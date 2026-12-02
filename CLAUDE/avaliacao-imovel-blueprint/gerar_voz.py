# Narração provisória (edge-tts) + .srt por palavra de cada cena. A voz definitiva é a do dono.
# Rodar de dentro desta pasta: python gerar_voz.py
import asyncio, edge_tts

VOZ = "pt-BR-AntonioNeural"
FALAS = {
    "c1": "Você sabe quanto vale o seu imóvel de verdade? Não o que você acha… o que o mercado paga?",
    "c2": "Avaliar um imóvel não é chute nem sentimento. É quase como ler uma planta: cada detalhe tem medida, e cada medida pesa no preço.",
    "c3": "E a primeira coisa que entra na conta nem está dentro dele: é onde ele está. Rua, bairro, o que tem a poucos minutos… localização é o que mais move o valor.",
    "c4": "Aí vem o método mais usado: o comparativo. A gente olha imóveis parecidos, na mesma região, que foram vendidos de verdade — não só anunciados. O valor do metro quadrado deles vira a base do seu.",
    "c5": "Depois, a avaliação desce pro detalhe: andar, posição do sol, vagas, área de lazer, idade do prédio, se precisa de reforma… Cada item soma ou tira um pouco do valor.",
    "c6": "E tem um ponto que muita gente esquece: documentação em dia. Imóvel com pendência vale menos e demora mais pra vender.",
    "c7": "No fim, tudo isso vira um número com base técnica — o preço certo pra vender rápido, sem deixar dinheiro na mesa.",
    "c8": "Quer saber quanto vale o seu? Chama a gente no arroba pinciara imóveis.",
}

async def main():
    for nome, texto in FALAS.items():
        com = edge_tts.Communicate(texto, VOZ, rate="-5%", boundary="WordBoundary")
        sub = edge_tts.SubMaker()
        with open(f"assets/voz/{nome}.mp3", "wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    sub.feed(ch)
        with open(f"assets/voz/{nome}.srt", "w", encoding="utf-8") as f:
            f.write(sub.get_srt())

asyncio.run(main())
