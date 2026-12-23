# Como escolher a música

**Regra confirmada:** a música tem de conversar com o estilo do produto. Ela vem antes dos tempos: escolha a trilha, meça e só então distribua as cenas.

## 1. Traduza o produto em som
Pergunte: se o primeiro gole ou uso tivesse um som, qual seria? Use as respostas da entrevista.

| Produto e atitude | Som que combina | Andamento | Evite |
|---|---|---|---|
| Isotônico, esporte, energia | Trap eletrônico, bass, percussão física | 130 a 150, ou 65 a 75 sentido na metade | Corporativo alegre, ukulele |
| Energético, noite, provocação | Bass pesado, drum and bass, rock industrial | 140 a 175 | Pop fofo |
| Refrigerante, festa, humor | Funk, pop eletrônico, house com metais | 115 a 130 | Épico de cinema |
| Suco, fruta, manhã | Groove orgânico, violão, palmas, MPB moderna | 95 a 115 | Bass escuro |
| Água, leveza, bem-estar | Eletrônica limpa, pouca nota, muito ar | 80 a 100 | Batida cheia o tempo todo |
| Premium, café, destilado | Jazz contemporâneo, soul, contrabaixo | 70 a 95 | Drop previsível |
| Tecnologia, equipamento | Minimal techno, texturas, cliques | 110 a 128 | Voz e refrão |

É ponto de partida, não receita. Marca com público ou região definidos pede o som daquele público.

## 2. Os seis testes da faixa certa
1. **Atitude:** de olhos fechados, dá para imaginar o produto? Se serviria para banco, imóvel e academia, é genérica.
2. **Virada:** existe um momento claro em que tudo entra? É ali que o produto aparece.
3. **Tensão antes:** de 4 a 8 batidas mais vazias antes da virada, para a abertura do logo.
4. **Grave e batida marcados:** corte precisa de ataque. Faixa só de tapete deixa a edição mole.
5. **Espaço para a marca:** sem voz por cima de frase importante. Letra de música é conferida palavra por palavra.
6. **Fim possível:** dá para terminar numa batida forte ou cortar seco, sem sumir no meio da frase.

Ofereça **3 direções diferentes**, com uma frase de motivo para cada, e recomende uma. A pessoa ouve e escolhe. Você mede; não diga que "ficou boa" se não escutou. Quem escuta é o Gemini: `escuta.md`.

## 3. Meça e encaixe
`python scripts/trilha.py medir musica.mp3 --batidas 42`

Mostra BPM, viradas e pontos de início com a virada na batida 6 a 8. Precisão de cerca de meio quadro a 30 fps em teste sintético; confira a metade e o dobro do andamento.

- Quadros por batida = 1800 ÷ BPM. O corte cai no quadro da batida, não perto dela.
- Meça de novo o trecho escolhido. Erro de 0,05 s no início já põe o filme inteiro 1,5 quadro fora.
- Cena com número par de batidas; cena grande com 4, 6 ou 8.
- Virada = revelação do produto. Vazio = logo, frase curta ou respiro.
- Nem toda batida precisa de corte: alterne corte, pulso do produto e letra que reage.

## 4. Efeitos por cima
Um efeito por gesto importante: impacto na virada, ar no giro, clique da tampa, pingo, gás. Monte um mapa e use `trilha.py mixar`. Efeito de 6 a 10 dB abaixo da trilha, na mesma batida do gesto. Sem bipe sintético e sem efeito em todo corte.

## 5. Licença
Anote faixa, autor, origem e licença na lista de entrega. Uso pessoal, assinatura de criador e música "sem copyright" do YouTube não garantem anúncio de marca. Faixa sem origem conhecida serve para prévia; a peça publicada precisa de licença comercial.

## Exemplo aprovado
Isotônico esportivo, lançamento de 23 s. **Trap eletrônico, 139 BPM**, com 47% da energia abaixo de 120 Hz. As primeiras batidas são cerca de 4 dB mais baixas: ali o logo se transforma. A virada cai na batida 8, no quadro em que a garrafa aparece. A trilha foi elogiada justamente por combinar com o produto: físico, direto, com impulso.
