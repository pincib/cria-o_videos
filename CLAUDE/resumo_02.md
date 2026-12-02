# Resumo 02: "How to Make Viral Animated Shorts Using Claude (Full Workflow)"

## 1. Ficha

- **Título:** How to Make Viral Animated Shorts Using Claude (Full Workflow)
- **Canal:** Mr omi (@mr_omix), cerca de 24,4 mil inscritos na época da coleta
- **URL:** https://youtu.be/OtbLL6OBNE4
- **Duração:** 11:52 (712 s), 1440p, 30 fps
- **Visualizações na coleta:** cerca de 1,57 milhão

**Objetivo do vídeo:** ensinar a usar o Claude para analisar uma referência de shorts animados frame a frame, criar um guia de estilo com números e reproduzir o estilo em um short próprio, feito em three.js no computador do criador, sem gerador de vídeo com IA.

## 2. Resumo do vídeo

O criador parte de dois shorts (um dele e um de referência) e mostra o método que usou para reproduzir o estilo: 2D nos personagens e 3D no mundo, com contornos de tinta preta, cores saturadas e câmera em movimento lento. Primeiro, pediu ao Claude que baixasse os 20 shorts mais recentes do canal de referência e os analisasse a 30 fps, em vez de amostrar alguns quadros. O Claude transcreveu o áudio em inglês, identificou a fórmula do roteiro (paradoxo na primeira frase, escalada, virada, desfecho) e mediu, com um script próprio, cortes, movimento de câmera, brilho, contraste e saturação. Depois, escolheu uma história nova (uma ponte que cai sob o passo de soldados em 1831), migrou a construção de Blender para three.js (renderizado quadro a quadro pelo Remotion) e comparou os quadros com os da referência usando 7 agentes de análise e 4 de reconstrução, cada um com sua própria cópia de arquivos. O vídeo também mostra os erros encontrados nos próprios apontamentos e, ao final, divulga um repositório gratuito com a "skill" que reúne as regras.

## 3. Ferramentas citadas

| Nome | Para que serve (segundo o vídeo) | Grátis/pago | Link |
|---|---|---|---|
| Claude (Claude Code, pela tela: modelo Opus) | Baixar os vídeos, transcrever áudio, medir frames, escrever o código e coordenar agentes | Pago (assinatura/uso) [inferido quanto ao modelo de cobrança] | não citado no vídeo |
| three.js | Construir o mundo 3D e os personagens com código, no navegador | Grátis (open source) | não citado no vídeo |
| Remotion | Transformar a cena three.js em vídeo quadro a quadro | Grátis para uso pessoal; licença para empresas [inferido] | não citado no vídeo |
| Blender | Primeira tentativa de modelagem 3D, depois abandonada para a cena | Grátis (open source) | não citado no vídeo |
| Modelos 3D gratuitos | 37 modelos (árvores, pedras, flores, barracas, carroça, moinho) | Grátis | não citados |
| Skill do criador (repositório GitHub) | Reúne regras, fluxo e cerca de 5.000 imagens para o Claude aprender o estilo | Grátis | https://github.com/mromidev/claude-animated-shorts (descrição do vídeo) |
| Comunidade Skool do criador | Mais skills e 3D realista | Pago | https://www.skool.com/mromi (descrição do vídeo) |

Observação: o vídeo cita ainda duas soluções concorrentes sem nome, uma vendida dentro de app (US$ 67/mês ou US$ 97 pelo pacote) e outra com alguns prompts.

## 4. Passo a passo do método (na ordem do vídeo)

**Passo 1. Escolher as referências (0:34 a 1:35)**
- O que fazer: reunir os 20 shorts mais recentes do estilo que se quer copiar.
- Como fazer: o criador pediu ao Claude que baixasse os 20 shorts do canal. A tela mostra uma pasta com os quadros extraídos e a ferramenta de visualização de arquivos. O vídeo não mostra o comando exato de download.

**Passo 2. Pedir análise a 30 fps, quadro a quadro (1:35 a 2:00)**
- O que fazer: obrigar o Claude a olhar todos os quadros, não uma amostra.
- Como fazer: o prompt descrito na fala foi, em essência: "watch all of them at 30 frames per second and check everything: the lighting, the contrast, the shadows, the movement, the effects, the cuts, everything." O resultado foi 20 shorts, cerca de 18 minutos e mais de 32.000 quadros, convertidos em um "rule book" (guia de estilo).
- Motivo dado no vídeo: pequenos detalhes (micro animações, pequenos movimentos de câmera, sombra e luz) só aparecem quadro a quadro.

