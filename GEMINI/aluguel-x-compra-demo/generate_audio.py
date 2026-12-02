import asyncio
import json
import math
import struct
import subprocess
import wave
from pathlib import Path
import edge_tts

VOICE = "pt-BR-AntonioNeural"
RATE = "+2%"

BLOCKS = [
    ("b1_hook", "Pagar aluguel é mesmo jogar dinheiro fora? Ou será que comprar na hora errada sai ainda mais caro?"),
    ("b2_bridge", "Olha, essa é a dúvida que a gente mais escuta por aqui. E sendo bem sincero... não existe resposta pronta. Depende da conta, e do momento que você está vivendo."),
    ("b3_costs", "O que mais confunde quem está decidindo é comparar só o aluguel com a parcela do financiamento, e parar por aí. Quando você compra, antes mesmo de pegar as chaves, já sai um dinheiro pesado do bolso: a entrada e a documentação... ITBI, escritura e registro, que costumam somar entre quatro e cinco por cento do imóvel."),
    ("b4_opportunity", "E tem uma coisa que quase ninguém coloca no papel: esse dinheiro parado na entrada poderia estar rendendo. Quando o aluguel é baixo perto do preço do imóvel, e os juros estão altos, a diferença entre comprar e alugar pode trabalhar a seu favor... claro, se você realmente investir essa sobra, e não gastar no dia a dia."),
    ("b5_rent", "Por isso, alugar faz muito sentido se você ainda não sabe se fica naquele bairro pelos próximos cinco anos, se a sua vida ou carreira estão mudando, ou se comprar agora for zerar a sua reserva. Nesses casos, você não está jogando dinheiro fora. Você está comprando liberdade e protegendo o seu caixa."),
    ("b6_buy", "Agora, o jogo vira quando você pensa no longo prazo. Se você já sabe onde quer morar, tem estabilidade de renda, uma boa entrada e achou um imóvel bem localizado... comprar deixa de ser só emoção. Você ganha paz pra reformar do seu jeito, foge de reajustes inesperados e transforma o esforço de todo mês em patrimônio seu de verdade."),
    ("b7_conclusion", "No fundo, é simples: alugar protege o seu caixa no curto prazo; comprar constrói estabilidade e patrimônio no longo prazo. O erro nunca é alugar ou comprar. É decidir no impulso, sem colocar tudo na ponta do lápis."),
    ("b8_cta", "Salva esse vídeo pra rever antes da sua próxima decisão. E se quiser fazer essa conta pro seu cenário real, manda CONTA aqui no direct."),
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
    pause_gap = 0.22  # subtle natural breathing pause between paragraphs

    for idx, (block_id, text) in enumerate(BLOCKS):
        mp3_path = tmp_dir / f"{block_id}.mp3"
        clean_text = text.replace("...", ",")
        words = []
        for attempt in range(4):
            try:
                com = edge_tts.Communicate(clean_text, VOICE, rate="+3%", boundary="WordBoundary")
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
            except Exception as e:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.2 * (attempt + 1))
        await asyncio.sleep(0.35)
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
                    "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=24000:cl=mono",
                    "-t", str(pause_gap), "-q:a", "4", str(sil_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            concat_inputs.append(sil_path)
            offset += pause_gap

    # Concatenate into assets/narration.mp3 with clean loudness normalization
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

    # Write SRT (grouped into 3-4 word chunks)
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
            if gap > 0.32 or all_words[i + 1]["block"] != w["block"]:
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


def generate_ambient_music(total_duration: float, outro_start: float):
    """Synthesize a warm, restrained dark-luxury architectural ambient pad with gentle outro swell."""
    sr = 22050
    n_samples = int(math.ceil(total_duration * sr))
    wav_path = ASSETS / "_tmp_tts" / "music_bed.wav"
    mp3_path = ASSETS / "music_bed.mp3"

    # Subtle architectural chord progression (Dm9 -> Bbmaj7 -> Fmaj7 -> Asus4) cycling every 16s
    chords = [
        [146.83, 220.00, 261.63, 329.63],  # Dm9
        [116.54, 174.61, 220.00, 293.66],  # Bbmaj7
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [110.00, 164.81, 220.00, 293.66],  # Asus4
    ]
    chord_len = 4.0

    frames = bytearray()
    for i in range(n_samples):
        t = i / sr
        c_idx = int(t / chord_len) % len(chords)
        local_t = t % chord_len
        next_idx = (c_idx + 1) % len(chords)

        # Smooth crossfade in last 0.8s of each chord
        blend = max(0.0, (local_t - (chord_len - 0.8)) / 0.8)
        blend = blend * blend * (3.0 - 2.0 * blend)

        val = 0.0
        for f1, f2 in zip(chords[c_idx], chords[next_idx]):
            s1 = math.sin(2.0 * math.pi * f1 * t) + 0.25 * math.sin(4.0 * math.pi * f1 * t)
            s2 = math.sin(2.0 * math.pi * f2 * t) + 0.25 * math.sin(4.0 * math.pi * f2 * t)
            val += (s1 * (1.0 - blend) + s2 * blend)

        # Sub bass pulse (very subtle, 0.5 Hz architectural breath)
        breath = 0.82 + 0.18 * math.sin(2.0 * math.pi * 0.25 * t)
        val = (val / 4.8) * breath

        # Envelope: fade in 1.2s, soft under voice, swell on outro, fade out last 0.8s
        env = 1.0
        if t < 1.2:
            env *= t / 1.2
        if t >= outro_start:
            swell = min(1.0, (t - outro_start) / 1.2)
            env *= 1.0 + 0.85 * swell
        if t > total_duration - 0.9:
            env *= max(0.0, (total_duration - t) / 0.9)

        sample = max(-1.0, min(1.0, val * env * 0.22))
        frames.extend(struct.pack("<h", int(sample * 32767)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(frames)

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(wav_path),
            "-af", "lowpass=f=1400,aecho=0.8:0.88:60:0.25",
            "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    meta = asyncio.run(generate_narration())
    generate_ambient_music(meta["total_duration"], meta["narration_duration"])
    print(json.dumps({
        "narration_duration": meta["narration_duration"],
        "total_duration": meta["total_duration"],
        "blocks": meta["blocks"],
        "word_count": len(meta["words"]),
    }, ensure_ascii=False, indent=2))
