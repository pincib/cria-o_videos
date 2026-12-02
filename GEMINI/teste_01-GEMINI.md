# Planejamento e Roteiro v2 — "Não assina antes de ver isso" (Ponto Comercial em Niterói)

- **Formato:** Formato 3 — Educativo em Three.js (`9:16`, `1080 × 1920`, `30 fps`)
- **Duração estimada:** ~45 a 50 segundos *(com vinheta de assinatura nos últimos 3s)*
- **Tema visual:** Dark Luxo Pinciara (`#050505` + Mármore Carrara Escuro + Grafite `#333333` + Dourado Metálico `#FFBB00` / Âmbar `#D46E00`)
- **Público-alvo:** Empresários buscando alugar loja, sala comercial ou galpão em Niterói
- **Objetivo:** Autoridade consultiva, salvamentos e geração de leads qualificados via Direct
- **Plataformas:** Instagram Reels, YouTube Shorts, TikTok e LinkedIn
- **Marca:** Pinciara Imóveis Exclusivos (`CRECI CJ7119`)

---

## Resumo dos Ajustes Aplicados (v1 → v2)

1. **Abertura com gancho de pergunta + Intro movida para o final:** o vídeo não abre com vinheta; começa imediatamente no frame `0:00` com a maquete arquitetônica em movimento suave e uma **pergunta direta**. A vinheta animada da Pinciara (que funcionava como intro) vai **exclusivamente para o encerramento (últimos 3s)** como assinatura da marca.
2. **Legenda mais baixa e natural:** a legenda desce da zona central-alta (`top: 1105px`) para a faixa inferior segura (`bottom: 400px` / `top ≈ 1400px–1440px` em `1080×1920`), liberando toda a área nobre da maquete 3D e respeitando a *safe zone* de `380px` do Reels/Shorts/TikTok. Passa a entrar em **trechos curtos (2 a 5 palavras)** no ritmo da fala, em vez de blocos longos.
3. **Takes conectados e padrão visual Pinciara:** fim dos cortes secos e trocas desconexas de cenário (`scale -> 0`). Todo o vídeo acontece em **um único palco arquitetônico contínuo** — a maquete de um ponto comercial de alto padrão sobre plinto de Mármore Carrara Escuro — com **movimento de câmera cinematográfico contínuo** (*slow-in / slow-out*) conduzindo o olhar da fachada → interior/viabilidade → projeção arquitetônica de custos ao lado da própria loja → corte em planta para obra/reforma → retorno elegante à fachada completa.
4. **Texto fluido e natural (sem cara de checklist blocado):** removidos os cortes secos de *"Erro 1: / Erro 2: / Erro 3:"*. A narração usa linguagem falada, próxima e consultiva, com **frases de ponte** conectando cada ponto ao anterior.

---

## Direção Visual, Câmera Contínua e Padrão Pinciara

### 1. Universo 3D Único (Zero Takes Desconexos)
Em vez de destruir uma cena 3D e spawnar outra do nada, o palco mantém **a mesma maquete arquitetônica do ponto comercial em Niterói** sobre uma base polida de **Mármore Carrara Escuro** com grid técnico dourado (`#FFBB00`, opacidade sutil):
- **Fio condutor:** a loja comercial é o centro da narrativa do início ao fim.
- **Transições espaciais (sem corte seco):** cada movimento de câmera termina exatamente na direção e velocidade em que o próximo plano se desenvolve (dolly-in → elevação orbital → pan lateral para a bancada de custos acoplada à maquete → merge suave para o corte arquitetônico da planta interna → pull-back final revelando a loja pronta).
- **Acabamento de alto padrão:** iluminação de estúdio em 3 pontos (`Key Light` quente suave, `Fill Light` balanceada, `Rim Light` dourada `#FFBB00` recortando silhuetas), `RoomEnvironment` para reflexo real no ouro escovado, linhas de cota finas (`EdgesGeometry`), sem elementos cartoon ou blocos genéricos flutuando no vazio.

