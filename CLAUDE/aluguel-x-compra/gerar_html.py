# Monta o index.html a partir da voz: tempos dos blocos, legendas por palavra (.srt) e plano 3D.
# Rodar depois do gerar_voz.py (ou depois de trocar os .mp3/.srt pela voz do dono): python gerar_html.py
import re, subprocess, html
from gerar_voz import FALAS

BLOCOS = list(FALAS)
dur = {b: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"assets/voz/{b}.mp3"])) for b in BLOCOS}
S, t = {}, 0.0
for b in BLOCOS:
    S[b] = round(t, 2); t += dur[b]
VINHETA = round(t, 2); TOTAL = round(t + 3, 2)

def srt(b):
    txt = open(f"assets/voz/{b}.srt", encoding="utf-8").read()
    ts = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
    return [(ts(a), ts(c)) for a, c in re.findall(r"(\S+) --> (\S+)", txt)]

# Palavras do texto (com pontuação) alinhadas às do .srt, em tempo absoluto.
PAL = {}
for b in BLOCOS:
    tok, tm = FALAS[b].split(), srt(b)
    assert len(tok) == len(tm), (b, len(tok), len(tm))
    PAL[b] = [[w, S[b] + a, S[b] + c] for w, (a, c) in zip(tok, tm)]

limpa = lambda w: re.sub(r"[^\wÀ-ú]", "", w).lower()
def em(b, palavra, n=0):  # segundo absoluto em que a palavra começa (n-ésima ocorrência)
    hits = [p[1] for p in PAL[b] if limpa(p[0]) == palavra]
    return round(hits[n], 2)

NUMEROS = [("quinhentos mil reais", "R$ 500 mil"), ("dois mil e duzentos", "R$ 2.200"), ("vinte por cento", "20%"),
           ("quatro mil e quatrocentos", "R$ 4.400"), ("três mil e quinhentos", "R$ 3.500"), ("vinte mil reais", "R$ 20 mil"), ("cem mil", "R$ 100 mil")]
OURO = [r"jogado fora", r"R\$ 500 mil", r"\bjuros?\b", r"R\$ 20 mil", r"\btempo\b", r"\balugar\b", r"\bcomprar\b", r"\bconta\b", r"\bCONTA\b"]

