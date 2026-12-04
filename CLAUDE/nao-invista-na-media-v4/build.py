# Gera index.html (v4, blueprint / prancha de arquitetura; mesmo roteiro e voz da v2) a partir de assets/voz/*.mp3 + *.srt.
# Rodar nesta pasta: python build.py   (depois de gerar_voz_studio.py)
# Edições feitas direto no index.html são sobrescritas: mude aqui e rode de novo.
import re, random, subprocess, unicodedata

CENAS = ["c1", "c2", "c3", "c4", "c5", "c6", "c7"]
GAP = 0.45
VINHETA = 3.0

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9%]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

def ts(x):
    h, m, s = x.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)

# ---------- tempos ----------
inicio, fim_voz, palavras = {}, {}, {}
t = 0.0
for c in CENAS:
    d = dur(f"assets/voz/{c}.mp3")
    inicio[c], fim_voz[c] = t, t + d
    palavras[c] = []
    for b in open(f"assets/voz/{c}.srt", encoding="utf-8").read().strip().split("\n\n"):
        ln = b.splitlines()
        a, z = ln[1].split(" --> ")
        palavras[c].append((ln[2], t + ts(a), t + ts(z)))
    t += d + GAP
T_VIN = t
TOTAL = round(T_VIN + VINHETA, 2)

def W(c, txt, n=1):
    """Início (s, absoluto) da n-ésima palavra da cena c que começa com txt."""
    k = norm(txt)
    hits = [s for w, s, _ in palavras[c] if norm(w).startswith(k)]
    assert len(hits) >= n, (c, txt, n)
    return round(hits[n - 1], 2)

# ---------- legendas automáticas: 2–4 palavras, quebra na pontuação ----------
CHAVE = {"13%", "1%", "2027", "endereco", "disparar", "media", "problema", "enchendo", "esvaziando", "morno",
         "recorde", "opostos", "onde", "41%", "5%", "35%", "dobrar", "antes", "escolher", "pinciaraimoveis"}
legendas = []
for c in CENAS:
    grupos, g = [], []
    for w in palavras[c]:
        g.append(w)
        if len(g) == 4 or re.search(r"[.,:?!…]$", w[0]):
            grupos.append(g); g = []
    if g: grupos.append(g)
    juntos = []
    for g in grupos:  # palavra solta gruda na anterior se couber
        if len(g) == 1 and juntos and len(juntos[-1]) < 4 and not re.search(r"[.?!]$", juntos[-1][-1][0]):
            juntos[-1] += g
        else:
            juntos.append(g)
    for k, g in enumerate(juntos):
        html = " ".join(f"<em>{w}</em>" if norm(w) in CHAVE else w for w, _, _ in g)
        fim = juntos[k + 1][0][1] if k + 1 < len(juntos) else g[-1][2] + 0.3
        legendas.append((html, g[0][1], fim))

# ---------- papel (determinístico) ----------
rng = random.Random(11)
def rasgado(*_, **__):
    return "none"  # v4: prancha técnica tem borda reta
def _rasgado_v3(lados="ltrb", amp=1.6, n=24):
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
ROT = lambda a=0: 0  # v4: tudo no esquadro

# ---------- animação (traço suave, como desenho técnico) ----------
A, SFX = [], []
st = lambda d: f"steps({max(2, round(d * 12))})"
def entra(sel, t, d=0.45, ease="power3.out", **de):
    A.append(f'tl.from("{sel}",{{{",".join(f"{k}:{v}" for k, v in de.items())},duration:{d},ease:"{ease}"}},{t:.2f});')
def vai(sel, t, d=0.45, ease="power2.inOut", **para):
    A.append(f'tl.to("{sel}",{{{",".join(f"{k}:{v}" for k, v in para.items())},duration:{d},ease:"{ease}"}},{t:.2f});')
def poe(sel, t, **para):
    A.append(f'tl.set("{sel}",{{{",".join(f"{k}:{v}" for k, v in para.items())}}},{t:.2f});')
POP = dict(scaleX=0, opacity=0, transformOrigin='"left center"')

c1, c2, c3, c4, c5, c6, c7 = (inicio[c] for c in CENAS)
# estados iniciais de transform ficam no GSAP (nunca no CSS de elemento animado)
poe("#wipe", 0, x=1200); poe("#bup, #bdn", 0, scaleY=0.55)

