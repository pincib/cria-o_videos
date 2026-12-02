# Regras do projeto — Vídeos da Pinciara Imóveis

## Gatilho: quando o usuário mandar apenas um arquivo Markdown (`.md`)

Esta regra vale **exclusivamente** dentro da pasta `ideias_video-imobiliária` e deve ser acionada **apenas quando o usuário enviar somente um arquivo Markdown (`.md`) no chat** (por exemplo, anexando/referenciando apenas o `.md` do roteiro, sem outra instrução paralela).

- Se a mensagem não for apenas o envio de um arquivo `.md` (ex.: perguntas gerais, conversas, ajustes pontuais), **não** acione esta regra automaticamente.

Quando o gatilho for atendido, leia primeiro o arquivo `.md` enviado e, **antes de responder, planejar ou gerar código/edição**, carregue automaticamente o `SKILL.md` das skills correspondentes abaixo (sem precisar que o usuário peça):

| Tipo de roteiro | Skills a carregar automaticamente (nesta ordem) |
|---|---|
| **Formato 3 — Vídeo Three.js / educativo / tema do mercado** | `pinciara-threejs-workflow`, `pinciara-threejs-brand`, `shot-director`, `hyperframes` *(e skills `threejs-*` específicas conforme a cena)* |
| **Formato 2 — Dono apresentando o imóvel (tour longo 16:9 / bruto gravado)** | `video-editing`, `ffmpeg`, `captions-overlay` *(se tiver cortes verticais: `short-editing`; se tiver B-roll 3D: `pinciara-threejs-brand`, `pinciara-threejs-workflow`)* |
| **Formato 1 — Cardápio do imóvel / reel curto com cortes rápidos** | `short-editing`, `beat-sync-video-editing`, `hyperframes`, `captions-overlay` |

### Complementos automáticos (adicionar quando aplicável)
- **Precisa de narração/locução em voz:** adicionar `text-to-speech`.
- **Projeto em Remotion (vídeo ou legendas):** adicionar `remotion-best-practices` e `remotion-captions`.
- **Análise de vídeo de referência (link ou arquivo):** adicionar `watch`.

### Regras de execução
1. Se não der para identificar o formato pelo roteiro, pergunte em **uma linha** antes de carregar as skills.
2. Após carregar as skills, siga rigorosamente o que elas definem (identidade visual, safe zones, estrutura, checklist e compliance).
3. Logo no início da resposta, informe em **uma linha** quais skills foram carregadas.
4. Referência de formatos e estratégia: `GEMINI/planejamento_gemini.md` e `CLAUDE/planejamento_claude.md`.

### Diretrizes fixas para novos vídeos (Formato 3 — Three.js)
- **Duração alvo:** **90 a 120 segundos** (ritmo contínuo e aprofundado, sem pausas mortas).
- **Abertura e vinheta:** nunca abrir com vinheta/intro; começar no frame `0:00` com **gancho de pergunta direta** e cena 3D já em movimento. A **vinheta animada da Pinciara (intro)** entra **apenas no final** (últimos 2,5–3s), sem repetir o logo no CTA anterior.
- **Legendas (`9:16`):** posicionar mais abaixo na tela (`bottom: 400px` / `y ≈ 1400px–1440px`, acima da *safe zone* inferior de `380px`), em **trechos curtos (2 a 5 palavras)** no ritmo da fala, com palavras-chave em `#FFBB00`.
- **Continuidade e padrão Pinciara:** manter **um único palco arquitetônico contínuo** com movimento de câmera fluido (*slow-in / slow-out*) ligando todos os takes, sem cortes secos ou cenas desconexas, fiel ao padrão de alto luxo da Pinciara (Mármore Carrara, Grafite `#333333`, Dourado `#FFBB00` / `#D46E00`, blueprint técnico sutil).
- **Texto natural:** evitar texto blocado/enumerado seco (*"Erro 1 / Erro 2 / Erro 3"*); escrever em tom conversacional e consultivo com **frases de ponte** entre os blocos.
