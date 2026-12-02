# Roteiro — "Área útil × área privativa × área total" (Direção Papel Recortado)

- **Formato:** Formato 3 — Educativo em **Papel Recortado Arquitetônico 2.5D** (`9:16`, `1080 × 1920`, `30 fps` + adaptação `16:9` / `1:1` para LinkedIn)
- **Duração estimada:** **~106 segundos** *(~325 palavras em ritmo conversacional de ~103 s + 3 s de vinheta final)*
- **Tema visual:** **Modo Claro Arquitetônico em Papel Recortado (Papercraft Editorial de Luxo)** — saindo do 3D puro e adotando camadas físicas de papel com sombra projetada real, textura de fibra fina e acabamento em folha dourada (`#FFBB00` → `#D46E00`)
- **Público-alvo:** Compradores de primeiro imóvel, quem compara apartamentos em portais e clientes que visitam imóveis na planta ou prontos
- **Objetivo:** Autoridade consultiva, utilidade prática imediata, salvamentos, compartilhamentos e geração de leads via Direct
- **Plataformas:** Instagram Reels, YouTube Shorts, TikTok e LinkedIn
- **Marca:** Pinciara Imóveis Exclusivos (`CRECI CJ7119`)

---

## Direção de Arte — Modelo Papel Recortado (Saindo do 3D Puro)

### 1. Conceito Visual: Maquete de Papel em Camadas (2.5D Tátil)
Em vez de um cenário WebGL 3D puro e frio, o vídeo acontece inteiro sobre uma **prancheta editorial de arquitetura em papel off-white texturizado** (`#F6F3EC` / `#F5F5F5`, granulação sutil de papel Canson/algodão). Cada conceito de metragem é literalmente **uma camada física recortada a estilete** que entra, desdobra, encaixa ou se destaca com **sombra projetada suave** (*drop shadow* direcional, luz vindo do canto superior esquerdo):

- **Paleta Pinciara traduzida para papéis reais:**
  - **Base (Prancheta):** Papel algodão off-white `#F6F3EC` com grid técnico milimetrado quase invisível (`opacity: 0.14`) e cotas finas em Grafite `#333333`.
  - **Camada Área Útil:** Papel **Dourado Fosco / Foil `#FFBB00`** (com leve textura metálica escovada) recortado exatamente no formato interno dos cômodos.
  - **Camada Área Privativa (Paredes + Varanda + Acessórios):** Cartão **Grafite Estrutural `#333333`** recortado em relevo (espessura aparente de papel-cartão) + papel manteiga/vegetal translúcido destacando o contorno externo da unidade.
  - **Camada Área Total (Fração Comum):** Recortes em **papel cinza-pedra claro `#E4E0D8`** com filete fino dourado `#D46E00` representando hall, elevador, escada, portaria e lazer.
  - **Detalhes gráficos:** Etiquetas adesivas/carimbos minimalistas, linha pontilhada de corte (tesoura/estilete sutil), fita métrica/escalímetro de papel deslizando para medir cotas, e miniaturas de móveis recortadas em papel branco `#FFFFFF`.

### 2. Movimento e Linguagem de Câmera (Zero Cortes Secos)
- **Um único palco contínuo:** a câmera acompanha a mesma planta baixa recortada em visão superior (*top-down*) com leve inclinação 2.5D (`6°–10°` de paralaxe quando as camadas se elevam para mostrar o empilhamento).
- **Física tátil de papel:** entradas com *slow-in / slow-out* suave (sem quique infantil ou *bounce* exagerado), folhas deslizando sobre a mesa, abas dobrando (*paper fold*), e camada de papel vegetal sendo puxada para cima revelando o que está embaixo.
- **Execução técnica recomendada:** HTML/SVG/CSS 2.5D + filtros de textura de papel (`feTurbulence` / PNG de fibra) em **HyperFrames** ou **Remotion**, sem necessidade de render pesado em Three.js puro.