TREME = ["#l1", "#l2", "#l3", "#parc", "#w-seg", "#w-esp", "#w-dep", "#med2", "#q2", "#na3", "#end3", "#morno", "#sp", "#juros4",
         "#tag-a", "#tag-b", "#t-cid", "#t-ano", "#t-jur", "#onde4", "#nit", "#lab41", "#lab5", "#x2", "#k0", "#k1", "#k2", "#k3", "#viva",
         "#e0", "#e1", "#e2", "#ck0", "#ck1", "#ck2", "#ck3", "#ck4", "#fim-a", "#fim-b", "#cta-a", "#cta-b", "#cta-c", "#mapa1", "#dn", "#pa", "#pb"]
for s in TREME:
    poe(s, 0, rotation=ROT())
poe("#opostos, #antes", 0, rotation=-6)
for k in range(len(legendas)):
    poe(f"#leg{k} span", 0, rotation=ROT(1.5))

# troca de cena: faixa marinho varre da direita pra esquerda; a cena troca quando ela cobre a tela
for k, tt in enumerate([c2, c3, c4, c5, c6, c7, T_VIN]):
    A.append(f'tl.fromTo("#wipe",{{x:1200}},{{x:-1200,duration:0.7,ease:"power2.inOut"}},{tt - 0.35:.2f});')
    if k < 6:
        poe(f"#s{k + 1}", tt, opacity=0); poe(f"#s{k + 2}", tt, opacity=1)
    else:
        poe("#s7", tt, opacity=0); poe("#f-vin", tt, opacity=1)
    SFX.append(("desliza", tt - 0.35))

# Cena 1: gancho
for sel, w in [("#l1", "juros"), ("#l2", "crescendo"), ("#l3", "2027")]:
    entra(sel, W("c1", w), 0.35, ease="expo.out", scale=2.2, opacity=0); SFX.append(("tap", W("c1", w)))
vai("#s1 .big", W("c1", "pior"), 0.5, opacity=0.45, filter='"grayscale(1)"')
entra("#mapa1", W("c1", "mesmo"), 0.5, y=200, opacity=0)
entra("#pin1", W("c1", "endereco"), 0.45, ease="bounce.out", y=-500, opacity=0); SFX.append(("alfinete", W("c1", "endereco") + 0.3))
entra("#up1", W("c1", "disparar"), 0.4, ease="back.out(2)", y=120, opacity=0); SFX.append(("pop", W("c1", "disparar")))
entra("#onde1", W("c1", "onde"), 0.35, **POP)

# Cena 2: pessimismo
A.append(f'tl.fromTo("#linha2",{{strokeDashoffset:1600}},{{strokeDashoffset:0,duration:{W("c2", "segurar") - c2:.2f},ease:"none"}},{c2:.2f});')
entra("#parc", W("c2", "parcela"), 0.35, **POP); SFX.append(("pop", W("c2", "parcela")))
for sel, w in [("#w-seg", "segurar"), ("#w-esp", "esperar"), ("#w-dep", "deixar")]:
    entra(sel, W("c2", w), 0.3, x=-300, opacity=0); SFX.append(("tap", W("c2", w)))
vai("#pilha", W("c2", "media") - 0.3, 0.3, opacity=0)
entra("#med2", W("c2", "media"), 0.4, y=60, opacity=0)
entra("#q2", W("c2", "problema"), 0.4, ease="back.out(2.5)", scale=0, rotation=-30); SFX.append(("pop", W("c2", "problema")))

# Cena 3: a média esconde
entra("#na3", c3 + 0.05, 0.35, y=40, opacity=0)
A.append(f'tl.from("#risca3",{{scaleX:0,duration:0.3,ease:"power2.out"}},{W("c3", "voce"):.2f});'); SFX.append(("caneta", W("c3", "voce")))
entra("#end3", W("c3", "endereco"), 0.45, **POP)
entra("#barras3", W("c3", "pega"), 0.4, y=80, opacity=0)
vai("#bdn", W("c3", "esvaziando"), 0.8, scaleY=0.2, ease="power2.out")
vai("#bup", W("c3", "enchendo"), 0.8, scaleY=1, ease="power2.out")
A.append(f'tl.from("#med3",{{scaleX:0,opacity:0,duration:0.5,ease:"power2.out"}},{W("c3", "mistura"):.2f});'); SFX.append(("caneta", W("c3", "mistura")))
entra("#morno", W("c3", "morno"), 0.4, **POP); SFX.append(("pop", W("c3", "morno")))

