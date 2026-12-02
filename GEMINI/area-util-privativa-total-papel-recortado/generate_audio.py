import asyncio
import json
import math
import random
import struct
import subprocess
import wave
from pathlib import Path
import edge_tts

VOICE = "pt-BR-AntonioNeural"
RATE = "+2%"

BLOCKS = [
    (
        "b1_hook",
        "Você já visitou um apartamento anunciado com cento e dez metros quadrados... e, quando entrou, sentiu que ele era bem menor?",
    ),
    (
        "b2_bridge",
        "Na maioria das vezes, não é impressão sua. É que o mercado usa três nomes diferentes pra medir o mesmo imóvel: área útil, área privativa e área total.",
    ),
    (
        "b3_util",
        "Vamos começar pela área útil, que a gente também chama de área de vassoura. É literalmente o espaço onde você pisa e coloca os seus móveis... medido por dentro, de uma parede até a outra, sem contar a espessura das paredes nem os pilares. É essa medida que te diz se o sofá e a cama cabem de verdade.",
    ),
    (
        "b4_privativa",
        "Agora, quando você soma a área útil com a espessura das paredes — inteiras na fachada e metade das paredes divididas com o vizinho — mais a varanda, você chega na área privativa. Em muitos prédios, a vaga de garagem ou o depósito também podem entrar como área privativa acessória. E é esse número oficial que costuma valer na matrícula do imóvel.",
    ),
    (
        "b5_total",
        "Por fim, vem a área total. Ela pega a sua área privativa e soma a sua parte proporcional nas áreas comuns do condomínio: hall, corredores, escadas, elevadores, portaria e toda a área de lazer. Por isso, dois apartamentos com os mesmos cento e dez metros de área total podem ter tamanhos bem diferentes por dentro, dependendo de quanto lazer o prédio tem.",
    ),
    (
        "b6_trap",
        "E é aqui que muita gente cai numa armadilha sem perceber. Quando você compara o preço do metro quadrado de dois anúncios, precisa confirmar se os dois estão falando da mesma metragem. Um imóvel de oitocentos mil parece muito mais barato por metro quadrado quando o anúncio usa a área total, e bem mais caro quando usa a área privativa... mesmo sendo exatamente o mesmo apartamento.",
    ),
    (
        "b7_conclusion",
        "Não existe metragem errada — existe comparação injusta. Antes de fechar ou visitar, pergunta sempre: esse tamanho é de área útil, privativa ou total?",
    ),
    (
        "b8_cta",
        "Salva esse vídeo pra consultar na próxima visita. E se quiser ajuda pra analisar a planta de um imóvel antes de comprar, manda PLANTA no direct.",
    ),
]

