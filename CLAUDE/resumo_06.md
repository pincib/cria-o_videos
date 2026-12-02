# Resumo 06: "How I Make ANY Style of Viral 3D Shorts with Antigravity for Free"

## 1. Ficha

- **Título:** How I Make ANY Style of Viral 3D Shorts with Antigravity for Free (Like Zelva Studios, Rick Clips)
- **Canal:** Goretska AI (@aiGoretksa)
- **URL:** https://www.youtube.com/watch?v=JmR5zS42Bt8
- **Duração:** 22:24 (1344 s)
- **Publicado em:** 30/11/2026 (dado de metadados)

**Objetivo do vídeo:** ensinar a replicar, com o Google Antigravity e o Gemini (sem Blender), vários estilos de animação 3D/2D que estão viralizando no YouTube, a partir de vídeos de referência baixados e de um "prompt-guia" (arquivo MD) gerado pela própria IA.

## 2. Resumo do vídeo

O autor propõe um método único para qualquer estilo: (1) juntar 2 a 4 vídeos de referência do estilo que se quer copiar; (2) pedir ao agente do Antigravity que estude as referências (roteiro, câmera, iluminação, direção, cenas) e escreva um guia detalhado em MD com uma pasta de referências; (3) colar esse guia e as referências em uma conversa nova e pedir uma demo curta (8 a 20 s); (4) corrigir por iterações curtas ("faça os personagens se moverem mais", pedir um "agente crítico" para checar objetos que atravessam outros e cenas sem sentido). Ele aplica o método a seis estilos: Rick's Clips (stickman 3D), documentário estilo Vox/Netflix, explainer pixelado 3D (com música e pace), storytelling estilo Roblox com meme, Zack D Films (fotorrealista, com assets gratuitos baixados por HDRI/PBR/GLB), Fern (documentário longo 3D) e Zelva Studio (2D cinematográfico, que usa API paga). Ao final, promete um "documento de IA" com skills, prompts e referências para quem comentar e se inscrever; isso não está no vídeo e não foi verificado.

## 3. Ferramentas citadas

| Nome | Para que serve | Grátis/pago | Link |
|---|---|---|---|
| Google Antigravity | IDE/agente onde o projeto roda e onde se gera a demo | Grátis (segundo o vídeo; pode ter limite de uso no plano gratuito) | https://antigravity.google (na descrição) |
| Gemini (citado como "Gemini 4 Neon" na transcrição) | Modelo usado dentro do Antigravity para estudar referências e gerar vídeo | Grátis no plano gratuito, segundo o autor [nome do modelo provavelmente transcrito de forma errada] | - |
| kie.ai | API que dá acesso a modelos de IA (inclui Seedance 2.5 e modelos de imagem), usada no estilo Zelva | Pago (precisa carregar créditos em billing) | https://kie.ai (na descrição) |
| Seedance 2.5 (citado como "Sea Dance 2.5") | Modelo de vídeo acessado pela API do kie.ai | Pago (via kie.ai) | - |
| Three.js Skills | Skill para montar cenas 3D, câmera e iluminação | Grátis (open source) | https://github.com/CloudAI-X/threejs-skills |
| Watch (claude-video) | Skill que faz o agente "assistir" a um vídeo quadro a quadro | Grátis | https://github.com/bradautomates/claude-video (skill em /skills/watch) |
| REA Video | Skill que faz engenharia reversa de um vídeo plano a plano | Grátis | https://github.com/JuneYaooo/rea-video |
| Shot Director | Skill com linguagem de câmera cinematográfica | Grátis | https://github.com/AustinZ21/cinematic-skills |
| Webapp Testing | Skill para o agente testar seus próprios renders | Grátis | https://github.com/anthropics/skills/tree/main/skills/webapp-testing |
| Reverse Engineer Any Style (REAS) prompt | Prompt/documento para o agente fazer engenharia reversa de um estilo | Grátis (documento do autor) | https://docs.google.com/document/d/13YaxCN6T0HR3kakTQs7rWVeH0UqGOGE3G8th3QZL09k/edit (na descrição) |
| HDRI, texturas PBR e humanos GLB | Assets prontos para a cena (Zack D Films) | Gratuitos segundo o vídeo; sites não nomeados | - |
| ElevenLabs | Áudio/voz (citado só na descrição) | Pago (opcional) | - |
| Blender | Citado como o método tradicional, que o autor evita | Grátis, mas exige GPU | - |
| Claude / Opus | Citados como comparação de custo e de qualidade | Pago | - |

## 4. Passo a passo do método (ordem do vídeo)

