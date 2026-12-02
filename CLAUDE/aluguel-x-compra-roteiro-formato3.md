# "Aluguel é dinheiro jogado fora?" — roteiro formato 3 (animado) · v3 (tempos medidos para 90–120 s)

**Tema:** escuro (dinheiro) · **Duração:** **~112 s** medidos (109 s de fala com `pt-BR-AntonioNeural` a +5% + 3 s de vinheta) · `data-duration` do `#root` = 112 · **1080×1920** · **Voz:** só a do dono, com legenda · **Som:** música baixa contínua do início ao fim + efeitos curtos quando as peças aparecem

**Fio do vídeo:** o apartamento de R$ 500 mil. Abre nele, os números saem dele, a decisão volta para dentro dele e o vídeo fecha nele.

| # | Tempo aprox. | Cena 3D (e como ela liga com a próxima) | Título na tela (palavra-chave em dourado) | Fala do dono |
|---|---|---|---|---|
| 1 | 0–8,3 s | `casa` já montada, câmera de fora **avançando devagar** em direção à fachada | — (só a legenda) | "Aluguel é dinheiro jogado fora? Olha… eu escuto isso quase todo dia. E a resposta sincera é: depende." |
| 2 | 8,3–18,8 s | mesma `casa`, a câmera continua avançando; uma etiqueta "R$ 500 mil" sobe da fachada | ALUGAR OU COMPRAR: **QUANDO VALE A PENA** | "Vamos fazer essa conta juntos. Pensa num apartamento de quinhentos mil reais. Pra morar nele de aluguel, você paga mais ou menos dois mil e duzentos por mês." |
| 3 | 18,8–36,3 s | **3a (~6 s)** a etiqueta "R$ 500 mil" desce e vira a 1ª barra do `grafico` (Aluguel R$ 2.200) · **3b (~6 s)** a câmera desliza pra direita e sobe a barra da 1ª parcela (R$ 4.400) · **3c (~6 s)** a barra da parcela **se divide**: R$ 900 amortização (dourado) + R$ 3.500 juros (grafite), câmera aproxima dos juros | PARCELA R$ 4.400 → **R$ 3.500 SÃO JUROS** · nota: *exemplo ilustrativo* | "Agora, se você comprar… dando vinte por cento de entrada e financiando o resto, a primeira parcela fica em torno de quatro mil e quatrocentos. Só que repara numa coisa: desse valor, uns três mil e quinhentos são só juros. E juro, assim como o aluguel, não volta pro seu bolso." |
| 4 | 36,3–55,9 s | **4a (~7 s)** a câmera segue pra direita e sobe a barra ITBI + cartório (~R$ 20 mil, uma vez) · **4b (~6 s)** sobe a barra "entrada parada" (R$ 100 mil sem render) · **4c (~7 s)** a câmera recua até ver todas as barras: aluguel de um lado, juros + custos do outro | A CONTA CERTA: ALUGUEL x **JUROS + CUSTOS** | "E não para por aí. Na hora de comprar, ainda tem ITBI e cartório, coisa de uns vinte mil reais. Sem contar que os cem mil da entrada deixam de render numa aplicação. Então a comparação certa não é aluguel contra parcela, tá? É aluguel contra juros, taxas… e o que o seu dinheiro deixa de ganhar." |
| 5 | 55,9–73,4 s | **5a (~6 s)** a câmera segue pra direita e cai na `linhaDoTempo`: 1 ano → 3 anos → **5 anos** → 10 anos → 20 anos · **5b (~6 s)** os marcos de 1 e 3 anos acendem com "ALUGAR" · **5c (~6 s)** a câmera passa devagar pelo marco de 5 anos (o ponto de virada) | POUCO TEMPO? **ALUGAR** COSTUMA GANHAR | "E aí, o que pesa mesmo nessa decisão é o tempo. Se existe chance de você mudar de cidade, de emprego, ou de a família crescer nos próximos anos, alugar costuma sair mais barato. E ainda te deixa livre. Os custos da compra simplesmente não têm tempo de se pagar." |
| 6 | 73,4–89,5 s | **6a (~8 s)** a linha continua; 10 e 20 anos acendem com "COMPRAR" · **6b (~8 s)** o último marco **abre na `casa` por dentro**, bem perto, câmera andando pelo ambiente | MUITOS ANOS E RENDA ESTÁVEL? **COMPRAR** COMEÇA A VALER | "Agora, se a ideia é ficar muitos anos, se a sua renda é estável, e você consegue dar a entrada sem zerar a reserva… aí sim, a compra começa a fazer sentido. A parcela vai ficando mais leve com o tempo, o imóvel é seu, e você reforma do jeito que quiser." |
| 7 | 89,5–100,6 s | a câmera recua de dentro da `casa` até ver o prédio inteiro (fecha o círculo com a abertura) | NÃO É JOGAR FORA. **É FAZER A CONTA.** | "Então não, aluguel não é dinheiro jogado fora. Mas comprar também nem sempre é o melhor negócio. O segredo é fazer a conta com o seu prazo e a sua renda, antes de decidir." |
| 8 | 100,6–108,8 s | bloco `#cta` (sem logo, a logo fica pra vinheta) | Salva 📌 · Direct: **CONTA** · @pinciaraimoveis | "Salva esse vídeo pra fazer essa conta com calma depois. E se quiser ajuda pra comparar o seu caso, me chama no direct com a palavra CONTA." |
| 9 | 108,8–111,8 s | `vinheta` (3 s) como assinatura de fechamento | — | — |