# Cena 4: São Paulo
entra("#sp", c4 + 0.05, 0.4, y=-60, opacity=0)
entra("#juros4", W("c4", "juros"), 0.35, **POP)
entra("#pa, #pb", W("c4", "juros") + 0.2, 0.5, y=300, opacity=0, stagger=0.1)
JAN = 24  # 4 × 6 janelas por prédio
for k in range(JAN):
    poe(f"#ja{k}", W("c4", "recorde") + 0.04 * k, background='"#ffbb00"')
    poe(f"#jb{k}", W("c4", "esvaziando") + 0.07 * k, background='"#2a3550"')
entra("#tag-a", W("c4", "recorde"), 0.35, **POP); entra("#tag-b", W("c4", "esvaziando"), 0.35, **POP)
SFX += [("pop", W("c4", "recorde")), ("pop", W("c4", "esvaziando"))]
for sel, w, n in [("#t-cid", "cidade", 1), ("#t-ano", "ano", 1), ("#t-jur", "juros", 2)]:
    entra(sel, W("c4", w, n), 0.3, x=-1100); SFX.append(("desliza", W("c4", w, n)))
entra("#opostos", W("c4", "resultados"), 0.3, ease="back.out(2)", scale=2.5, opacity=0); SFX.append(("carimbo", W("c4", "resultados") + 0.15))
vai("#tiras4", W("c4", "entao"), 0.3, opacity=0)
entra("#onde4", W("c4", "onde"), 0.4, **POP); SFX.append(("pop", W("c4", "onde")))

# Cena 5: Niterói
entra("#nit", c5 + 0.05, 0.4, y=-60, opacity=0)
A.append(f'tl.from("#bar41",{{scaleX:0,duration:0.7,ease:"power3.out"}},{W("c5", "41%"):.2f});')
entra("#lab41", W("c5", "41%"), 0.3, opacity=0, x=-40)
A.append(f'tl.from("#bar5",{{scaleX:0,duration:0.5,ease:"power3.out"}},{W("c5", "5%"):.2f});')
entra("#lab5", W("c5", "5%"), 0.3, opacity=0, x=-40); SFX += [("tap", W("c5", "41%")), ("tap", W("c5", "5%"))]
entra("#dn", W("c5", "dia"), 0.4, y=80, opacity=0)
vai("#dn", W("c5", "noite"), 0.5, backgroundColor='"#1f2d4a"')
vai("#sol", W("c5", "noite"), 0.5, y=260, opacity=0); entra("#lua", W("c5", "noite"), 0.5, y=-200, opacity=0)
vai("#dn-txt", W("c5", "noite"), 0.4, color='"#f4f1ea"')
A.append(f'tl.set("#dn-a",{{opacity:0}},{W("c5", "noite"):.2f}).set("#dn-b",{{opacity:1}},{W("c5", "noite"):.2f});')
vai("#g5a", W("c5", "movimento") - 0.2, 0.35, opacity=0)
entra("#g5b", W("c5", "movimento"), 0.4, y=80, opacity=0)
A.append(f'tl.to("#cnt",{{textContent:35,snap:{{textContent:1}},duration:1,ease:"power2.out"}},{W("c5", "35%"):.2f});')
entra("#x2", W("c5", "dobrar"), 0.4, **POP); SFX.append(("pop", W("c5", "dobrar")))
vai("#g5b", W("c5", "pensa") - 0.2, 0.35, opacity=0)
entra("#g5c", W("c5", "pensa"), 0.35, opacity=0)
for k, w in enumerate(["padaria", "mercado", "academia", "restaurante"]):
    entra(f"#k{k}", W("c5", w), 0.35, **POP); SFX.append(("pop", W("c5", w)))
entra("#viva", W("c5", "rua"), 0.4, y=60, opacity=0)
entra("#antes", W("c5", "antes"), 0.4, ease="back.out(2)", scale=2, opacity=0); SFX.append(("carimbo", W("c5", "antes") + 0.1))

