# Gera index.html (colagem de papel e papelão) a partir das vozes em assets/voz/*.srt.
# Rodar nesta pasta: python build.py   (depois de gerar_voz.py, ou depois de trocar pela voz do dono)
# Edições feitas direto no index.html são sobrescritas: mude aqui e rode de novo.
import re, random, subprocess, unicodedata, json

CENAS = ["c1", "c2", "c3", "c4", "c5", "c6", "c7"]
GAP = 0.5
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
    blocos = open(f"assets/voz/{c}.srt", encoding="utf-8").read().strip().split("\n\n")
    palavras[c] = []
    for b in blocos:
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
    return round(hits[n - 1], 2)

# ---------- legendas: trechos de 2–4 palavras; *palavra* = destaque dourado ----------
LEG = {
    "c1": ["Juros de *13%*", "e o país crescendo", "menos de *1%*.", "Essa é a previsão", "pra *2027*.", "E mesmo assim,", "tem endereço", "que vai *disparar*.", "Parece contraditório, né?", "Mas não é.", "Fica comigo", "que eu te mostro", "por quê,", "com exemplo de verdade,", "aqui do lado", "de casa."],
    "c2": ["E aí a reação", "é natural:", "segura, espera,", "deixa pra depois.", "Olhando pro país,", "faz sentido.", "A *média*", "vai parecer ruim.", "Ninguém quer tomar", "decisão grande", "com o juro", "lá em cima.", "E é verdade:", "o financiamento", "fica mais caro", "e o mercado inteiro", "anda mais devagar.", "Só que tem", "um *detalhe*", "que quase ninguém olha."],
    "c3": ["Só que ninguém", "compra imóvel", "na *média*.", "Compra num *endereço*.", "A média junta tudo", "no mesmo saco:", "o bairro que esvazia", "e o bairro que enche.", "O que *valoriza*", "o seu imóvel", "não é a manchete", "do jornal.", "É a rua,", "a quadra,", "o que tá acontecendo", "em volta."],
    "c4": ["Olha São Paulo.", "Com os mesmos juros,", "tem escritório batendo", "*recorde* de aluguel…", "e tem prédio", "*esvaziando*,", "a poucos quilômetros.", "Mesma cidade.", "Mesmo ano.", "Mesmos juros.", "Resultados *opostos*.", "Então quando alguém", "te fala que", "o mercado tá ruim,", "a pergunta certa é:", "ruim *onde*?"],
    "c5": ["Agora traz isso", "pra Niterói.", "O Centro tem", "*41%* dos empregos", "da cidade", "e só *5%*", "dos moradores.", "De dia, lotado.", "À noite, vazio.", "Mas *35%*", "dos lançamentos", "residenciais", "de 2025 foram ali.", "E a prefeitura quer", "mais que *dobrar*", "o número de moradores.", "Pensa:", "mais gente morando…", "o que vem", "logo atrás?", "Comércio, serviço,", "padaria, academia,", "restaurante aberto", "até mais tarde.", "Rua movimentada", "também à noite.", "E quem chega", "*antes* desse movimento", "costuma pagar menos", "do que quem", "chega depois."],
    "c6": ["2027 não é", "o ano de esperar.", "Nem de correr.", "É o ano", "de *escolher*.", "Esperar a média", "melhorar", "pode custar caro.", "E sair comprando", "qualquer coisa também.", "O segredo é", "estudar o *endereço*", "antes:", "quem vai morar ali,", "o que vai abrir ali,", "o que a cidade", "tá planejando ali.", "Não invista", "na média.", "Invista no *endereço*."],
    "c7": ["Quer saber", "quais endereços olhar?", "Manda *2027* no", "direct do", "*@pinciaraimoveis*"],
}

legendas = []  # (html, ini, fim)
for c in CENAS:
    toks, i = palavras[c], 0
    trechos = []
    for frase in LEG[c]:
        alvo, acc, ini = norm(frase.replace("*", "")), "", None
        while len(acc) < len(alvo):
            w, s, e = toks[i]
            ini = s if ini is None else ini
            acc += norm(w)
            fim = e
            i += 1
        assert acc == alvo, (c, frase, acc)
        html = re.sub(r"\*(.+?)\*", r"<em>\1</em>", frase)
        trechos.append([html, ini, fim])
    assert i == len(toks), (c, "sobrou fala sem legenda")
    for j, tr in enumerate(trechos):  # cada trecho fica até o próximo começar (ou 0,3 s após a última palavra da cena)
        tr[2] = trechos[j + 1][1] if j + 1 < len(trechos) else tr[2] + 0.3
    legendas += trechos

