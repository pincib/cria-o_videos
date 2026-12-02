# Roteiro — "Como funciona a avaliação de um imóvel" (Estética Blueprint / Planta Baixa)

- **Formato:** Formato 3 — Educativo em **Motion Gráfico de Planta Baixa / Blueprint Arquitetônico** (`9:16`, `1080 × 1920`, `30 fps` + adaptação `16:9` / `1:1` para LinkedIn)
- **Duração estimada:** **~108 segundos** *(~331 palavras em ritmo conversacional de ~105 s + 3 s de vinheta final)*
- **Tema visual:** **Modo Dark Luxo — Blueprint Arquitetônico Noir & Ouro** (`#050505` + traçado vetorial técnico em `#F5F5F5` + cotas, escaneamentos e destaques em Dourado `#FFBB00` → `#D46E00` — sem usar azul, preservando 100% da identidade Pinciara)
- **Público-alvo:** Proprietários que querem vender sem perder dinheiro, compradores que querem saber se um imóvel está caro ou barato, e investidores imobiliários
- **Objetivo:** Autoridade técnica e consultiva, salvamentos, compartilhamentos e geração de leads qualificados para avaliação e venda
- **Plataformas:** Instagram Reels, YouTube Shorts, TikTok e LinkedIn
- **Marca:** Pinciara Imóveis Exclusivos (`CRECI CJ7119`)

---

## Direção de Arte — Blueprint Arquitetônico Noir & Ouro (Motion Gráfico 2D/2.5D)

### 1. Conceito Visual: Prancheta CAD de Alto Padrão
Em vez do blueprint azul tradicional (que quebraria a paleta da marca), o vídeo inteiro acontece sobre uma **prancha técnica arquitetônica escura** — como nanquim branco e folha de ouro desenhados sobre papel preto fosco (`#050505`), combinando precisão de engenharia com sofisticação editorial:

- **Paleta Pinciara aplicada ao Blueprint:**
  - **Prancha / Fundo:** Preto Institucional `#050505` com textura sutil de papel técnico fosco / mármore escuro + malha milimetrada fina em **Cinza Grafite `#333333`** (`opacity: 0.28`, subdivisões de 10 px e 50 px).
  - **Traçado da Planta Baixa:** Linhas vetoriais nítidas em **Branco Técnico `#F5F5F5`** (`1.5 px` paredes externas, `0.8 px` divisórias, `0.5 px` arcos de abertura de porta e mobiliário em wireframe).
  - **Camada de Análise & Avaliação:** **Dourado Principal `#FFBB00`** e degradê **Dourado → Âmbar (`#FFBB00` → `#D46E00`)** para cotas dimensionais, feixe de varredura (*scan*), linhas de triangulação comparativa, tags de ajuste técnico e a faixa final de valor.
  - **Elementos fora da curva / descartados:** Grafite translúcido `#333333` com hachura diagonal técnica (estilo corte arquitetônico) e linha tracejada, sem recorrer a vermelho berrante ou cores fora da marca.
- **Assinaturas gráficas de Blueprint que dão vida à cena:**
  - **Desenho progressivo (`stroke-dashoffset`):** paredes, portas com arco de 90° e cotas se desenham em tempo real com *ease-in-out* suave.
  - **Feixe de varredura CAD (*scanline* dourada):** uma linha fina luminosa em `#FFBB00` percorre a planta lendo área privativa, incidência solar e padrão de acabamento.
  - **Carimbo Técnico (*Title Block*):** no rodapé da própria planta (dentro da área nobre), um quadro técnico minimalista atualiza dinamicamente o status da análise (`ESCALA 1:100`, `NBR 14653`, `FAIXA TÉCNICA`).
  - **Mira / Crosshair de precisão:** um cursor técnico sutil com coordenadas `(X, Y)` acompanha a câmera quando ela desliza da planta para o mapa do quarteirão.