### 2. Especificação das Legendas e HUD
- **Posição vertical da legenda:** `bottom: 400px` (faixa ~74%–79% da altura, sempre acima dos `380px` da interface das plataformas e bem abaixo da maquete 3D central).
- **Estilo:** caixa escura translúcida `rgba(5, 5, 5, 0.78)` com borda sutil dourada, fonte `Calibri` / `Montserrat` SemiBold branca, **2 a 5 palavras por vez** com palavras-chave em `#FFBB00`.
- **Títulos superiores (HUD):** enxutos, dentro da *safe zone* superior (`top: 260px–300px`), entrando e saindo de forma sutil em sincronia com a transição da câmera — sem competir com a maquete nem repetir literalmente a legenda.
- **Marca d'água:** apenas o monograma `"P"` discreto (`opacity: 0.30`) durante o vídeo; logotipo completo (`Logotipo.svg`) reservado **somente para a vinheta final**.

---

## Roteiro & Coreografia Contínua (Plano a Plano)

| Bloco | Tempo est. | Cena 3D e Movimento Contínuo de Câmera | HUD Superior (discreto) | Narração (tom natural e conversacional) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Gancho de Pergunta** | `0–4s` | **Frame 0 já enquadrado:** maquete da loja comercial de esquina em Mármore Escuro e detalhes dourados iluminada por dentro. Câmera faz **dolly-in lento e cinematográfico** em direção à fachada enquanto a porta de vidro/brise se fecha suavemente. | *(sem título pesado — foco total na maquete e na pergunta)* | *"Você assinaria o contrato de um ponto comercial sem ter certeza de que pode abrir as portas ali?"* |
| **2. Ponte de Abertura** | `4–7s` | Câmera continua avançando e **sobe em arco suave** revelando o quarteirão minimalista ao redor da loja com linhas técnicas de cota em `#FFBB00`. | `ANTES DE ALUGAR UM PONTO COMERCIAL` | *"Parece exagero, mas acontece o tempo todo aqui em Niterói — e tem três detalhes que derrubam a conta de muito empresário."* |
| **3. Ponto 1 — Viabilidade e Alvará** | `7–18s` | No mesmo movimento orbital, a cobertura do prédio se eleva sutilmente em corte arquitetônico; um contorno técnico dourado demarca o lote e a fachada, destacando zoneamento e regras do edifício antes de um feixe de varredura dourada validar o imóvel. | `1 · VIABILIDADE E ALVARÁ` | *"O primeiro é justamente esse: fechar o ponto antes de checar se o seu CNAE é permitido naquele endereço. Entre o zoneamento da cidade e até a convenção do prédio, o alvará pode travar — e você fica pagando aluguel de porta fechada. Isso se confere antes da assinatura, nunca depois."* |
| **4. Ponto 2 — Custo Real de Ocupação** | `18–30s` | Sem cortar a cena, a câmera desliza em **pan contínuo para a direita da mesma base de mármore**, onde um gráfico arquitetônico em barras metálicas/grafite emerge diretamente da planta da loja, empilhando **Aluguel + Condomínio + IPTU + Seguro + Reajuste** enquanto a linha de margem se comprime. | `2 · CUSTO REAL DE OCUPAÇÃO` | *"E mesmo com tudo liberado pra abrir, vem a segunda pegadinha: fazer a conta olhando só pro valor do aluguel. No comercial, condomínio, IPTU, seguro incêndio e o reajuste anual mudam completamente o número final. Sem colocar tudo na ponta do lápis, a margem some sem você perceber."* |
| **5. Ponto 3 — Reforma, Carência e Devolução** | `30–42s` | A câmera sobe acima das barras e **desce de volta para dentro da própria maquete da loja**, agora em corte de planta baixa (`cutaway`): paredes internas de reforma sobem suavemente, um trilho dourado marca o tempo de carência na base e 4 pontos de luz destacam o laudo de vistoria. | `3 · REFORMA, CARÊNCIA E SAÍDA` | *"Agora, o que costuma pesar mais no bolso fica pro momento da obra. Começar a reformar sem deixar por escrito quantos dias de carência você tem, quem banca as benfeitorias e o que fica no imóvel quando você sair é pedir dor de cabeça. Tudo isso precisa nascer amarrado na vistoria e no contrato."* |
| **6. Fechamento + CTA** | `42–47s` | A câmera faz um **pull-back elegante** fechando o teto da loja, iluminando toda a fachada em dourado quente (fechando o círculo visual com o frame inicial). | `SALVA 📌 · DIRECT: PONTO` *(sem logo duplicado)* | *"Conferir isso antes sai barato; descobrir depois custa caro. Salva esse vídeo pra sua próxima visita — e se quiser ajuda pra escolher um ponto seguro em Niterói, manda **PONTO** no direct."* |
| **7. Vinheta Final (antiga Intro)** | `47–50s` | **Transição suave da maquete para a vinheta animada da Pinciara** (a intro aprovada, agora no encerramento): fundo `#050505` / Mármore Escuro + logotipo completo `Logotipo.svg` (`CRECI CJ7119`) com brilho metálico dourado. | *(vinheta limpa de marca)* | *(somente fechamento musical elegante)* |