# ---------- formas de papel (determinísticas) ----------
rng = random.Random(7)

def rasgado(lados="l", amp=1.6, n=28):
    """clip-path com borda fibrosa nos lados pedidos (l, r, t, b), em %."""
    j = lambda: rng.uniform(0, amp)
    pts = []
    for k in range(n + 1):  # topo, esquerda → direita
        x = 100 * k / n
        pts.append((x, j() if "t" in lados else 0))
    for k in range(1, n + 1):  # direita, cima → baixo
        y = 100 * k / n
        pts.append((100 - (j() if "r" in lados else 0), y))
    for k in range(n - 1, -1, -1):  # base
        x = 100 * k / n
        pts.append((x, 100 - (j() if "b" in lados else 0)))
    for k in range(n - 1, 0, -1):  # esquerda
        y = 100 * k / n
        pts.append(((j() if "l" in lados else 0), y))
    return "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in pts) + ")"

def rasgo_meio():
    """Duas metades do jornal: linha de rasgo vertical irregular perto do meio."""
    ys = [100 * k / 30 for k in range(31)]
    xs = [50 + rng.uniform(-4, 4) for _ in ys]
    esq = "polygon(0% 0%," + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in zip(xs, ys)) + ",0% 100%)"
    dir_ = "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in zip(xs, ys)) + ",100% 100%,100% 0%)"
    return esq, dir_

ROT = lambda: f"{rng.uniform(-2, 2):.2f}deg"  # tremida de ±2° de cada recorte

FONTES = ["Archivo Black", "Playfair Display", "Oswald", "EB Garamond", "Space Mono", "Montserrat"]
def bilhete(txt, ident, tam=118):
    """Letras de manchete recortadas (bilhete de resgate), cinza e preto."""
    out = []
    for k, ch in enumerate(txt):
        if ch == " ":
            out.append('<span class="esp"></span>'); continue
        f = FONTES[rng.randrange(len(FONTES))]
        claro = rng.random() < 0.55
        fundo = rng.choice(["#e9e6df", "#d7d4cc", "#f2f0ea"]) if claro else rng.choice(["#2b2b2b", "#555", "#3c3c3c"])
        cor = "#1a1a1a" if claro else "#ecebe6"
        out.append(f'<span id="{ident}{k}" class="letra" style="font-family:\'{f}\';background:{fundo};color:{cor};font-size:{tam * rng.uniform(.82, 1.08):.0f}px;transform:rotate({rng.uniform(-6, 6):.1f}deg)">{ch}</span>')
    return "".join(out)

ruas = lambda n, cor, larg: "".join(  # ruas do mapa recortado
    f'<line x1="{rng.uniform(-100,1180):.0f}" y1="{rng.uniform(-100,2020):.0f}" x2="{rng.uniform(-100,1180):.0f}" y2="{rng.uniform(-100,2020):.0f}" stroke="{cor}" stroke-width="{rng.choice(larg)}"/>' for _ in range(n))

BONECO = '<svg viewBox="0 0 40 80"><circle cx="20" cy="12" r="10"/><path d="M6 30 Q20 20 34 30 L32 78 L8 78 Z"/></svg>'
CASA = '<svg viewBox="0 0 80 80"><path d="M6 38 L40 8 L74 38 L74 78 L6 78 Z" fill="#f3efe6"/><rect x="30" y="44" width="20" height="18" fill="#ffd34d"/></svg>'

# ---------- montagem ----------
esqJ, dirJ = rasgo_meio()
H = []  # html
A = []  # linhas do timeline

def seta(txt, ident, x, y, rot, lado):
    ponta = 'clip-path:polygon(0 0,82% 0,100% 50%,82% 100%,0 100%)' if lado == "d" else 'clip-path:polygon(18% 0,100% 0,100% 100%,18% 100%,0 50%)'
    return f'<div id="{ident}" class="seta papel" style="left:{x}px;top:{y}px;transform:rotate({rot});{ponta}">{txt}</div>'

c1, c2, c3, c4, c5, c6, c7 = (inicio[c] for c in CENAS)
pin_t = W("c1", "tem")
WIN = 12  # janelas do prédio que esvazia

