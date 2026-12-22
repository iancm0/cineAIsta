# Caso prático: lançamento de um isotônico

Projeto real, contado sem marca. Garrafa de 500 ml, linha nova de uma marca conhecida, duas versões (original e zero), um sabor, vídeo vertical de 23 s no estilo letra viva + contorno que pulsa. Modelo em código com marca fictícia: `scripts/demo-lancamento.html`.

## As correções que viraram perguntas
| A pessoa precisou dizer | Era evitável se... | Hoje está em |
|---|---|---|
| "Quero qualidade melhor na garrafa" | o 3D tivesse saído direto em render realista | `3d.md`: não se economiza |
| "Tem 2 versões, com açúcar e zero" | tivéssemos perguntado quantas versões existem | Briefing, pergunta 1 |
| "Esqueceu os subagentes" | o trabalho fosse dividido no plano | Abaixo |
| "Me manda antes para validar" | a garrafa parada fosse uma etapa com OK | Portão 2 |
| "Ajuste o selo oficial" | selo só entrasse com arquivo oficial | Briefing, imagem 7 |
| "Faltam os benefícios que estão na imagem" | todo texto das imagens fosse transcrito | Briefing, parte 2 |
| "Adicione o sabor" | o rótulo tivesse sido lido inteiro | Briefing, parte 2 |
| "A fruta está pouco realista" | tivéssemos partido de fotos reais | `produto.md`, ingrediente |
| "E se usar meu PC com RTX?" | perguntássemos sobre a placa no começo | Briefing, pergunta 8 |

O que foi elogiado: a garrafa final, a trilha e o estilo com letra gigante e contorno.

## Portões
Cada um termina com algo que a pessoa vê e aprova.
1. **Briefing** devolvido com textos exatos, estilo, música e planos.
2. **Produto parado**, todas as versões, em tamanho final. Ingrediente parado também.
3. **Prévia do filme inteiro com som**, 3D a 40% e 1 a cada 3 quadros. Só ritmo, textos e composição.
4. **Render final** e conferência (`conferir_video.py`, olho e outro modelo).
5. **Entrega** com pendências e licenças.

Mudou o texto depois do portão 3? Refaça só a cena em código. Mudou o produto? Refaça só as tomadas em que ele aparece.

## Roteiro em batidas (139 BPM, 54 batidas)
| Batidas | Cena | O que acontece | Por que funciona |
|---|---|---|---|
| 0–8 | Logo | Letras do logo conhecido se encaixam uma a uma; o bloco da marca cresce e inunda a tela; o nome novo desce por uma janela e um traço se desenha | Começa no conhecido e entrega a novidade |
| 8–14 | Entrada | Virada da música. Garrafa entra girando; "NOVO" atrás; anéis do contorno em 2 e depois 3 cores | O maior impacto coincide com o produto |
| 14–20 | Promessa | Duas frases curtas de 3 batidas: uma pesa e é erguida, na outra as letras disputam espaço | A palavra faz o que diz |
| 20–28 | Benefícios | 4 telas de 2 batidas, cada uma com um recorte da garrafa: perto, inteira, macro, deitada | Informação sem lista |
| 28–32 | Sabor | Fruta inteira, metade e outra atrás caem com quique | Uma peça por batida |
| 32–40 | Versões | Sequência o o z z o z o z; acelera no fim | Repetição e quebra |
| 40–44 | Parede | Abre de uma garrafa para dezenas | Escala |
| 44–48 | Assinatura | A frase da campanha se monta em blocos | Fica na memória |
| 48–51 | Dupla | As duas versões sobre um traço gigante do logo | Resumo da linha |
| 51–54 | Selo | Logo, frase e versões | Serve de pôster |

## Quem fez o quê
| Parte | Entrada | Entrega que se confere |
|---|---|---|
| Direção (agente principal) | Briefing, trilha medida | Roteiro em batidas, cores, regras |
| Produto 3D | Packshots, vetor, textos do rótulo | Garrafa parada, lado a lado com a foto |
| Logo | Vetor antigo e novo | Cena de transformação, quadro a quadro |
| Letra e benefícios | Textos exatos, fonte da marca | Cenas com função de desenho |
| Ingrediente | 3 a 5 fotos | Fruta parada, depois a queda |
| Crítica | Só o vídeo e o briefing | Lista de defeitos com tempo |

