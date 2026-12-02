# Resumo 03: Vídeos animados 3D com Claude Code (sem gerador de vídeo pago)

## 1. Ficha

- **Título:** I Made VIRAL Animation Videos Using Claude Code (FREE Plugin)
- **Canal:** Grow With Kaz
- **URL:** https://www.youtube.com/watch?v=3tpaWHaiLQ8
- **Duração:** 10:01 (601 s)
- **Publicado em:** 04/11/2026 (no metadado; 626.994 visualizações na data de extração)
- **Objetivo do vídeo:** ensinar a criar vídeos animados em 3D (estilo "faceless" para YouTube) usando Claude Code, Three.js e Remotion, com um plugin/skill próprio do autor e um prompt-mestre para gerar ideias e roteiros.
- **Base da transcrição:** legenda automática em inglês (YouTube), lida inteira. Os trechos de tela foram conferidos em quadros extraídos do vídeo.

## 2. Resumo do vídeo

O autor mostra um fluxo para produzir vídeos de YouTube com animação 3D sem usar geradores de vídeo com IA pagos. Ele usa o Claude Code para instalar Three.js (animações 3D) e Remotion (legendas, áudio e renderização final), instala um plugin de animação que ele mesmo montou a partir de screenshots de vídeos de referência, e usa um prompt-mestre para gerar 10 ideias de vídeo e um roteiro. O roteiro é dividido em partes, cada parte vira narração no ElevenLabs, e a narração é enviada ao Claude, que gera a animação correspondente. Ele diz que o vídeo final de cerca de 6 minutos ficou pronto em uma hora (cerca de 45 minutos). Na parte final, recomenda escolher um nicho amplo, achar um subnicho e manter um estilo reconhecível.

## 3. Ferramentas citadas

| Nome | Para que serve (segundo o vídeo) | Grátis / pago | Link |
|---|---|---|---|
| Claude Code | Executa toda a instalação, geração de roteiro e de animação | Pago (assinatura ou uso). O vídeo diz que Claude Code e os serviços de voz "podem ter limites de uso ou custos" (descrição) | Não consta |
| Three.js | Animações 3D | Não foi dito explicitamente. [inferido] Biblioteca open source, grátis | Não consta |
| Remotion | Legendas, áudio e renderização do vídeo final | Não foi dito explicitamente. [inferido] Grátis para uso pessoal, com licença para uso comercial | Não consta |
| Plugin/skill de animação do autor | Gera animações no estilo do vídeo a partir do roteiro e da narração | Grátis, segundo a descrição | https://shorturl.at/QafQ4 (mesmo link do prompt-mestre na descrição) |
| Prompt-mestre do autor | Gera 10 ideias de vídeo e o roteiro | Grátis, segundo a descrição | https://shorturl.at/QafQ4 |
| ElevenLabs | Narração (voz) das partes do roteiro | Pago com plano gratuito de teste? Não foi dito. O vídeo diz que o link da descrição pode dar desconto | https://try.elevenlabs.io/axy9kpsgs2if |
| Higgsfield | Citado como exemplo de gerador de vídeo com IA caro. Não é usado | Pago (segundo o autor) | Não consta |

Canais citados como exemplo de estilo (não são ferramentas): Rick's Clips, Ifverse e Capital Case.

## 4. Passo a passo do método (na ordem do vídeo)

**Passo 1. Ver o estilo e o conceito (0:00 a 1:21)**
- O que fazer: entender o formato. Canais novos usam animações 3D com visual parecido e alcançam muitas visualizações (o autor cita um vídeo com mais de 4,6 milhões).
- Como: o autor diz que pegou vários vídeos desse estilo, tirou prints de cenas diferentes e usou essas referências para montar o plugin. O plugin "faz o trabalho de programação, técnica de animação e reprodução do visual".

**Passo 2. Instalar Three.js e Remotion pelo Claude Code (1:21 a 2:11)**
- O que fazer: pedir ao Claude Code que instale e configure tudo.
- Como: abrir o Claude Code e digitar um pedido. O quadro em 1:55 mostra o pedido digitado: "I want to create 3D animated videos. For that, I need Three.js for 3D animations and Remotion for captions, audio, and video rendering." A fala complementa: "Please install and set up everything I need." Não é preciso instalar nada manualmente.