janelas = "".join(f'<i id="jan{k}" class="jan"><b id="janp{k}"></b></i>' for k in range(WIN))
povo = "".join(f'<div id="povo{k}" class="boneco mini" style="left:{280 + (k % 5) * 100 + rng.uniform(-14,14):.0f}px;top:{720 + (k // 5) * 150 + rng.uniform(-14,14):.0f}px">{BONECO}</div>' for k in range(15))
predios_n = "".join(f'<div id="pn{k}" class="predio-n" style="left:{300 + k * 78}px;top:{960 - (k % 3) * 40}px;height:{150 + (k % 3) * 40}px;transform:rotate({ROT()})"></div>' for k in range(7))
casas = "".join(f'<div id="casa{k}" class="casinha" style="left:{{x}}px;top:{{y}}px">{CASA}</div>'.format(x=260 + k * 92, y=1130 + (k % 2) * 18) for k in range(6))

H.append(f'''
  <div id="mesa"></div>

  <!-- Folha 1 (cenas 1–4): o mapa de SP fica por baixo do jornal -->
  <div id="f-sp" class="folha" style="z-index:1">
    <svg class="mapa" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#1f2d4a"/>
      <path d="M-20 1500 C 300 1380, 500 1600, 1100 1350" stroke="#3d5a8a" stroke-width="46" fill="none"/>
      {ruas(26, "#34476e", [4, 6, 10])}</svg>
    <div id="sp-tag" class="etiqueta" style="left:90px;top:300px;transform:rotate(-3deg)">SÃO PAULO</div>
    <div id="pr-a" class="predio" style="left:150px;top:760px;width:300px;height:500px"><div class="faces"></div></div>
    <div id="pr-a-tag" class="etiqueta ouro" style="left:110px;top:680px;transform:rotate(-4deg)">ALUGUEL RECORDE</div>
    <div id="pr-a-seta" class="seta-up"></div>
    <div id="pr-b" class="predio" style="left:640px;top:760px;width:300px;height:500px"><div class="grade">{janelas}</div></div>
    <div id="pr-b-tag" class="etiqueta" style="left:640px;top:680px;transform:rotate(3deg)">ESVAZIANDO</div>
    <div id="selo" class="selo">13%</div>
    <div id="tira1" class="tira" style="top:330px;transform:rotate(-2deg)">MESMA CIDADE.</div>
    <div id="tira2" class="tira" style="top:440px;transform:rotate(1.5deg)">MESMO ANO.</div>
    <div id="tira3" class="tira" style="top:550px;transform:rotate(-1deg)">MESMOS JUROS.</div>
    <div id="carimbo" class="carimbo">RESULTADOS<br>OPOSTOS.</div>
  </div>

  <div id="jornal" class="pecas" style="z-index:2">
    <div id="jn-esq" class="jornal-meia" style="clip-path:{esqJ}">
      <div class="jornal-fundo"></div>
      <div id="boneco" class="boneco" style="left:170px;top:930px;width:150px">{BONECO}</div>
      <div id="balao" class="balao" style="left:30px;top:740px;font-size:38px">SEGURA, ESPERA?</div>
    </div>
    <div id="jn-dir" class="jornal-meia" style="clip-path:{dirJ}">
      <div class="jornal-fundo"></div>
      <div id="graf" class="graf" style="left:600px;top:880px">
        <i id="g0" style="height:260px"></i><i id="g1" style="height:200px"></i><i id="g2" style="height:140px"></i><i id="g3" style="height:80px"></i>
      </div>
    </div>
    <div class="cabeca"><span>GAZETA DA MÉDIA</span><small>EDIÇÃO 2027 · PREVISÕES</small></div>
    <div id="manchete" class="manchete">
      <div class="linha">{bilhete("JUROS 13%", "la")}</div>
      <div class="linha">{bilhete("PIB < 1%", "lb")}</div>
      <div class="linha">{bilhete("2027", "lc", 150)}</div>
    </div>
    <div id="buraco" class="buraco" style="clip-path:{rasgado("ltrb", 9, 14)}"><svg viewBox="0 0 200 200"><rect width="200" height="200" fill="#1f2d4a"/><line x1="0" y1="60" x2="200" y2="140" stroke="#3d5a8a" stroke-width="12"/><line x1="70" y1="0" x2="120" y2="200" stroke="#34476e" stroke-width="6"/></svg></div>
    <div id="fita" class="fita" style="left:560px;top:1020px;transform:rotate(-24deg)"></div>
    <div id="mao" class="mao"><svg viewBox="0 0 300 420"><path d="M70 420 L60 250 Q20 200 30 150 L40 60 Q55 40 70 60 L80 150 L95 30 Q112 10 128 32 L130 150 L150 20 Q168 0 184 22 L180 155 L205 50 Q222 32 236 52 L222 190 Q260 160 285 175 Q295 190 270 215 L220 300 L230 420 Z" fill="#7a5532"/></svg></div>
  </div>
  <div id="alfinete" class="alfinete" style="z-index:3"><b></b></div>

  <!-- Folha 2 (cena 5): Niterói, o Centro em azul-marinho -->
  <div id="f-nit" class="folha" style="z-index:4;clip-path:{rasgado("l", 2.2)}">
    <svg class="mapa" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#ebe5d6"/>
      {ruas(22, "#cfc6b2", [5, 8, 12])}
      <path d="M1080 0 L1080 700 C 980 760, 900 640, 820 600 L 860 0 Z" fill="#9fb7cf"/>
      <path id="centro" d="M230 650 L870 610 L900 1220 L250 1260 Z" fill="#1f2d4a"/></svg>
    <div id="nit-tag" class="etiqueta" style="left:90px;top:300px;transform:rotate(2deg)">NITERÓI · CENTRO</div>
    <div id="noite" class="noite"></div>
    <div id="sol" class="astro" style="background:#ffcf3f"></div>
    <div id="lua" class="astro" style="background:#efe9d6;box-shadow:inset -30px -8px 0 #c9c1a8"></div>
    {povo}
    <div id="grua1" class="grua" style="left:330px;top:640px"></div>
    <div id="grua2" class="grua" style="left:640px;top:680px;transform:scaleX(-1)"></div>
    {predios_n}
    {casas}
    <div id="calcada" class="calcada"><div id="vaga" class="vaga"></div><div id="toldo" class="toldo"></div></div>
    <div id="t41" class="etiqueta grande" style="left:120px;top:1290px;transform:rotate(-2deg)"><em>41%</em> DOS EMPREGOS</div>
    <div id="t5" class="etiqueta grande" style="left:150px;top:1290px;transform:rotate(2deg)"><em>5%</em> DOS MORADORES</div>
    <div id="t35" class="etiqueta grande" style="left:120px;top:1290px;transform:rotate(-1.5deg)"><em id="cont">0%</em> DOS LANÇAMENTOS</div>
    <div id="tx2" class="etiqueta grande" style="left:160px;top:1290px;transform:rotate(1.5deg)">MORADORES <em>×2</em></div>
  </div>

  <!-- Folha 3 (cena 6): escolher -->
  <div id="f-fim" class="folha kraft" style="z-index:5;clip-path:{rasgado("l", 2.2)}">
    <div id="recorte-j" class="recorte-j" style="transform:rotate(-4deg)">{bilhete("JUROS 13%", "ld", 62)}</div>
    <div id="recorte-m" class="recorte-m" style="clip-path:{rasgado("ltrb", 3, 16)}"><svg viewBox="0 0 430 430"><rect width="430" height="430" fill="#1f2d4a"/>{ruas(9, "#34476e", [4, 7])}</svg></div>
    <div id="alf2" class="alfinete" style="left:770px;top:520px"><b></b></div>
    {seta("ESPERAR", "s-esp", 120, 880, "-3deg", "e")}
    {seta("CORRER", "s-cor", 460, 1020, "2deg", "d")}
    <div id="risco1" class="risco" style="left:110px;top:930px;width:430px;transform:rotate(-6deg)"></div>
    <div id="risco2" class="risco" style="left:450px;top:1068px;width:480px;transform:rotate(5deg)"></div>
    <div id="escolher" class="etiqueta ouro gigante" style="left:220px;top:1180px;transform:rotate(-2deg)">ESCOLHER</div>
    <div id="frase-fim" class="tira" style="top:330px;transform:rotate(-1.5deg)">INVISTA NO <em>ENDEREÇO</em></div>
  </div>

  <!-- Folha 4 (cena 7): CTA -->
  <div id="f-cta" class="folha kraft" style="z-index:6;clip-path:{rasgado("l", 2.2)}">
    <div id="cta1" class="etiqueta gigante" style="left:110px;top:760px;transform:rotate(-2deg)">MANDE <em>“2027”</em><br>NO DIRECT</div>
    <div id="cta2" class="etiqueta ouro" style="left:250px;top:1030px;font-size:58px;transform:rotate(1.5deg)">@pinciaraimoveis</div>
    <div id="fita2" class="fita" style="left:40px;top:700px;width:200px;transform:rotate(-38deg)"></div>
    <div id="fita3" class="fita" style="left:760px;top:1020px;transform:rotate(30deg)"></div>
  </div>

  <!-- Vinheta 3D (recorte final que cobre tudo) -->
  <div id="f-vin" class="folha" style="z-index:7;background:#050505;clip-path:{rasgado("l", 2.2)}"><canvas id="palco" width="1080" height="1920"></canvas></div>
''')