### 3. Legendas, HUD e Marca (`9:16`)
- **Safe Zones obrigatórias:** topo `220 px`, base `380 px`, direita `140 px`, esquerda `60 px`. Área nobre da planta recortada entre `y = 320 px` e `y = 1320 px`.
- **Legendas:** posicionadas em `bottom: 400px` (`y ≈ 1400px–1440px`), em **blocos curtos de 2 a 5 palavras** no ritmo exato da fala, dentro de caixa escura translúcida `rgba(5, 5, 5, 0.82)` (garante leitura instantânea sobre o papel claro), fonte `Montserrat` / `Calibri` SemiBold branca com palavras-chave em **Dourado `#FFBB00`**.
- **HUD superior:** discreto (`top: 250px`), em formato de etiqueta de papel grafite `#333333` com texto branco/dourado ou carimbo técnico minimalista — nunca repetindo a legenda.
- **Marca d'água e vinheta:** apenas o monograma `"P"` em grafite/dourado discreto (`opacity: 0.30`) durante o vídeo; logotipo completo (`Logotipo.svg` + `CRECI CJ7119`) **exclusivamente na vinheta final de 3 s** sobre fundo `#050505` (transição de folha escura fechando a prancheta).

---

## Roteiro & Coreografia em Papel Recortado (Plano a Plano)

**Fio condutor do vídeo:** Um único apartamento ilustrativo anunciado como **110 m²** na ficha, que se desdobra na prancheta em **72 m² de área útil**, **82 m² de área privativa** e **110 m² de área total**.

