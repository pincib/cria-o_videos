# Resumo 04: Claude Makes 3D Animations Easy Now

## 1. Ficha

- **Título:** Claude Makes 3D Animations Easy Now
- **Canal:** Futurepedia
- **URL:** https://www.youtube.com/watch?v=ZxaMmG71g8c
- **Duração:** 7:51 (471 s)
- **Publicado:** 12/11/2026

**Objetivo:** ensinar a criar animações 3D explicativas (estilo motion) com o Claude, usando Three.js, a partir de um único prompt, e a usar um atlas de 37 estilos prontos com a opção de sincronizar a animação com uma narração.

## 2. Resumo do vídeo

O autor explica a diferença entre o método anterior dele (desenhar animação quadro a quadro em JavaScript 2D) e o método com Three.js, em que o código descreve uma cena 3D (objetos, luzes, câmera, materiais) e o motor calcula o que a câmera enxerga, com sombras, reflexos e profundidade. Em seguida mostra duas formas de produzir o vídeo: (a) pedir diretamente ao Claude uma animação de 15 segundos sobre um tema, sem definir estilo; e (b) escolher um dos 37 estilos do "3D Style Atlas", copiar o prompt pronto, trocar o tema e colar no Claude. Como todo o estilo está em código dentro do prompt, o Claude reconstrói a cena com a mesma aparência e pode gerar outras animações no mesmo estilo, o que mantém o vídeo coeso. Para narração, o autor gera o áudio no Google AI Studio, pede ao Claude uma transcrição SRT com tempos, cola a transcrição no prompt do estilo e envia o áudio para sincronizar. O autor afirma que o Claude também cria efeitos sonoros, desde que pedidos.

## 3. Ferramentas citadas

| Nome | Para que serve (segundo o vídeo) | Grátis / pago | Link |
|---|---|---|---|
| Claude | Gera o código Three.js da cena inteira; transforma um estilo em skill; gera a transcrição SRT do áudio | Não informado no vídeo | Não informado |
| Three.js | Biblioteca JavaScript para 3D na web (base de todas as animações) | Grátis (o vídeo diz "free library") | Não informado |
| 3D Style Atlas (Futurepedia) | 37 estilos prontos em código, cada um com botão "Copy prompt"; inclui biblioteca de efeitos sonoros em JavaScript | Grátis (o vídeo diz "free") | Primeiro link da descrição: https://clickhubspot.com/777a |
| Conta Futurepedia (gratuita) | Libera salvar itens e acessar os recursos do site | Grátis com conta (o vídeo diz "creating an account gives you access") | Link da descrição: https://clickhubspot.com/691m |
| Google AI Studio | Aba Audio, com modelo de texto para voz (narração) | Não informado no vídeo | Não informado |
| Modelo de voz "Gemini 3.8 Flash text-to-speech" | Gera a narração a partir do roteiro (nome como falado no vídeo) | Não informado | Não informado |
| Fable 5.2 (modelo citado pelo autor) | Modelo usado no Claude para o vídeo, em esforço "high" | Não informado | Não informado |

## 4. Passo a passo do método (na ordem do vídeo)

**Passo 1. Entender a técnica [0:28 a 2:07]**
- O que fazer: entender que o Three.js não desenha quadro a quadro. Ele descreve um mundo (caixa com material fosco, lâmpada, câmera com lente) e calcula a luz e as sombras. Para animar, move os objetos ou a câmera e filma a cena.
- Como: não é preciso saber Three.js para usar o método. O autor diz que o resultado é semelhante ao que se faz no Blender, mas não é o mesmo processo.

**Passo 2. Criar uma animação do zero com um prompt [2:07 a 3:05]**
- O que fazer: descrever a cena e o tema e pedir a animação em Three.js.
- Como (prompt exato mostrado e falado na tela):
  `Use Three.js to make a 15-second animated explainer on how closed-loop cooling works in a data center.`
- Configuração: o autor usou o Claude com o modelo Fable 5.2 em esforço "High". A geração levou cerca de 12 minutos.
- Resultado mostrado: animação "Closed-loop cooling" com legendas na tela ("Fans push the heat outside").
- Sons: o resultado do prompt acima não tinha efeitos sonoros. Para tê-los, é preciso pedir. Isso aumenta um pouco o tempo de geração.
- Estilo: como o prompt não definiu estética, o visual ficou genérico. O autor diz que pode melhorar muito com instruções de estilo.