# legendas
H.append(f'  <div id="legendas" class="clip" data-start="0" data-duration="{T_VIN}" data-track-index="3" data-track-kind="captions" style="z-index:9">')
for k, (html, a, z) in enumerate(legendas):
    H.append(f'    <p id="leg{k}" class="leg"><span style="transform:rotate({ROT()})">{html}</span></p>')
    A.append(f'tl.set("#leg{k}",{{opacity:1}},{a:.2f}).set("#leg{k}",{{opacity:0}},{z:.2f});')
H.append("  </div>")

# ---------- animação (stop-motion: ease steps, ~12 fps) ----------
st = lambda d: f'"steps({max(2, round(d * 12))})"'
def entra(sel, t, d=0.4, **de):
    vals = ",".join(f"{k}:{v}" for k, v in de.items())
    A.append(f'tl.from("{sel}",{{{vals},duration:{d},ease:{st(d)}}},{t:.2f});')
def vai(sel, t, d=0.4, **para):
    vals = ",".join(f"{k}:{v}" for k, v in para.items())
    A.append(f'tl.to("{sel}",{{{vals},duration:{d},ease:{st(d)}}},{t:.2f});')
SFX = []  # (arquivo, tempo)

# Cena 1: letras pousam com "tap", alfinete atravessa, buraco mostra o mapa
for linha, tx, txt in (("la", W("c1", "juros"), "JUROS 13%"), ("lb", W("c1", "crescendo"), "PIB < 1%"), ("lc", W("c1", "2027"), "2027")):
    ids = [f"#{linha}{k}" for k, ch in enumerate(txt) if ch != " "]
    A.append(f'tl.from({json.dumps(ids)},{{y:-60,scale:1.6,opacity:0,duration:0.17,ease:"steps(2)",stagger:0.08}},{tx:.2f});')
    SFX += [("tap", tx + 0.08 * k) for k in range(0, len(ids), 2)]