### 2. Movimento e Linguagem de Câmera (Um Único Palco Contínuo)
- **Zero cortes secos:** tudo acontece no mesmo plano infinito de prancha CAD. A câmera apenas faz **zoom in** (para detalhar cômodos, paredes e reforma), **zoom out** (revelando o quarteirão com os imóveis comparáveis ao redor da planta principal), **pan suave** (para a escala de preço e liquidez) e **retorno ao centro** com leve inclinação 2.5D no fechamento.
- **Ritmo:** cinematográfico e preciso (*cubic ease-in-out* de 20–30 frames), sem *bounce* exagerado ou efeitos infantis.
- **Execução técnica recomendada:** SVG vetorial animado + CSS/GSAP ou Canvas 2D em **HyperFrames** ou **Remotion** (nitidez subpixel perfeita em `1080 × 1920`).

### 3. Legendas, HUD e Safe Zones (`9:16` — `1080 × 1920`)
- **Safe Zones obrigatórias:** topo `220 px`, base `380 px`, direita `140 px`, esquerda `60 px`. Área nobre da planta blueprint entre `y = 300 px` e `y = 1340 px`.
- **Legendas:** posicionadas em `bottom: 400px` (`y ≈ 1400px–1440px`), em **trechos curtos de 2 a 5 palavras** no ritmo da fala, dentro de caixa escura translúcida `rgba(5, 5, 5, 0.82)` com filete superior dourado sutil (`1px solid rgba(255, 187, 0, 0.25)`), fonte `Montserrat` / `Calibri` SemiBold branca com palavras-chave em **Dourado `#FFBB00`**.
- **HUD superior:** discreto (`top: 245px`), estilo código de prancha técnica (`PRANCHA 01 · AVALIAÇÃO`), em `Montserrat` tracking aberto, nunca repetindo a legenda.
- **Marca d'água e vinheta:** apenas o monograma `"P"` discreto (`opacity: 0.30`) durante o vídeo; logotipo completo (`Logotipo.svg` + `CRECI CJ7119`) **exclusivamente na vinheta final de 3 s** sobre `#050505`.

---

## Roteiro & Coreografia Blueprint (Plano a Plano)

**Fio condutor visual:** Uma única planta baixa central de **90 m² privativos** *(exemplo ilustrativo)* que nasce na prancha CAD, é comparada por triangulação a 3 imóveis do mesmo quarteirão, recebe ajustes técnicos de homogeneização e revela sua faixa real de mercado (**R$ 860 mil a R$ 910 mil**).