**Passo 3. Usar um estilo pronto do 3D Style Atlas [3:05 a 3:53]**
- O que fazer: escolher um dos 37 estilos, digitar o tema, copiar o prompt e colar no Claude.
- Como (passos mostrados):
  1. Abrir o 3D Style Atlas (página "The 3D Style Atlas", com a filtragem por categorias).
  2. Escolher um estilo (o vídeo mostra, por exemplo, Low-Poly, Paper Pop-Up e Soft Clay).
  3. Digitar o tema.
  4. Clicar em "Copy prompt".
  5. Colar no Claude e enviar.
- Por que: o prompt já traz todo o código da cena, então o Claude não precisa criar o estilo do zero. O autor diz que isso economiza muitos tokens. Os estilos são de dois tipos: os que servem a qualquer cena e os mais específicos, que funcionam melhor como tela de título.
- Como adaptar um estilo: o código é editável em texto. Dá para trocar para as cores da marca, incluir objetos ou personagens recorrentes e corrigir erros ou o estilo. Depois, o autor sugere pedir ao Claude para transformar o estilo ajustado em skill. Na tela aparece um exemplo de skill chamada `/my-style`, com os arquivos SKILL.md, style.js e sound.js, e o comando digitado começa com `/my-style a 30-se...` (o comando aparece cortado no vídeo). Com a skill criada, não é preciso voltar ao atlas.

**Passo 4. Exemplo com o estilo Low-Poly: "como vulcões funcionam" [3:53 a 5:19]**
- O que fazer: escolher o estilo Low-Poly, digitar o tema e enviar o prompt sem narração.
- Como: o autor digita o tema "how volcanoes work", clica em "Copy prompt", cola no Claude e envia.
- Prompt copiado (início visível na tela): "I want a short 3D motion graphic made with three.js in the 'Low-Poly' style. Below is the complete source of a reference animation in this exact style ... Use them as your style guide and rebuild the animation around my content. MY CONTENT: how volcanoes work."
- Resultado: o Claude devolve o código da cena. Para manter a coesão, o autor reaproveita o mesmo estilo em várias animações do mesmo vídeo.
- Por que funciona (segundo o autor): como tudo está em código, qualquer mudança no que acontece na cena, correção de erro ou mudança de estilo vira um pedido em texto.

**Passo 5. Adicionar narração sincronizada [5:19 a 6:21 e a parte final]**
- Gerar a narração:
  1. No Google AI Studio, abrir o seletor de modelo à direita e escolher a aba Audio.
  2. Escolher o modelo "Gemini 3.8 Flash text-to-speech" (nome como falado no vídeo).
  3. Colar o roteiro.
  4. Manter a voz padrão ou escolher outra voz natural. Para estilo narrativo, o autor escolhe o modo "narration".
  5. Gerar (leva cerca de um segundo) e baixar o áudio.
- Gerar a transcrição com tempos: enviar o áudio ao Claude e pedir uma transcrição em SRT com timestamps. Pode-se pedir tempos palavra a palavra. Demora cerca de um minuto.
- Montar a animação com narração: voltar ao 3D Style Atlas, escolher "Paper Pop-Up", digitar o tema ("a short history of talking to computers"), colar a transcrição SRT e copiar o prompt. Abrir um novo chat, colar e enviar.
- Enviar a narração: no Claude, usar a opção de enviar a voz (o autor já tinha o áudio pronto e apenas o selecionou). A animação sai sincronizada com a fala.

## 5. Dicas e regras para o melhor resultado

- **Descreva a cena e a história de forma explícita** (ex.: "15-second animated explainer on ..."). Porque o Claude monta a cena 3D inteira a partir dessa descrição.
- **Defina o estilo no prompt.** Porque sem estilo o resultado fica genérico, segundo o autor ("could look much better").
- **Use o Atlas em vez de criar o estilo do zero.** Porque os componentes do estilo já estão prontos, o que economiza tokens (citado pelo autor).
- **Mantenha um mesmo estilo em todo o vídeo.** Porque a coesão visual vem do reaproveitamento do mesmo código de estilo.
- **Peça os efeitos sonoros no prompt se quiser som.** Porque o Claude não os inclui por padrão. Isso só adiciona um pouco de tempo de geração.
- **Transforme o estilo ajustado em skill** (como `/my-style`). Porque você chama o estilo direto, sem voltar ao atlas a cada vez.
- **Use SRT com tempos, e até palavra a palavra, para a sincronia.** Porque a animação precisa dos tempos de cada linha para acompanhar a fala.
- **Gere a narração antes e envie o áudio pronto.** Porque o áudio serve de base para a sincronização. Você pode usar a própria gravação de voz, como o autor faz com o áudio que já tinha.
- **Use um modelo de esforço alto para cenas complexas.** Porque o autor obteve o resultado que apresentou com esforço "High", mesmo que a geração leve cerca de 12 minutos.