**Passo 0. Preparar o projeto (00:00 a 02:05)**
- O quê: abrir o Antigravity e criar um projeto só para essa finalidade.
- Como: uma pasta de projeto separada, para que o agente tenha o contexto dos arquivos de referência.
- Antes de começar, o vídeo sugere instalar 5 skills: Three.js Skills, Watch, REA Video, Shot Director e Webapp Testing (links na tabela acima).

**Passo 1. Coletar referências (cada estilo)**
- O quê: baixar 2 a 3 vídeos (ou "os 5 mais populares", no caso do Zelva) do estilo que se quer copiar. Para o estilo pixelado, o autor usa 3 a 4 referências.
- Como: baixar os vídeos e guardá-los na pasta do projeto ou passar os links, conforme o método.
- Para o caso Fern, o autor escolheu o vídeo mais popular do canal e usou 2 a 3 referências.

**Passo 2. Gerar o guia MD com o agente (Rick's Clips, 02:05 a 05:43)**
- O quê: pedir ao agente do Antigravity para estudar as referências e criar um "prompt guide" detalhado em MD, com uma pasta de referências.
- Como: o vídeo usa a ideia de "reverse engineer any style" com um prompt que descreve o estilo e pede a leitura de roteiro, câmera e direção. Texto falado no vídeo: "a background em 3D, os personagens em stickman 2D, e você deve garantir um estilo one-to-one, bem detalhado, olhando como o roteiro é escrito, como a câmera se move e como o vídeo é dirigido". O agente deve olhar também os frames de referência ("contact sheet") para que cada cena bata com a referência.
- Ao final, o vídeo diz para conferir o guia gerado (no Zelva, a parte da engenharia reversa é descrita como o passo inicial).

**Passo 3. Demo curta (10 a 20 s) (todos os estilos)**
- O quê: em uma conversa nova, colar o MD e a pasta de referências e pedir uma demo curta.
- Como: pedir para "ler o arquivo e a pasta de referências e depois fazer um vídeo de 10 s / 15 s / 8 s / 20 s", conforme o estilo. O autor sempre recomenda demo curta antes do vídeo final.
- Exemplo falado: "make a 10-second video in this style" (Pixel 3D) e "make a 15-second demo" (Roblox).

**Passo 4. Corrigir por iterações (cada estilo)**
- O quê: apontar o que está errado e pedir ajustes específicos.
- Exemplos citados: "make the characters move more" (Roblox); "ensure the lighting looks like the reference given to you" e pedir história com textura, iluminação e câmera "100% similar à referência" (Zack D Films); ajustar mãos e humanos "parados" (Zack D Films).
- Para cenas sem sentido ou objetos atravessando outros, o autor usa um agente crítico ("critique agent") que checa se objetos se atravessam e se a cena faz sentido.
- O autor sempre diz para corrigir por partes e não de uma vez.

**Passo 5. Assets (Zack D Films, 12:49)**
- O quê: pedir ao agente para baixar HDRIs, texturas PBR e modelos humanos GLB (com rig) gratuitos, em vez de criar do zero.
- Como: o agente baixou os arquivos e deixou os links no chat; o autor diz que isso poupa o uso de GPU.

**Passo 6. Estilo Zelva (19:12), o mais complexo**
- O quê: baixar os 5 vídeos mais populares do estilo; criar conta no kie.ai, carregar créditos em billing e criar uma API key em "API keys".
- Como: colar a chave no Antigravity e pedir algo como "read this carefully, recreate it one to one and make sure it matches" (texto falado no vídeo). O agente usa o Seedance 2.5 e modelos de imagem via API, combinados com 3D.
- Depois: corrigir personagens de fundo que não ficaram consistentes ou que não entraram no estilo, com um pedido textual.
- [inferido] A combinação de modelo de vídeo e imagens e o fluxo exato de chamadas à API não foram detalhados no vídeo.

**Frame de referência (20:10, kie.ai):** a página mostra "Explore AI API", "Transparent Pricing" e "$0 monthly fee", o que confirma que o serviço é de API paga por crédito.

## 5. Dicas e regras (com o porquê dado no vídeo)

- **Tudo depende do prompt.** Porque o resultado segue a qualidade do guia MD; o autor insiste em pedir que o agente olhe as referências durante a geração.
- **Sempre começar com demo curta (8 a 20 s).** Porque erros aparecem cedo e é mais barato corrigir antes do vídeo final.
- **Usar um agente crítico.** Porque ele aponta o que está errado (objetos atravessando, cenas sem sentido) e corrige.
- **Corrigir de forma específica e curta.** Porque pedidos pontuais, como "make the characters move more", foram ajustados "perfeitamente" segundo o autor.
- **Usar 2 a 4 referências do mesmo estilo.** Porque o guia é gerado a partir delas e precisa de exemplos suficientes para repetir o estilo.
- **Usar assets gratuitos (HDRI, PBR, GLB) em vez de modelar do zero.** Porque economiza tempo e não exige GPU, segundo o autor.
- **Escolher um estilo por vez no plano gratuito.** Porque, segundo o autor, o limite de uso pode acabar; ele afirma também que, no plano pago, há bastante geração.
- **Pedir ao agente sugestões para deixar mais rápido.** Porque, segundo o autor, o agente sugere formas de acelerar o processo.

## 6. Erros a evitar (citados no vídeo)

- Gerar o vídeo final sem antes fazer demo curta.
- Pedir o estilo sem enviar as referências para o agente ver durante a geração (o autor diz que o agente então não acerta o estilo "one-to-one").
- Não corrigir: personagens que não aparecem, mãos paradas ou fora do estilo, personagens de fundo que não se encaixam.
- Não usar o agente crítico, e então ficar com objetos que atravessam uns aos outros.
- Tentar fazer tudo de uma vez no plano gratuito (o autor diz que o limite de uso pode acabar).
- Recriar o estilo com Blender, que exige GPU e é caro (segundo o autor).

## 7. Como aplicar aos vídeos de imobiliária

1. **Cardápio do imóvel 9:16:** pegar 2 a 3 referências de cardápios/listas animadas que o público já compartilha; gerar o MD com o agente e pedir demo de 10 s em 9:16 com os dados do imóvel (preço, metragem, quartos) fornecidos em texto, para revisar antes de finalizar.
2. **Dono apresentando o imóvel:** como o método é para cenas animadas, para o dono em vídeo real usar o fluxo de avatar ou de captura real; o estilo deste vídeo serve para cenários, não para a pessoa real. [inferido]
3. **Vídeo educativo animado (ex.: dicas de financiamento):** usar o estilo "explainer pixelado" (referências com música e pace), pedindo ao agente que a música e os cortes batam com cada explicação (o vídeo cita isso como ponto central do estilo).
4. **Usar as skills REA Video e Shot Director** para estudar a linguagem de câmera de vídeos de imóveis que você admira, antes de gerar.
5. **Manter um arquivo de regras** (cores da marca, tipografia, duração, formato 9:16) no projeto, para o agente seguir em todas as demos. [inferido]
6. **Para qualquer afirmação com preço ou imóvel real,** conferir os dados fora do vídeo gerado; as animações não devem apresentar valores ou áreas que não foram fornecidos.

## 8. Afirmações duvidosas ou exageradas (sem julgar demais)

- **"Grátis" versus pago:** o título e o texto falam em "for free", mas o estilo Zelva depende de API paga (kie.ai, com créditos) e o ElevenLabs aparece como pago. O próprio autor diz que no plano gratuito o uso "pode acabar".
- **"Nunca ficou sem créditos" e "10 vezes mais rápido que o Claude":** são experiências pessoais, sem medição apresentada.
- **"O YouTube não consegue desmonetizar este estilo porque é único":** afirmação sem fonte; a política de monetização depende de outros critérios.
- **"Ninguém mais conseguiu replicar este estilo, só eu":** o próprio vídeo mostra que outros canais e tutoriais tentam o mesmo; é uma promoção do conteúdo.
- **Resultados apresentados como "one-to-one":** o autor reconhece que "nem sempre é perfeito" e que há erros a corrigir; o vídeo não mostra comparação lado a lado com a referência.
- **Uso de vídeos de terceiros como referência:** o método é baixar vídeos de outros canais para copiar o estilo. Vale checar os termos de uso das plataformas e os direitos de imagem e de marca antes de publicar algo parecido, sobretudo em uso comercial (um imóvel, por exemplo).
- **Oferta de "documento de IA" em troca de like, inscrição e comentário:** é uma isca de engajamento; o conteúdo não foi verificado e não está neste material.

---

**Nota sobre a transcrição:** é automática e tem erros de nome ("Gemini 4 Neon", "Sea Dance 2.5", "k-e.ai", "Opus 5.5"). Os nomes corretos de ferramentas foram cruzados com a descrição do vídeo quando possível. Frames extraídos e vistos: t_1210.jpg (kie.ai) e t_1322.jpg (Antigravity, demo de 15 s com guia gerado). Não há frame do prompt exato do guia MD; os textos de prompt acima são os falados no vídeo.
