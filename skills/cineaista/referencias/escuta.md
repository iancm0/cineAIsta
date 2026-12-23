# Escuta: o Gemini é o ouvido da equipe

**Regra confirmada (23/12/2026):** quem julga música, voz e emoção do som é um modelo que ouve áudio. Hoje, o Gemini. `trilha.py` mede batida e volume; não sabe se arrepia. Claude e GPT não dizem que a trilha "ficou boa": medem e pedem a escuta.

## Quando chamar
| Momento | O que ele ouve | O que devolve |
|---|---|---|
| Briefing | Vídeos de referência | Mapa de emoção por segundo e o que têm em comum |
| Escolha da música | As candidatas, inteiras | Notas, melhor trecho, 3 direções e 1 recomendada |
| Voz, se houver | As tomadas isoladas e dentro do filme | Naturalidade, pronúncia palavra a palavra, volume contra a música |
| Prévia (portão 3) | O filme com som, ao lado das referências | O que falta em emoção e energia, com segundos |
| Final (portão 4) | O MP4 pronto | Aprovado ou não, com segundo exato |

A escuta das referências vem **antes** de baixar músicas. Fazer só no fim custa refazer a trilha.

## Como chamar
- No T3: `delegate_task`, `antigravity`, `gemini-helium`, `thought_level: high`, uma vez por etapa. Demora: a primeira avaliação completa levou cerca de 15 min ou mais. Adiante o resto enquanto isso.
- Sem T3: conversa nova no Gemini com os arquivos anexados.
- Se você é o Gemini, ouça você mesmo; para a crítica final, use conversa nova.
- Material confidencial: só com autorização para sair do computador.
- **Peça a leitura do áudio de forma explícita.** Na primeira tentativa ele abriu o MP4 só com os quadros e precisou abrir de novo com som. Se falhar, mande o áudio separado: `ffmpeg -i video.mp4 -vn som.mp3`.

## Pedido pronto
> Abra os arquivos com leitura de ÁUDIO e ouça de verdade. Se algum não tocar, diga qual; nunca descreva som que não ouviu. Não edite, não apague e não baixe nada.
> 1. **Referências:** <arquivos>. Para cada uma: estilo, instrumentos, andamento, voz ou locutor, motor, torcida, silêncios, e como a emoção é construída, com os segundos. O que causa arrepio? O que todas têm em comum?
> 2. **Nosso filme:** <arquivo e cenas por segundo>. O que falta em relação a elas?
> 3. **Candidatas:** <arquivos>. Notas de 0 a 10 para emoção, energia e cara da marca; melhor segundo de início; onde cai a virada.
> 4. **Recomendação:** uma faixa e o desenho de som por segundo (tensão, silêncio, impacto, ambiente).

## Prova de que ouviu
Exija algo que só o som entrega: palavras ditas, instrumento que entra, segundo da virada. Confronte com `trilha.py medir` e com o transcritor, se houver. Discordou: vale a medição para tempo e volume; para emoção, a escuta. A resposta final sobre gosto é da pessoa.

## Além da música: camadas que dão emoção
Pergunte sempre por locutor original, torcida, motor, respiração, silêncio antes da virada e contraste de volume.

**Caso real (energético, lançamento):** a trilha foi escolhida por medição e a pessoa achou pouco emocionante. Medidas depois, duas das três referências explicavam parte disso: uma tinha pausas fortes (variação de volume de 18,6 dB contra 3,1 dB da nossa), outra tinha locutor de corrida narrando a disputa. A escuta no começo teria mostrado isso.
