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
        "Juros de treze por cento e o país crescendo menos de um por cento. Essa é a previsão pra dois mil e vinte e sete. E mesmo assim, tem endereço que vai disparar.",
    ),
    (
        "b2_pessimism",
        "Olhando só pra essa manchete, a reação mais natural é pisar no freio. Pensar: 'segura, espera a poeira baixar'. E faz sentido — quando o noticiário fala em juros altos e economia travada, parece que o mercado inteiro congela junto.",
    ),
    (
        "b3_sp",
        "Só que a cidade não se move igual. Olha o que já acontece em São Paulo sob esses mesmos juros. De um lado, escritórios nos endereços mais disputados batendo recorde de aluguel. Do outro, prédios perdendo força e esvaziando mês após mês. Mesma cidade. Mesmo ano. Mesmos juros. Resultados opostos.",
    ),
    (
        "b4_bridge",
        "Quem decide pela manchete quase sempre olha pra média do país. Só que ninguém compra a média — você compra um endereço.",
    ),
    (
        "b5_niteroi_today",
        "Traz isso pra Niterói e olha pro Centro como exemplo. Hoje, ele concentra quarenta e um por cento dos empregos da cidade, mas só cinco por cento dos moradores. Na prática: um bairro lotado de dia... e vazio à noite.",
    ),
    (
        "b6_niteroi_turn",
        "Mas olha o que começou a mudar. Trinta e cinco por cento dos lançamentos residenciais de dois mil e vinte e cinco foram lá. E a prefeitura quer mais do que dobrar o número de moradores da região. Quando milhares de pessoas passam a morar onde antes só se trabalhava... o bairro deixa de apagar às seis da tarde. Você já imagina o que acontece com a rua quando isso vira realidade.",
    ),
    (
        "b7_resolution",
        "Os números do país podem parecer duros no papel. Mas o movimento real acontece quarteirão por quarteirão. Dois mil e vinte e sete não é o ano de esperar nem de correr. É o ano de escolher. Não invista na média. Invista no endereço.",
    ),
    (
        "b8_cta",
        "Salva esse vídeo pra não decidir no susto. E se quiser analisar endereços estratégicos em Niterói com a nossa equipe, manda dois mil e vinte e sete no direct.",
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


def generate_editorial_music(total_duration: float, outro_start: float, niteroi_turn_start: float):
    """Minimalist dark-luxury financial documentary bed: deep piano + restrained pulse, warming at Niteroi turn."""
    sr = 22050
    n_samples = int(math.ceil(total_duration * sr))
    wav_path = ASSETS / "_tmp_tts" / "music_bed.wav"
    mp3_path = ASSETS / "music_bed.mp3"

    # Dark analytical progression (Dm9 -> Bbmaj7 -> Gm9 -> A7sus4)
    dark_chords = [
        [73.42, 110.00, 146.83, 174.61, 220.00],  # Dm9
        [58.27, 116.54, 146.83, 174.61, 220.00],  # Bbmaj7
        [98.00, 116.54, 146.83, 196.00, 220.00],  # Gm9
        [55.00, 110.00, 146.83, 164.81, 220.00],  # Asus4
    ]
    # Warmer hopeful progression for Niteroi New Cycle & Resolution (Fmaj9 -> Cmaj9 -> Dm9 -> Csus2)
    warm_chords = [
        [87.31, 130.81, 164.81, 196.00, 261.63],  # Fmaj9
        [65.41, 130.81, 164.81, 196.00, 293.66],  # Cmaj9
        [73.42, 110.00, 164.81, 196.00, 261.63],  # Dm11
        [65.41, 98.00, 146.83, 196.00, 261.63],   # Csus2
    ]

    arp_times = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    chord_len = 4.0

    frames = bytearray()
    for i in range(n_samples):
        t = i / sr
        chords = warm_chords if t >= niteroi_turn_start else dark_chords
        c_idx = int(t / chord_len) % len(chords)
        local_t = t % chord_len
        next_idx = (c_idx + 1) % len(chords)

        blend = max(0.0, (local_t - (chord_len - 0.85)) / 0.85)
        blend = blend * blend * (3.0 - 2.0 * blend)

        # Deep warm pad
        pad = 0.0
        for f1, f2 in zip(chords[c_idx][:4], chords[next_idx][:4]):
            s1 = math.sin(2.0 * math.pi * f1 * t) + 0.16 * math.sin(4.0 * math.pi * f1 * t)
            s2 = math.sin(2.0 * math.pi * f2 * t) + 0.16 * math.sin(4.0 * math.pi * f2 * t)
            pad += s1 * (1.0 - blend) + s2 * blend
        pad /= 4.8

        # Restrained muted bass pulse every 0.5s (120 BPM editorial tick)
        beat_t = t % 0.5
        bass_freq = chords[c_idx][0]
        pulse = math.sin(2.0 * math.pi * bass_freq * t) * math.exp(-beat_t * 7.5) * 0.28

        # Felt piano motif
        piano = 0.0
        chord_notes = chords[c_idx]
        for k, nt in enumerate(arp_times):
            dt = local_t - nt
            if 0.0 <= dt < 1.8 and (k % 2 == 0 or t >= niteroi_turn_start):
                freq = chord_notes[(k % 3) + 2] * 2.0
                attack = min(1.0, dt / 0.02)
                decay = math.exp(-dt * 2.6)
                tone = (
                    0.78 * math.sin(2.0 * math.pi * freq * t)
                    + 0.18 * math.sin(4.0 * math.pi * freq * t) * math.exp(-dt * 4.5)
                )
                piano += tone * attack * decay * 0.22

        val = pad * 0.62 + pulse * 0.45 + piano * 0.58

        env = 1.0
        if t < 0.8:
            env *= t / 0.8
        if t >= outro_start:
            swell = min(1.0, (t - outro_start) / 0.9)
            env *= 1.0 + 0.85 * swell
        if t > total_duration - 0.85:
            env *= max(0.0, (total_duration - t) / 0.85)

        sample = max(-1.0, min(1.0, val * env * 0.25))
        frames.extend(struct.pack("<h", int(sample * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(frames)

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(wav_path),
            "-af", "lowpass=f=2400,aecho=0.8:0.85:50:0.20",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def generate_collage_sfx(meta: dict):
    """Tactile paper & cardboard foley: crisp paper tear, cardboard thuds, stamp hits, paper slide, fold pops, cardstock close."""
    sr = 22050
    total_dur = meta["total_duration"]
    n_samples = int(math.ceil(total_dur * sr))
    buf = [0.0] * n_samples
    rng = random.Random(2027)

    bmap = {b["id"]: b for b in meta["blocks"]}

    def add_paper_tear(t0: float, dur: float = 0.48, amp: float = 0.34):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        prev2 = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            # Ripping fiber envelope with jagged micro-bursts
            rip_mod = 0.65 + 0.35 * math.sin(u * 48.0) * math.sin(u * 19.0)
            env = (math.sin(math.pi * u) ** 0.9) * rip_mod
            white = rng.uniform(-1.0, 1.0)
            hp = white - 0.78 * prev
            bp = 0.48 * hp + 0.52 * prev2
            prev = white
            prev2 = bp
            buf[idx] += bp * env * amp

    def add_cardboard_thud(t0: float, amp: float = 0.30):
        i0 = max(0, int(t0 * sr))
        length = int(0.18 * sr)
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            body = math.sin(2.0 * math.pi * (108.0 - 42.0 * dt) * dt) * math.exp(-dt * 26.0)
            paper_tap = rng.uniform(-1.0, 1.0) * math.exp(-dt * 75.0) * 0.25
            buf[idx] += (body * 0.85 + paper_tap) * amp

    def add_stamp(t0: float, amp: float = 0.28):
        i0 = max(0, int(t0 * sr))
        length = int(0.13 * sr)
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            dt = j / sr
            thud = math.sin(2.0 * math.pi * (142.0 - 55.0 * dt) * dt) * math.exp(-dt * 36.0)
            click = rng.uniform(-1.0, 1.0) * math.exp(-dt * 110.0) * 0.32
            buf[idx] += (thud * 0.8 + click) * amp

    def add_paper_slide(t0: float, dur: float = 0.36, amp: float = 0.22):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        prev2 = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            env = math.sin(math.pi * u) ** 1.6
            white = rng.uniform(-1.0, 1.0)
            hp = white - 0.65 * prev
            lp = 0.32 * hp + 0.68 * prev2
            prev = white
            prev2 = lp
            buf[idx] += lp * env * amp

    def add_paper_fold(t0: float, dur: float = 0.22, amp: float = 0.26):
        i0 = max(0, int(t0 * sr))
        length = int(dur * sr)
        prev = 0.0
        for j in range(length):
            idx = i0 + j
            if idx >= n_samples:
                break
            u = j / max(1, length - 1)
            env = (math.exp(-u * 9.0) * 0.7 + math.exp(-((u - 0.42) ** 2) / 0.015) * 0.9) * (1.0 - u)
            white = rng.uniform(-1.0, 1.0)
            crisp = white - 0.82 * prev
            prev = white
            thump = math.sin(2.0 * math.pi * 160.0 * (j / sr)) * math.exp(-u * 14.0) * 0.22
            buf[idx] += (crisp * 0.55 + thump) * env * amp

    # Find exact timestamps of key spoken words for razor-sharp foley sync
    words = meta["words"]
    def find_word_time(block_id: str, needle: str, fallback: float) -> float:
        for w in words:
            if w["block"] == block_id and needle in w["word"].lower():
                return w["start"]
        return fallback

    # Block 1: Hook — paper tear right when "mesmo assim" / "disparar" hits
    b1 = bmap["b1_hook"]
    tear_t = find_word_time("b1_hook", "mesmo", b1["start"] + 5.2)
    add_stamp(b1["start"] + 0.15, 0.22)
    add_paper_tear(tear_t, 0.50, 0.34)
    add_cardboard_thud(tear_t + 0.35, 0.28)

    # Block 2: Pessimism — headlines pile up + ESPERAR? padlock stamp
    b2 = bmap["b2_pessimism"]
    add_paper_slide(b2["start"] + 0.15, 0.38, 0.22)
    add_cardboard_thud(find_word_time("b2_pessimism", "freio", b2["start"] + 3.2), 0.28)
    add_stamp(find_word_time("b2_pessimism", "congela", b2["start"] + 9.0), 0.24)

    # Block 3: Sao Paulo — split + 2 buildings + 4 rhythmic stamps
    b3 = bmap["b3_sp"]
    add_paper_fold(b3["start"] + 0.15, 0.26, 0.24)
    add_cardboard_thud(find_word_time("b3_sp", "recorde", b3["start"] + 7.2), 0.28)
    add_cardboard_thud(find_word_time("b3_sp", "esvaziando", b3["start"] + 11.2), 0.26)
    # Four stamps: Mesma cidade / Mesmo ano / Mesmos juros / Resultados opostos
    s_cidade = find_word_time("b3_sp", "cidade", b3["end"] - 5.0)
    # Find the second occurrence of "cidade" (near the end of b3)
    b3_words = [w for w in words if w["block"] == "b3_sp"]
    for w in reversed(b3_words):
        if "mesma" in w["word"].lower():
            s_cidade = w["start"]
            break
    s_ano = find_word_time("b3_sp", "ano", s_cidade + 1.0)
    s_juros = s_ano + 1.0
    for w in reversed(b3_words):
        if "juros" in w["word"].lower():
            s_juros = w["start"]
            break
    s_res = find_word_time("b3_sp", "resultados", s_juros + 1.0)
    add_stamp(s_cidade, 0.26)
    add_stamp(s_ano, 0.26)
    add_stamp(s_juros, 0.26)
    add_stamp(s_res, 0.32)

    # Block 4: Bridge — fold MEDIA aside, gold pin on ENDERECO
    b4 = bmap["b4_bridge"]
    add_paper_slide(b4["start"] + 0.15, 0.36, 0.22)
    add_paper_fold(find_word_time("b4_bridge", "ninguém", b4["start"] + 3.2), 0.24, 0.24)
    add_stamp(find_word_time("b4_bridge", "endereço", b4["start"] + 5.0), 0.28)

    # Block 5: Niteroi Today — map unfolds, day -> night disc rotation
    b5 = bmap["b5_niteroi_today"]
    add_paper_slide(b5["start"] + 0.15, 0.40, 0.24)
    add_cardboard_thud(find_word_time("b5_niteroi_today", "quarenta", b5["start"] + 4.0), 0.26)
    add_paper_slide(find_word_time("b5_niteroi_today", "cinco", b5["start"] + 7.5), 0.42, 0.26)
    add_cardboard_thud(find_word_time("b5_niteroi_today", "noite", b5["start"] + 11.0), 0.24)

    # Block 6: Niteroi New Cycle — pop-up residential towers + night awnings unfold
    b6 = bmap["b6_niteroi_turn"]
    add_paper_fold(b6["start"] + 0.20, 0.24, 0.24)
    add_cardboard_thud(find_word_time("b6_niteroi_turn", "trinta", b6["start"] + 2.5), 0.26)
    add_paper_fold(find_word_time("b6_niteroi_turn", "dobrar", b6["start"] + 8.0), 0.26, 0.25)
    add_paper_slide(find_word_time("b6_niteroi_turn", "seis", b6["start"] + 14.5), 0.38, 0.24)
    add_paper_fold(find_word_time("b6_niteroi_turn", "rua", b6["start"] + 18.0), 0.24, 0.24)

    # Block 7: Resolution — pull back + strike MEDIA + gold ENDERECO
    b7 = bmap["b7_resolution"]
    add_paper_slide(b7["start"] + 0.15, 0.38, 0.22)
    add_stamp(find_word_time("b7_resolution", "escolher", b7["start"] + 8.0), 0.26)
    add_stamp(find_word_time("b7_resolution", "endereço", b7["end"] - 1.5), 0.32)

    # Block 8: CTA — cardboard folder closes + gold wax seal
    b8 = bmap["b8_cta"]
    add_paper_fold(b8["start"] + 0.20, 0.28, 0.26)
    add_stamp(find_word_time("b8_cta", "direct", b8["end"] - 1.2), 0.28)

    # Block 9: Outro — heavy black cardstock closes over desk
    add_paper_slide(meta["narration_duration"] - 0.15, 0.48, 0.30)
    add_cardboard_thud(meta["narration_duration"] + 0.22, 0.30)

    wav_path = ASSETS / "_tmp_tts" / "sfx_collage.wav"
    mp3_path = ASSETS / "sfx_collage.mp3"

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
            "-af", "highpass=f=85,lowpass=f=6800",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    meta = asyncio.run(generate_narration())
    bmap = {b["id"]: b for b in meta["blocks"]}
    generate_editorial_music(
        meta["total_duration"],
        meta["narration_duration"],
        bmap["b6_niteroi_turn"]["start"],
    )
    generate_collage_sfx(meta)
    print(json.dumps({
        "narration_duration": meta["narration_duration"],
        "total_duration": meta["total_duration"],
        "blocks": meta["blocks"],
        "word_count": len(meta["words"]),
    }, ensure_ascii=False, indent=2))
