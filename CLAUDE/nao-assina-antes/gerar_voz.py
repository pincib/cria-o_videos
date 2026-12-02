# Gera a narração (voz neural da Microsoft via edge-tts) e um .srt POR PALAVRA de cada bloco (roteiro v3).
# A voz definitiva é a do dono: quando ela existir, troque os .mp3 e gere o .srt por palavra a partir dela.
# Rodar de dentro desta pasta: python gerar_voz.py   (troque VOZ para pt-BR-FranciscaNeural se quiser voz feminina)
import asyncio, edge_tts

VOZ = "pt-BR-AntonioNeural"
FALAS = {
    "gancho": "Você assinaria o aluguel de uma loja sem saber se pode abrir ela ali? Muita gente assina. E esse nem é o erro mais caro. Vou te mostrar os três que mais dão prejuízo.",
    "erro1": "O primeiro é justamente esse: fechar o contrato sem checar se a sua atividade é permitida no endereço. Uma loja de roupa pode abrir sem problema onde um restaurante ou uma clínica não podem. Antes de assinar, pede a consulta de viabilidade na Prefeitura. Se o alvará não sair, você fica com o aluguel pra pagar e a porta fechada.",
    "erro2": "E mesmo com o alvará liberado, tem a conta. O segundo erro é olhar só o valor do aluguel. No comercial, condomínio, IPTU e seguro geralmente ficam com você. Aqueles 5 mil viram uns 7 fácil, e isso antes de luz e água. Pede os últimos boletos de condomínio e o carnê do IPTU antes de fechar.",
    "erro3": "Agora, o que mais pesa é o terceiro: começar a reforma sem combinar no contrato quem paga e o que fica no imóvel quando você sair. Muito contrato comercial traz uma cláusula em que você abre mão de receber pelas melhorias. Sem ler isso antes, você investe em piso, fachada e instalação, e na saída fica tudo pro dono.",
    "conclusao": "Nem todo ponto tem esses problemas. Mas, pra revisar: viabilidade antes de assinar, custo real e não só o aluguel, e reforma no contrato. Conferir antes sai barato. Descobrir depois sai caro.",
    "cta": "Salva esse vídeo e manda pra quem tá procurando ponto. E se quiser ajuda pra escolher o seu, me chama no direct com a palavra PONTO.",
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