Contrato entre as partes: tela 1080x1920, 30 fps, tempo em batidas, mesma paleta, `desenha(batida, quadro)` sem sorteio nem relógio. Assim as cenas se juntam sem retrabalho.

Pedido pronto para uma parte:
> Faça só a cena **[nome]**, batidas [a] a [b], em `[arquivo]`. Contrato: `cena(nome, ini, fim, (b, n) => ...)`, tela 1080x1920, cores [..], fonte [..], textos exatos [..]. O desenho depende só de `b` e `n`. Gesto principal: [..]. Não pode: esticar letra, repetir a transição da cena anterior, cobrir o rótulo. Entregue o código e uma folha com 8 momentos. Não mexa em outros arquivos.

## Defeitos que apareceram e a causa
| Defeito | Causa | Correção |
|---|---|---|
| Bebida cinza | Plástico bloqueando a luz | Raio de sombra transparente (`deixa_luz`) |
| Título "Zero" com a garrafa original por 1 quadro | Um usava tempo, o outro quadro | Os dois pelo número do quadro |
| Produto pequeno na prévia | Imagem a 40% desenhada no tamanho original | Desenhar sempre em 1080x1920 |
| Linha no meio da fruta | Fórmula com corte seco no equador | Transição suave |
| Fruta de plástico | Cor única, sem pelo nem fibra | Três camadas de cor, penugem, fibra saindo do caroço |
| Música 0,05 s fora | Início medido na música inteira | Medir de novo só no trecho |
| Mistura de giros na troca | Borrão de movimento atravessando o corte | Sem borrão no quadro do corte |
| Cena de parede travava o render | Dezenas de produtos redesenhados por quadro | Desenhar uma vez grande e repetir a imagem (`carimbo`) |
| Recorte do produto terminando em linha reta no vazio | Corte e fundo da mesma cor | Painel de outra cor atrás: o corte vira janela |
| Logo parado mais de 0,3 s | Animação terminou e a cena continuou | Aproximação lenta de 0,8% por batida |
| Render parado perdia tudo | Vídeo salvo de uma vez | Quadro a quadro, retomando |

## Tempos medidos
- Garrafa 1080x1920 em processador de 6 núcleos, 56 amostras: cerca de 80 s por quadro.
- RTX 4060 Ti, 256 amostras: cerca de 9 s por quadro.

## Para ficar melhor que o caso
1. Efeitos sonoros por gesto: o caso saiu só com a trilha.
2. Um plano de macro com foco raso e gota escorrendo.
3. Luz do 3D combinando com a cor do fundo de cada cena (reflexo coral no fundo coral).
4. Um gesto humano: mão, atleta ou torcida em filmagem com direito de uso.
5. Versões de 6 e 15 s pensadas desde o roteiro, não cortadas depois.
6. Capa: escolher o quadro que funciona parado na grade da rede.
7. Testar mudo e em celular com brilho baixo.

## Segunda versão no outro formato (vertical e horizontal)
- **Recompor, nunca cortar.** Mesma trilha, mesmas batidas e mesmos quadros 3D transparentes; muda só a composição. Na horizontal, texto de um lado e produto do outro funciona na maioria das cenas; a parede ganha mais colunas e o fecho ganha o produto dos dois lados da marca.
- **Não precisa renderizar o 3D de novo** se os quadros têm fundo transparente. Se a garrafa sai pela borda do quadro 3D, essa borda precisa cair fora da tela ou dentro de um painel; senão aparece um corte reto.
- **Miolo da letra não pode fechar.** Em letra que estica, limitar o traço a cerca de 38% da largura média da letra e 25% da altura. Sem isso, ENERGIA, SUA e PARA ficaram ilegíveis ao apertar.
- **Tempo de leitura:** frase longa ou aviso com asterisco fica pelo menos 1,3 s (3 batidas a 139 BPM); uma palavra só, 0,9 s.
- **Alongou uma cena, olhe o último quadro dela em tamanho real.** O produto continuou se movendo e cobriu a primeira letra do texto; o quadro do meio estava perfeito.