---

## Opções de Gancho de Pergunta (para validação / teste A/B)

1. **Principal (escolhida acima — direta e visual):** *"Você assinaria o contrato de um ponto comercial sem ter certeza de que pode abrir as portas ali?"*
2. **Mais financeira:** *"Já imaginou pagar meses de aluguel comercial em Niterói sem poder abrir as portas?"*
3. **Mais consultiva:** *"Vai alugar loja, sala ou galpão em Niterói? Você sabe quanto esse ponto custa de verdade além do aluguel?"*

---

## Diretrizes de Áudio e Sincronia

- **Áudio primeiro:** gerar/gravar a nova locução em tom conversacional (ritmo natural, sem pausas artificiais entre os blocos; as transições de câmera acontecem **em cima das frases de ponte**).
- **Trilha sonora contínua:** música institucional discreta e elegante (baixo volume sob a voz) do início ao fim, crescendo suavemente nos 3 segundos finais da vinheta, acompanhada de efeitos sonoros arquitetônicos sutis (*whoosh* leve nas transições, *click* fino nos dados).
- **Timestamps palavra por palavra:** gerar `.srt` / `narration_words.json` do novo áudio para alimentar as legendas curtas (2–5 palavras) e sincronizar cada movimento de câmera com a fala exata.

---

## Legenda do Post

### Instagram
> Você assinaria o aluguel de um ponto comercial sem saber se pode abrir as portas ali?
>
> Antes de fechar sua loja, sala ou galpão em Niterói, salva este checklist rápido 📌
>
> **1. Viabilidade e alvará:** seu CNAE é permitido no zoneamento do imóvel e na convenção do condomínio?
> **2. Custo real de ocupação:** some aluguel + condomínio + IPTU + seguro incêndio + índice de reajuste (IPCA/IGP-M).
> **3. Reforma e saída:** carência durante a obra, quem custeia benfeitorias e laudo completo de vistoria de entrada.
>
> Qual desses pontos você já viu dar dor de cabeça? Conta aqui nos comentários 👇
>
> Procurando ponto comercial em Niterói com segurança jurídica e análise de mercado? Manda **"PONTO"** no direct que nossa equipe te ajuda.
>
> *Pinciara Imóveis Exclusivos — CRECI CJ7119*
>
> `#niteroi #imoveiscomerciais #pontocomercial #empreendedorismo #icarai #centroniteroi #negociosniteroi`

### LinkedIn
- Manter o mesmo vídeo vertical (`9:16`) com abertura na pergunta e vinheta Pinciara no encerramento.
- CTA na legenda: *"Está avaliando uma loja, sala ou galpão em Niterói? Comente **PONTO** ou envie uma mensagem para analisarmos as opções com segurança."*