**Passo 3. Decodificar o roteiro (1:46 a 3:00)**
- O que fazer: extrair a fórmula de roteiro dos shorts de referência.
- Como fazer: o Claude baixou a faixa de áudio original em inglês (e não a dublagem alemã que o YouTube entregou primeiro) e transcreveu os 20 vídeos. A fórmula identificada: paradoxo já na primeira frase, sem introdução; escalada; "pivô" com a razão real; desfecho; uma última linha que entrega a virada. Padrão observado: 14 dos 20 terminam a explicação com as mesmas duas palavras. Ritmo de cerca de 4 palavras por segundo, quase sem silêncio.

**Passo 4. Medir o visual com código, não com opinião (2:36 a 3:50)**
- O que fazer: pedir ao Claude um script de medição em vez de uma avaliação subjetiva.
- Como fazer: o Claude criou uma ferramenta própria:
  - cada 2 segundos de vídeo virou uma folha de contato com 60 quadros (549 no total);
  - rastreamento de câmera por correlação de fase (mede o deslocamento da imagem entre quadros);
  - detecção de cortes secos;
  - medição de brilho, contraste e saturação por plano.
- Resultado: a câmera quase parada em cerca de 80% dos quadros (o criador depois descobriu que estava errado, ver item 8). Estilo: personagens 2D iluminados como objetos 3D, mundo 3D com traço preto de quadrinho, cores muito saturadas, luz quente no início e azul noturno na explicação, 12 de 20 vídeos com zero ou um corte.
- Dica do criador: "Don't ask Claude what it thinks of a video. Make it measure."

**Passo 5. Escolher história própria, mas com a mesma fórmula (3:50 a 4:55)**
- O que fazer: manter iluminação, câmera, cortes e fórmula de roteiro, trocando o conteúdo.
- Como fazer: a primeira ideia (tempo que parece desacelerar em perigo) foi descartada porque um dos 20 shorts já tinha o mesmo experimento com 5,7 milhões de views. A escolhida: a ponte de 1831 com 74 soldados. O Claude checou data, número de soldados e profundidade do rio (2 pés) antes de escrever. O erro de fato virou piada: "Luckily, the river was only 2 ft deep. Unluckily, the river was only 2 ft deep."

**Passo 6. Teste de 5 segundos e troca de ferramenta (4:55 a 5:30)**
- O que fazer: fazer um teste curto antes da produção.
- Como fazer: um teste de 5 segundos com um personagem criado pelo Claude (um "courier"), prédios 3D gratuitos e nuvens cartoon. Problema: no terceiro movimento de câmera, a câmera atravessou o personagem. Em seguida, o criador lembrou que o estilo parecia 3D feito com código no navegador e o Claude confirmou pelos quadros. Migração: Blender para three.js, com render quadro a quadro pelo Remotion.

**Passo 7. Construir o mundo e os personagens em código (5:30 a 6:44)**
- O que fazer: montar a cena inteira por código.
- Como fazer, segundo o vídeo: 37 modelos 3D gratuitos (árvores, pedras, flores, barracas, carroça, moinho); texturas (grama, paralelepípedo, telhados, água) pintadas por código; 14 expressões de rosto; ponte com duas torres, correntes de ferro e tabuleiro de 5 m; 74 soldados em 4 colunas, com o balanço do passo aumentando até romper. Os contornos pretos foram feitos com um efeito que encontra as bordas da cena 3D e desenha uma linha preta sobre elas.
- Tempo: cerca de 1 hora após a troca, as 15 tomadas funcionavam (2025 quadros).

**Passo 8. Revisar quadros fixos antes do vídeo (6:00 a 6:44)**
- O que fazer: checar imagens paradas antes de renderizar a animação completa.
- Como fazer: o Claude revisou quadros fixos e achou três problemas: câmera dentro de uma casa, árvores em tom azul-esverdeado e uma corrente na frente dos rostos. A tela mostra o Claude revisando 18 quadros e corrigindo as tomadas 2, 8, 11, 12, 13, 14 e 15 (enquadramento, casas bloqueando lentes, correntes e "foot blobs" [descrição de tela, leitura parcial]).

