# Gera index.html (São Francisco: casa que virou endereço; colagem de papel e papelão).
# A voz vem frase a frase (gerar_voz_studio.py): cada animação é presa ao início da frase dela (F)
# ou a uma fração da frase (P), então imagem e fala andam juntas sem depender de transcrição.
# Rodar nesta pasta: python build.py. Edições feitas direto no index.html são sobrescritas.
import json, random, re, subprocess, unicodedata
from gerar_voz_studio import FRASES

CENAS = list(FRASES)
INICIO = 0.35      # respiro antes da primeira fala
PAUSA_VIRG = 0.10  # depois de frase que termina sem ponto
PAUSA_PONTO = 0.30 # depois de . ? ! : …
PAUSA_CENA = 0.55  # entre cenas (a folha de papelão passa)
FIM = 2.6          # CTA fica parado no fim (sem vinheta)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
def norm(s):
    return re.sub(r"[^a-z0-9%]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn"))

# ---------- tempos: frase a frase ----------
fr = {}          # (cena, n) -> (inicio, fim, texto)
inicio = {}
t = INICIO
for ci, c in enumerate(CENAS):
    if ci: t += PAUSA_CENA
    inicio[c] = t
    for n, txt in enumerate(FRASES[c]):
        d = dur(f"assets/voz/{c}_{n}.mp3")
        fr[(c, n)] = (t, t + d, txt)
        t += d + (PAUSA_PONTO if re.search(r"[.?!:…]$", txt) else PAUSA_VIRG)
FIM_FALA = max(z for _, z, _ in fr.values())
TOTAL = round(FIM_FALA + FIM, 2)
F = lambda c, n: round(fr[(c, n)][0], 2)
def P(c, n, frac):
    a, z, _ = fr[(c, n)]
    return round(a + (z - a) * frac, 2)