## 6. Erros a evitar citados no vídeo

- **Não definir o estilo.** Citado: o resultado sem estilo fica sem identidade visual.
- **Recriar um estilo do zero em cada vídeo.** Citado: consome muitos tokens; o atlas existe para evitar isso.
- **Esperar que a geração seja rápida.** Citado: a primeira animação levou cerca de 12 minutos com esforço alto.
- **Esquecer de pedir som.** Citado: sem pedido explícito, o vídeo não tem efeitos sonoros.
- **Deixar a transcrição sem tempos.** [inferido] O autor pede SRT com timestamps "porque isso funciona para o que estou fazendo"; sem tempos, a sincronia não tem onde se apoiar.

## 7. Como aplicar isso aos vídeos de uma imobiliária

1. **Vídeo educativo animado (ex.: como funciona o financiamento, a escritura ou o ITBI):** usar o prompt de "animated explainer" com a duração e o tema. Como o método é para vídeos explicativos, o formato combina com temas de processo. [inferido] Incluir na descrição o formato vertical (9:16), porque o vídeo não fala de proporção de tela; testar antes de produzir em série.
2. **Cardápio do imóvel em 9:16:** [inferido] criar uma cena por bloco (área, quartos, preço, diferenciais), todas no mesmo estilo, escolhido no atlas e salvo como skill da marca. Isso mantém a identidade entre os cards.
3. **Dono apresentando o imóvel com narração:** usar o fluxo do passo 5. Se o dono gravar a própria voz, enviar o áudio direto e pedir o SRT para sincronizar. [inferido] A narração gerada por voz sintética deve ser identificada como tal, para não passar a ideia de que é o próprio dono falando.
4. **Criar um estilo próprio da imobiliária:** pegar um estilo do atlas, trocar as cores da marca e um objeto recorrente (ex.: a placa ou o logotipo da imobiliária), e transformar em skill. O vídeo sugere exatamente isso para manter a coesão.
5. **Planejar o tempo de produção:** [inferido] a geração pode levar cerca de 12 minutos por vídeo com esforço alto. Em lote, agendar as gerações e revisar depois.
6. **Conferir dados antes de publicar:** [inferido] o vídeo não fala de precisão de conteúdo. Preço, metragem, documentos e condições devem ser conferidos manualmente, porque a animação gerada não tem fonte de verificação.

## 8. Afirmações duvidosas ou promessas exageradas

- **"Incredible... really easy to do"** (início): o vídeo mostra poucos exemplos escolhidos pelo autor. Não há métrica de sucesso, taxa de erro ou número de tentativas.
- **Tempo e custo:** "about 12 minutes" depende do modelo e do esforço e não é reproduzível com precisão. "Saves a lot of tokens" não tem número.
- **Qualidade subjetiva:** "looks awesome", "looks really solid", "blows my mind". São opiniões. O resultado do vulcão não foi verificado frame a frame nesta análise.
- **Efeitos sonoros "nativos":** o autor diz que a biblioteca de SFX em JavaScript cobre o desenho de som, mas a qualidade do som não é mostrada.
- **Coesão pelo código:** o autor afirma que o prompt com o código completo mantém o estilo consistente. Plausível, mas não medido no vídeo.
- **"Free":** os recursos são gratuitos, mas salvar itens e acessar outros recursos exige conta. Os links da descrição são de redirecionamento do próprio canal.
- **Nomes de modelos:** "Fable", "Fable 5.2" e "Gemini 3.8 Flash text-to-speech" são os nomes falados no vídeo. [inferido] Confirmar os nomes e a disponibilidade no próprio provedor antes de usar.

---
Arquivos de apoio (pasta do material): frames em `C:/Users/berna/AppData/Local/Temp/claude/fc8660666052ae7b/84ad905c-a945-4f1e-a5d3-2cb86e4b6bae/scratchpad/v04/` (t_18.jpg, t_135.jpg, t_165.jpg, t_200.jpg, t_255.jpg, t_285.jpg, t_315.jpg, t_345.jpg).
