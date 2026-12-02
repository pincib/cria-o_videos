# Análise de Vídeo: How to Make Viral Animated Shorts Using Claude (Full Workflow)

- **Título Original:** How to Make Viral Animated Shorts Using Claude (Full Workflow)
- **Canal:** Mr omi
- **URL do Vídeo:** [https://youtu.be/OtbLL6OBNE4](https://youtu.be/OtbLL6OBNE4?si=ej70l6yNG2S9i57a)
- **Duração:** 11 minutos e 52 segundos (712 segundos)
- **Idioma:** Inglês (Legendas em PT-BR / Inglês)
- **Data de Publicação:** Novembro de 2026
- **Métricas Relevantes:** 1.571.854 visualizações, 36.128 likes
- **Output Markdown Path:** `c:\Users\berna\Desktop\ideias_video-imobiliária\buscar_padrão_vídeo_exemplo\GEMINI\02_mr_omi_viral_animated_shorts_claude_OtbLL6OBNE4.md`

---

## 1. Informações Gerais & Recursos Citados

O vídeo demonstra como criar vídeos curtos animados de alto padrão (estilo 2D cartoon characters em mundos 3D coloridos com contornos pretos, semelhantes a canais de curiosidades virais com milhões de visualizações) utilizando **Claude**, **Three.js** e **Remotion**, sem recorrer a geradores de vídeo por IA tradicionais (como Sora, Runway ou Kling).

### Links & Recursos Mencionados na Descrição:
- **Free Skill (GitHub):** [https://github.com/mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (Contém o repositório completo com 5.000 imagens e a skill pronta para o Claude).
- **Comunidade (Skool - Pago):** `https://www.skool.com/mromi` (Skills avançadas e 3D realista).
- **Trilha Sonora:** Lukrembo - *bread*.

---

## 2. Resumo Executivo

O método central baseia-se em **engenharia reversa rigorosa baseada em dados por IA**. Em vez de pedir para a IA "criar um vídeo bonito", o autor alimentou o Claude com os últimos 20 shorts de um canal de sucesso (baixados frame a frame a 30 fps — mais de 32.000 quadros), instruindo a IA a **medir** características objetivas (brilho, contraste, saturação, movimento de câmera via correlação de fases, espessura de linhas, proporções de cabeça/corpo) gerando um guia de estilo preciso (*style bible*). Em seguida, o mundo 3D é gerado via código usando **Three.js** (rodando localmente), as animações 2D/3D são montadas e o **Remotion** compila o vídeo quadro a quadro, garantindo qualidade profissional idêntica aos maiores canais do nicho.

---

## 3. Stack de Ferramentas, Plugins e Custos

| Ferramenta / Software | Função Principal | Custo / Licenciamento |
| :--- | :--- | :--- |
| **Claude (Claude Code / Opus)** | Análise frame a frame, geração de regras de estilo, escrita de roteiro e codificação via agentes. | Gratuito (com plano Anthropic / Claude Code) |
| **yt-dlp** | Download de metadados, áudio e frames de referência do YouTube. | Open Source (Grátis) |
| **Three.js** | Motor 3D baseado em JavaScript rodando no navegador/Node.js para renderizar o mundo e os personagens. | Open Source (Grátis) |
| **Remotion** | Framework React para criar vídeos programaticamente (renderização frame a frame). | Open Source para uso individual / Comercial adaptado |
| **Blender (opcional)** | Testes iniciais de inclinações e proporções 3D. | Open Source (Grátis) |
| **GitHub** | Repositório público para compartilhamento da *skill* e 5.000 imagens de referência. | Grátis |

---

## 4. Workflow Passo a Passo

```mermaid
flowchart TD
    A[1. Coleta de Referências] -->|yt-dlp baixa 20 shorts| B[2. Análise Frame a Frame a 30 FPS]
    B -->|Claude mede pixels, luz, contraste, câmera| C[3. Geração do Style Guide & Ferramenta de Medição]
    C -->|Roteiro com fórmula de paradoxo + 'You see'| D[4. Escolha e Verificação de Fatos da História]
    D -->|Desenho do mundo e personagens em código| E[5. Construção em Three.js & Remotion]
    E -->|12 agentes paralelos isolados por arquivos| F[6. Correção de Defeitos & Ajuste Fino de Qualidade]
    F -->|Renderização final de alta retenção| G[7. Vídeo Publicado Pronto para Viralizar]
```

### Passo 1: Coleta e Extração de Referências
- O Claude baixa os últimos 20 shorts de um canal de referência de alta performance.
- Extração obrigatória a **30 quadros por segundo (fps)** para capturar micro-animações, micro-movimentos de câmera, iluminação e sombras que análises superficiais ignoram.

### Passo 2: Análise Exata e Medição (Em vez de Opinião)
- Claude constrói um script de medição próprio para analisar folhas de contato (60 frames por imagem, gerando centenas de imagens de contato).
- Medição objetiva via **correlação de fases** para rastrear movimentos de câmera, além de métricas de brilho, contraste e saturação.

### Passo 3: Engenharia de Roteiro
- **Gancho (Hook):** Começa obrigatoriamente com uma frase contendo um **paradoxo** (sem introduções longas ou enrolação). Exemplo: *"74 soldiers knock down an iron bridge just by walking across it."*
- **Transição de Transição:** 14 dos 20 vídeos estudados usam exatamente as mesmas duas palavras para entrar na explicação: **"You see..."**.
- **Ritmo Relentless:** Cerca de 4 palavras por segundo, com praticamente zero silêncio (*dead air*).

### Passo 4: Construção do Mundo em Three.js & Remotion
- O mundo 3D é construído via código (**37 modelos 3D gratuitos**: árvores, rochas, mercado, carroça, moinho).
- Texturas (grama, paralelepípedos, telhados, água) pintadas por código.
- Personagens 2D com cabeças proporcionadas (corpos com cerca de 3.5 cabeças de altura) e 14 expressões faciais diferentes.
- **Efeito de Contorno (Ink Lines):** Um shader personalizado detecta arestas no mundo 3D e desenha linhas pretas estilo histórias em quadrinhos (*comic book*).

### Passo 5: Arquitetura de Multi-Agentes para Correção de Qualidade
- Quando a primeira versão parecia "barata" ou sem graça (*dull*), o autor escalou **12 agentes em paralelo** do Claude.
- **Divisão por Arquivos:** Cada agente recebeu sua própria cópia e arquivos exclusivos para evitar que edições simultâneas corrompessem o trabalho dos outros.
- **Sete agentes especializados na análise do gap:** Cor, contornos (ink lines), luz/sombras, texturas, personagens, profundidade/enquadramento e movimento (câmera/personagens). Mais um agente de som e quatro agentes de reconstrução.

---

## 5. Técnicas de Roteiro, Visual, Áudio, Ritmo e Retenção

- **Gancho de Impacto Imediato:** O vídeo prende a atenção nos primeiros 3 segundos com uma afirmação contraintuitiva ou paradoxal.
- **Ritmo Visual e Câmera:** Evita cortes secos excessivos (12 dos 20 vídeos têm apenas 1 corte seco ou nenhum). A câmera desliza suavemente (*slow in, slow out* ao longo de ~23 frames) para manter o espectador imerso.
- **Paleta de Cores Estratégica:** Sem pretos puros; sombras noturnas em tons profundos de azul/roxo, com destaques quentes para dar sensação premium e evitar o aspecto chapado de IA barata.
- **Áudio Imersivo:** Trilha sonora de fundo leve (lo-fi/calma como Lukrembo) combinada com narração em ritmo acelerado e pausas estratégicas de impacto.

---

## 6. Erros Comuns / O que Evitar

1. **Acreditar na Intuição da IA:** Pedir para a IA "achar o vídeo bonito" resulta em falhas. O correto é obrigá-la a **medir** números (contraste, saturação, pixels, deslocamento de câmera).
2. **Ignorar os 30 FPS:** Analisar apenas miniaturas ou vídeos cortados faz perder os micro-movimentos de luz e câmera que geram o realismo subconsciente.
3. **Agentes Simultâneos Sem Isolamento:** Colocar vários agentes de IA editando o mesmo código/arquivo causa conflitos destrutivos. **Regra de ouro:** Divida os arquivos por agente.
4. **Falta de Contornos e Profundidade:** Mundos 3D sem *ink lines* pretas e sem desfoque de fundo (*depth of field*) parecem assets colados de banco de imagens (*clip art*).

---

## 7. Elementos-Chave para Definir Nosso Padrão de Produção

- **Metodologia Orientada a Dados:** Padronizar prompts e scripts de análise para engenharia reversa de qualquer canal de sucesso antes de iniciar a produção.
- **Uso de IA como Arquiteta de Código (Three.js / Remotion):** Substituir geradores de vídeo caros ou instáveis por pipelines de código determinísticos controlados por agentes especializados.
- **Estrutura de Roteiro Validada:** Adotar o modelo de gancho paradoxal de 1 frase, transição rápida com "You see" e densidade de 4 palavras por segundo.
- **Isolamento de Tarefas por Agentes:** Em projetos complexos de automação de vídeo, rodar instâncias de agentes com arquivos estanque para garantir paralelismo sem colisões.

---

## 8. Checklist Prático

- [ ] Clonar/baixar a skill do repositório público (`claude-animated-shorts`).
- [ ] Baixar os 20 shorts de referência do nicho-alvo a 30 fps usando `yt-dlp`.
- [ ] Executar o script de análise estatística/métricas do Claude nas referências.
- [ ] Validar fatos históricos e consistência da narrativa antes de gerar o roteiro.
- [ ] Configurar o Three.js com texturas procedurais e shader de *ink lines*.
- [ ] Aplicar o sistema de multi-agentes com arquivos isolados para polimento visual.
- [ ] Renderizar via Remotion e verificar quadros estáticos para evitar sobreposição de elementos de câmera.