ASSETS = Path(__file__).parent / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def get_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_time(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


async def generate_narration():
    tmp_dir = ASSETS / "_tmp_tts"
    tmp_dir.mkdir(exist_ok=True)

    all_words = []
    block_timings = []
    concat_inputs = []
    offset = 0.0
    pause_gap = 0.24

    for idx, (block_id, text) in enumerate(BLOCKS):
        mp3_path = tmp_dir / f"{block_id}.mp3"
        clean_text = text.replace("...", ",").replace(" — ", ", ")
        words = []
        for attempt in range(4):
            try:
                com = edge_tts.Communicate(clean_text, VOICE, rate=RATE, boundary="WordBoundary")
                words = []
                with open(mp3_path, "wb") as f:
                    async for ch in com.stream():
                        if ch["type"] == "audio":
                            f.write(ch["data"])
                        elif ch["type"] == "WordBoundary":
                            start_s = ch["offset"] / 10_000_000.0
                            dur_s = ch["duration"] / 10_000_000.0
                            words.append({
                                "word": ch["text"],
                                "start": round(offset + start_s, 3),
                                "end": round(offset + start_s + dur_s, 3),
                                "block": block_id,
                            })
                break
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.2 * (attempt + 1))
        await asyncio.sleep(0.3)
        dur = get_duration(mp3_path)
        block_timings.append({
            "id": block_id,
            "start": round(offset, 3),
            "end": round(offset + dur, 3),
            "duration": round(dur, 3),
        })
        all_words.extend(words)
        concat_inputs.append(mp3_path)
        offset += dur
        if idx < len(BLOCKS) - 1:
            sil_path = tmp_dir / f"sil_{idx}.mp3"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", str(pause_gap), "-q:a", "4", str(sil_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            concat_inputs.append(sil_path)
            offset += pause_gap

    list_file = tmp_dir / "concat.txt"
    list_file.write_text(
        "\n".join(f"file '{p.as_posix()}'" for p in concat_inputs),
        encoding="utf-8",
    )
    narration_mp3 = ASSETS / "narration.mp3"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
            "-af", "aresample=44100,loudnorm=I=-15:TP=-1.5:LRA=9",
            "-c:a", "libmp3lame", "-b:a", "192k", str(narration_mp3),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    final_dur = get_duration(narration_mp3)

    srt_lines = []
    chunk = []
    idx_srt = 1
    for i, w in enumerate(all_words):
        chunk.append(w)
        flush = False
        if len(chunk) >= 4:
            flush = True
        elif i + 1 < len(all_words):
            gap = all_words[i + 1]["start"] - w["end"]
            if gap > 0.30 or all_words[i + 1]["block"] != w["block"]:
                flush = True
        else:
            flush = True
        if flush:
            srt_lines.append(
                f"{idx_srt}\n{fmt_srt_time(chunk[0]['start'])} --> {fmt_srt_time(chunk[-1]['end'])}\n"
                + " ".join(x["word"] for x in chunk)
                + "\n"
            )
            idx_srt += 1
            chunk = []

    (ASSETS / "narration.srt").write_text("\n".join(srt_lines), encoding="utf-8")
    meta = {
        "voice": VOICE,
        "narration_duration": round(final_dur, 3),
        "outro_duration": 3.0,
        "total_duration": round(final_dur + 3.0, 3),
        "blocks": block_timings,
        "words": all_words,
    }
    (ASSETS / "narration_words.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return meta


def generate_editorial_music(total_duration: float, outro_start: float):
    """Warm architectural daylight felt-piano & soft strings bed with gentle outro resolution."""
    sr = 22050
    n_samples = int(math.ceil(total_duration * sr))
    wav_path = ASSETS / "_tmp_tts" / "music_bed.wav"
    mp3_path = ASSETS / "music_bed.mp3"

    # Warm editorial daylight progression: Cmaj9 -> Am9 -> Fmaj7 -> G6
    chords = [
        [130.81, 196.00, 246.94, 293.66, 329.63],  # Cmaj9
        [110.00, 164.81, 220.00, 246.94, 261.63],  # Am9
        [174.61, 220.00, 261.63, 329.63, 392.00],  # Fmaj7
        [196.00, 246.94, 293.66, 329.63, 392.00],  # G6
    ]
    # Gentle felt-piano arpeggio note offsets inside each 4s bar
    arp_times = [0.0, 0.75, 1.5, 2.25, 3.0]
    chord_len = 4.0

    frames = bytearray()
    for i in range(n_samples):
        t = i / sr
        c_idx = int(t / chord_len) % len(chords)
        local_t = t % chord_len
        next_idx = (c_idx + 1) % len(chords)

        blend = max(0.0, (local_t - (chord_len - 0.9)) / 0.9)
        blend = blend * blend * (3.0 - 2.0 * blend)

        # Warm sustained pad
        pad = 0.0
        for f1, f2 in zip(chords[c_idx][:4], chords[next_idx][:4]):
            s1 = math.sin(2.0 * math.pi * f1 * t) + 0.18 * math.sin(4.0 * math.pi * f1 * t)
            s2 = math.sin(2.0 * math.pi * f2 * t) + 0.18 * math.sin(4.0 * math.pi * f2 * t)
            pad += s1 * (1.0 - blend) + s2 * blend
        pad /= 5.2

        # Soft felt-piano plucks (muted upper harmonics)
        piano = 0.0
        chord_notes = chords[c_idx]
        for k, nt in enumerate(arp_times):
            dt = local_t - nt
            if 0.0 <= dt < 2.2:
                freq = chord_notes[k % len(chord_notes)] * 2.0
                attack = min(1.0, dt / 0.025)
                decay = math.exp(-dt * 2.1)
                tone = (
                    0.75 * math.sin(2.0 * math.pi * freq * t)
                    + 0.20 * math.sin(4.0 * math.pi * freq * t) * math.exp(-dt * 4.0)
                )
                piano += tone * attack * decay * 0.24

        val = pad * 0.68 + piano * 0.65

        # Overall envelope: soft intro, steady under voice, warm swell on outro, clean fade out
        env = 1.0
        if t < 1.0:
            env *= t / 1.0
        if t >= outro_start:
            swell = min(1.0, (t - outro_start) / 1.0)
            env *= 1.0 + 0.9 * swell
        if t > total_duration - 0.85:
            env *= max(0.0, (total_duration - t) / 0.85)

        sample = max(-1.0, min(1.0, val * env * 0.24))
        frames.extend(struct.pack("<h", int(sample * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(frames)

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(wav_path),
            "-af", "lowpass=f=2200,aecho=0.8:0.85:55:0.22",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def generate_paper_sfx(meta: dict):
    """Synthesize subtle tactile paper foley (slides, folds, soft architectural stamps) synced to blocks."""
    sr = 22050
    total_dur = meta["total_duration"]
    n_samples = int(math.ceil(total_dur * sr))
    buf = [0.0] * n_samples
    rng = random.Random(7119)  # deterministic seed

    bmap = {b["id"]: b for b in meta["blocks"]}

    def add_paper_slide(t0: float, dur: float = 0.34, amp: float = 0.22):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        prev2 = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            # Smooth friction bell curve
            env = math.sin(math.pi * u) ** 1.6
            white = rng.uniform(-1.0, 1.0)
            # Simple gentle resonant smoothing for paper-on-paper swish
            hp = white - 0.65 * prev
            lp = 0.32 * hp + 0.68 * prev2
            prev = white
            prev2 = lp
            buf[idx] += lp * env * amp

    def add_paper_fold(t0: float, dur: float = 0.22, amp: float = 0.25):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            # Crisp double-peak crease envelope
            env = (math.exp(-u * 9.0) * 0.7 + math.exp(-((u - 0.42) ** 2) / 0.015) * 0.9) * (1.0 - u)
            white = rng.uniform(-1.0, 1.0)
            crisp = white - 0.82 * prev
            prev = white
            thump = math.sin(2.0 * math.pi * 155.0 * (j / sr)) * math.exp(-u * 14.0) * 0.22
            buf[idx] += (crisp * 0.55 + thump) * env * amp

    def add_stamp(t0: float, amp: float = 0.26):
        i0 = max(0, int(t0 * sr))
        length = int(0.14 * sr)
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            # Soft wooden-rubber stamp thud + subtle paper contact
            thud = math.sin(2.0 * math.pi * (128.0 - 45.0 * dt) * dt) * math.exp(-dt * 34.0)
            click = rng.uniform(-1.0, 1.0) * math.exp(-dt * 95.0) * 0.28
            buf[idx] += (thud * 0.85 + click) * amp

    # Cue paper foley to exact block events
    add_paper_slide(0.35, 0.36, 0.22)  # Flyer slides aside in hook
    add_stamp(2.1, 0.20)               # 72m2 gold sheet docks

    add_paper_slide(bmap["b2_bridge"]["start"] + 0.2, 0.34, 0.20)  # 3 divider tabs slide in

    add_paper_slide(bmap["b3_util"]["start"] + 0.15, 0.32, 0.18)   # Zoom & gold floor highlight
    add_stamp(bmap["b3_util"]["start"] + 1.8, 0.22)                # 72 m2 seal
    add_paper_fold(bmap["b3_util"]["start"] + 5.2, 0.20, 0.18)     # Furniture landing
    add_paper_slide(bmap["b3_util"]["start"] + 8.5, 0.30, 0.16)    # Architect scale ruler slides

    add_paper_slide(bmap["b4_privativa"]["start"] + 0.15, 0.38, 0.22)  # Graphite wall frame rises
    add_paper_fold(bmap["b4_privativa"]["start"] + 6.4, 0.24, 0.24)    # Balcony flap unfolds
    add_paper_slide(bmap["b4_privativa"]["start"] + 10.2, 0.30, 0.18)  # Garage/deposit card slides
    add_stamp(bmap["b4_privativa"]["start"] + 13.8, 0.26)              # MATRÍCULA NBR 12721 stamp

    add_paper_slide(bmap["b5_total"]["start"] + 0.2, 0.40, 0.22)       # Common area tiles slide in
    add_paper_fold(bmap["b5_total"]["start"] + 7.5, 0.24, 0.22)        # Fração ideal slice docks
    add_stamp(bmap["b5_total"]["start"] + 9.2, 0.24)                   # 110 m2 seal

    add_paper_slide(bmap["b6_trap"]["start"] + 0.15, 0.42, 0.24)       # Board pans to 2 listing cards
    add_stamp(bmap["b6_trap"]["start"] + 7.2, 0.24)                    # R$ 7.272/m2
    add_stamp(bmap["b6_trap"]["start"] + 10.2, 0.24)                   # R$ 9.756/m2
    add_stamp(bmap["b6_trap"]["start"] + 12.8, 0.30)                   # É O MESMO APARTAMENTO seal

    add_paper_slide(bmap["b7_conclusion"]["start"] + 0.15, 0.38, 0.22) # Exploded 2.5D stack
    add_paper_fold(bmap["b8_cta"]["start"] + 0.25, 0.28, 0.25)         # Architectural folder closes
    add_paper_slide(meta["narration_duration"] - 0.15, 0.48, 0.28)     # Black cardstock sheet closes for outro

    wav_path = ASSETS / "_tmp_tts" / "sfx_paper.wav"
    mp3_path = ASSETS / "sfx_paper.mp3"

    frames = bytearray()
    for s in buf:
        clamped = max(-0.95, min(0.95, s))
        frames.extend(struct.pack("<h", int(clamped * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(frames)

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(wav_path),
            "-af", "highpass=f=90,lowpass=f=6500",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    meta = asyncio.run(generate_narration())
    generate_editorial_music(meta["total_duration"], meta["narration_duration"])
    generate_paper_sfx(meta)
    print(json.dumps({
        "narration_duration": meta["narration_duration"],
        "total_duration": meta["total_duration"],
        "blocks": meta["blocks"],
        "word_count": len(meta["words"]),
    }, ensure_ascii=False, indent=2))
