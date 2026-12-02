# Gera a narração (edge-tts, pt-BR-AntonioNeural, +5%) e um .srt por palavra de cada bloco do roteiro.
# A voz definitiva é a do dono: quando existir, troque os .mp3 e gere os .srt a partir dela.
# Rodar de dentro desta pasta: python gerar_voz.py
import asyncio, edge_tts

VOZ = "pt-BR-AntonioNeural"
FALAS = {
    "b1": "Aluguel é dinheiro jogado fora? Olha… eu escuto isso quase todo dia. E a resposta sincera é: depende.",
    "b2": "Vamos fazer essa conta juntos. Pensa num apartamento de quinhentos mil reais. Pra morar nele de aluguel, você paga mais ou menos dois mil e duzentos por mês.",
    "b3": "Agora, se você comprar… dando vinte por cento de entrada e financiando o resto, a primeira parcela fica em torno de quatro mil e quatrocentos. Só que repara numa coisa: desse valor, uns três mil e quinhentos são só juros. E juro, assim como o aluguel, não volta pro seu bolso.",
    "b4": "E não para por aí. Na hora de comprar, ainda tem ITBI e cartório, coisa de uns vinte mil reais. Sem contar que os cem mil da entrada deixam de render numa aplicação. Então a comparação certa não é aluguel contra parcela, tá? É aluguel contra juros, taxas… e o que o seu dinheiro deixa de ganhar.",
    "b5": "E aí, o que pesa mesmo nessa decisão é o tempo. Se existe chance de você mudar de cidade, de emprego, ou de a família crescer nos próximos anos, alugar costuma sair mais barato. E ainda te deixa livre. Os custos da compra simplesmente não têm tempo de se pagar.",
    "b6": "Agora, se a ideia é ficar muitos anos, se a sua renda é estável, e você consegue dar a entrada sem zerar a reserva… aí sim, a compra começa a fazer sentido. A parcela vai ficando mais leve com o tempo, o imóvel é seu, e você reforma do jeito que quiser.",
    "b7": "Então não, aluguel não é dinheiro jogado fora. Mas comprar também nem sempre é o melhor negócio. O segredo é fazer a conta com o seu prazo e a sua renda, antes de decidir.",
    "b8": "Salva esse vídeo pra fazer essa conta com calma depois. E se quiser ajuda pra comparar o seu caso, me chama no direct com a palavra CONTA.",
}

async def main():
    for nome, texto in FALAS.items():
        com = edge_tts.Communicate(texto, VOZ, rate="+5%", boundary="WordBoundary")
        sub = edge_tts.SubMaker()
        with open(f"assets/voz/{nome}.mp3", "wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    sub.feed(ch)
        with open(f"assets/voz/{nome}.srt", "w", encoding="utf-8") as f:
            f.write(sub.get_srt())

if __name__ == "__main__":
    asyncio.run(main())