**Passo 9. Comparar com a referência e pedir um ajuste amplo (6:44 a 7:35)**
- O que fazer: pôr um quadro próprio lado a lado com um da referência e pedir a análise.
- Como fazer: o prompt descrito: "The original is colorful, high contrast. It looks premium. Ours looks dull. So go analyze it frame by frame. Take your time. Use 10 agents if you have to. Just make it as close as you possibly can." Diferenças apontadas pelo Claude: contornos pretos em todo o mundo, cores ousadas com sombras azuis longas e pretos profundos, madeira e pedra pintadas à mão, fundo desfocado para destacar o personagem, cabeças em formato de ovo e membros finos (a referência tem corpo de cerca de 3,5 cabeças de altura).

**Passo 10. Montar a equipe de agentes (7:35 a 8:35)**
- O que fazer: dividir a análise e a reconstrução entre agentes.
- Como fazer: o criador pediu 10 agentes; o Claude usou 12.
  - 7 agentes de análise: cor, contornos pretos, luz e sombra, texturas, personagens, profundidade e enquadramento, movimento (câmera e personagens). Cada um colocava quadros da referência lado a lado com os próprios e media a diferença.
  - 1 agente para o som.
  - 4 agentes de reconstrução: câmera, mundo, personagens e acabamento final.
- Regra para não quebrar o trabalho: cada agente recebeu uma cópia própria do projeto e era o único dono dos seus arquivos. Ao final, o Claude juntou tudo arquivo por arquivo.
- Tempo total dado pelo criador: 10 horas para aprender o estilo e produzir o vídeo final.

**Passo 11. Ler os resultados dos agentes (8:35 a 9:44)**
- Achados medidos: contornos pretos em quase 3 de cada 4 bordas na referência e zero no resultado (o efeito de contorno existia, mas o desfoque rodava na mesma etapa e o apagava); câmera que avançava em 3 quadros contra cerca de 23 quadros de movimento suave na referência (entrada e saída lentas); ausência de preto puro na referência (sombras do pôr do sol roxas, as do criador marrons); personagens de menos de 3 cabeças de altura contra cerca de 3,5, e braços e pernas 5 vezes mais grossos.
- Correção de apontamentos próprios: a análise de 38 cabeças mostrou que a referência tinha cabeças mais redondas (as em formato de ovo eram as do criador). A câmera não estava parada em 80% dos quadros: estava em movimento em 65%, com avanço lento que a ferramenta de medição não detectava.

**Passo 12. Empacotar tudo como skill gratuita (9:44 a fim)**
- O criador reuniu as regras, as correções e o fluxo como uma skill do Claude, no GitHub, com cerca de 5.000 imagens. Afirma que o usuário só precisa instalar e começar. O vídeo não mostra o comando de instalação.

## 5. Dicas e regras para o melhor resultado

- **Peça quadro a quadro (30 fps), não uma amostra.** Porque os detalhes que dão realismo (micro movimentos, luz, sombra) só aparecem em quadros individuais.
- **Peça medição, não opinião.** "You can't recreate an opinion. You can recreate a number." Porque números permitem reproduzir e comparar o estilo.
- **Transcreva o áudio original, não a dublagem.** Porque a dublagem não tem a fórmula de roteiro da versão original.
- **Use a fórmula de roteiro da referência com um tema novo.** Porque o formato (paradoxo, escalada, virada) é o que se repete entre os vídeos de sucesso.
- **Verifique o tema antes de escrever.** Porque o Claude achou fatos (data, número de soldados, profundidade do rio) que viraram humor, e porque checou se o tema já tinha sido feito por outro short.
- **Faça um teste curto antes da produção completa.** Porque o teste de 5 segundos revelou problemas de câmera (atravessar o personagem) antes de gastar horas.
- **Revise quadros fixos antes de renderizar o vídeo.** Porque assim se pegam problemas de câmera dentro de objetos, cor e elementos bloqueando o rosto sem gastar render.
- **Compare lado a lado com a referência e peça análise por tema.** Porque sem comparação o Claude não sabia por que o resultado parecia "barato". Com comparação, achou diferenças concretas.
- **Ao usar vários agentes, divida os arquivos, não só as tarefas.** Porque agentes trabalhando no mesmo arquivo se quebram. Cada um com cópia própria e dono dos seus arquivos evita o conflito, e a junção final é feita arquivo por arquivo.
- **Confira as conclusões dos agentes e dos seus próprios apontamentos.** Porque, no vídeo, dois apontamentos do criador estavam errados (formato de cabeça e câmera parada) e só a medição mostrou.

## 6. Erros a evitar citados no vídeo