A.append('tl.set("#alfinete",{opacity:0},0);')
entra("#alfinete", pin_t, 0.25, y=-260, scale=2.6)
A.append(f'tl.set("#alfinete",{{opacity:1}},{pin_t:.2f});')
SFX.append(("alfinete", pin_t + 0.2))
entra("#buraco", pin_t + 0.3, 0.5, scale=0)
SFX.append(("rasgo", pin_t + 0.3))

# Cena 2: fita fecha o rasgo, alfinete sai, boneco encolhe, balão, gráfico desce em degraus
entra("#fita", c2 + 0.05, 0.25, x=500, opacity=0)
SFX.append(("fita", c2 + 0.05))
vai("#buraco", c2 + 0.3, 0.1, opacity=0)
vai("#alfinete", c2 + 0.1, 0.3, y=-300, opacity=0)
entra("#boneco", c2 + 0.4, 0.3, y=80, opacity=0)
vai("#boneco", W("c2", "segura"), 0.8, scale=0.62)
entra("#balao", W("c2", "segura"), 0.3, scale=0, opacity=0)
SFX.append(("tap", W("c2", "segura")))
for k in range(4):
    entra(f"#g{k}", W("c2", "olhando") + k * 0.35, 0.2, scaleY=0)
    SFX.append(("tap", W("c2", "olhando") + k * 0.35))

