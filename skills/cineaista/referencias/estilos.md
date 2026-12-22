# Estilos de vídeo de produto

Escolha **um** estilo como base e, no máximo, um recurso de outro. Ao oferecer opções, mostre a coluna "Em uma frase" e uma imagem parada com o produto da pessoa.

| Estilo | Em uma frase | Combina com | Risco |
|---|---|---|---|
| 1. Letra viva | A palavra faz o que ela diz | Lançamento, marca com atitude | Virar só tipografia: produto até o 4º segundo |
| 2. Contorno que pulsa | O formato da embalagem manda no mundo | Embalagem icônica, várias versões | Fazer com forma genérica em vez do contorno real |
| 3. Cor por sabor | Produto parado, o mundo troca em volta | Linha de sabores | Muita cor junta: uma por ideia |
| 4. Luz no escuro | Nasce da silhueta, acende na virada | Energético, premium, noite | Rótulo ilegível; neon gratuito |
| 5. Macro sensorial | Perto a ponto de sentir gelado | Bebida, cosmético, alimento | Gota falsa, poucas texturas |
| 6. Ingrediente em cena | A fruta entra como personagem | Sabor novo | Fruta de plástico, splash clichê |
| 7. Um vira cem | Do objeto à parede inteira | Preço, distribuição, PDV | Repetição sem câmera |
| 8. Janela que vaza | Gente e produto saem da moldura | Esporte, rotina | Recorte ruim de cabelo e mão |
| 9. Preto técnico | Um atributo por plano, luz de borda | Equipamento, tecnologia | Lento demais em rede social |
| 10. Geometria | Círculo, faixa e bloco contam a história | Marca gráfica, retrô moderno | Parecer pôster sem produto |

## Receitas
**1. Letra viva** · Fonte da marca, pesada, tocando as margens. 4 a 6 palavras, um gesto cada. Três cores. Trilha com ataque seco. Modelo: `demo-maxima.html`.
**2. Contorno que pulsa** · Meça o contorno (`material.py silhueta`), engrosse para fora em anéis, um por batida, em 2 ou 3 cores. Produto fixo no centro. Modelo: `demo-lancamento.html`, entrada e versões.
**3. Cor por sabor** · Giro de 0,4 s, rótulo parado 0,6 s ou mais, fundo e título no mesmo quadro. Mesma diagonal em todos. Modelo: `demo-principal.html`.
**4. Luz no escuro** · Contraluz primeiro, frontal na virada. Preto da marca, não preto puro em tudo. Alterne plano aberto e macro.
**5. Macro sensorial** · 3D ou foto em alta, foco raso, movimento de 2 a 4% por segundo, varredura de luz única. Som de gelo, gás ou tampa.
**6. Ingrediente em cena** · Uma peça por batida, queda com um quique, sombra que cresce ao chegar. No máximo 3 peças, sem cobrir logo ou sabor.
**7. Um vira cem** · Comece dentro de uma embalagem, abra a câmera em 0,8 s; colunas em sentidos opostos. A marca abre espaço no meio.
**8. Janela que vaza** · Moldura inclinada em ~8°, pessoa ultrapassa 10 a 15%. Precisa de filmagem com direito de uso.
**9. Preto técnico** · 3 s por plano, linha fina e um número com fonte. Movimento exato, sem elasticidade.
**10. Geometria** · Uma forma tirada do logo vira cenário, máscara e transição.

## Misturas que funcionam
- Lançamento com versões: 1 + 2 (a do caso em `caso-lancamento.md`).
- Sabor novo: 3 + 6.
- Energético: 4 + 5, com letra do 1 na virada.
- Oferta e PDV: 7 + número gigante.

## Como saber se é estilo ou enfeite
Tire o som e o logo: ainda dá para reconhecer uma regra visual repetida? Troque o produto por outro qualquer: o vídeo continuaria igual? Se sim, está genérico. Volte à forma, à cor e ao gesto que só este produto tem.

Quadros de cada estilo para abrir e comparar: `biblioteca.md`. Leitura plano a plano: `estilo-da-casa.md` e `exemplos.md`.