_pausas = {}
def pausas(c, n):
    """Fim de cada pausa dentro da frase (s, relativo), pelo silencedetect do ffmpeg."""
    if (c, n) not in _pausas:
        log = subprocess.run(["ffmpeg", "-i", f"assets/voz/{c}_{n}.mp3", "-af", "silencedetect=noise=-35dB:d=0.07", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        _pausas[(c, n)] = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    return _pausas[(c, n)]
def W(c, n, palavra):
    """Início de uma palavra na frase. Nas frases com vírgula, cada trecho começa no fim da pausa real
    do áudio (silencedetect); dentro do trecho, proporcional ao tamanho das palavras."""
    a, z, txt = fr[(c, n)]
    ws = txt.split()
    k = next(i for i, w in enumerate(ws) if norm(w).startswith(norm(palavra)))
    cortes = [i + 1 for i, w in enumerate(ws[:-1]) if re.search(r"[,:.…?!]$", w)]  # índice da 1ª palavra de cada trecho
    pz = pausas(c, n)
    if len(pz) == len(cortes):
        ini_tr = [0] + cortes
        bordas = [a] + [a + p for p in pz] + [z]
    else:  # pausas não batem com a pontuação: frase inteira como um trecho
        ini_tr, bordas = [0], [a, z]
    j = max(i for i, b in enumerate(ini_tr) if b <= k)
    fim_tr = ini_tr[j + 1] if j + 1 < len(ini_tr) else len(ws)
    pesos = [len(w) + 1 for w in ws[ini_tr[j]:fim_tr]]
    ta, tz = bordas[j], bordas[j + 1]
    return round(ta + (tz - ta) * sum(pesos[:k - ini_tr[j]]) / sum(pesos), 2)

# ---------- legendas: 2–3 palavras por tira, dentro da frase ----------
CHAVE = {"casa", "acaso", "renda", "tunel", "minutos", "estacionamento", "fachada", "espaco", "conforto", "volta",
         "sossego", "familia", "endereco", "predio", "comentarios"}
legendas = []
for (c, n), (a, z, txt) in fr.items():
    ws = txt.split()
    grupos, g = [], []
    for w in ws:
        g.append(w)
        if len(g) == 3 or re.search(r"[.,:?!…]$", w):
            grupos.append(g); g = []
    if g: grupos.append(g)
    if len(grupos) > 1 and len(grupos[-1]) == 1 and len(grupos[-2]) < 3:  # palavra solta gruda na anterior
        grupos[-2] += grupos.pop()
    pesos = [sum(len(w) + 1 for w in g) for g in grupos]
    tt = a
    for g, p in zip(grupos, pesos):
        d = (z - a) * p / sum(pesos)
        html = " ".join(f"<em>{w}</em>" if norm(w) in CHAVE else w for w in g)
        legendas.append([html, tt, tt + d])
        tt += d
for k in range(len(legendas) - 1):  # tira fica até a próxima, se o vão for curto
    if legendas[k + 1][1] - legendas[k][2] < 0.6:
        legendas[k][2] = legendas[k + 1][1]
legendas[-1][2] = TOTAL - 0.2

# ---------- papel (determinístico) ----------
rng = random.Random(7)
def rasgado(lados="ltrb", amp=1.6, n=24):
    """clip-path com borda fibrosa nos lados pedidos (l, t, r, b), em %."""
    j = lambda on: rng.uniform(0, amp) if on else 0
    pts = [(100 * k / n, j("t" in lados)) for k in range(n + 1)]
    pts += [(100 - j("r" in lados), 100 * k / n) for k in range(1, n + 1)]
    pts += [(100 * k / n, 100 - j("b" in lados)) for k in range(n - 1, -1, -1)]
    pts += [(j("l" in lados), 100 * k / n) for k in range(n - 1, 0, -1)]
    return "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in pts) + ")"
FONTES = ["Archivo Black", "Playfair Display", "Oswald", "EB Garamond", "Space Mono", "Montserrat"]
def bilhete(txt, ident, tam=120, ouro=()):
    """Letras recortadas (bilhete de resgate); posições em `ouro` saem em papel dourado."""
    out = []
    for k, ch in enumerate(txt):
        if ch == " ":
            out.append('<span class="esp"></span>'); continue
        claro = rng.random() < 0.55
        fundo = "#ffbb00" if k in ouro else (rng.choice(["#e9e6df", "#d7d4cc", "#f2f0ea"]) if claro else rng.choice(["#2b2b2b", "#555", "#1f2d4a"]))
        cor = "#1a1a1a" if (claro or k in ouro) else "#ecebe6"
        out.append(f'<span id="{ident}{k}" class="letra" style="font-family:{rng.choice(FONTES)};background:{fundo};color:{cor};font-size:{tam * rng.uniform(.82, 1.08):.0f}px;rotate:{rng.uniform(-7, 7):.1f}deg">{ch}</span>')
    return "".join(out)
ROT = lambda a=2.5: round(rng.uniform(-a, a), 2)

# ---------- animação (stop-motion: steps a ~12 fps) ----------
A, SFX = [], []
st = lambda d: f"steps({max(2, round(d * 12))})"
def entra(sel, t, d=0.4, **de):
    A.append(f'tl.from("{sel}",{{{",".join(f"{k}:{v}" for k, v in de.items())},duration:{d},ease:"{st(d)}"}},{t:.2f});')
def vai(sel, t, d=0.4, **para):
    A.append(f'tl.to("{sel}",{{{",".join(f"{k}:{v}" for k, v in para.items())},duration:{d},ease:"{st(d)}"}},{t:.2f});')
def poe(sel, t, **para):
    A.append(f'tl.set("{sel}",{{{",".join(f"{k}:{v}" for k, v in para.items())}}},{t:.2f});')
def risca(sel, t):
    A.append(f'tl.from("{sel}",{{scaleX:0,duration:0.3,ease:"steps(4)"}},{t:.2f});'); SFX.append(("caneta", t))
POP = dict(scale=0.3, opacity=0, rotation=-14)
CAI = dict(y=-700, opacity=0)
ANTES = 0.08  # o recorte pousa um tiquinho antes da palavra, como num corte de edição

TREME = ["#h0", "#h1", "#h2", "#p0", "#p1", "#p2", "#q1", "#k0", "#k1", "#k2", "#k3", "#rot2", "#jg", "#gr", "#acaso", "#renda", "#m-ic", "#m-ch",
         "#m-ro", "#tun", "#min", "#pr4", "#cs4", "#sv", "#ck0", "#ck1", "#ck2", "#r0", "#r1", "#dn", "#mov", "#fam",
         "#o0", "#o1", "#o2", "#o3", "#a6", "#b6", "#cta-a", "#cta-q", "#cta-b", "#cta-c", "#balao"]
poe("#wipe", 0, x=1200)
for s in TREME:
    poe(s, 0, rotation=ROT())
poe("#acaso, #min", 0, rotation=-6)
for k in range(len(legendas)):
    poe(f"#leg{k} span", 0, rotation=ROT(1.5))

# troca de cena: folha de papelão desliza da direita e cobre tudo; a cena troca no meio da passada
TROCAS = [inicio[c] - PAUSA_CENA / 2 for c in CENAS[1:]]
for k, tt in enumerate(TROCAS):
    A.append(f'tl.fromTo("#wipe",{{x:1200}},{{x:-1200,duration:0.7,ease:"steps(9)"}},{tt - 0.35:.2f});')
    poe(f"#s{k + 1}", tt, opacity=0); poe(f"#s{k + 2}", tt, opacity=1)
    SFX.append(("desliza", tt - 0.35))
# câmera: cada cena aproxima devagar (2,5%) enquanto está no ar
lim = [0] + TROCAS + [TOTAL]
for k in range(7):
    A.append(f'tl.fromTo("#s{k + 1} .zoom",{{scale:1}},{{scale:1.025,duration:{lim[k + 1] - lim[k]:.2f},ease:"none"}},{lim[k]:.2f});')

# Cena 1: gancho
NOME = "SÃO FRANCISCO"
for k in range(len(NOME)):
    if NOME[k] != " ":
        entra(f"#n{k}", 0.05 + 0.035 * k, 0.25, scale=2, opacity=0)
SFX.append(("tap", 0.05))
for k in range(3):
    entra(f"#h{k}", P("c1", 0, 0.25) + 0.12 * k, 0.4, y=500, opacity=0)
SFX.append(("fita", P("c1", 0, 0.25)))
a, z, _ = fr[("c1", 1)]
for k in range(3):  # uma placa por sílaba forte de "não é mais casa"
    tt = a - ANTES + (z - a) * 0.22 * k
    entra(f"#p{k}", tt, 0.3, **CAI); SFX.append(("tap", tt + 0.25))
entra("#q1", W("c1", 1, "casa"), 0.35, **POP); SFX.append(("pop", W("c1", 1, "casa")))

# Cena 2: a observação (um cartão por palavra da lista)
for k, w in enumerate(["consultorio", "estudio", "restaurante", "escritorio"]):
    entra(f"#k{k}", W("c2", 0, w) - ANTES, 0.3, **POP); SFX.append(("pop", W("c2", 0, w) - ANTES))
entra("#rot2", W("c2", 1, "casa") - ANTES, 0.4, y=-200, opacity=0); SFX.append(("fita", W("c2", 1, "casa")))
entra("#jg", W("c2", 1, "jardim") - ANTES, 0.3, x=-600, opacity=0); SFX.append(("fita", W("c2", 1, "jardim")))
entra("#gr", W("c2", 1, "garagem") - ANTES, 0.3, x=600, opacity=0); SFX.append(("fita", W("c2", 1, "garagem")))
entra("#acaso", W("c2", 2, "acaso") - ANTES, 0.3, scale=2.5, opacity=0); SFX.append(("carimbo", W("c2", 2, "acaso") + 0.1))

# Cena 3: quem mora em volta (mapa recortado)
entra("#m-sf", F("c3", 0), 0.4, scale=0.4, opacity=0); SFX.append(("fita", F("c3", 0)))
entra("#renda", W("c3", 0, "renda") - ANTES, 0.35, **POP); SFX.append(("pop", W("c3", 0, "renda")))
for sel, n, w in [("#m-ic", 1, "icarai"), ("#m-ch", 1, "charitas"), ("#m-ro", 2, "regiao")]:
    entra(sel, W("c3", n, w) - ANTES, 0.35, y=300, opacity=0); SFX.append(("fita", W("c3", n, w)))
entra("#tun", W("c3", 2, "tunel") - ANTES, 0.35, scaleY=0, transformOrigin='"top center"'); SFX.append(("tap", W("c3", 2, "tunel")))
for k in range(5):
    entra(f"#bq{k}", F("c3", 3) + 0.12 * k, 0.3, scale=0, opacity=0)
SFX.append(("pop", F("c3", 3)))
vai("#bqs", F("c3", 4), 0.6, y=-60)  # os clientes "chegam" ao bairro
entra("#min", W("c3", 4, "poucos") - ANTES, 0.3, scale=2.5, opacity=0); SFX.append(("carimbo", W("c3", 4, "poucos") + 0.1))

# Cena 4: o que a sala no prédio não tem
entra("#pr4", F("c4", 0), 0.4, y=600, opacity=0); SFX.append(("desliza", F("c4", 0)))
entra("#sv", W("c4", 0, "nunca") - ANTES, 0.3, **POP); SFX.append(("pop", W("c4", 0, "nunca")))
entra("#cs4", P("c4", 0, 0.85), 0.4, y=600, opacity=0)
for k in range(4):
    entra(f"#v{k}", F("c4", 1) + 0.1 * k, 0.25, x=-200, opacity=0)
for k, w in enumerate(["estacionamento", "fachada", "espaco"]):
    entra(f"#ck{k}", W("c4", 1, w) - ANTES, 0.3, x=-300, opacity=0); SFX.append(("tap", W("c4", 1, w)))
vai("#g4a, #sv", F("c4", 2) - 0.25, 0.25, opacity=0)
entra("#r0", F("c4", 2) - ANTES, 0.35, x=700); SFX.append(("desliza", F("c4", 2)))
vai("#r0 em", W("c4", 2, "conforto"), 0.2, scale=1.12)
entra("#r1", F("c4", 3) - ANTES, 0.35, x=-700); SFX.append(("desliza", F("c4", 3)))
vai("#r1 em", W("c4", 3, "volta"), 0.2, scale=1.12)

# Cena 5: noite (orla) → dia (rua de bairro)
entra("#dn", F("c5", 0), 0.4, y=300, opacity=0)
a, z, _ = fr[("c5", 0)]
for k in range(8):
    poe(f"#lz{k}", W("c5", 0, "enche") + (z - W("c5", 0, "enche")) * k / 8, opacity=1)
SFX.append(("pop", W("c5", 0, "bar")))
t = F("c5", 1) - ANTES
vai("#dn", t, 0.5, backgroundColor='"#9fb7cf"'); vai("#lua5", t, 0.5, y=-300, opacity=0); entra("#sol5", t, 0.5, y=300, opacity=0)
vai(".lz", t, 0.3, opacity=0); vai(".orla", t, 0.4, backgroundColor='"#6d8a5a"')
A.append(f'tl.set("#dn-a",{{opacity:0}},{t:.2f}).set("#dn-b",{{opacity:1}},{t:.2f});')
for k, w in enumerate(["casa", "arvore", "silencio"]):
    entra(f"#o{k}", W("c5", 1, w) - ANTES, 0.3, **POP); SFX.append(("pop", W("c5", 1, w)))
entra("#mov", W("c5", 2, "movimento") - ANTES, 0.4, x=-1100); SFX.append(("desliza", W("c5", 2, "movimento")))
vai("#mov em", W("c5", 2, "sossego"), 0.2, scale=1.12)
entra("#fam", W("c5", 3, "familia") - ANTES, 0.35, **POP); SFX.append(("pop", W("c5", 3, "familia")))

# Cena 6: a virada
entra("#a6", F("c6", 0), 0.35, x=-700); SFX.append(("fita", F("c6", 0)))
entra("#b6", F("c6", 1) - ANTES, 0.35, x=700); SFX.append(("fita", F("c6", 1)))
entra("#o3", W("c6", 2, "andar") - ANTES, 0.35, y=200, opacity=0)
risca("#rx", W("c6", 2, "predio") - ANTES)
entra("#casa6", F("c6", 3) - ANTES, 0.45, **CAI); SFX.append(("carimbo", P("c6", 3, 0.25)))
entra("#pin6", W("c6", 3, "francisco") - ANTES, 0.35, y=-500, opacity=0); SFX.append(("alfinete", W("c6", 3, "francisco") + 0.25))

# Cena 7: CTA nos comentários
entra("#logo7", F("c7", 0), 0.5, y=-60, opacity=0)
entra("#cta-a", F("c7", 0) + 0.1, 0.4, y=60, opacity=0)
entra("#cta-q", F("c7", 1) - ANTES, 0.35, **POP); SFX.append(("pop", F("c7", 1)))
entra("#cta-b", F("c7", 2) - ANTES, 0.35, x=-700); SFX.append(("desliza", F("c7", 2)))
entra("#balao", W("c7", 2, "sao") - ANTES, 0.35, **POP); SFX.append(("pop", W("c7", 2, "sao")))
# o comentário "se digita" dentro do balão, letra a letra
DIG = "São Francisco"
t0, t1 = W("c7", 2, "sao"), W("c7", 2, "aqui")
for k in range(len(DIG)):
    poe(f"#dg{k}", t0 + 0.15 + (t1 - t0) * k / len(DIG), opacity=1)
entra("#cta-c", W("c7", 2, "comentarios") - ANTES, 0.35, **POP); SFX.append(("tap", W("c7", 2, "comentarios")))
vai("#coracao", FIM_FALA + 0.5, 0.3, scale=1.3, color='"#c62a1f"'); vai("#coracao", FIM_FALA + 0.8, 0.2, scale=1)
SFX.append(("pop", FIM_FALA + 0.5))

for k, (_, a, z) in enumerate(legendas):
    A.append(f'tl.set("#leg{k}",{{opacity:1}},{a:.2f}).set("#leg{k}",{{opacity:0}},{z:.2f});')

# ---------- html ----------
def casa(ident, left, top, w=280, cor="#f4f1ea"):
    return (f'<div id="{ident}" class="casa" style="left:{left}px;top:{top}px;width:{w}px">'
            f'<div class="telhado"></div>'
            f'<div class="corpo" style="background:{cor};clip-path:{rasgado("lrb", 1.2)}"><i class="jan"></i><i class="jan d"></i><i class="porta"></i></div></div>')
janelas = "".join('<i></i>' for _ in range(20))
digita = "".join(f'<span id="dg{k}" style="opacity:0">{ch}</span>' for k, ch in enumerate(DIG))
H = f'''
  <div id="s1" class="cena" style="opacity:1"><div class="zoom">
    <div class="big" style="top:200px">{bilhete(NOME, "n", 84, ouro=range(4, 13))}</div>
    {casa("h0", 70, 620)}{casa("h1", 400, 620, cor="#ffe7a3")}{casa("h2", 730, 620)}
    <div id="p0" class="placa" style="left:70px;top:560px">CLÍNICA</div>
    <div id="p1" class="placa ouro" style="left:395px;top:560px;font-size:28px">RESTAURANTE</div>
    <div id="p2" class="placa" style="left:730px;top:560px;font-size:36px">ESCRITÓRIO</div>
    <div id="q1" class="q" style="top:1110px;right:auto;left:430px">?</div>
  </div></div>

  <div id="s2" class="cena"><div class="zoom">
    <div id="k0" class="card" style="left:110px;top:230px">CONSULTÓRIO</div>
    <div id="k1" class="card" style="left:560px;top:230px">ESTÚDIO</div>
    <div id="k2" class="card" style="left:110px;top:480px">RESTAURANTE</div>
    <div id="k3" class="card" style="left:560px;top:480px">ESCRITÓRIO</div>
    <div id="rot2" class="tira" style="top:740px;font-size:58px">EM <em>CASA</em> DE RUA</div>
    <div id="jg" class="chip" style="left:150px;top:900px;background:#7fae6a">JARDIM</div>
    <div id="gr" class="chip" style="left:600px;top:900px">GARAGEM</div>
    <div id="acaso" class="carimbo" style="top:1090px">NÃO É<br>POR ACASO</div>
  </div></div>

  <div id="s3" class="cena"><div class="zoom">
    <div class="rotulo" style="top:160px">NITERÓI · ZONA SUL</div>
    <div class="agua" style="clip-path:{rasgado("ltrb", 2)}">BAÍA DE GUANABARA</div>
    <div id="m-ic" class="bairro" style="left:80px;top:560px;width:270px;clip-path:{rasgado("ltrb", 3)}">ICARAÍ</div>
    <div id="m-sf" class="bairro ouro" style="left:370px;top:540px;width:340px;height:260px;clip-path:{rasgado("ltrb", 3)}">SÃO<br>FRANCISCO</div>
    <div id="m-ch" class="bairro" style="left:730px;top:560px;width:270px;clip-path:{rasgado("ltrb", 3)}">CHARITAS</div>
    <div id="tun" class="tunel"><span>TÚNEL</span></div>
    <div id="m-ro" class="bairro" style="left:300px;top:1060px;width:480px;clip-path:{rasgado("ltrb", 3)}">REGIÃO OCEÂNICA</div>
    <div id="renda" class="chip ouro" style="left:270px;top:400px">RENDA ALTA EM VOLTA</div>
    <div id="bqs">{"".join(f'<i id="bq{k}" class="boneco" style="left:{l}px;top:{t}px"></i>' for k, (l, t) in enumerate([(160, 870), (860, 870), (250, 1000), (790, 1000), (250, 880)]))}</div>
    <div id="min" class="carimbo" style="top:1270px;font-size:60px">A POUCOS MINUTOS</div>
  </div></div>

  <div id="s4" class="cena"><div class="zoom">
    <div id="pr4" class="predio"><div class="grade">{janelas}</div><b class="sala">SALA 1208</b></div>
    <div id="sv" class="chip" style="left:80px;top:1010px;background:#d8d5cd;color:#c62a1f">SEM VAGA</div>
    <div id="cs4">{casa("c4h", 570, 460, 400)}<div class="garagem">{"".join(f'<i id="v{k}" class="carro"></i>' for k in range(4))}</div></div>
    <div id="g4a" class="lista" style="left:560px;top:1060px">
      <p id="ck0">✓ ESTACIONAMENTO</p><p id="ck1">✓ FACHADA PRÓPRIA</p><p id="ck2">✓ ESPAÇO</p>
    </div>
    <div id="r0" class="tira" style="top:1130px;font-size:56px">CLÍNICA → <em>CONFORTO</em></div>
    <div id="r1" class="tira" style="top:1270px;font-size:56px">RESTAURANTE → <em>VOLTA</em></div>
  </div></div>

  <div id="s5" class="cena"><div class="zoom">
    <div class="rotulo" style="top:160px">A ORLA E A RUA</div>
    <div id="dn" class="dn" style="background:#1f2d4a;top:280px;height:600px">
      <div id="sol5" class="astro"></div><div id="lua5" class="astro lua"></div>
      <div class="orla">{"".join(f'<i id="lz{k}" class="lz" style="left:{40 + 100 * k}px"></i>' for k in range(8))}</div>
      <div class="dn-txt" style="color:#f4f1ea"><span id="dn-a">À NOITE: ORLA CHEIA</span><span id="dn-b" style="opacity:0;color:#1d1d1d">DE DIA: RUA DE BAIRRO</span></div>
    </div>
    <div id="o0" class="chip" style="left:100px;top:930px">CASA</div>
    <div id="o1" class="chip" style="left:390px;top:930px;background:#7fae6a">ÁRVORE</div>
    <div id="o2" class="chip" style="left:700px;top:930px">SILÊNCIO</div>
    <div id="mov" class="tira" style="top:1090px;font-size:60px">MOVIMENTO + <em>SOSSEGO</em></div>
    <div id="fam" class="chip ouro" style="left:300px;top:1260px">FAMÍLIAS TAMBÉM</div>
  </div></div>

  <div id="s6" class="cena"><div class="zoom">
    <div id="a6" class="tira" style="top:220px;font-size:54px">NEGÓCIO → <em>ENDEREÇO</em></div>
    <div id="b6" class="tira" style="top:360px;font-size:54px">FAMÍLIA → <em>ESPAÇO</em></div>
    <div id="o3" class="opcao" style="top:560px;font-size:64px">UM ANDAR A MAIS<b id="rx" class="risca"></b></div>
    <div id="casa6">{casa("h6", 330, 780, 420, "#ffe7a3")}<div class="tira" style="top:1190px;font-size:48px">UMA CASA EM <em>SÃO FRANCISCO</em></div></div>
    <div id="pin6" class="alfinete" style="left:495px;top:760px"><b></b></div>
  </div></div>

  <div id="s7" class="cena painel-fixo"><div class="zoom">
    <img id="logo7" src="assets/logo-pinciara.svg" class="logo" alt="Pinciara">
    <div id="cta-a" class="mid claro" style="top:470px;font-size:54px">A GENTE CONHECE<br>ESSAS RUAS UMA A UMA</div>
    <div id="cta-q" class="chip ouro" style="left:300px;top:720px;font-size:56px">QUER SABER MAIS?</div>
    <div id="cta-b" class="tira" style="top:860px;font-size:58px">ESCREVE AQUI EMBAIXO</div>
    <div id="balao" class="balao"><i class="avatar"></i><div class="bt">{digita}</div><b id="coracao" class="coracao">♥</b></div>
    <div id="cta-c" class="chip" style="left:290px;top:1250px;font-size:52px">NOS COMENTÁRIOS ↓</div>
  </div></div>

  <div id="wipe" style="clip-path:{rasgado("l", 2.2)}"><div class="fita" style="left:-40px;top:300px;rotate:-30deg"></div><div class="fita" style="left:-40px;top:1500px;rotate:25deg"></div></div>
'''
H += f'  <div id="legendas" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions">\n'
H += "\n".join(f'    <p id="leg{k}" class="leg"><span>{h}</span></p>' for k, (h, _, _) in enumerate(legendas)) + "\n  </div>"

AUD = [f'<audio id="voz-{c}-{n}" src="assets/voz/{c}_{n}.mp3" data-start="{a:.3f}" data-duration="{z - a:.3f}" data-track-index="{4 + k % 2}"></audio>'
       for k, ((c, n), (a, z, _)) in enumerate(fr.items())]
AUD.append(f'<audio id="trilha" src="assets/trilha.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-volume="0.3"></audio>')
SFX = sorted({(n, round(t, 2)) for n, t in SFX}, key=lambda x: x[1])
DUR_SFX = {n: dur(f"assets/sfx/{n}.wav") for n, _ in SFX}
AUD += [f'<audio id="sfx{k}" src="assets/sfx/{n}.wav" data-start="{max(0, tt):.2f}" data-duration="{DUR_SFX[n]:.2f}" data-track-index="{7 + k % 4}" data-volume="0.55"></audio>' for k, (n, tt) in enumerate(SFX)]

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- GERADO por build.py: edite build.py / estilo.css e rode python build.py -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{open("estilo.css", encoding="utf-8").read()}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{H}
{chr(10).join(AUD)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(A)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
open("index.html", "w", encoding="utf-8").write(html)
ids = set(re.findall(r'id="([^"]+)"', html))  # autoverificação: todo seletor animado existe
faltam = {p for s in re.findall(r'tl\.\w+\("([^"]+)"', html) for p in s.split(",") if p.strip().startswith("#") and p.strip()[1:].split(" ")[0] not in ids}
assert not faltam, faltam
print(f"index.html: {TOTAL}s, {len(fr)} frases, {len(legendas)} legendas, {len(SFX)} sfx; cenas", {c: round(v, 2) for c, v in inicio.items()})