**Passo 3. Baixar e instalar o plugin de animação (2:11 a 3:04)**
- O que fazer: baixar o plugin (link na descrição), enviar o arquivo .zip ao Claude e pedir a instalação.
- Como: o autor diz "upload the zip file to Claude and ask it to install the plugin and use it for the next steps". O texto exato do pedido não foi mostrado. [inferido] Basta anexar o .zip no chat e pedir a instalação.
- Observação de tela: um quadro (em 2:55, aprox.) mostra uma tela de chat com a skill renomeada para "Growkaz" e o pedido "install this". O nome na tela não é o mesmo que o autor fala.

**Passo 4. Escolher o nicho e gerar 10 ideias (3:04 a 3:27)**
- O que fazer: usar o prompt-mestre para gerar ideias.
- Como: copiar o prompt-mestre (link da descrição), colar no Claude e executar. Ele gera 10 ideias para o nicho. Escolha uma e envie de volta no chat. O texto do prompt-mestre não aparece na transcrição nem na tela. Não o invente, use o arquivo do link.
- Nicho usado no exemplo: dinheiro (money).

**Passo 5. Definir duração e gerar o roteiro (3:27 a 3:58)**
- O que fazer: informar a duração.
- Como: o Claude pergunta o tamanho do vídeo. O autor escolhe 6 minutos, "um bom ponto de partida", e o roteiro é gerado. O roteiro mostrado tem marcações do tipo [VISUAL], [NARRATOR], [ON SCREEN] e [CUTAWAY], com tempos como "0:35-1:25". Esse formato aparece na tela.

**Passo 6. Dividir o roteiro e gerar a narração (3:58 a 4:17)**
- O que fazer: dividir o roteiro em três partes e gerar a voz de cada uma.
- Como: o autor divide o roteiro em 3 partes e gera a narração no ElevenLabs (falado como "11 Labs"). Na tela aparece o ElevenLabs em Text to Speech, com o modelo Eleven v3, o texto colado e o controle de estabilidade. O autor não explica por que dividir em três partes. [inferido] Isso facilita trabalhar por trecho e revisar.

**Passo 7. Enviar a narração ao Claude e gerar a animação (4:17 a 4:24)**
- O que fazer: enviar o áudio da primeira parte ao Claude e pedir a animação com a skill instalada.
- Como: "upload it to Claude and ask it to generate the 3D animated video using the custom skill we installed earlier." O texto exato do pedido não foi mostrado. Depois, repetir para as partes seguintes (o autor diz "let Claude generate the rest of the animations").

**Passo 8. Revisar a parte gerada (4:24 a 5:38)**
- O que fazer: assistir o trecho gerado e verificar.
- Como: o autor vê a primeira parte renderizada (ele fala do exemplo de "$75.000 por ano" e do estudo de felicidade com renda). Quando algo não agrada, ele pede ao Claude alternativas.

**Passo 9. Trocar o visual dos personagens (5:38 a 6:43)**
- O que fazer: se o estilo ou as cores não agradarem, pedir outros desenhos de personagem.
- Como: o pedido exato, visível na tela em 5:46: "Can you suggest some unique character designs with more details? I also need visual examples so I can see what each style looks like." O Claude devolve opções (bonecos palito e personagens humanoides mais detalhados).

**Passo 10. Finalizar a produção (6:43 a 7:39)**
- O que fazer: enviar as partes de narração restantes e pedir a geração de todas as animações.
- Como: adicionar as narrações que faltam, pedir a geração e revisar o vídeo completo. O autor diz que levou cerca de 45 minutos, do começo ao fim, para o vídeo completo.

**Passo 11. Escolher o nicho certo (7:39 a 9:16)**
- O que fazer: definir um nicho amplo e depois um subnicho.
- Como: o autor cita psicologia, autoaperfeiçoamento, finanças (por exemplo, "por que as pessoas continuam sem dinheiro" e "como a inflação afeta o dia a dia"), história, ciência e cenários "e se". Sugere escolher um nicho amplo, achar um subnicho e construir o canal em torno dele.

## 5. Dicas e regras para o melhor resultado

