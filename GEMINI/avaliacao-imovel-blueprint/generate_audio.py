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
        "Você já tentou descobrir quanto vale o seu imóvel... olhando o preço que o vizinho colocou no anúncio?",
    ),
    (
        "b2_trap",
        "Parece o caminho mais lógico, mas quase sempre leva a um erro caro. É que o valor publicado num portal é o preço de oferta — aquilo que o dono gostaria de receber. Não é, necessariamente, o valor pelo qual os imóveis estão sendo fechados de verdade.",
    ),
    (
        "b3_nbr",
        "Uma avaliação profissional não nasce de achismo, nem de quanto você gastou na reforma. No Brasil, ela segue normas técnicas, como a NBR catorze seiscentos e cinquenta e três, e parte de um princípio simples: comparar imóveis realmente parecidos, na mesma régua.",
    ),
    (
        "b4_comp",
        "Funciona assim. Primeiro, o avaliador levanta imóveis semelhantes na mesma microrregião — e aqui, duas ruas de distância já mudam tudo. Depois, aplica o que a gente chama de homogeneização: ajusta cada diferença técnica entre eles. Metragem privativa real, posição do sol, andar, vista, vagas de garagem e o estado de conservação da planta.",
    ),
    (
        "b5_doc",
        "E não para na estrutura física. O mercado também olha pra documentação — se a matrícula está redonda e aceita financiamento — e pro momento de liquidez daquela faixa de preço. Um imóvel muito bem reformado, mas com problema de registro, perde compradores na hora e o valor sente esse peso.",
    ),
    (
        "b6_range",
        "No fim, uma boa avaliação não entrega um número mágico cravado na pedra. Ela aponta uma faixa realista de mercado. Porque colocar um preço muito acima, só pra testar, costuma ter o efeito contrário: o imóvel fica meses parado, perde atratividade... e muitas vezes acaba vendendo por menos do que valia no começo.",
    ),
    (
        "b7_conclusion",
        "Avaliar bem não é jogar o preço pra baixo pra vender rápido, nem inflar pra agradar. É usar dado real pra você vender no melhor valor, no tempo certo.",
    ),
    (
        "b8_cta",
        "Salva esse vídeo pra consultar antes de anunciar ou fazer uma proposta. E se quiser avaliar um imóvel com critério, manda VALOR no direct.",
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
    pause_gap = 0.28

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
        await asyncio.sleep(0.25)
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
        "outro_duration": 3.2,
        "total_duration": round(final_dur + 3.2, 3),
        "blocks": block_timings,
        "words": all_words,
    }
    (ASSETS / "narration_words.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return meta


def generate_noir_architectural_music(total_duration: float, outro_start: float):
    """Minimalist architectural noir electronic ambient bed: deep sub-pulse, warm glass rhodes, subtle arpeggio."""
    sr = 22050
    n_samples = int(math.ceil(total_duration * sr))
    wav_path = ASSETS / "_tmp_tts" / "music_bed.wav"
    mp3_path = ASSETS / "music_bed.mp3"

    # Sophisticated dark luxury progression: Dm9 -> Bbmaj7 -> Gm9 -> A7sus4
    chords = [
        [73.42, 146.83, 174.61, 220.00, 261.63, 329.63],  # Dm9
        [58.27, 116.54, 174.61, 220.00, 293.66, 349.23],  # Bbmaj7
        [98.00, 146.83, 196.00, 233.08, 293.66, 349.23],  # Gm9
        [55.00, 110.00, 164.81, 220.00, 293.66, 329.63],  # A7sus4
    ]
    arp_times = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    chord_len = 4.0

    frames = bytearray()
    for i in range(n_samples):
        t = i / sr
        c_idx = int(t / chord_len) % len(chords)
        local_t = t % chord_len
        next_idx = (c_idx + 1) % len(chords)

        blend = max(0.0, (local_t - (chord_len - 1.0)) / 1.0)
        blend = blend * blend * (3.0 - 2.0 * blend)

        # Deep warm bass pulse (subtle architectural heartbeat every 1.0s)
        sub_f = chords[c_idx][0] * (1.0 - blend) + chords[next_idx][0] * blend
        pulse = 0.72 + 0.28 * math.exp(-((t % 1.0) * 5.0))
        sub = math.sin(2.0 * math.pi * sub_f * t) * 0.28 * pulse

        # Velvet dark synth pad
        pad = 0.0
        for f1, f2 in zip(chords[c_idx][1:5], chords[next_idx][1:5]):
            s1 = math.sin(2.0 * math.pi * f1 * t) + 0.12 * math.sin(4.0 * math.pi * f1 * t)
            s2 = math.sin(2.0 * math.pi * f2 * t) + 0.12 * math.sin(4.0 * math.pi * f2 * t)
            pad += s1 * (1.0 - blend) + s2 * blend
        pad /= 5.4

        # Subtle precision glass pluck arpeggio
        pluck = 0.0
        chord_notes = chords[c_idx][2:]
        for k, nt in enumerate(arp_times):
            dt = local_t - nt
            if 0.0 <= dt < 1.3:
                freq = chord_notes[k % len(chord_notes)] * 2.0
                attack = min(1.0, dt / 0.015)
                decay = math.exp(-dt * 3.6)
                tone = 0.8 * math.sin(2.0 * math.pi * freq * t) + 0.2 * math.sin(6.0 * math.pi * freq * t) * math.exp(-dt * 7.0)
                pluck += tone * attack * decay * (0.16 if k % 2 == 0 else 0.09)

        val = sub + pad * 0.58 + pluck * 0.55

        # Envelope: gentle entry, steady under voice, warm gold swell on outro
        env = 1.0
        if t < 0.9:
            env *= t / 0.9
        if t >= outro_start:
            swell = min(1.0, (t - outro_start) / 0.9)
            env *= 1.0 + 0.95 * swell
        if t > total_duration - 0.8:
            env *= max(0.0, (total_duration - t) / 0.8)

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
            "-af", "lowpass=f=2600,aecho=0.8:0.86:60:0.25",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def generate_blueprint_sfx(meta: dict):
    """Synthesize architectural CAD sound design: drafting pen sweeps, sonar radar pings, caliper ticks, tonal chime."""
    sr = 22050
    total_dur = meta["total_duration"]
    n_samples = int(math.ceil(total_dur * sr))
    buf = [0.0] * n_samples
    rng = random.Random(14653)  # ABNT NBR 14653 deterministic seed

    bmap = {b["id"]: b for b in meta["blocks"]}

    def add_line_sweep(t0: float, dur: float = 0.42, amp: float = 0.20, f_start: float = 900.0, f_end: float = 2100.0):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            dt = j / sr
            env = math.sin(math.pi * u) ** 1.4
            white = rng.uniform(-1.0, 1.0)
            crisp = white - 0.88 * prev
            prev = white
            freq = f_start + (f_end - f_start) * u
            whistle = math.sin(2.0 * math.pi * freq * dt) * 0.12
            buf[idx] += (crisp * 0.32 + whistle) * env * amp

    def add_sonar_ping(t0: float, freq: float = 880.0, amp: float = 0.22):
        i0 = max(0, int(t0 * sr))
        length = int(0.65 * sr)
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            env = min(1.0, dt / 0.008) * math.exp(-dt * 5.8)
            s = 0.78 * math.sin(2.0 * math.pi * freq * dt) + 0.22 * math.sin(4.0 * math.pi * freq * dt)
            buf[idx] += s * env * amp

    def add_caliper_tick(t0: float, amp: float = 0.24, pitch: float = 1650.0):
        i0 = max(0, int(t0 * sr))
        length = int(0.055 * sr)
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            env = math.exp(-dt * 95.0)
            click = math.sin(2.0 * math.pi * pitch * dt) * 0.65 + rng.uniform(-1.0, 1.0) * 0.35
            buf[idx] += click * env * amp

    def add_gold_chime(t0: float, amp: float = 0.28):
        i0 = max(0, int(t0 * sr))
        length = int(1.6 * sr)
        freqs = [587.33, 880.00, 1174.66]  # D5, A5, D6
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            env = min(1.0, dt / 0.015) * math.exp(-dt * 2.4)
            s = sum(math.sin(2.0 * math.pi * f * dt) * (0.5 ** k) for k, f in enumerate(freqs))
            buf[idx] += s * env * amp * 0.6

    # Synced CAD cues across all 9 acts
    add_line_sweep(0.25, 0.45, 0.18, 700, 1600)          # Hook: listing card tether + question pulse
    add_caliper_tick(1.9, 0.20, 1500)

    # Block 2: Dual parallel dimension bars
    t2 = bmap["b2_trap"]["start"]
    add_line_sweep(t2 + 0.2, 0.45, 0.20, 600, 1400)
    add_caliper_tick(t2 + 4.8, 0.22, 1400)               # Oferta bar
    add_caliper_tick(t2 + 9.2, 0.24, 1800)               # Valor fechado bar
    add_sonar_ping(t2 + 11.4, 740.0, 0.16)               # GAP highlight

    # Block 3: ABNT NBR 14653 stamp & calibration level
    t3 = bmap["b3_nbr"]["start"]
    add_line_sweep(t3 + 0.25, 0.40, 0.18, 800, 1800)
    add_sonar_ping(t3 + 5.8, 880.0, 0.20)                # NBR 14653 stamp draw
    add_caliper_tick(t3 + 9.8, 0.22, 1750)               # Mesma régua lock

    # Block 4: Zoom out neighborhood radar + triangulation + scanline homogenization
    t4 = bmap["b4_comp"]["start"]
    add_line_sweep(t4 + 0.2, 0.55, 0.22, 500, 1500)      # Zoom out to city block
    add_sonar_ping(t4 + 2.4, 660.0, 0.22)                # Comparable A
    add_sonar_ping(t4 + 3.4, 784.0, 0.22)                # Comparable B
    add_sonar_ping(t4 + 4.4, 987.77, 0.22)               # Comparable C
    add_line_sweep(t4 + 8.5, 0.55, 0.22, 900, 2200)      # Zoom back in + golden scanline
    for k in range(5):
        add_caliper_tick(t4 + 10.6 + k * 1.45, 0.22, 1500 + k * 110)

    # Block 5: X-ray overlay + matricula + liquidity gauge
    t5 = bmap["b5_doc"]["start"]
    add_line_sweep(t5 + 0.2, 0.45, 0.20, 750, 1900)
    add_sonar_ping(t5 + 3.4, 880.0, 0.20)                # Matricula OK
    add_caliper_tick(t5 + 7.2, 0.24, 1200)               # Liquidity gauge sweep
    add_caliper_tick(t5 + 10.5, 0.26, 980)               # Warning dip
    add_sonar_ping(t5 + 13.8, 1046.5, 0.18)              # Recovery

    # Block 6: Market range ruler + stalled days counter
    t6 = bmap["b6_range"]["start"]
    add_line_sweep(t6 + 0.2, 0.50, 0.20, 650, 1650)
    add_gold_chime(t6 + 4.2, 0.22)                       # Fair range bracket R$ 860k - 910k
    for k in range(6):
        add_caliper_tick(t6 + 8.6 + k * 0.48, 0.18, 1300 + k * 70)  # 30 -> 120 -> 240 dias
    add_line_sweep(t6 + 13.4, 0.55, 0.22, 1600, 650)     # Price drop arc to R$ 820k

    # Block 7: 2.5D extrusion + Price x Time equilibrium
    t7 = bmap["b7_conclusion"]["start"]
    add_line_sweep(t7 + 0.2, 0.50, 0.20, 700, 1750)
    add_gold_chime(t7 + 5.2, 0.22)

    # Block 8: CTA frame lock
    t8 = bmap["b8_cta"]["start"]
    add_line_sweep(t8 + 0.2, 0.42, 0.20, 800, 1900)
    add_caliper_tick(t8 + 4.2, 0.24, 1850)

    # Block 9: Outro mechanical lock + warm gold brand chime
    t9 = meta["narration_duration"]
    add_caliper_tick(t9 + 0.05, 0.28, 1950)
    add_gold_chime(t9 + 0.22, 0.30)

    wav_path = ASSETS / "_tmp_tts" / "sfx_blueprint.wav"
    mp3_path = ASSETS / "sfx_blueprint.mp3"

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
            "-af", "highpass=f=110,lowpass=f=7200",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    meta = asyncio.run(generate_narration())
    generate_noir_architectural_music(meta["total_duration"], meta["narration_duration"])
    generate_blueprint_sfx(meta)
    print(json.dumps({
        "narration_duration": meta["narration_duration"],
        "total_duration": meta["total_duration"],
        "blocks": meta["blocks"],
        "word_count": len(meta["words"]),
    }, ensure_ascii=False, indent=2))