Os tempos acima foram **medidos** gerando a fala de cada bloco com a mesma voz do `gerar_voz.py` (edge-tts, `pt-BR-AntonioNeural`, +5%). Blocos de mais de 10 s foram quebrados em movimentos de 6 a 8 s (3a, 3b…) dentro da mesma câmera contínua, para a cena não ficar parada no ritmo calmo da marca. Quando o áudio definitivo existir, os tempos finais saem dele. Sem pausa entre blocos: a troca de cena acontece em cima da frase de ponte ("Agora, se você comprar…", "E não para por aí.", "E aí, o que pesa mesmo…", "Agora, se a ideia é ficar…", "Então não…").

## Texto para a dublagem (colar direto na IA)

Aluguel é dinheiro jogado fora? Olha… eu escuto isso quase todo dia. E a resposta sincera é: depende.

Vamos fazer essa conta juntos. Pensa num apartamento de quinhentos mil reais. Pra morar nele de aluguel, você paga mais ou menos dois mil e duzentos por mês.

Agora, se você comprar… dando vinte por cento de entrada e financiando o resto, a primeira parcela fica em torno de quatro mil e quatrocentos. Só que repara numa coisa: desse valor, uns três mil e quinhentos são só juros. E juro, assim como o aluguel, não volta pro seu bolso.

E não para por aí. Na hora de comprar, ainda tem ITBI e cartório, coisa de uns vinte mil reais. Sem contar que os cem mil da entrada deixam de render numa aplicação. Então a comparação certa não é aluguel contra parcela, tá? É aluguel contra juros, taxas… e o que o seu dinheiro deixa de ganhar.

E aí, o que pesa mesmo nessa decisão é o tempo. Se existe chance de você mudar de cidade, de emprego, ou de a família crescer nos próximos anos, alugar costuma sair mais barato. E ainda te deixa livre. Os custos da compra simplesmente não têm tempo de se pagar.

Agora, se a ideia é ficar muitos anos, se a sua renda é estável, e você consegue dar a entrada sem zerar a reserva… aí sim, a compra começa a fazer sentido. A parcela vai ficando mais leve com o tempo, o imóvel é seu, e você reforma do jeito que quiser.

Então não, aluguel não é dinheiro jogado fora. Mas comprar também nem sempre é o melhor negócio. O segredo é fazer a conta com o seu prazo e a sua renda, antes de decidir.