| Bloco | Tempo est. | Cena Blueprint & Movimento Contínuo | HUD Superior *(discreto)* | Narração *(tom consultivo natural)* |
| :--- | :--- | :--- | :--- | :--- |
| **1. Gancho de Pergunta** | `0:00–0:06` | **Frame 0 já vivo:** sobre a prancha preta milimetrada, a planta baixa central (`90 m²`) já está desenhada em branco técnico. Ao lado dela, um card estilo anúncio de portal flutua preso por uma linha tracejada com o valor **`R$ 1.150.000`** *(exemplo ilustrativo)* e um ponto de interrogação dourado pulsante sobre a planta. | *(sem HUD — foco total na planta + etiqueta de preço do vizinho)* | *"Você já tentou descobrir quanto vale o seu imóvel... olhando o preço que o vizinho colocou no anúncio?"* |
| **2. A Armadilha do Preço Pedido** | `0:06–0:21` | A câmera dá um leve *pan* lateral enquanto o card do anúncio se desdobra em **duas cotas paralelas** em estilo régua arquitetônica:<br>• Linha superior tracejada (`PREÇO DE OFERTA`): barra longa em Grafite `#333333` (`R$ 1.150 mil`).<br>• Linha inferior sólida (`VALOR FECHADO`): barra dourada `#FFBB00` mais curta (`R$ 890 mil`), com a diferença hachurada entre elas marcada como **`GAP DE OFERTA`** *(exemplo ilustrativo)*. | `OFERTA × VALOR REAL` · nota: *exemplo ilustrativo* | *"Parece o caminho mais lógico, mas quase sempre leva a um erro caro. É que o valor publicado num portal é o preço de oferta — aquilo que o dono gostaria de receber. Não é, necessariamente, o valor pelo qual os imóveis estão sendo fechados de verdade."* |
| **3. O Que É Avaliação Técnica** | `0:21–0:36` | A régua se recolhe e a câmera centraliza na planta principal. Uma hachura rápida de "custo de reforma" se apaga em fade, dando lugar a um **carimbo técnico dourado** desenhado linha por linha no canto da prancha: **`ABNT NBR 14653`** + régua de calibração nivelando o plano. | `BASE TÉCNICA · NBR 14653` | *"Uma avaliação profissional não nasce de achismo, nem de quanto você gastou na reforma. No Brasil, ela segue normas técnicas, como a NBR catorze seiscentos e cinquenta e três, e parte de um princípio simples: comparar imóveis realmente parecidos, na mesma régua."* |
| **4. Método Comparativo & Homogeneização** | `0:36–0:55` | **4a (~9 s):** *zoom out* fluido na prancha! A planta central vira um bloco dentro de um **mapa blueprint de quarteirão** com ruas ortogonais finas. Um radar circular dourado se expande e conecta **3 imóveis comparáveis** (`A`, `B`, `C`) por linhas de triangulação.<br>**4b (~10 s):** a câmera volta em *zoom in* para a planta central. Um **feixe dourado de varredura** cruza a planta acendendo callouts técnicos com linhas de chamada (*leader lines*): `90 m² PRIV.`, arco solar `SOL MANHÃ`, ícone `ANDAR / VISTA`, `2 VAGAS` e `PADRÃO REFORMA`, ajustando cada fator em sliders minimalistas. | `MÉTODO COMPARATIVO · HOMOGENEIZAÇÃO` | *"Funciona assim. Primeiro, o avaliador levanta imóveis semelhantes na mesma microrregião — e aqui, duas ruas de distância já mudam tudo. Depois, aplica o que a gente chama de homogeneização: ajusta cada diferença técnica entre eles. Metragem privativa real, posição do sol, andar, vista, vagas de garagem e o estado de conservação da planta."* |
| **5. Documentação e Liquidez** | `0:55–1:12` | Sem corte, a planta ganha uma camada translúcida em estilo **raio-X técnico** sobreposta ao desenho: entra um selo vetorial de **`MATRÍCULA OK · FINANCIÁVEL`** (check dourado) ao lado de um mostrador semicircular de **`LIQUIDEZ`**. Num instante sutil, quando um ícone de pendência documental pisca no canto, o ponteiro de liquidez recua visivelmente — e volta ao ponto ideal quando o registro está regular. | `DOCUMENTAÇÃO & LIQUIDEZ` | *"E não para na estrutura física. O mercado também olha pra documentação — se a matrícula está redonda e aceita financiamento — e pro momento de liquidez daquela faixa de preço. Um imóvel muito bem reformado, mas com problema de registro, perde compradores na hora e o valor sente esse peso."* |
| **6. Faixa de Valor × Imóvel Encalhado** | `1:12–1:30` | A prancha desliza suavemente para uma **escala horizontal de blueprint** logo abaixo da planta:<br>• Um colchete dourado luminoso (`cota de tolerância`) delimita a **`FAIXA DE MERCADO: R$ 860k — R$ 910k`** *(exemplo ilustrativo)*.<br>• Bem à direita, o pino do "preço teste" (`R$ 1.150k`) acende um contador de tempo parado (`30 → 120 → 240 DIAS`), perde brilho ficando em grafite hachurado e uma seta curva tracejada mostra o preço caindo **abaixo** da faixa inicial (`R$ 820k`). | `FAIXA TÉCNICA DE VALOR` · nota: *exemplo ilustrativo* | *"No fim, uma boa avaliação não entrega um número mágico cravado na pedra. Ela aponta uma faixa realista de mercado. Porque colocar um preço muito acima, só pra testar, costuma ter o efeito contrário: o imóvel fica meses parado, perde atratividade... e muitas vezes acaba vendendo por menos do que valia no começo."* |
| **7. Conclusão Sincera** | `1:30–1:40` | A escala se encaixa no rodapé da planta principal, que ganha uma leve inclinação 2.5D limpa (extrusão sutil em wireframe dourado) com um selo central de equilíbrio entre **`PREÇO`** e **`PRAZO`** perfeitamente alinhados no eixo. | `DADO REAL · MELHOR DECISÃO` | *"Avaliar bem não é jogar o preço pra baixo pra vender rápido, nem inflar pra agradar. É usar dado real pra você vender no melhor valor, no tempo certo."* |
| **8. Fechamento + CTA** | `1:40–1:46` | Todas as linhas da planta se recolhem com precisão geométrica formando um quadro técnico minimalista no centro da prancha, exibindo a chamada de ação limpa (sem repetir o logotipo da marca). | `SALVA 📌 · DIRECT: VALOR` *(sem logo)* | *"Salva esse vídeo pra consultar antes de anunciar ou fazer uma proposta. E se quiser avaliar um imóvel com critério, manda **VALOR** no direct."* |
| **9. Vinheta Final (Encerramento)** | `1:46–1:49` | O quadro técnico se fecha num traço horizontal dourado que acende o logotipo completo da Pinciara (`Logotipo.svg` + `CRECI CJ7119`) sobre `#050505` com reflexo metálico suave passando pelo `#FFBB00`. | *(vinheta limpa de marca)* | *(somente fechamento musical elegante + som sutil de trava mecânica/compasso)* |