# Cena 3: mão puxa a ponta, jornal rasga ao meio devagar
entra("#mao", c3 + 0.1, 0.6, x=420, y=420)
t_rasga = W("c3", "compra", 1) - 0.2
vai("#mao", t_rasga, 2.0, x=520, y=-60, rotation=12)
A.append(f'tl.set("#f-sp",{{opacity:0}},0).set("#f-sp",{{opacity:1}},{t_rasga:.2f});')
vai("#jn-esq", t_rasga, 2.0, x=-1150, rotation=-9)
vai("#jn-dir", t_rasga, 2.0, x=1150, rotation=9)
vai(".cabeca, #manchete, #fita", t_rasga, 0.8, opacity=0, y=-120)
SFX.append(("rasgo-longo", t_rasga))

# Cena 4: SP, prédios pop-up, janelas apagam, tiras, carimbo
entra("#sp-tag", c4 + 0.05, 0.3, x=-300, opacity=0)
entra("#pr-a", W("c4", "escritorio"), 0.6, scaleY=0)
entra("#pr-a-tag", W("c4", "recorde"), 0.25, scale=0)
entra("#pr-a-seta", W("c4", "recorde") + 0.2, 0.6, y=120, opacity=0)
entra("#pr-b", W("c4", "predio"), 0.6, scaleY=0)
entra("#selo", W("c4", "juros", 1), 0.3, scale=0, rotation=-30)
SFX += [("pop", W("c4", "escritorio")), ("pop", W("c4", "predio")), ("tap", W("c4", "recorde"))]
t_esv = W("c4", "esvaziando")
entra("#pr-b-tag", t_esv, 0.25, scale=0)
for k in range(WIN):
    A.append(f'tl.from("#janp{k}",{{scale:0,duration:0.08,ease:"steps(1)"}},{t_esv + k * 0.18:.2f});')
for k, w in enumerate(["mesma", "mesmo", "mesmos"]):
    entra(f"#tira{k + 1}", W("c4", w), 0.25, x=-700, rotation=-8, opacity=0)
    SFX.append(("fita", W("c4", w)))
entra("#carimbo", W("c4", "resultados"), 0.17, scale=2.4, opacity=0)
SFX.append(("carimbo", W("c4", "resultados") + 0.15))

# Transições: cada folha nova desliza da direita e cobre a anterior
for sel, t0 in (("#f-nit", c5), ("#f-fim", c6), ("#f-cta", c7), ("#f-vin", T_VIN)):
    entra(sel, t0 - 0.45, 0.5, x=1180)
    SFX.append(("desliza", t0 - 0.45))

# Cena 5: Niterói
t_dia = W("c5", "centro")
entra("#sol", t_dia, 0.3, scale=0)
A.append(f'tl.from({json.dumps([f"#povo{k}" for k in range(15)])},{{scale:0,duration:0.09,ease:"steps(1)",stagger:0.07}},{t_dia + 0.3:.2f});')
entra("#t41", W("c5", "41"), 0.25, scale=0, rotation=-10)
SFX.append(("tap", W("c5", "41")))
t_noite = W("c5", "noite")
vai("#sol", t_noite - 0.3, 0.35, rotationY=90)
A.append('tl.set("#lua",{rotationY:-90},0);')
vai("#lua", t_noite + 0.05, 0.35, rotationY=0)
entra("#noite", t_noite - 0.3, 0.5, opacity=0)
A.append(f'tl.to({json.dumps([f"#povo{k}" for k in range(15)])},{{x:900,duration:0.5,ease:"steps(6)",stagger:0.04}},{W("c5", "moradores") - 0.4:.2f});')
entra("#casa0", W("c5", "so"), 0.25, scale=0)
vai("#t41", W("c5", "so"), 0.1, opacity=0)
entra("#t5", W("c5", "so"), 0.25, scale=0, rotation=10)
SFX += [("pop", W("c5", "so")), ("tap", W("c5", "5"))]
t_mas = W("c5", "mas")
vai("#noite", t_mas, 0.5, opacity=0)
vai("#lua", t_mas, 0.3, scale=0)
vai("#sol", t_mas + 0.3, 0.3, rotationY=0)
entra("#grua1", t_mas, 0.4, scaleY=0)
entra("#grua2", t_mas + 0.25, 0.4, scaleY=0)
vai("#t5", W("c5", "35"), 0.1, opacity=0)
entra("#t35", W("c5", "35"), 0.25, scale=0, rotation=-10)
for k in range(7):
    entra(f"#pn{k}", W("c5", "35") + 0.2 + k * 0.32, 0.25, y=-700, opacity=0)
    SFX.append(("tap", W("c5", "35") + 0.45 + k * 0.32))