| Bloco | Tempo est. | Cena em Papel Recortado & Movimento Contínuo | HUD Superior *(discreto)* | Narração *(tom consultivo natural)* |
| :--- | :--- | :--- | :--- | :--- |
| **1. Gancho de Pergunta** | `0:00–0:06` | **Frame 0 já vivo:** sobre a prancheta clara, um folheto de anúncio recortado em papel diz **"APARTAMENTO 110 m²"**. Uma mão invisível desliza o folheto para o lado e desdobra a planta do imóvel: uma lâmina dourada (`72 m²`) encaixa no centro deixando uma borda vazia evidente ao redor. | *(sem HUD — foco total no contraste 110 m² × 72 m²)* | *"Você já visitou um apartamento anunciado com cento e dez metros quadrados... e, quando entrou, sentiu que ele era bem menor?"* |
| **2. Ponte de Abertura** | `0:06–0:15` | A câmera aproxima suavemente da planta na prancheta. Três abas de papel (como divisórias de fichário) deslizam para a borda superior da planta: **Útil**, **Privativa** e **Total**. | `3 METRAGENS, 1 IMÓVEL` | *"Na maioria das vezes, não é impressão sua. É que o mercado usa três nomes diferentes pra medir o mesmo imóvel: área útil, área privativa e área total."* |
| **3. Área Útil ("Área de Vassoura")** | `0:15–0:32` | **3a (~8 s):** a câmera dá um zoom suave no miolo da planta. As paredes em papel grafite ficam em contorno fino; **apenas o piso interno** acende com o recorte em **papel dourado `#FFBB00`**, com um selo `72 m²` *(exemplo ilustrativo)*.<br>**3b (~9 s):** miniaturas recortadas em papel branco — sofá, cama de casal, mesa de jantar e um círculo de circulação — pousam suavemente sobre o dourado com sombra real, enquanto um escalímetro mede de face interna a face interna. | `ÁREA ÚTIL · ONDE VOCÊ PISA` · nota: *exemplo ilustrativo* | *"Vamos começar pela área útil, que a gente também chama de área de vassoura. É literalmente o espaço onde você pisa e coloca os seus móveis... medido por dentro, de uma parede até a outra, sem contar a espessura das paredes nem os pilares. É essa medida que te diz se o sofá e a cama cabem de verdade."* |
| **4. Área Privativa (Paredes + Varanda + Matrícula)** | `0:32–0:53` | **4a (~7 s):** sem corte, uma folha de **cartão grafite `#333333`** se eleva em 2.5D ao redor do dourado, encaixando a espessura das paredes internas e externas (uma linha pontilhada dourada mostra o corte *até o eixo* da parede com o vizinho).<br>**4b (~7 s):** uma aba de papel se desdobra na lateral revelando a **varanda** e, num recorte anexo ligado por linha fina, uma **vaga de garagem / depósito** (com etiqueta *"quando privativa"*).<br>**4c (~7 s):** um carimbo editorial sutil **"MATRÍCULA · NBR 12721"** aparece no canto enquanto o contador sobe de `72 m²` para `82 m²`. | `ÁREA PRIVATIVA · 82 m²` | *"Agora, quando você soma a área útil com a espessura das paredes — inteiras na fachada e metade das paredes divididas com o vizinho — mais a varanda, você chega na área privativa. Em muitos prédios, a vaga de garagem ou o depósito também podem entrar como área privativa acessória. E é esse número oficial que costuma valer na matrícula do imóvel."* |
| **5. Área Total (A Fração Ideal)** | `0:53–1:12` | **5a (~9 s):** a câmera recua (*zoom out*) na mesma prancheta. Ao redor do apartamento grafite+dourado, entram deslizando peças recortadas em **papel cinza-pedra** com ícones arquitetônicos limpos: **hall, elevadores, escada, portaria, piscina e salão de festas**.<br>**5b (~10 s):** um gráfico de fatia em papel dourado destaca uma "fatia" proporcional dessas áreas comuns — etiquetada **"FRAÇÃO IDEAL"** — que desliza e se soma à planta, levando o número de `82 m²` para `110 m²`. | `ÁREA TOTAL · 110 m²` | *"Por fim, vem a área total. Ela pega a sua área privativa e soma a sua parte proporcional nas áreas comuns do condomínio: hall, corredores, escadas, elevadores, portaria e toda a área de lazer. Por isso, dois apartamentos com os mesmos cento e dez metros de área total podem ter tamanhos bem diferentes por dentro, dependendo de quanto lazer o prédio tem."* |
| **6. A Armadilha do Preço por m²** | `1:12–1:29` | A prancheta desliza para a direita revelando **dois cartões de anúncio recortados em papel**, lado a lado, ambos com preço `R$ 800 mil` *(exemplo ilustrativo)*:<br>• Cartão A: `110 m² (Área Total)` → carimbo `R$ 7.272 / m²`<br>• Cartão B: `82 m² (Área Privativa)` → carimbo `R$ 9.756 / m²`<br>Uma linha dourada liga os dois cartões e um selo de papel desliza por cima: **"É O MESMO APARTAMENTO"**. | `CUIDADO AO COMPARAR O m²` · nota: *exemplo ilustrativo* | *"E é aqui que muita gente cai numa armadilha sem perceber. Quando você compara o preço do metro quadrado de dois anúncios, precisa confirmar se os dois estão falando da mesma metragem. Um imóvel de oitocentos mil parece muito mais barato por metro quadrado quando o anúncio usa a área total, e bem mais caro quando usa a área privativa... mesmo sendo exatamente o mesmo apartamento."* |
| **7. Conclusão Sincera** | `1:29–1:38` | A câmera volta suavemente para a planta principal no centro da prancheta. As três camadas de papel se alinham em vista levemente inclinada (sanduíche 2.5D limpo: Dourado `72 m²` / Grafite `82 m²` / Pedra `110 m²`) com a frase-resumo estampada na base. | `COMPARE SEMPRE NA MESMA BASE` | *"Não existe metragem errada — existe comparação injusta. Antes de fechar ou visitar, pergunta sempre: esse tamanho é de área útil, privativa ou total?"* |
| **8. Fechamento + CTA** | `1:38–1:43` | As três camadas se dobram perfeitamente como um folder arquitetônico elegante no centro da prancheta, restando a etiqueta de ação limpa abaixo (sem duplicar o logo da marca). | `SALVA 📌 · DIRECT: PLANTA` *(sem logo)* | *"Salva esse vídeo pra consultar na próxima visita. E se quiser ajuda pra analisar a planta de um imóvel antes de comprar, manda **PLANTA** no direct."* |
| **9. Vinheta Final (Encerramento)** | `1:43–1:46` | Uma folha de papel **Preto Institucional `#050505`** desliza fechando a prancheta com textura sutil, revelando o logotipo completo da Pinciara (`Logotipo.svg` + `CRECI CJ7119`) com brilho suave passando pelo dourado `#FFBB00`. | *(vinheta limpa de marca)* | *(somente fechamento musical elegante + som sutil de papel fechando)* |