# Cena 6: escolher
for k, w in enumerate(["esperar", "correr", "escolher"]):
    entra(f"#e{k}", W("c6", w), 0.35, x=600, opacity=0)
A.append(f'tl.from("#r0",{{scaleX:0,duration:0.3,ease:"power2.out"}},{W("c6", "nem"):.2f});')
A.append(f'tl.from("#r1",{{scaleX:0,duration:0.3,ease:"power2.out"}},{W("c6", "escolher") - 0.35:.2f});')
SFX += [("caneta", W("c6", "nem")), ("caneta", W("c6", "escolher") - 0.35)]
vai("#e2", W("c6", "escolher"), 0.3, backgroundColor='"#ffbb00"', scale=1.08)
SFX.append(("carimbo", W("c6", "escolher")))
for k, w in enumerate(["rua", "quadra", "morar", "abrir", "planejando"]):
    entra(f"#ck{k}", W("c6", w), 0.3, x=-80, opacity=0); SFX.append(("tap", W("c6", w)))
entra("#fim6", W("c6", "nao", 2), 0.45, ease="power3.inOut", y=1920)
entra("#fim-a", W("c6", "nao", 2) + 0.2, 0.4, y=80, opacity=0)
A.append(f'tl.from("#risca6",{{scaleX:0,duration:0.3,ease:"power2.out"}},{W("c6", "media"):.2f});'); SFX.append(("caneta", W("c6", "media")))
entra("#fim-b", W("c6", "invista", 2), 0.45, **POP); SFX.append(("carimbo", W("c6", "invista", 2) + 0.15))

# Cena 7: CTA
entra("#logo7", c7 + 0.05, 0.5, y=-60, opacity=0)
entra("#cta-a", c7 + 0.1, 0.4, y=60, opacity=0)
entra("#cta-b", W("c7", "manda"), 0.4, **POP); SFX.append(("pop", W("c7", "manda")))
entra("#cta-c", W("c7", "pinciaraimoveis") - 0.3, 0.4, **POP); SFX.append(("tap", W("c7", "pinciaraimoveis") - 0.3))

# legendas
for k, (_, a, z) in enumerate(legendas):
    A.append(f'tl.set("#leg{k}",{{opacity:1}},{a:.2f}).set("#leg{k}",{{opacity:0}},{z:.2f});')

