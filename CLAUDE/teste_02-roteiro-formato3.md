# "Não assina antes de ver isso" — roteiro formato 3 (animado) · v2

**Tema:** escuro (custos e contrato) · **Duração:** ~50 s · **1080×1920** · **Voz:** só a do dono, com legenda · **Som:** música baixa contínua do início ao fim + efeitos curtos quando as peças aparecem

| # | Cena 3D (e como ela liga com a próxima) | Título na tela (palavra-chave em dourado) | Fala do dono |
|---|---|---|---|
| 1 | `casa` já montada, câmera de fora da loja **avançando devagar** até a porta | — (só a legenda) | "Você assinaria o aluguel de uma loja sem saber se pode abrir ela ali?" |
| 2 | mesma `casa`, a câmera continua avançando; o título entra por cima | 3 ERROS ANTES DE ALUGAR UM **PONTO COMERCIAL** | "Muita gente assina. E esse nem é o erro mais caro." |
| 3 | a câmera **passa pela porta** e cai na `linhaDoTempo`, que corre na mesma direção (da esquerda pra direita): Achar o ponto → **Viabilidade** → Assinar → Alvará → Abrir | 1. CONSULTE A **VIABILIDADE** ANTES | "O primeiro é justamente esse: fechar o contrato sem checar se a sua atividade é permitida no endereço. Antes de assinar, pede a consulta de viabilidade na Prefeitura. Se o alvará não sair, você fica com o aluguel pra pagar e a porta fechada." |
| 4 | o último marco da linha ("Abrir") vira a primeira barra do `grafico`, que vai somando: Aluguel R$ 5.000 → +Condomínio R$ 6.200 → +IPTU R$ 6.800 → +Seguro R$ 7.000 | 2. ALUGUEL R$ 5 MIL → **CUSTO REAL R$ 7 MIL** · nota: *exemplo ilustrativo* | "E mesmo com o alvará liberado, tem a conta. O segundo erro é olhar só o valor do aluguel. No comercial, condomínio, IPTU e seguro geralmente ficam com você. Aqueles 5 mil viram uns 7 fácil." |
| 5 | a câmera sobe acima da barra mais alta e **desce de volta na `casa`**, agora por dentro, bem perto (o imóvel onde se investe) | 3. REFORMA E **BENFEITORIAS** NO CONTRATO | "Agora, o que mais pesa é o terceiro: começar a reforma sem combinar no contrato quem paga e o que fica no imóvel quando você sair. Sem isso por escrito, você investe pesado e pode sair sem nada." |
| 6 | a câmera se afasta da `casa` até ver a loja inteira (fecha o círculo com a abertura) | CONFERIR ANTES SAI BARATO. **DESCOBRIR DEPOIS** SAI CARO. | "Nem todo ponto tem esses problemas. Mas conferir antes sai barato. Descobrir depois sai caro." |
| 7 | bloco `#cta` (sem logo, a logo fica pra vinheta) | Salva 📌 · Direct: **PONTO** · [@ da Pinciara] | "Salva esse vídeo e manda pra quem tá procurando ponto. E se quiser ajuda pra escolher o seu, me chama no direct com a palavra PONTO." |
| 8 | `vinheta` (3 s) como assinatura de fechamento | — | — |

Os tempos de cada bloco saem do áudio novo. Não deixe pausa entre um bloco e outro: a troca de cena acontece em cima da frase de ponte ("E mesmo com o alvará liberado…", "Agora, o que mais pesa…").

## Legendas
- **Mais baixas:** a base da legenda desce de ~72% para ~79% da altura (`bottom: 540px` → `bottom: 400px`). Abaixo disso a interface do Reels/TikTok começa a cobrir.
- **Em pedaços curtos, não em frase inteira:** de 2 a 4 palavras por vez, sempre em uma linha só, trocando no ritmo da fala (pelo tempo de cada palavra do .srt). A palavra-chave do trecho fica em dourado (viabilidade, 7 mil, reforma, PONTO).
- O `gerar_voz.py` deve gerar o .srt por palavra (só `WordBoundary`) para dar esse tempo.

## Como os takes ficam ligados
- **Uma câmera só, sempre andando pra frente:** cada cena termina no movimento em que a próxima começa (porta → linha do tempo → barra do gráfico → loja por dentro → loja inteira). Nada de corte seco para uma cena parada.
- **A loja é o fio do vídeo:** abre na loja, volta pra ela no erro 3 e fecha nela antes do CTA.
- **Os títulos não somem e reaparecem:** o título sai pela esquerda e o próximo entra pela direita, no mesmo lugar, na mesma direção da linha do tempo.
- **Frases de ponte na fala:** cada erro começa ligado ao anterior, em vez de "Erro 1:", "Erro 2:", "Erro 3:".
- **Música contínua** por baixo de tudo, sem cortar entre os blocos.

## O que mudou em relação à v1
- Vídeo abre com uma pergunta direta (gancho), sem vinheta antes.
- A vinheta foi para o final, como assinatura, e a logo saiu do CTA para não aparecer duas vezes seguidas.
- Fala reescrita em tom de conversa: sem "Erro 1/2/3:" no começo das frases e com ponte entre os erros.
- Legendas mais baixas e em pedaços curtos.
- Cenas ligadas por movimento de câmera contínuo, com a loja abrindo, voltando e fechando o vídeo.

## Pendências antes de gravar a voz
- Nome oficial da consulta em Niterói: não confirmei em fonte oficial. Até lá, a fala fica genérica ("consulta de viabilidade na Prefeitura").
- Valores do exemplo de custo para o bairro do vídeo.
- @ oficial da Pinciara para o CTA.
- Duração: com a voz sintética a v1 deu 67 s. A fala nova é um pouco mais curta, mas deve ficar perto de 50 s, não 40. Se precisar de 40, o corte mais fácil é a frase "Nem todo ponto tem esses problemas."
