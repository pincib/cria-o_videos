# Narração com a voz do Pablo (VoiceStudio local, porta 3900), gerada FRASE A FRASE.
# Cada frase vira assets/voz/<cena>_<n>.mp3 com o silêncio das pontas cortado, então o build.py
# sabe exatamente quando cada frase começa e prende a animação nela (sem depender de transcrição).
# Cada frase é transcrita e comparada com o texto; se a nota ficar baixa, tenta outras seeds e fica com a melhor.
# Rodar nesta pasta com o VoiceStudio aberto: python gerar_voz_studio.py   (depois: python build.py)
# Frase já gerada é pulada: apague o .mp3 para refazer. Notas em assets/voz/_notas.json.
import os, difflib, json, re, subprocess, unicodedata, urllib.request, uuid

# Texto exato do roteiro (../teste_06-...-roteiro.md), quebrado nas pausas naturais.
FRASES = {
    "c1": ["Já reparou quanta casa em São Francisco", "não é mais casa?"],
    "c2": ["Consultório, estúdio, restaurante, escritório…", "Tudo funcionando em casa de rua, com jardim e garagem.",
           "E isso não é por acaso."],
    "c3": ["São Francisco fica no meio de alguns dos bairros com maior renda de Niterói.", "Icaraí de um lado, Charitas do outro,",
           "e a Região Oceânica a um túnel de distância.", "O cliente que todo negócio quer", "mora a poucos minutos."],
    "c4": ["E tem o que sala comercial em prédio quase nunca tem:", "estacionamento, fachada própria e espaço.",
           "Pra uma clínica, isso é conforto pro paciente.", "Pra um restaurante, é cliente que volta."],
    "c5": ["À noite, a orla enche de bar e restaurante.", "De dia, a rua é de bairro: casa, árvore, silêncio.",
           "É raro um lugar ter movimento sem perder o sossego.", "Por isso tanta família também escolhe morar aqui."],
    "c6": ["Então se você tem um negócio procurando endereço,", "ou uma família procurando espaço,",
           "talvez a resposta não seja um andar a mais num prédio.", "Talvez seja uma casa em São Francisco."],
    "c7": ["A gente está no bairro e conhece essas ruas uma a uma.", "Quer saber mais?", "Escreve \"São Francisco\" aqui nos comentários."],
}
# só a grafia muda para o modelo pronunciar melhor; a legenda usa FRASES
FALADO = {"escritório…": "escritório.", "Pra": "Para", "pro paciente": "para o paciente"}
# grafias alternativas para nomes que o clone erra; cada uma é tentada com as seeds até passar na nota
VARIANTES = {"Icaraí": ["Icaraí", "Ica-raí", "Icarahy"], "Charitas": ["Charitas", "Xáritas"], "Niterói": ["Niterói", "Nite-rói"],
             "Oceânica": ["Oceânica", "O-ceânica"], "fachada": ["fachada", "fa-chada"]}

API = "http://127.0.0.1:3900"
PERFIL = "31dea8be"  # Pablo-voz
VELOCIDADE = 1.0
SEEDS = [42, 7, 99, 2024]  # tenta na ordem até a nota passar de NOTA_OK
NOTA_OK = 0.6

def post(path, campos, arquivo=None):
    b = uuid.uuid4().hex
    corpo = b""
    for k, v in campos.items():
        corpo += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    if arquivo:
        corpo += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode() + open(arquivo, "rb").read() + b"\r\n"
    corpo += f"--{b}--\r\n".encode()
    req = urllib.request.Request(API + path, corpo, {"Content-Type": f"multipart/form-data; boundary={b}"})
    for tentativa in range(3):  # o VoiceStudio às vezes devolve 500 numa frase; tenta de novo
        try:
            return urllib.request.urlopen(req, timeout=900).read()
        except urllib.error.HTTPError:
            if tentativa == 2: raise

norm = lambda s: re.sub(r"[^a-z0-9 ]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")).split()
def falado(t):
    for a, b in FALADO.items(): t = t.replace(a, b)
    return t

if __name__ == "__main__":  # o build.py importa só FRASES
    os.makedirs("assets/voz", exist_ok=True)
    notas = json.load(open("assets/voz/_notas.json", encoding="utf-8")) if os.path.exists("assets/voz/_notas.json") else {}
    CORTA = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.08,areverse"
    for c, frases in FRASES.items():
        for n, texto in enumerate(frases):
            nome = f"assets/voz/{c}_{n}"
            if os.path.exists(nome + ".mp3"): continue
            melhor = (-1, None, None)
            grafias = [falado(texto)]
            for nome_dif, alts in VARIANTES.items():
                if nome_dif in texto:
                    grafias = [g.replace(nome_dif, alt) for g in grafias for alt in alts]
            for k, (grafia, seed) in enumerate((g, sd) for sd in SEEDS for g in grafias):
                if k >= 2: break  # teto de tentativas por frase
                tmp = f"{nome}_t{k}.wav"
                open(tmp, "wb").write(post("/generate", {"text": grafia, "profile_id": PERFIL, "language": "Portuguese (Brazil)", "speed": VELOCIDADE, "seed": seed}))
                ouvido = json.loads(post("/v1/audio/transcriptions", {"language": "pt", "response_format": "json"}, tmp)).get("text", "")
                nota = difflib.SequenceMatcher(None, norm(texto), norm(ouvido)).ratio()
                if nota > melhor[0]:
                    if melhor[1]: os.remove(melhor[1])
                    melhor = (nota, tmp, ouvido)
                else:
                    os.remove(tmp)
                if nota >= NOTA_OK: break
            nota, tmp, ouvido = melhor
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", CORTA, "-b:a", "192k", nome + ".mp3"], check=True)
            os.remove(tmp)
            notas[f"{c}_{n}"] = {"texto": texto, "ouvido": ouvido, "nota": round(nota, 2)}
            json.dump(notas, open("assets/voz/_notas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"{c}_{n} nota {nota:.2f}: {ouvido}", flush=True)