- **Escolha um nicho e depois um subnicho.** Porque isso ajuda a criar um estilo reconhecível e dá ao público um motivo para voltar.
- **Não publique conteúdo aleatório só porque a ferramenta permite.** Porque "just because you can create these videos doesn't mean you should start making random content".
- **Não copie o que todos já fazem.** Porque é possível mudar personagens, cores e estilo visual. O autor diz que o prompt-mestre não prende a um estilo só.
- **Peça exemplos visuais antes de escolher o personagem.** Porque o pedido com "visual examples" permite ver cada estilo antes de decidir.
- **Revise a primeira parte antes de gerar as seguintes.** Porque o autor faz isso no vídeo (ele assiste o trecho antes de continuar). [inferido] Um erro no início tende a se repetir nas partes seguintes.
- **A IA é uma ferramenta.** Porque o que faz o canal se destacar são a ideia, a narrativa e a forma de apresentar, segundo o autor.

## 6. Erros a evitar citados no vídeo

- Começar a criar conteúdo aleatório sem escolher um nicho (o autor diz explicitamente).
- Copiar o que os outros já fazem em vez de criar um subnicho próprio (o autor sugere evitar).
- O vídeo não cita outros erros de forma explícita.

## 7. Como aplicar isso aos vídeos de uma imobiliária

1. **Cardápio do imóvel em 9:16.** Use o mesmo fluxo para montar uma ficha animada vertical com preço, área, quartos e bairro, com o Remotion em composição 9:16 [inferido]. Uma única ficha-modelo pode ser reaproveitada e mudar só os dados de cada imóvel.
2. **Dono apresentando o imóvel.** O método do vídeo é de narração gerada por IA. Para um dono que aparece falando, [inferido] use o áudio real dele como narração (no lugar do ElevenLabs), divida em partes e peça ao Claude para montar sobreposições animadas (números, mapas, destaques) sobre a gravação. Isso mantém a autenticidade.
3. **Vídeo educativo animado.** Siga a lógica do nicho de finanças do vídeo. Exemplos adaptados ao setor: "quanto de renda preciso para financiar um imóvel", "como a inflação mexe no aluguel", "o que muda entre financiar e pagar à vista". Uma pergunta por vídeo.
4. **Gere ideias com o prompt-mestre usando "mercado imobiliário" como nicho.** Peça 10 ideias e depois reduza o roteiro para 60 a 90 segundos, que é o formato de shorts e reels [inferido].
5. **Padronize o personagem da marca.** Use o pedido de "character designs" para escolher um único personagem (corretor ou mascote) e mantê-lo em todos os vídeos. Isso cria reconhecimento, como o vídeo recomenda para subnichos.
6. **Cheque as regras antes de publicar.** Afirmações sobre preço, rentabilidade, valorização ou financiamento precisam ser verificadas, e a publicidade imobiliária tem regras do setor (CRECI, CONAR) [inferido]. Não use o roteiro gerado sem revisão.

## 8. Afirmações duvidosas ou promessas exageradas

- **"Sem gastar um único dólar em outra IA."** O próprio vídeo usa o Claude Code (pago) e o ElevenLabs (pago), e a descrição avisa que podem ter custos ou limites. A afirmação vale só para o gerador de vídeo.
- **"Os criadores vendem esse método por centenas de dólares."** Não há prova no vídeo. O autor diz que vai mostrar o processo de graça.
- **"Um vídeo com mais de 4,6 milhões de visualizações."** Mostra um caso de sucesso, não a média. Canais novos podem não repetir o resultado. O autor fala em "several channels doing this successfully", sem dados.
- **"Não precisa saber programar nem animação profissional."** Plausível para o fluxo descrito, mas o vídeo mostra o uso do plugin pronto, não a criação de um estilo do zero.
- **"Cerca de 45 minutos para o vídeo inteiro."** Tempo de um caso específico, sem informar o tamanho da equipe, o número de revisões e o tempo de renderização.
- **"Recriar o estilo frame a frame."** O autor diz que o plugin foi feito a partir de screenshots. A correspondência com o original é afirmada pelo autor, não demonstrada.
- **Afirmação de saúde financeira no roteiro de exemplo.** O roteiro usa um estudo de 2010 sobre renda e felicidade (Kahneman e Deaton) e uma reanálise posterior. Antes de usar um tema desses em vídeo, confira a fonte original. Não avaliei o mérito científico.
- **"Qualquer nicho."** Afirmação do autor. Ele mesmo recomenda escolher um nicho e um subnicho.
