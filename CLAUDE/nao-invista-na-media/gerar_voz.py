# Narração provisória (edge-tts) + .srt por palavra de cada cena. A voz final é a do dono: troque os .mp3/.srt e rode build.py.
# Rodar nesta pasta: python gerar_voz.py
import asyncio, edge_tts

VOZ = "pt-BR-AntonioNeural"
FALAS = {
    "c1": "Juros de 13% e o país crescendo menos de 1%. Essa é a previsão pra 2027. E mesmo assim, tem endereço que vai disparar. Parece contraditório, né? Mas não é. Fica comigo que eu te mostro por quê, com exemplo de verdade, aqui do lado de casa.",
    "c2": "E aí a reação é natural: segura, espera, deixa pra depois. Olhando pro país, faz sentido. A média vai parecer ruim. Ninguém quer tomar decisão grande com o juro lá em cima. E é verdade: o financiamento fica mais caro e o mercado inteiro anda mais devagar. Só que tem um detalhe que quase ninguém olha.",
    "c3": "Só que ninguém compra imóvel na média. Compra num endereço. A média junta tudo no mesmo saco: o bairro que esvazia e o bairro que enche. O que valoriza o seu imóvel não é a manchete do jornal. É a rua, a quadra, o que tá acontecendo em volta.",
    "c4": "Olha São Paulo. Com os mesmos juros, tem escritório batendo recorde de aluguel… e tem prédio esvaziando, a poucos quilômetros. Mesma cidade. Mesmo ano. Mesmos juros. Resultados opostos. Então quando alguém te fala que o mercado tá ruim, a pergunta certa é: ruim onde?",
    "c5": "Agora traz isso pra Niterói. O Centro tem 41% dos empregos da cidade e só 5% dos moradores. De dia, lotado. À noite, vazio. Mas 35% dos lançamentos residenciais de 2025 foram ali. E a prefeitura quer mais que dobrar o número de moradores. Pensa: mais gente morando… o que vem logo atrás? Comércio, serviço, padaria, academia, restaurante aberto até mais tarde. Rua movimentada também à noite. E quem chega antes desse movimento costuma pagar menos do que quem chega depois.",
    "c6": "2027 não é o ano de esperar. Nem de correr. É o ano de escolher. Esperar a média melhorar pode custar caro. E sair comprando qualquer coisa também. O segredo é estudar o endereço antes: quem vai morar ali, o que vai abrir ali, o que a cidade tá planejando ali. Não invista na média. Invista no endereço.",
    "c7": "Quer saber quais endereços olhar? Manda 2027 no direct do @pinciaraimoveis.",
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

asyncio.run(main())
