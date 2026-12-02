# Relatório de Análise de Vídeo: Produção de Shorts e Vídeos 3D Virais com Google Antigravity

- **Título do Vídeo:** How I Make ANY Style of Viral 3D Shorts with Antigravity for Free (Like Zelva Studios, Rick Clips)
- **Canal:** Goretska AI
- **URL do Vídeo:** [https://youtu.be/JmR5zS42Bt8?si=PA40vqD2bf90T6Mq](https://youtu.be/JmR5zS42Bt8?si=PA40vqD2bf90T6Mq)
- **Duração:** 22 minutos e 24 segundos (1.344 segundos)
- **Idioma Principal:** Inglês
- **Data de Publicação / Recuperação:** Dezembro de 2026

---

## 1. Informações Gerais e Recursos Mencionados

O vídeo é um tutorial prático e abrangente ("masterclass") demonstrando como engenheiros de conteúdo e criadores podem usar a plataforma **Google Antigravity** em conjunto com modelos de IA (como Gemini 4 Neon) para engenharia reversa e reprodução fiel de estilos virais de animação 3D e documentários (como Zelva Studio, Rick Clips, Vox, Zack D. Films, Fern, entre outros) **sem precisar de Blender, editores de vídeo tradicionais ou geradores de vídeo pagos caros**.

### Ferramentas, Plataformas e Links Citados na Descrição:
- **Google Antigravity:** Plataforma principal de IA e desenvolvimento (`https://antigravity.google`)
- **Kie.ai:** Plataforma de API para modelos como Seedance 2.5 (`https://kie.ai`)
- **Reverse Engineer Any Style (REAS) Prompt / Guia:** [Documento Google Docs compartilhado pelo autor](https://docs.google.com/document/d/13YaxCN6T0HR3kakTQs7rWVeH0UqGOGE3G8th3QZL09k/edit?usp=sharing)
- **Repositórios de Skills e Frameworks:**
  1. *Three.js Skills:* [GitHub - CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills)
  2. *Claude Video (Watch Skill):* [GitHub - bradautomates/claude-video](https://github.com/bradautomates/claude-video/tree/main/skills/watch)
  3. *REA Video:* [GitHub - JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)
  4. *Shot Director (Cinematic Skills):* [GitHub - AustinZ21/cinematic-skills](https://github.com/AustinZ21/cinematic-skills)
  5. *Webapp Testing (Anthropic Skills):* [GitHub - anthropics/skills/tree/main/skills/webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)

---

## 2. Resumo Executivo

O método central defendido pelo autor consiste em **desmontar visualmente vídeos virais de concorrentes (engenharia reversa de estilo)**, baixar 2 a 4 referências visuais/vídeos, criar arquivos de prompt estruturados (`.md`) com diretrizes estritas de câmera, iluminação, escala e estilo, e injetá-los no **Google Antigravity** operando com o modelo **Gemini 4 Neon**. 

A IA executa o pipeline completo: escrita de roteiro otimizado para retenção, geração de código 3D (via Three.js), download automático de ativos livres (texturas PBR, HDRI, modelos GLB) e renderização direta, permitindo iterar via agentes críticos (*critique agents*) até atingir uma replicação fiel 1:1 sem travamentos de GPU ou custos de renderizadores profissionais como Blender.

---

## 3. Stack de Ferramentas, Plugins e Custos

| Ferramenta / Plugin | Função Principal | Custo |
| :--- | :--- | :--- |
| **Google Antigravity** | Ambiente de desenvolvimento e execução de agentes de IA para geração de código 3D e automação. | Gratuito (com planos pagos opcionais). |
| **Gemini 4 Neon** | Modelo de linguagem e raciocínio rápido para processar referências visuais e gerar código. | Gratuito / Incluído. |
| **Three.js Skills** | Biblioteca de habilidades para estruturar cenas 3D, câmeras, iluminação e geometrias web. | Gratuito (Open Source). |
| **Kie.ai** | Provedor de API para modelos avançados de vídeo/imagem (como Seedance 2.5) para estilos complexos (ex: Zelva Studio). | Pago (consumo por API / créditos). |
| **ElevenLabs** | Geração opcional de dublagem e vozes neurais ultrarrealistas. | Freemium / Pago. |
| **Agentes de Crítica (*Critique Agents*)** | Agentes autônomos integrados para revisar frames, detectar colisão de objetos e corrigir falhas de animação. | Gratuito (dentro do Antigravity). |

---

## 4. Workflow Passo a Passo

O fluxo operacional detalhado no vídeo para criar qualquer estilo de vídeo viral consiste em 7 etapas:

1. **Coleta de Referências (Sourcing):**
   - Baixar 3 a 5 vídeos de sucesso do canal que deseja replicar (ex: Rick Clips, Vox, Zack D. Films, Zelva Studio).
2. **Configuração do Projeto no Antigravity:**
   - Criar uma pasta/projeto dedicado no Google Antigravity.
3. **Instalação das 5 Skills Essenciais:**
   - *Three.js Skills* (estruturação 3D), *Watch* (análise frame a frame), *REA Video* (engenharia reversa shot-by-shot), *Shot Director* (linguagem real de câmera) e *Webapp Testing* (validação de render).
4. **Criação do Prompt de Engenharia Reversa (REAS):**
   - Escrever ou carregar o documento MD de instrução detalhada de estilo, especificando iluminação, texturas, proporção de personagens e movimento de câmera.
5. **Geração de Demo Curta (8 a 15 segundos):**
   - Solicitar sempre um teste curto inicial para validar a fidelidade antes de gerar o vídeo completo. Isso economiza tempo e tokens.
6. **Automação de Ativos (Assets):**
   - Deixar o agente buscar automaticamente HDRI, texturas PBR e modelos 3D (GLB) gratuitos da web para compor o cenário.
7. **Iteração e Correção via Agente Crítico:**
   - Caso haja falhas (ex: membros atravessando objetos, falta de animação nas mãos), enviar comandos de correção direta ao agente para polimento final.

---

## 5. Técnicas de Roteiro, Visual, Áudio, Ritmo e Retenção / Algoritmo

- **Ganchos Psicológicos Fortes:** O vídeo começa destacando a exclusividade da informação ("outros cobram caro ou colocam atrás de paywall, eu entrego de graça").
- **Gamificação do Engajamento (CTA de Comentário):** O autor condiciona o recebimento dos prompts e arquivos de skill a uma interação em três passos ("Like, Subscribe, and comment 'I want the AI document'"). O bot automatiza o envio.
- **Estética de Alta Retenção:** Foco em estilos visuais hiper-específicos que já possuem validação de mercado (3D stickman, voxel/pixel art, documentários limpos estilo Vox/Fern, 3D fotorrealista estilo Zack D. Films).
- **Ritmo e Cortes Rápidos:** Uso de demos curtas e transições dinâmicas para manter a atenção do espectador elevada ao longo de tutoriais longos.

---

## 6. Erros Comuns / O que Evitar

- **Tentar renderizar vídeos longos de primeira:** Gerar vídeos de 1 ou 2 minutos sem testar demos curtas (8-15s) desperdiça tokens e tempo de processamento.
- **Depender de softwares pesados locais:** Tentar usar Blender sem GPU dedicada ou conhecimentos avançados de modelagem 3D.
- **Negligenciar o Agente Crítico:** Aceitar a primeira geração sem verificar colisões de malha (*mesh collisions*) e naturalidade dos movimentos.

---

## 7. Elementos-Chave para Definir Nosso Padrão de Produção

- **Padronização de Prompts por Estilo:** Criar um catálogo de arquivos `.md` reutilizáveis para cada formato de vídeo (ex: estilo imobiliário moderno, estilo explanação 3D de bairros, estilo tour virtual).
- **Uso de Demos Iterativas:** Validar sempre trechos de 10 segundos antes da renderização final.
- **Automação de Assets:** Integrar busca automática de texturas e modelos limpos para enriquecer o visual sem sobrecarregar a produção.
- **Estratégia de Retenção:** Aplicar ganchos agressivos nos primeiros 5 segundos e CTA clara de engajamento nos comentários.

---

## 8. Checklist Prático

- [ ] Identificar canal/estilo de referência e baixar 3 vídeos de exemplo.
- [ ] Configurar o projeto no Google Antigravity com as 5 skills essenciais instaladas.
- [ ] Redigir ou carregar o prompt de engenharia reversa de estilo (REAS).
- [ ] Solicitar uma demo curta (10-15s) utilizando Gemini 4 Neon.
- [ ] Acionar o agente de crítica para revisar falhas de iluminação, textura e colisão.
- [ ] Gerar a versão final e exportar para edição.
