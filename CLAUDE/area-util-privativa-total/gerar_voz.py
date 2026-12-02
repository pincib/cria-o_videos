# Gera a narração (edge-tts), o .srt por palavra de cada bloco e assets/legendas.js (blocos + pedaços de 2-4 palavras).
# Rodar de dentro desta pasta: python gerar_voz.py
import asyncio, json, re, edge_tts

VOZ = "pt-BR-AntonioNeural"
FALAS = {  # texto exato do roteiro teste_03
    "gancho": "Esse apartamento tem 100 metros quadrados. Tem mesmo?",
    "problema": "O mesmo imóvel pode aparecer com três metragens diferentes. E não é mentira — é que existem três tipos de área. Se você não sabe qual está lendo, compara errado.",
    "util": "Área útil é o chão que você pisa. Do lado de dentro, sem contar paredes. É o espaço que você consegue varrer, colocar móvel, viver. É a menor das três — e a mais honesta pra saber se o seu sofá cabe.",
    "privativa": "Área privativa é tudo que é só seu: o piso mais as paredes, a varanda, e em muitos casos a vaga e o depósito. É a área que aparece na matrícula e a mais usada pra calcular preço por metro quadrado.",
    "total": "E a área total soma a privativa com a sua fração das áreas comuns: hall, corredor, piscina, academia. Você paga por elas, mas não mora nelas. Por isso ela é sempre o número maior do anúncio.",
    "pratica": "Então, quando for comparar dois imóveis, compare área com área igual. Às vezes o que parece menor no anúncio é o maior por dentro. Pergunte sempre: essa metragem é útil, privativa ou total?",
    "cta": "Na dúvida, chama a gente. Pinciara Imóveis Exclusivos. @pinciaraimoveis",
}
DESTAQUE = {"útil", "privativa", "total", "privativa:", "total?", "útil,", "100", "comuns:", "igual."}
FOLGA = 0.35  # respiro entre blocos

def tempo(s):
    h, m, r = s.split(":"); seg, ms = r.split(",")
    return int(h) * 3600 + int(m) * 60 + int(seg) + int(ms) / 1000

async def main():
    blocos, legs, t = [], [], 0.0
    for nome, texto in FALAS.items():
        com = edge_tts.Communicate(texto, VOZ, rate="+5%", boundary="WordBoundary")
        sub = edge_tts.SubMaker()
        with open(f"assets/voz/{nome}.mp3", "wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio": f.write(ch["data"])
                elif ch["type"] == "WordBoundary": sub.feed(ch)
        srt = sub.get_srt()
        open(f"assets/voz/{nome}.srt", "w", encoding="utf-8").write(srt)
        # palavras com tempo; pontuação/símbolos do texto original vêm por ordem
        pal = [(tempo(a), tempo(b), w) for a, b, w in re.findall(r"(\S+) --> (\S+)\s*\n(.+)", srt)]
        orig = [w for w in texto.split() if re.search(r"\w", w)]
        pal = [(a, b, orig[i] if i < len(orig) else w) for i, (a, b, w) in enumerate(pal)]
        pedaco = []
        dur = pal[-1][1] + 0.25  # fim da última palavra + cauda
        for i, p in enumerate(pal):
            pedaco.append(p)
            fim_frase = p[2][-1] in ".?:,!"
            if len(pedaco) >= 4 or (fim_frase and len(pedaco) >= 2) or i == len(pal) - 1:
                txt = " ".join(f"<em>{w}</em>" if w.lower() in DESTAQUE else w for _, _, w in pedaco)
                legs.append([round(t + pedaco[0][0], 2), round(t + pedaco[-1][1], 2), txt])
                pedaco = []
        dur = pal[-1][1] + 0.25  # fim da última palavra + cauda
        blocos.append({"nome": nome, "inicio": round(t, 2), "dur": round(dur, 2)})
        t += dur + FOLGA
    for a, b in zip(legs, legs[1:]):  # legenda fica até a próxima, se a pausa for curta
        if b[0] - a[1] < 0.6: a[1] = b[0]
    js = "// Gerado por gerar_voz.py. Não editar à mão.\nwindow.BLOCOS = " + json.dumps(blocos, ensure_ascii=False) + ";\nwindow.LEGENDAS = " + json.dumps(legs, ensure_ascii=False) + ";\n"
    open("assets/legendas.js", "w", encoding="utf-8").write(js)
    print(json.dumps(blocos, indent=1), len(legs), "legendas")

asyncio.run(main())
