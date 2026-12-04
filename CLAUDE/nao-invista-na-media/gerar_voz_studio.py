# Narração final com a voz clonada do Bernardo (VoiceStudio local, porta 3900) + .srt por palavra.
# Rodar nesta pasta com o VoiceStudio aberto: python gerar_voz_studio.py   (depois: python build.py)
import difflib, json, re, subprocess, unicodedata, urllib.request, uuid
import ast
# texto do roteiro, sem alteração (vira a legenda); lido do gerar_voz.py sem executá-lo
FALAS = ast.literal_eval(open("gerar_voz.py", encoding="utf-8").read().split("FALAS = ")[1].split("\n}")[0] + "}")

API = "http://127.0.0.1:3900"
PERFIL = "841f98e9"  # Bernardo_voz_02
VELOCIDADE, SEED = 1.3, 42
# só a grafia muda para o modelo pronunciar certo; a legenda continua com o texto original
FALADO = {"c7": FALAS["c7"].replace("@pinciaraimoveis", "pin-ciára imóveis")}

def post(path, campos, arquivo=None):
    b = uuid.uuid4().hex
    corpo = b""
    for k, v in campos.items():
        corpo += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    if arquivo:
        corpo += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode() + open(arquivo, "rb").read() + b"\r\n"
    corpo += f"--{b}--\r\n".encode()
    req = urllib.request.Request(API + path, corpo, {"Content-Type": f"multipart/form-data; boundary={b}"})
    return urllib.request.urlopen(req, timeout=1800).read()

norm = lambda s: re.sub(r"[^a-z0-9%]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn"))
srt_t = lambda x: f"{int(x // 3600):02}:{int(x % 3600 // 60):02}:{x % 60:06.3f}".replace(".", ",")

def tempos(orig, stt):
    """Casa as palavras do roteiro com as da transcrição; as sem par dividem a lacuna pelo tamanho."""
    n = len(orig)
    ini, fim = [None] * n, [None] * n
    sm = difflib.SequenceMatcher(None, [norm(w) for w in orig], [norm(w["word"]) for w in stt], autojunk=False)
    for a, b, k in sm.get_matching_blocks():
        for i in range(k):
            ini[a + i], fim[a + i] = stt[b + i]["start"], stt[b + i]["end"]
    i = 0
    while i < n:
        if ini[i] is not None: i += 1; continue
        j = i
        while j < n and ini[j] is None: j += 1
        L = fim[i - 1] if i else stt[0]["start"]
        R = ini[j] if j < n else stt[-1]["end"]
        tot, t = sum(len(w) for w in orig[i:j]), L
        for g in range(i, j):
            d = (R - L) * len(orig[g]) / tot
            ini[g], fim[g] = t, t + d; t += d
        i = j
    return list(zip(orig, ini, fim))

for c, texto in FALAS.items():
    wav = f"assets/voz/{c}.wav"
    open(wav, "wb").write(post("/generate", {"text": FALADO.get(c, texto), "profile_id": PERFIL, "language": "Portuguese (Brazil)", "speed": VELOCIDADE, "seed": SEED}))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-b:a", "192k", f"assets/voz/{c}.mp3"], check=True)
    stt = json.loads(post("/v1/audio/transcriptions", {"language": "pt", "response_format": "verbose_json", "timestamp_granularities[]": "word"}, wav))["words"]
    pal = tempos(texto.split(), stt)
    assert all(a <= b for _, a, b in pal), c
    with open(f"assets/voz/{c}.srt", "w", encoding="utf-8") as f:
        f.write("\n\n".join(f"{i}\n{srt_t(a)} --> {srt_t(b)}\n{w}" for i, (w, a, b) in enumerate(pal, 1)) + "\n")
    print(c, "ok:", stt and " ".join(w["word"] for w in stt))