Salva esse vídeo pra fazer essa conta com calma depois. E se quiser ajuda pra comparar o seu caso, me chama no direct com a palavra CONTA.

**Por que está escrito assim:**
- Números por extenso ("quinhentos mil", "vinte por cento"): a voz sintética lê "R$ 500.000" e "20%" de jeito robótico.
- Reticências (…) marcam uma pausa curta de quem está pensando; vírgulas marcam respiração. Cada parágrafo é um bloco: deixe a IA fazer uma pausa leve entre eles, sem silêncio longo.
- Marcas de conversa ("Olha…", "tá?", "repara numa coisa", "aí sim") para soar como o dono falando, não como locução de banco. Uma por bloco, no máximo.
- Se a voz soletrar "ITBI" de forma estranha, troque por "imposto de transmissão".

## De onde saem os números (exemplo ilustrativo)
- Apartamento: R$ 500.000. Aluguel: ~0,44% ao mês = R$ 2.200.
- Entrada 20% = R$ 100.000. Financiado R$ 400.000 em 35 anos (420 meses), SAC, ~11% ao ano (~0,87% ao mês).
- 1ª parcela: amortização 400.000 ÷ 420 ≈ R$ 952 + juros 400.000 × 0,87% ≈ R$ 3.490 → ≈ R$ 4.440, sem seguros e taxa.
- ITBI + escritura/registro: ~4% do valor ≈ R$ 20.000.

## Legendas
- Base em ~79% da altura (`bottom: 400px`).
- Pedaços de 2 a 4 palavras, uma linha, no tempo de cada palavra (.srt por `WordBoundary`).
- Palavra-chave em dourado: jogado fora, 500 mil, juros, 20 mil, tempo, alugar, comprar, conta, CONTA.

## Como os takes ficam ligados
- **Uma câmera só, sempre andando pra frente / pra direita:** fachada → etiqueta de preço → barras → linha do tempo → apartamento por dentro → prédio inteiro.
- **O apartamento é o fio:** abre, gera os números, recebe a decisão e fecha o vídeo.
- **Títulos** saem pela esquerda e o próximo entra pela direita, no mesmo lugar.
- **Música contínua** por baixo de tudo.

## Pendências antes de gravar a voz
- **Conferir em fonte oficial:** taxa de financiamento atual (Caixa/bancos, dez/2026), alíquota de ITBI de Niterói e custo de escritura/registro. Se mudarem, ajustar parcela, juros e "uns 20 mil".
- **Aluguel de ~0,44% ao mês:** confirmar com o que a Pinciara vê no bairro escolhido para o exemplo.
- Nota "exemplo ilustrativo" fica na tela nos blocos 3 e 4 (números de financiamento são regrados; não prometer economia).

## Margem para ficar entre 90 e 120 s
Com a voz sintética o vídeo fica em ~112 s (8 s de folga). A voz real do dono costuma ser mais lenta. Se o áudio final sair de outro tamanho:

- **Passou de 120 s:** corte nesta ordem (cada corte sai inteiro, sem quebrar a ponte entre blocos):
  1. "E ainda te deixa livre." (bloco 5) — ~1,5 s
  2. "Olha… eu escuto isso quase todo dia." (bloco 1) — ~2,5 s
  3. "Sem contar que os cem mil da entrada deixam de render numa aplicação." (bloco 4) e trocar o fim do bloco por "É aluguel contra juros e taxas." — ~5 s (a barra "entrada parada", 4b, sai junto)
  4. Usar `rate="+10%"` no edge-tts — ~5 s a menos no total.
- **Ficou abaixo de 90 s:** segure 1 s a mais no fim dos blocos 3, 4 e 6 (deixa o gráfico e a casa respirarem) e aumente a vinheta para 4 s.
- Depois de qualquer ajuste, refaça os tempos da tabela e o `data-duration` do `#root`.