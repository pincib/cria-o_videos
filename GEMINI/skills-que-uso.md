# Skills que uso nos vídeos da Pinciara (Antigravity / Gemini)

Estou produzindo os vídeos da **Pinciara Imóveis Exclusivos** usando o **Antigravity (Gemini)** com um sistema de **skills**.

Uma **skill** é um pacote de instruções técnicas (um arquivo `SKILL.md` + referências) que o agente carrega antes de começar a trabalhar. Em vez de repetir regras de marca, enquadramento, render e edição em todo prompt, eu mando o roteiro em `.md` e o arquivo [`GEMINI.md`](GEMINI.md) aciona automaticamente o conjunto exato de skills para aquele formato de vídeo.

---

## Como as skills se combinam por formato

| Formato | O que é | Skills carregadas automaticamente (nesta ordem) |
| :--- | :--- | :--- |
| **Formato 3 — Educativo em Three.js** | Vídeos 3D explicando temas do mercado imobiliário (área útil × privativa, aluguel × compra, SAC × Price, ITBI, avaliação…) | `pinciara-threejs-workflow` → `pinciara-threejs-brand` → `shot-director` → `hyperframes` *(+ skills `threejs-*` conforme a cena)* |
| **Formato 2 — Tour longo do dono (16:9)** | Dono apresentando o imóvel em vídeo gravado (YouTube + cortes verticais) | `video-editing` → `ffmpeg` → `captions-overlay` *(+ `short-editing` para cortes verticais; + `pinciara-threejs-brand` e `pinciara-threejs-workflow` quando entram B-rolls 3D)* |
| **Formato 1 — Cardápio / Reel curto** | Mostruário dinâmico de imóveis com cortes rápidos no ritmo da música | `short-editing` → `beat-sync-video-editing` → `hyperframes` → `captions-overlay` |

### Complementos adicionados sob demanda
- **Precisa de narração/locução por IA:** `+ text-to-speech`
- **Projeto usando Remotion (vídeo ou legendas):** `+ remotion-best-practices` e `remotion-captions`
- **Análise de vídeo de referência ou auditoria de vídeo pronto:** `+ watch`
- **Inspeção visual de frames antes do render final:** `+ webapp-testing`

---

## O que cada skill faz

### 1. Skills próprias da marca (Pinciara)
- **`pinciara-threejs-brand`**: carrega a identidade visual oficial da Pinciara Imóveis (`CRECI CJ7119`). Define a paleta RGB/Hex (Dourado `#FFBB00` → Âmbar `#D46E00`, Preto `#050505`, Grafite `#333333`, Off-White `#F5F5F5`), receitas de materiais PBR em Three.js (ouro escovado, mármore Carrara claro e escuro), tipografia (`Montserrat`, `Calibri`, `Lucida Sans Unicode`), regras do logotipo, *safe zones* de `9:16` e o estilo visual (*maquete arquitetônica minimalista + blueprint técnico*).
- **`pinciara-threejs-workflow`**: define o passo a passo de produção dos vídeos 3D: validação factual (taxas, ITBI, regras de financiamento, compliance CRECI/CONAR), regra de gerar **áudio + SRT antes da animação**, criação de **demo curta de 10–15s** antes do render completo, revisão visual por agente crítico (colisão de malhas, contraste, *safe zones*, iluminação do dourado) e checklist pré-publicação.

### 2. Direção, 3D e renderização
- **`shot-director`**: atua como diretor de fotografia. Converte pedidos genéricos ("deixa cinematográfico") em movimentos de câmera concretos (*dolly*, *orbit*, *push-in*, *slow-in / slow-out*), cuidando de enquadramento, escala e ritmo.
- **`hyperframes`**: motor que transforma uma composição HTML (com Three.js, tipografia, overlays e legendas) em vídeo final renderizado. Define o contrato de render, timeline e estrutura de cada tipo de vídeo.
- **`hyperframes-cli`** e **`hyperframes-registry`**: comandos do CLI do HyperFrames (criar projeto, inspecionar frames, preview e render) e catálogo de blocos/componentes prontos (transições, gráficos, overlays e efeitos) para evitar recriar tudo do zero.
- **Família `threejs-*`** *(carregada conforme a necessidade técnica da cena)*:
  - `threejs-fundamentals`: estrutura de cena, câmera, renderer, tone mapping e loop.
  - `threejs-geometry`: construção de geometrias, texto 3D, instancing e linhas técnicas.
  - `threejs-materials` e `threejs-textures`: configuração de materiais PBR, shaders e texturas procedurais/HDR.
  - `threejs-lighting`: iluminação de estúdio, sombras e ambiente HDR/PMREM (essencial para o dourado refletir luz de verdade).
  - `threejs-animation`: animações por keyframes, interpolação e movimento procedural.
  - `threejs-postprocessing` e `threejs-performance`: pós-processamento (bloom, profundidade) e otimização de performance.

### 3. Edição de vídeo gravado, cortes e legendas
- **`video-editing`**: fluxo completo para cortar, estruturar e enriquecer vídeos gravados reais (captura → FFmpeg → Remotion/HyperFrames → áudio → acabamento).
- **`short-editing`**: edita vídeos verticais curtos (`1080×1920`) com cortes de silêncio, ritmo ágil, elementos visuais/motion acima do vídeo, legendas palavra por palavra e normalização de áudio (`-14 LUFS`).
- **`beat-sync-video-editing`**: sincroniza cortes de clipes no tempo exato das batidas da trilha sonora (ideal para o Formato 1 — Cardápio).
- **`ffmpeg`**: manipulação de áudio e vídeo via linha de comando (conversão, redimensionamento, compressão, extração de áudio e filtros).
- **`captions-overlay`**: regras de composição de legendas como *overlay* por cima do vídeo (sem reservar faixas mortas ou deslocar a composição principal), decidindo o que entra na legenda contínua e o que vira destaque visual.

### 4. Áudio, Remotion e revisão visual
- **`text-to-speech`**: gera narração em voz natural via ElevenLabs (usada para protótipos ou vídeos sem gravação de voz humana).
- **`remotion-best-practices`** e **`remotion-captions`**: boas práticas e legendas sincronizadas para projetos que usam Remotion.
- **`watch`**: baixa/lê um vídeo (URL ou arquivo local), extrai frames e transcrição para analisar referências visuais ou revisar o vídeo já renderizado.
- **`webapp-testing`**: tira screenshots em navegador headless (Playwright) de quadros-chave da cena (`0s`, gancho, pico da animação, legenda, vinheta) para auditar o visual antes de gastar tempo no render final.

---

## Padrão atual dos vídeos educativos (Formato 3)

- **Duração:** 90 a 120 segundos, ritmo contínuo sem pausas mortas.
- **Abertura:** começa direto no frame `0:00` com pergunta direta + cena 3D já em movimento (sem vinheta de abertura).
- **Vinheta:** entra só nos últimos 2,5–3 segundos como assinatura da Pinciara.
- **Câmera contínua:** um único palco arquitetônico contínuo com transições suaves (*slow-in / slow-out*), sem cortes secos desconexos.
- **Legendas (`9:16`):** posicionadas na faixa inferior segura (`bottom: ~400px`, acima dos botões do Reels/Shorts), em blocos curtos de 2 a 5 palavras com palavras-chave em Dourado `#FFBB00`.
- **Tom do roteiro:** conversacional e consultivo, com frases de ponte (evitando listas engessadas do tipo "Erro 1 / Erro 2").