# ---------- html ----------
janelas = lambda p: "".join(f'<i id="j{p}{k}"></i>' for k in range(JAN))
H = f'''
  <div id="s1" class="cena" style="opacity:1">
    <div class="selo-prancha"><b>PINCIARA · ESTUDO DE MERCADO</b><span>PRANCHA 01/07 · PREVISÃO 2027 · ESC. 1:100</span></div>
    <div id="l1" class="big" style="top:300px">JUROS <em>13%</em></div>
    <div id="l2" class="big" style="top:490px">PIB <em>&lt; 1%</em></div>
    <div id="l3" class="big" style="top:670px;font-size:200px"><em>2027</em></div>
    <div class="cota" style="top:470px"><span>CRESCIMENTO</span></div>
    <div id="mapa1" class="mapa" style="clip-path:{rasgado("ltrb", 2.5)}"><svg viewBox="0 0 860 420"><rect x="4" y="4" width="852" height="412" fill="none" stroke="#e8f1ff" stroke-width="4"/>
      <path d="M0 140 L860 90 M0 300 L860 330 M220 0 L260 420 M560 0 L520 420" stroke="#e8f1ff" stroke-opacity=".55" stroke-width="3" stroke-dasharray="14 10"/>
      <rect x="290" y="130" width="200" height="170" fill="#ffbb00" fill-opacity=".25" stroke="#ffbb00" stroke-width="5"/></svg>
      <div id="up1" class="up">▲</div></div>
    <div id="pin1" class="alfinete"><b></b></div>
    <div id="onde1" class="chip ouro" style="left:300px;top:960px">ONDE? POR QUÊ?</div>
  </div>

  <div id="s2" class="cena">
    <div class="rotulo" style="top:200px">O PAÍS · 2027</div>
    <svg class="graf" viewBox="0 0 900 460"><path d="M0 40 H900 M0 230 H900 M0 420 H900" stroke="#e8f1ff" stroke-opacity=".35" stroke-width="2" stroke-dasharray="8 8"/>
      <path id="linha2" d="M20 60 L160 120 L280 100 L420 230 L560 210 L700 340 L880 420" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1600"/></svg>
    <div id="parc" class="chip ouro" style="left:640px;top:260px">PARCELA ↑</div>
    <div id="pilha">
      <div id="w-seg" class="mid" style="top:860px">SEGURAR.</div>
      <div id="w-esp" class="mid" style="top:990px">ESPERAR.</div>
      <div id="w-dep" class="mid" style="top:1120px">DEIXAR PRA DEPOIS.</div>
    </div>
    <div id="med2" class="mid cinza" style="top:930px">A MÉDIA VAI<br>PARECER RUIM</div>
    <div id="q2" class="q">?</div>
  </div>

  <div id="s3" class="cena">
    <div id="na3" class="mid cinza" style="top:190px">NA MÉDIA<b id="risca3" class="risca"></b></div>
    <div id="end3" class="mid" style="top:320px">NUM <em>ENDEREÇO</em></div>
    <div id="barras3">
      <div class="col" style="left:190px"><div id="bup" class="barra ouro"></div><span>ENCHENDO</span></div>
      <div class="col" style="left:610px"><div id="bdn" class="barra cinza"></div><span>ESVAZIANDO</span></div>
      <div id="med3" class="media"><span>MÉDIA</span></div>
    </div>
    <div id="morno" class="chip" style="left:250px;top:1230px">UM NÚMERO MORNO</div>
  </div>

  <div id="s4" class="cena">
    <div id="sp" class="rotulo" style="top:190px">SÃO PAULO</div>
    <div id="juros4" class="chip" style="left:400px;top:290px">JUROS 13%</div>
    <div id="pa" class="predio" style="left:150px"><div class="grade">{janelas("a")}</div></div>
    <div id="pb" class="predio" style="left:590px"><div class="grade">{janelas("b")}</div></div>
    <div id="tag-a" class="chip ouro" style="left:70px;top:440px;font-size:38px">ALUGUEL RECORDE</div>
    <div id="tag-b" class="chip" style="left:620px;top:440px;font-size:38px">ESVAZIANDO</div>
    <div id="tiras4">
      <div id="t-cid" class="tira" style="top:640px">MESMA CIDADE.</div>
      <div id="t-ano" class="tira" style="top:780px">MESMO ANO.</div>
      <div id="t-jur" class="tira" style="top:920px">MESMOS JUROS.</div>
      <div id="opostos" class="carimbo">RESULTADOS<br>OPOSTOS</div>
    </div>
    <div id="onde4" class="tira" style="top:780px;font-size:110px">RUIM <em>ONDE?</em></div>
  </div>

  <div id="s5" class="cena">
    <div id="nit" class="rotulo" style="top:190px">NITERÓI · CENTRO</div>
    <div id="g5a">
      <div class="linha-b" style="top:330px"><span>EMPREGOS</span><div class="trilho"><div id="bar41" class="enche" style="width:41%"></div></div><b id="lab41"><em>41%</em></b></div>
      <div class="linha-b" style="top:500px"><span>MORADORES</span><div class="trilho"><div id="bar5" class="enche cinza" style="width:5%"></div></div><b id="lab5"><em>5%</em></b></div>
      <div id="dn" class="dn"><div id="sol" class="astro"></div><div id="lua" class="astro lua"></div>
        <div id="dn-txt" class="dn-txt"><span id="dn-a">DE DIA: LOTADO</span><span id="dn-b" style="opacity:0">À NOITE: VAZIO</span></div></div>
    </div>
    <div id="g5b">
      <div class="num"><em><span id="cnt">0</span>%</em></div>
      <div class="sub">DOS LANÇAMENTOS<br>RESIDENCIAIS DE 2025</div>
      <div id="x2" class="chip ouro" style="left:250px;top:1020px;font-size:64px">MORADORES ×2</div>
    </div>
    <div id="g5c">
      <div id="k0" class="card" style="left:110px;top:330px">PADARIA</div>
      <div id="k1" class="card" style="left:560px;top:330px">MERCADO</div>
      <div id="k2" class="card" style="left:110px;top:580px">ACADEMIA</div>
      <div id="k3" class="card" style="left:560px;top:580px">RESTAURANTE</div>
      <div id="viva" class="mid" style="top:860px;font-size:90px">RUA VIVA</div>
      <div id="antes" class="carimbo" style="top:1050px">QUEM CHEGA<br>ANTES</div>
    </div>
  </div>

  <div id="s6" class="cena">
    <div id="e0" class="opcao" style="top:220px">ESPERAR<b id="r0" class="risca"></b></div>
    <div id="e1" class="opcao" style="top:400px">CORRER<b id="r1" class="risca"></b></div>
    <div id="e2" class="opcao" style="top:580px">ESCOLHER</div>
    <div class="lista">
      <p id="ck0">✓ A RUA</p><p id="ck1">✓ A QUADRA</p><p id="ck2">✓ QUEM VAI MORAR</p><p id="ck3">✓ O QUE VAI ABRIR</p><p id="ck4">✓ O QUE A CIDADE PLANEJA</p>
    </div>
    <div id="fim6" class="painel" style="clip-path:{rasgado("t", 1.5)}">
      <div id="fim-a" class="mid claro" style="top:520px">NÃO INVISTA<br>NA <span class="rel">MÉDIA<b id="risca6" class="risca ouro"></b></span>.</div>
      <div id="fim-b" class="mid claro" style="top:860px">INVISTA NO<br><em>ENDEREÇO.</em></div>
    </div>
  </div>

  <div id="s7" class="cena painel-fixo">
    <img id="logo7" src="assets/logo-pinciara.svg" class="logo" alt="Pinciara">
    <div id="cta-a" class="mid claro" style="top:560px;font-size:64px">QUER SABER QUAIS<br>ENDEREÇOS OLHAR?</div>
    <div id="cta-b" class="mid claro" style="top:820px">MANDE <em>2027</em><br>NO DIRECT</div>
    <div id="cta-c" class="chip ouro" style="left:190px;top:1120px;font-size:66px">@pinciaraimoveis</div>
  </div>

  <div id="f-vin" class="cena" style="background:#050505;clip-path:none"><canvas id="palco" width="1080" height="1920"></canvas></div>
  <div id="wipe"><div class="carimbo-w">REVISÃO</div></div>
'''
H += f'  <div id="legendas" class="clip" data-start="0" data-duration="{T_VIN:.2f}" data-track-index="3" data-track-kind="captions">\n'
H += "\n".join(f'    <p id="leg{k}" class="leg"><span>{h}</span></p>' for k, (h, _, _) in enumerate(legendas)) + "\n  </div>"