---

## Texto Corrido para Dublagem por IA (Pronto para TTS)

> Você já visitou um apartamento anunciado com cento e dez metros quadrados... e, quando entrou, sentiu que ele era bem menor?
>
> Na maioria das vezes, não é impressão sua. É que o mercado usa três nomes diferentes pra medir o mesmo imóvel: área útil, área privativa e área total.
>
> Vamos começar pela área útil, que a gente também chama de área de vassoura. É literalmente o espaço onde você pisa e coloca os seus móveis... medido por dentro, de uma parede até a outra, sem contar a espessura das paredes nem os pilares. É essa medida que te diz se o sofá e a cama cabem de verdade.
>
> Agora, quando você soma a área útil com a espessura das paredes — inteiras na fachada e metade das paredes divididas com o vizinho — mais a varanda, você chega na área privativa. Em muitos prédios, a vaga de garagem ou o depósito também podem entrar como área privativa acessória. E é esse número oficial que costuma valer na matrícula do imóvel.
>
> Por fim, vem a área total. Ela pega a sua área privativa e soma a sua parte proporcional nas áreas comuns do condomínio: hall, corredores, escadas, elevadores, portaria e toda a área de lazer. Por isso, dois apartamentos com os mesmos cento e dez metros de área total podem ter tamanhos bem diferentes por dentro, dependendo de quanto lazer o prédio tem.
>
> E é aqui que muita gente cai numa armadilha sem perceber. Quando você compara o preço do metro quadrado de dois anúncios, precisa confirmar se os dois estão falando da mesma metragem. Um imóvel de oitocentos mil parece muito mais barato por metro quadrado quando o anúncio usa a área total, e bem mais caro quando usa a área privativa... mesmo sendo exatamente o mesmo apartamento.
>
> Não existe metragem errada — existe comparação injusta. Antes de fechar ou visitar, pergunta sempre: esse tamanho é de área útil, privativa ou total?
>
> Salva esse vídeo pra consultar na próxima visita. E se quiser ajuda pra analisar a planta de um imóvel antes de comprar, manda PLANTA no direct.

### Notas de Direção de Voz, Trilha e Sound Design (Papel Recortado)
- **Tom de voz:** consultivo, calmo, didático e próximo — como um arquiteto ou corretor de confiança desenhando na mesa com o cliente.
- **Ritmo:** ~3,1 a 3,3 palavras por segundo, respeitando as pausas marcadas por `...` e `—`.
- **Sound Design tátil (diferencial do papel recortado):** substituir *whooshes* eletrônicos genéricos por **efeitos orgânicos sutis** em volume baixo:
  - *Paper slide* suave quando camadas entram na prancheta;
  - *Paper fold / crease* discreto ao desdobrar a varanda e ao fechar o folder no CTA;
  - *Soft stamp / click* arquitetônico quando entram os carimbos (`72 m²`, `82 m²`, `110 m²` e `É O MESMO APARTAMENTO`).
- **Trilha:** instrumental minimalista (piano suave / cordas leves / *lo-fi* editorial limpo) em volume contínuo baixo sob a voz, subindo discretamente nos 3 s finais da vinheta.

---