---

## Texto Corrido para Dublagem (Pronto para Gravação ou TTS)

> Você já tentou descobrir quanto vale o seu imóvel... olhando o preço que o vizinho colocou no anúncio?
>
> Parece o caminho mais lógico, mas quase sempre leva a um erro caro. É que o valor publicado num portal é o preço de oferta — aquilo que o dono gostaria de receber. Não é, necessariamente, o valor pelo qual os imóveis estão sendo fechados de verdade.
>
> Uma avaliação profissional não nasce de achismo, nem de quanto você gastou na reforma. No Brasil, ela segue normas técnicas, como a NBR catorze seiscentos e cinquenta e três, e parte de um princípio simples: comparar imóveis realmente parecidos, na mesma régua.
>
> Funciona assim. Primeiro, o avaliador levanta imóveis semelhantes na mesma microrregião — e aqui, duas ruas de distância já mudam tudo. Depois, aplica o que a gente chama de homogeneização: ajusta cada diferença técnica entre eles. Metragem privativa real, posição do sol, andar, vista, vagas de garagem e o estado de conservação da planta.
>
> E não para na estrutura física. O mercado também olha pra documentação — se a matrícula está redonda e aceita financiamento — e pro momento de liquidez daquela faixa de preço. Um imóvel muito bem reformado, mas com problema de registro, perde compradores na hora e o valor sente esse peso.
>
> No fim, uma boa avaliação não entrega um número mágico cravado na pedra. Ela aponta uma faixa realista de mercado. Porque colocar um preço muito acima, só pra testar, costuma ter o efeito contrário: o imóvel fica meses parado, perde atratividade... e muitas vezes acaba vendendo por menos do que valia no começo.
>
> Avaliar bem não é jogar o preço pra baixo pra vender rápido, nem inflar pra agradar. É usar dado real pra você vender no melhor valor, no tempo certo.
>
> Salva esse vídeo pra consultar antes de anunciar ou fazer uma proposta. E se quiser avaliar um imóvel com critério, manda VALOR no direct.

### Notas de Direção de Voz, Trilha e Sound Design (Blueprint)
- **Tom de voz:** consultivo, seguro, calmo e transparente — sem tom de vendedor apressado nem "economês" acadêmico.
- **Ritmo:** ~3,1 a 3,2 palavras por segundo, respeitando as pausas indicadas por `...` e `—`.
- **Sound Design arquitetônico/técnico (em volume discreto sob a voz):**
  - *Drafting pen / fine line sweep* sutil quando as paredes e cotas da planta se desenham;
  - *Soft digital sonar / ping* discreto quando o radar conecta os 3 imóveis comparáveis no quarteirão;
  - *Mechanical precision tick* (estilo paquímetro/escalímetro) quando os sliders de homogeneização ajustam cada fator e quando o contador de dias parados avança;
  - *Warm tonal chime* suave no fechamento da faixa de valor e na vinheta final.
- **Trilha:** instrumental eletrônico minimalista / *ambient* arquitetônico (pulso sutil, piano ou synth quente contido) mantendo foco 100% na clareza da fala, crescendo levemente nos 3 s finais.

---

## Palavras-Chave para Destaque em Dourado nas Legendas
`preço que o vizinho`, `erro caro`, `preço de oferta`, `fechados de verdade`, `normas técnicas`, `mesma régua`, `microrregião`, `homogeneização`, `metragem privativa`, `documentação`, `liquidez`, `faixa realista`, `meses parado`, `dado real`, `VALOR`.