- Deixar o Claude analisar o vídeo sem exigir todos os quadros: ele "grabs a few here and there" e perde detalhes.
- Basear a análise em impressão ("ours looked cheap") sem números.
- Começar a produção sem teste de 5 segundos: a câmera atravessou o personagem no terceiro movimento.
- Renderizar sem revisar quadros fixos: câmera dentro de casas, árvores com cor errada e corrente na frente dos rostos.
- Deixar um efeito apagar outro: o efeito de contorno preto foi anulado pelo desfoque rodando na mesma etapa.
- Confiar em uma medição que não enxerga movimentos lentos: o rastreador marcou câmera quase parada em 80% dos quadros, quando ela se movia em 65%.
- Confiar nos próprios apontamentos sem checar: o formato de cabeça estava invertido.
- Pôr vários agentes no mesmo arquivo: eles quebram o trabalho uns dos outros.

## 7. Como aplicar isso aos vídeos de uma imobiliária

1. **Cardápio do imóvel 9:16 (cortes rápidos, texto e medição).** Reunir 10 a 20 vídeos de imóveis de alto desempenho no estilo desejado e pedir a análise quadro a quadro (iluminação, cortes, ritmo de texto, enquadramento). Usar a medição por número (ritmo de cortes por segundo, brilho e contraste) para padronizar os cortes do cardápio.
2. **Roteiro com fórmula, não com descrição.** Extrair a fórmula de abertura, desenvolvimento e fechamento dos vídeos de referência e aplicá-la a cada imóvel (ex.: uma frase de contraste na abertura: "tem 120 m² e custa menos que um apartamento de 60 m² no centro" [exemplo meu, não do vídeo]). Checar todos os dados do imóvel (metragem, valor, bairro) antes de escrever, como o criador fez com a data e o número de soldados.
3. **Dono apresentando o imóvel.** Para vídeos com o proprietário, usar a mesma lógica: teste curto de 5 segundos antes de gravar a versão completa, revisar os quadros de enquadramento (sem objetos bloqueando o rosto ou o imóvel) e comparar lado a lado com uma referência aprovada. [Inferido: o vídeo trata de animação 3D, não de gravação com pessoas.]
4. **Vídeo educativo animado (ex.: financiamento, ITBI, documentação).** O formato do vídeo (fato curioso, paradoxo, virada, explicação) funciona para temas educativos. Verificar cada número e fato (taxas, prazos, percentuais) antes do roteiro. [Inferido: aplicação ao setor imobiliário é sugestão, não do vídeo.]
5. **Separar o trabalho em partes com arquivos próprios.** Se a produção for feita com ajuda de IA em vários blocos (cenas, legendas, áudio), definir um dono para cada arquivo, como no vídeo, para não sobrescrever o trabalho.
6. **Não tratar a skill pronta como solução definitiva.** O criador diz que a skill foi feita para o estilo dele (shorts de animação). Para imóveis, a referência e o estilo precisariam ser recriados com os vídeos aprovados pela imobiliária. [Inferido]

## 8. Afirmações duvidosas ou promessas exageradas

- **"Ninguém dá esse resultado" e "I couldn't find a single tutorial that gets this close."** Afirmação do criador, sem comparação apresentada. Não foi possível verificar.
- **"You're going to get all of that for completely free" e "the output should be as polished as it gets".** Promessa de resultado. O próprio vídeo mostra que a primeira versão saiu "barata" e precisou de vários ajustes.
- **"Here's the tip... don't ask Claude what it thinks... make it measure".** Ponto útil, mas o próprio criador mostra que a medição também pode errar (câmera parada em 80% contra 65% real). A medição precisa ser validada.
- **Números de ganho em views e no canal.** Os 29 milhões e 200 milhões de views citados na abertura são do canal ou de terceiros, não verificados. O canal tinha cerca de 24 mil inscritos na coleta, o que indica que as views vieram de alcance grande e não de comunidade própria [inferido].
- **Afirmações sobre concorrentes** (preço de US$ 67 e US$ 97, "tutoriais que vendem"): não verificadas.
- **Custo e tempo.** O vídeo cita 10 horas de trabalho com o Claude, mas não informa o custo de uso de IA, o número de tentativas nem o tempo gasto em renders. Não dá para estimar o custo real.
- **"Free skill".** O link é gratuito na descrição, mas o criador também vende uma comunidade paga com mais skills e 3D realista. O vídeo não explica o que a skill cobre além de regras e 5.000 imagens.
- **Os dois shorts da abertura** são apresentados como comparação de mérito, sem método explicado.
