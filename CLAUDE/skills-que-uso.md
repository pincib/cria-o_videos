# Skills que uso nos vídeos da Pinciara

Faço os vídeos da Pinciara Imóveis com o Claude Code. Uma **skill** é um pacote de instruções que o Claude carrega antes de começar uma tarefa: ela diz o passo a passo, as regras da marca e o que conferir no fim. Eu mando o roteiro em `.md` e o Claude carrega as skills certas conforme o formato do vídeo.

## Por formato de vídeo

| Formato | Skills, nesta ordem |
|---|---|
| **Formato 3**: vídeo educativo em Three.js (financiamento, SAC x Price, FGTS, ITBI, aluguel x compra…) | `pinciara-threejs` → `hyperframes` → `shot-director` |
| **Formato 2**: o dono apresentando o imóvel (vídeo gravado) | `editar` (abre a etapa certa do fluxo `edit-*`) |
| **Formato 1**: cardápio do imóvel / reel curto com cortes | `short-editing` → `hyperframes` |
| Qualquer formato que precise de narração | + `text-to-speech` |

## O que cada skill faz

### Animação e render
- **`pinciara-threejs`**: skill feita para a Pinciara. Traz as cores, texturas, fontes e logo do manual de identidade e uma biblioteca de cenas 3D prontas (vinheta, casa, gráfico de barras, linha do tempo), em 9:16.
- **`hyperframes`**: transforma uma página HTML (com Three.js, textos e legendas) em vídeo. É ela que define como montar a cena e renderizar o MP4.
- **`hyperframes-cli`**: os comandos do HyperFrames: criar projeto, ver quadros, abrir o preview (`npm run dev`) e renderizar.
- **`shot-director`**: pensa como um diretor de fotografia. Troca pedidos vagos ("deixa cinematográfico") por movimentos de câmera concretos e confere ritmo e enquadramento.

### Edição de vídeo gravado
- **`editar`**: a porta de entrada do vídeo do dono. Mostra em que etapa o vídeo está e abre a próxima:
  - `edit-iniciar`: cria a pasta e o briefing do vídeo
  - `edit-preparar`: lista os brutos e mapeia silêncios e picos de áudio
  - `edit-cortes`: primeiro corte, sem pausas longas
  - `edit-motion-mapa`: planeja onde entram as ênfases animadas (número, nome, conceito)
  - `edit-assets`: busca logos e ícones com licença clara
  - `edit-motion-render`: renderiza as ênfases com fundo transparente
  - `edit-camera`: zoom leve nas ênfases
- **`short-editing`**: reels curtos com cortes rápidos.

### Áudio
- **`text-to-speech`**: gera a narração com vozes da ElevenLabs.

## Meu padrão para o formato 3
- 90 a 120 segundos, abrindo com uma pergunta como gancho
- vinheta da marca no fim, com o CTA @pinciaraimoveis
- legenda baixa e curta, takes contínuos
- cada vídeo testa um layout diferente, sempre dentro da identidade
- o roteiro vai como eu escrevi, sem o Claude mudar o texto