AUD = [f'<audio id="voz-{c}" src="assets/voz/{c}.mp3" data-start="{inicio[c]:.2f}" data-duration="{fim_voz[c] - inicio[c]:.2f}" data-track-index="4"></audio>' for c in CENAS]
AUD.append(f'<audio id="trilha" src="assets/trilha.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="0.35"></audio>')
SFX = sorted({(n, round(t, 2)) for n, t in SFX}, key=lambda x: x[1])
DUR_SFX = {n: dur(f"assets/sfx/{n}.wav") for n, _ in SFX}
AUD += [f'<audio id="sfx{k}" src="assets/sfx/{n}.wav" data-start="{tt:.2f}" data-duration="{DUR_SFX[n]:.2f}" data-track-index="{6 + k % 4}"></audio>' for k, (n, tt) in enumerate(SFX)]

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- GERADO por build.py: edite build.py / estilo.css e rode python build.py -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/"}}}}</script>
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
<script type="module">
import {{ iniciar }} from "./assets/pinciara3d.js";
iniciar(document.getElementById("palco"), [{{ cena: "vinheta", inicio: {T_VIN:.2f}, dur: {VINHETA}, tema: "escuro" }}]);
</script>
</body>
</html>
'''
open("index.html", "w", encoding="utf-8").write(html)
print(f"index.html: {TOTAL}s, {len(legendas)} legendas, {len(SFX)} sfx; inicios", {c: round(v, 2) for c, v in inicio.items()}, "vinheta", round(T_VIN, 2))