## Palavras-Chave para Destaque em Dourado nas Legendas
`cento e dez`, `área útil`, `área de vassoura`, `móveis`, `área privativa`, `matrícula`, `área total`, `áreas comuns`, `armadilha`, `mesma metragem`, `mesmo apartamento`, `PLANTA`.

---

## Opções de Gancho (Teste A/B)

1. **Principal (no roteiro acima — identificação imediata):** *"Você já visitou um apartamento anunciado com cento e dez metros quadrados... e, quando entrou, sentiu que ele era bem menor?"*
2. **Mais direta / provocativa:** *"Você pode estar pagando por cento e dez metros quadrados... mas morando de verdade em apenas setenta e dois."*
3. **Foco em preço por m²:** *"Dois apartamentos com o mesmo preço e metragens diferentes no anúncio... podem ser exatamente o mesmo imóvel. Olha por quê."*

---

## Título e Legendas de Publicação

- **Título YouTube Shorts** *(45 caracteres, sem hashtags)*: `Área útil, privativa ou total? Não caia nisso`

### Instagram / Reels
> Você já entrou num apartamento anunciado com 110 m² e sentiu que ele era menor?
>
> Antes de comparar preços em portais ou visitar imóveis, salva esse guia rápido 📌
>
> **1. Área útil ("área de vassoura"):**
> É o piso interno onde você circula e coloca os móveis — sem contar a espessura das paredes e pilares.
>
> **2. Área privativa:**
> Área útil + paredes (inteiras nas externas e até o eixo nas divisivas com vizinhos) + varanda privativa (e, conforme o registro do prédio, vaga de garagem ou depósito como área privativa acessória). É a referência oficial da matrícula (ABNT NBR 12721).
>
> **3. Área total:**
> Área privativa + sua fração ideal nas áreas comuns (hall, corredores, elevadores, portaria, piscina, salão de festas).
>
> ⚠️ **Atenção ao comparar o valor do m²:** nunca compare um anúncio em *área total* com outro em *área privativa*. Pergunte sempre qual metragem está sendo informada.
>
> Você já tinha reparado nessa diferença nos anúncios? Conta aqui nos comentários 👇
>
> Quer ajuda da nossa equipe para analisar a planta de um imóvel antes de decidir? Manda **"PLANTA"** no direct.
>
> *Pinciara Imóveis Exclusivos — CRECI CJ7119*

### LinkedIn
- Publicar o vídeo (em `9:16` ou adaptação `1:1` / `16:9`) com legenda analítica curta e CTA: *"Ao avaliar imóveis residenciais ou comerciais, comparar preço por m² sem padronizar a métrica (útil, privativa ou total) distorce toda a análise. Comente **PLANTA** ou envie mensagem se quiser apoio técnico na avaliação do seu próximo imóvel."*

---

## Conferência Técnica & Compliance (ABNT NBR 12721 / CRECI / CONAR)
- **ABNT NBR 12721:**
  - *Área útil* não é termo oficial de registro na NBR 12721, mas é amplamente adotado pelo mercado — no roteiro, fica claro que o número oficial da matrícula é a *área privativa*.
  - *Paredes na área privativa:* computa-se a espessura inteira das paredes externas e divisivas com áreas comuns, e até o eixo (metade) das paredes divisivas entre unidades autônomas vizinhas.
  - *Garagem:* varia conforme o memorial de incorporação (pode ser área privativa acessória vinculada/autônoma ou área comum de uso coletivo); por isso o roteiro usa *"em muitos prédios, a vaga de garagem ou o depósito também podem entrar como área privativa acessória"*.
- **Exemplo numérico:** `72 m²` (útil) → `82 m²` (privativa) → `110 m²` (total) e `R$ 800 mil` são coerentes entre si (`800.000 ÷ 110 ≈ R$ 7.272/m²` e `800.000 ÷ 82 ≈ R$ 9.756/m²`) e devem exibir a nota discreta *exemplo ilustrativo* na tela.
- **Compliance:** sem promessas de valorização, sem ataques a construtoras/anunciantes, postura estritamente educativa e consultiva.