legendas = []
for b in BLOCOS:
    ws = PAL[b][:]
    for frase, num in NUMEROS:  # junta o número falado num token só
        n = len(frase.split())
        for i in range(len(ws) - n + 1):
            if " ".join(limpa(x[0]) for x in ws[i:i + n]) == frase:
                fim = re.sub(r"[\wÀ-ú]", "", ws[i + n - 1][0])
                ws[i:i + n] = [[num + fim, ws[i][1], ws[i + n - 1][2]]]
                break
    oracoes, cur = [], []  # pedaços entre pontuações
    for w in ws:
        cur.append(w)
        if w[0][-1] in ".,?:…!":
            oracoes.append(cur); cur = []
    if cur: oracoes.append(cur)
    juntas = []  # oração de 1 palavra cola na vizinha
    for o in oracoes:
        if juntas and (len(o) == 1 or len(juntas[-1]) == 1) and len(juntas[-1]) + len(o) <= 4:
            juntas[-1] += o
        else:
            juntas.append(o)
    for o in juntas:  # cada oração em pedaços equilibrados de até 4 palavras
        n = -(-len(o) // 4)
        tam = [len(o) // n + (i < len(o) % n) for i in range(n)]
        i = 0
        for k in tam:
            legendas.append(o[i:i + k]); i += k
leg_html, leg_js = [], []
for k, g in enumerate(legendas):
    txt = html.escape(" ".join(w[0] for w in g))
    for r in OURO:
        txt = re.sub(f"({r})", r"<em>\1</em>", txt)
    ini = g[0][1]
    fim = legendas[k + 1][0][1] if k + 1 < len(legendas) and legendas[k + 1][0][1] - g[-1][2] < 0.6 else g[-1][2] + 0.25
    leg_html.append(f'        <p id="leg{k+1}" class="leg">{txt}</p>')
    leg_js.append(f'      tl.set("#leg{k+1}", {{ opacity: 1 }}, {ini:.2f}).set("#leg{k+1}", {{ opacity: 0 }}, {fim:.2f});')

def clip(id_, b_ini, b_fim, corpo):
    return f'''      <div id="{id_}" class="clip" data-start="{b_ini}" data-duration="{round(b_fim - b_ini, 2)}" data-track-index="1" data-track-kind="graphics">
{corpo}
      </div>'''

E = lambda b: round(S[b] + dur[b], 2)  # fim do bloco
# Momentos da fala que puxam a imagem
t_500 = em("b2", "quinhentos"); t_parc = em("b3", "parcela"); t_juros = em("b3", "juros"); t_repara = em("b3", "repara")
t_itbi = em("b4", "itbi"); t_cem = em("b4", "cem"); t_comp = em("b4", "comparação")
t_alugar = em("b5", "alugar"); t_compra6 = em("b6", "compra"); t_parc6 = em("b6", "parcela"); t_segredo = em("b7", "segredo")

titulos = [
    clip("t2", S["b2"], E("b2"), '''        <div id="t2-b" class="bloco">
          <h1 id="t2-titulo" class="titulo" style="font-size: 76px" data-var-text>Alugar ou comprar: <em>quando vale a pena</em></h1>
        </div>
        <div id="etiqueta" class="etiqueta" data-var-text>R$ 500 mil</div>'''),
    clip("t3", S["b3"], E("b3"), '''        <div id="t3-b" class="bloco">
          <h2 id="t3-titulo" class="titulo" style="font-size: 64px" data-var-text>Parcela R$ 4.400 &rarr; <em>R$ 3.500 são juros</em></h2>
          <p id="t3-nota" class="sub" style="font-size: 32px; opacity: 0.7" data-var-text>Exemplo ilustrativo.</p>
        </div>'''),
    clip("t4", S["b4"], E("b4"), '''        <div id="t4-b" class="bloco">
          <h2 id="t4-titulo" class="titulo" style="font-size: 64px" data-var-text>A conta certa: aluguel x <em>juros + custos</em></h2>
          <p id="t4-nota" class="sub" style="font-size: 32px; opacity: 0.7" data-var-text>Exemplo ilustrativo.</p>
        </div>'''),
    clip("t5", S["b5"], E("b5"), '''        <div id="t5-b" class="bloco">
          <h2 id="t5-titulo" class="titulo" style="font-size: 68px" data-var-text>Pouco tempo? <em>Alugar</em> costuma ganhar</h2>
        </div>'''),
    clip("t6", S["b6"], E("b6"), '''        <div id="t6-b" class="bloco">
          <h2 id="t6-titulo" class="titulo" style="font-size: 60px" data-var-text>Muitos anos e renda estável? <em>Comprar</em> começa a valer</h2>
        </div>'''),
    clip("t7", S["b7"], E("b7"), '''        <div id="t7-b" class="bloco">
          <h2 id="t7-titulo" class="titulo" style="font-size: 68px" data-var-text>Não é jogar fora. <em>É fazer a conta.</em></h2>
        </div>'''),
]
cta = f'''      <div id="cta" class="clip" data-start="{S["b8"]}" data-duration="{round(VINHETA - S["b8"], 2)}" data-track-index="2" data-track-kind="graphics">
        <p id="cta-titulo" class="titulo" data-var-text>Salva &#128204; &middot; Direct: <em>CONTA</em></p>
        <p id="cta-contato" class="contato" data-var-text>@pinciaraimoveis</p>
      </div>'''
audios = "\n".join(f'      <audio id="voz-{b}" src="assets/voz/{b}.mp3" data-start="{S[b]}" data-duration="{round(dur[b], 2)}" data-track-index="4"></audio>' for b in BLOCOS)

anim = [
    f'entra("#t2-b", {S["b2"] + 0.3:.2f}); sai("#t2-b", {E("b2") - 0.45:.2f});',
    f'tl.from("#etiqueta", {{ y: 120, opacity: 0, duration: 0.8, ease: "power3.out" }}, {t_500:.2f});',
    f'tl.to("#etiqueta", {{ y: 420, scale: 0.6, opacity: 0, duration: 0.6, ease: "power2.in" }}, {E("b2") - 0.6:.2f}); // desce e "vira" a 1ª barra',
    f'entra("#t3-b", {t_repara:.2f}); sai("#t3-b", {E("b3") - 0.45:.2f});',
    f'entra("#t4-b", {t_comp - 0.3:.2f}); sai("#t4-b", {E("b4") - 0.45:.2f});',
    f'entra("#t5-b", {t_alugar - 0.3:.2f}); sai("#t5-b", {E("b5") - 0.45:.2f});',
    f'entra("#t6-b", {t_compra6 - 0.3:.2f}); sai("#t6-b", {E("b6") - 0.45:.2f});',
    f'entra("#t7-b", {t_segredo - 0.3:.2f}); sai("#t7-b", {E("b7") - 0.45:.2f});',
    f'tl.from(["#cta-titulo", "#cta-contato"], {{ y: 24, opacity: 0, duration: 0.5, stagger: 0.15, ease: "power3.out" }}, {S["b8"] + 0.1:.2f});',
]

# Plano 3D (tempos locais de cada cena = absoluto - início da cena)
c3, c5, c6, c7 = S["b3"], S["b5"], t_parc6 - 0.3, S["b7"]
L = lambda x, ini: round(x - ini, 2)
fio_fim = L(t_compra6 + 1.5, c5)
plano = f'''        // 1–2: prédio já montado, câmera avança devagar até a fachada (a etiqueta R$ 500 mil sobe em HTML)
        {{ cena: "casa", inicio: 0, dur: {c3}, montada: true,
          cam: trilha([[0, [-1.5, 6, 21], [0, 4, 0]], [{c3}, [0, 2.4, 10], [0, 1.8, 0]]]) }},
        // 3–4: as contas, da esquerda para a direita; a parcela se divide em amortização + juros; no fim recua e vê tudo
        {{ cena: "conta", inicio: {c3}, dur: {round(c5 - c3, 2)}, itens: [
            {{ nome: "Aluguel/mês", texto: "R$ 2.200", h: 2.2, x: 0, entra: 0 }},
            {{ nome: "Parcela/mês", texto: "R$ 4.400", x: 2.4, entra: {L(t_parc, c3)}, divide: {L(t_juros, c3) - 0.4},
              partes: [{{ texto: "Amortização R$ 900", h: 0.9, material: "ouro" }}, {{ texto: "Juros R$ 3.500", h: 3.5, material: "grafite" }}] }},
            {{ nome: "ITBI + cartório", texto: "R$ 20 mil", h: 4.2, x: 4.8, material: "marmoreClaro", entra: {L(t_itbi, c3)} }},
            {{ nome: "Entrada parada", texto: "R$ 100 mil", h: 5.6, x: 7.2, material: "marmoreClaro", entra: {L(t_cem, c3)} }},
          ],
          cam: trilha([
            [0, [-1.5, 4.2, 13], [0, 0.9, 0]], [2.5, [0, 3.6, 12], [0, 1, 0]],
            [{L(t_parc, c3) - 0.3}, [0.3, 3.6, 12], [0.3, 1, 0]], [{L(t_parc, c3) + 1.8}, [2.4, 4, 13], [2.4, 1.6, 0]],
            [{L(t_juros, c3) - 0.4}, [2.4, 4, 13], [2.4, 1.6, 0]], [{L(t_juros, c3) + 1.6}, [2.8, 4.2, 11.5], [2.4, 3.2, 0]],
            [{L(t_itbi, c3) - 0.3}, [2.9, 4.2, 11.3], [2.4, 3.2, 0]], [{L(t_itbi, c3) + 1.8}, [4.8, 4, 13], [4.8, 1.7, 0]],
            [{L(t_cem, c3) - 0.3}, [5, 4, 13], [4.8, 1.7, 0]], [{L(t_cem, c3) + 1.8}, [7.2, 4.4, 15], [7.2, 2.2, 0]],
            [{L(t_comp, c3) - 0.5}, [7.3, 4.4, 14.8], [7.2, 2.2, 0]], [{L(t_comp, c3) + 2.5}, [3.6, 6, 25.5], [3.6, 3.6, 0]],
            [{round(c5 - c3, 2)}, [3.9, 5.8, 25], [3.6, 3.6, 0]] ]) }},
        // 5–6a: linha do tempo; para em 3 anos no "alugar", passa devagar pelo 5 (virada), chega a 20 no "compra"
        {{ cena: "linhaDoTempo", inicio: {c5}, dur: {round(c6 - c5, 2)},
          marcos: ["1 ano: alugar", "3 anos: alugar", "5 anos", "10 anos: comprar", "20 anos: comprar"],
          progresso: curva([[0, 0], [{L(t_alugar, c5)}, 0.25], [{round(dur["b5"], 2)}, 0.5], [{fio_fim}, 1]]) }},
        // 6b: o último marco abre na casa por dentro, câmera andando pelo ambiente
        {{ cena: "casa", inicio: {c6}, dur: {round(c7 - c6, 2)}, montada: true,
          cam: trilha([[0, [1.5, 1.4, 1.3], [-2, 1.2, -1.6]], [{round(c7 - c6, 2)}, [-1.1, 1.5, 1.3], [1.6, 1.2, -1.6]]]) }},
        // 7 (e por baixo do CTA): corta para a porta, por fora, e recua até ver o prédio inteiro, fechando o círculo com a abertura
        {{ cena: "casa", inicio: {c7}, dur: {round(VINHETA - c7, 2)}, montada: true,
          cam: trilha([[0, [0, 2.4, 9], [0, 1.8, 0]], [10, [-4.5, 6, 20.5], [0, 4, 0]]]) }},
        // assinatura
        {{ cena: "vinheta", inicio: {VINHETA}, dur: 3 }},'''

pagina = open("molde.html", encoding="utf-8").read()
for k, v in {"TOTAL": str(TOTAL), "TITULOS": "\n\n".join(titulos + [cta]), "LEGENDAS": "\n".join(leg_html),
             "AUDIOS": audios, "ANIM": "\n".join("      " + a for a in anim), "LEGJS": "\n".join(leg_js), "PLANO": plano}.items():
    pagina = pagina.replace("{{" + k + "}}", v)
open("index.html", "w", encoding="utf-8").write(pagina)
print("total", TOTAL, {b: S[b] for b in BLOCOS}, "legendas", len(legendas))