A.append(f'const cont={{v:0}};tl.to(cont,{{v:35,duration:2.4,ease:"steps(12)",onUpdate:()=>{{document.getElementById("cont").textContent=Math.round(cont.v)+"%"}}}},{W("c5", "35") + 0.1:.2f});')
vai("#t35", W("c5", "dobrar"), 0.1, opacity=0)
entra("#tx2", W("c5", "dobrar"), 0.25, scale=0, rotation=10)
for k in range(1, 6):
    entra(f"#casa{k}", W("c5", "dobrar") + 0.2 + k * 0.22, 0.17, scale=0)
    SFX.append(("pop", W("c5", "dobrar") + 0.2 + k * 0.22))
entra("#calcada", W("c5", "pensa"), 0.3, x=-900)
entra("#toldo", W("c5", "logo"), 0.4, y=-400, opacity=0)
A.append(f'tl.to("#toldo",{{y:-14,duration:0.5,ease:"steps(3)",yoyo:true,repeat:5}},{W("c5", "logo") + 0.4:.2f});')

# Cena 6: escolher
entra("#recorte-j", c6, 0.3, x=-600)
entra("#recorte-m", c6 + 0.2, 0.3, x=600)
entra("#alf2", c6 + 0.5, 0.25, y=-260, scale=2.6)
SFX.append(("alfinete", c6 + 0.7))
entra("#s-esp", W("c6", "esperar"), 0.3, x=-500)
entra("#risco1", W("c6", "nem") - 0.1, 0.35, scaleX=0, transformOrigin='"left center"')
entra("#s-cor", W("c6", "correr"), 0.3, x=500)
t_risco2 = W("c6", "correr") + 0.45
entra("#risco2", t_risco2, 0.35, scaleX=0, transformOrigin='"left center"')
SFX += [("caneta", W("c6", "nem") - 0.1), ("caneta", t_risco2)]
entra("#escolher", W("c6", "escolher"), 0.25, scale=0, rotation=-12)
SFX.append(("carimbo", W("c6", "escolher") + 0.2))
t_amassa = W("c6", "nao", 1)
vai("#recorte-j", t_amassa, 0.6, scale=0.25, rotation=-220, x=-1500, y=200, opacity=0)
SFX.append(("amassa", t_amassa))
vai("#s-esp, #s-cor, #risco1, #risco2", t_amassa + 0.2, 0.4, opacity=0)
entra("#frase-fim", W("c6", "invista", 2), 0.25, x=-700, rotation=-8, opacity=0)
SFX.append(("fita", W("c6", "invista", 2)))

# Cena 7: CTA
entra("#cta1", c7 + 0.1, 0.25, scale=0, rotation=-10)
entra("#fita2", c7 + 0.35, 0.2, opacity=0, x=-200)
entra("#cta2", W("c7", "pinciaraimoveis") - 0.4, 0.25, scale=0, rotation=10)
entra("#fita3", W("c7", "pinciaraimoveis") - 0.15, 0.2, opacity=0, x=200)
SFX += [("tap", c7 + 0.1), ("fita", c7 + 0.35), ("tap", W("c7", "pinciaraimoveis") - 0.4)]

# ---------- áudio ----------
AUD = []
for c in CENAS:
    AUD.append(f'<audio id="voz-{c}" src="assets/voz/{c}.mp3" data-start="{inicio[c]:.2f}" data-duration="{fim_voz[c] - inicio[c]:.2f}" data-track-index="4"></audio>')
AUD.append(f'<audio id="trilha" src="assets/trilha.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="5"></audio>')
SFX = sorted({(n, round(t, 2)) for n, t in SFX}, key=lambda x: x[1])
DUR_SFX = {n: dur(f"assets/sfx/{n}.wav") for n, _ in SFX}
for k, (nome, tt) in enumerate(SFX):
    AUD.append(f'<audio id="sfx{k}" src="assets/sfx/{nome}.wav" data-start="{tt:.2f}" data-duration="{DUR_SFX[nome]:.2f}" data-track-index="{6 + k % 4}"></audio>')

CSS = open("estilo.css", encoding="utf-8").read()
html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- GERADO por build.py: edite build.py / estilo.css e rode python build.py -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/"}}}}</script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{"".join(H)}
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