---

## Opções de Gancho (Teste A/B)

1. **Principal (no roteiro acima — identificação imediata):** *"Você já tentou descobrir quanto vale o seu imóvel... olhando o preço que o vizinho colocou no anúncio?"*
2. **Mais provocativa / foco em perda financeira:** *"Colocar o preço do seu imóvel um pouco acima 'só pra testar' pode fazer você vender por menos do que ele realmente vale."*
3. **Foco em reforma × valor de mercado:** *"Gastar cem mil na reforma não faz o seu imóvel valer cem mil a mais. Olha como funciona uma avaliação de verdade."*

---

## Título e Legendas de Publicação

- **Título YouTube Shorts** *(47 caracteres, sem hashtags)*: `Como funciona a avaliação real de um imóvel`

### Instagram / Reels
> Olhar o anúncio do vizinho no portal parece o jeito mais fácil de descobrir quanto vale um imóvel — mas quase sempre distorce a conta.
>
> Salva esse resumo de como funciona uma avaliação técnica de verdade 📌
>
> **1. Preço de oferta ≠ valor de venda:**
> Portal mostra o que o proprietário *pede*, não necessariamente o valor pelo qual os negócios estão sendo fechados.
>
> **2. Método Comparativo & Homogeneização (ABNT NBR 14653):**
> O avaliador compara imóveis semelhantes na mesma microrregião e ajusta tecnicamente cada diferença: metragem privativa real, insolação, andar, vista, vagas e conservação.
>
> **3. Documentação e liquidez:**
> Matrícula regular e apta a financiamento ampliam a base de compradores — e isso impacta diretamente o valor alcançável.
>
> **4. Faixa realista × imóvel "queimado":**
> Testar um preço muito acima do mercado costuma deixar o imóvel meses parado, derrubando a percepção de valor e levando a descontos maiores lá na frente.
>
> Você já viu um imóvel ficar meses anunciado e depois baixar bem o preço? Conta aqui 👇
>
> Quer avaliar um imóvel com critério antes de anunciar ou fazer proposta? Manda **"VALOR"** no direct.
>
> *Pinciara Imóveis Exclusivos — CRECI CJ7119*

### LinkedIn
- Publicar o vídeo (em `9:16` ou adaptação `1:1` / `16:9`) com legenda analítica curta e CTA: *"No mercado imobiliário, confundir preço de oferta em portais com valor real de transação é uma das principais causas de liquidez travada. Uma avaliação técnica baseada na ABNT NBR 14653 cruza comparáveis homogeneizados, regularidade documental e velocidade de absorção da microrregião. Comente **VALOR** ou envie mensagem para conversar com a nossa equipe."*

---

## Conferência Técnica & Compliance (ABNT NBR 14653 / COFECI-CRECI / CONAR)
- **ABNT NBR 14653 (especialmente Parte 2 — Imóveis Urbanos):** norma brasileira de referência para avaliação de bens, tendo o *Método Comparativo Direto de Dados de Mercado* (com tratamento por fatores / homogeneização ou inferência estatística) como método preferencial sempre que houver amostra suficiente.
- **Competência legal (Nota para atendimento/direct):**
  - Corretores de imóveis inscritos no **CNAI** (Cadastro Nacional de Avaliadores Imobiliários — Resolução COFECI nº 1.066/2007) emitem o **PTAM** (*Parecer Técnico de Avaliação Mercadológica*).
  - Engenheiros e arquitetos (CREA/CAU) emitem **Laudo de Avaliação** com ART/RRT.
  - O roteiro usa o termo abrangente *"avaliação profissional"* e *"avaliador"*, estando 100% correto e em conformidade sem gerar conflito de atribuição.
- **Exemplo numérico na tela:** `90 m² privativos`, oferta `R$ 1.150 mil` (encalhado `240 dias`), faixa técnica `R$ 860 mil — R$ 910 mil` (`~R$ 9.555/m²` a `R$ 10.111/m²`) e queda posterior `R$ 820 mil` são coerentes entre si e exibem a nota discreta `*exemplo ilustrativo*`.
- **Compliance:** sem promessa de valorização ou venda garantida, postura estritamente educativa, transparente e consultiva.
