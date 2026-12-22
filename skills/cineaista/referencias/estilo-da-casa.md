# Estilo da casa

Direção padrão desta skill, tirada de 61 vídeos avaliados um a um. Aproveite a técnica, nunca o nome, a frase, a trilha ou o visual registrado de outra marca. Quadros de todos os aprovados: `biblioteca.md`.

| Nível | Referência | Use para | Modelo em código |
|---|---|---|---|
| **1. Máxima** | Pepsi, letra cinética e Pepsi, identidade nova | Ponto de partida de tudo | `scripts/demo-maxima.html` |
| **2. Principal** | Powerade Power Water e Celsius | Sabores, esporte, produto em close, clima | `scripts/demo-principal.html` |
| **3. Apoio** | Os outros aprovados, no fim deste arquivo | Uma ideia pontual | `scripts/demo-tecnicas.html` |

A ficha da marca vence sempre. Nunca leve o azul, o globo ou a letra da Pepsi para outra marca. Para marca concorrente, confira se o resultado não lembra a Pepsi.

---

# Nível 1 · Referência máxima

## A ideia que manda
**A palavra faz o que ela diz.** "Esticado" estica, "gasoso" borbulha, "comprimido" é espremido, "pinga" escorre. A letra não enfeita o vídeo: ela é o ator. O produto entra depois, como prova.

## Pepsi, letra cinética
[Vídeo](https://youtu.be/3Mc0Jio-Jfg) · 20 s · 16:9 · 25 fps · quadros vistos: 8 por segundo

| Tempo | O que acontece | O que aprender |
|---|---|---|
| 0–1,7 | Nome gigante recua até caber e a cor inverte de uma vez; sai pela lateral | Começa dentro da letra, não em tela vazia |
| 1,7–3,7 | Uma palavra mais larga que a tela passa da direita para a esquerda, parando em cada pedaço | A câmera lê a palavra |
| 3,7–6,8 | Cinco linhas da mesma palavra; uma letra de cada vez fica comprida, com atraso entre as linhas | Repetição com atraso cria onda |
| 6,8–9,2 | Letras sobem e ficam em alturas diferentes, balançando | Movimento com o sentido da palavra |
| 9,2–11,4 | Nasce espremida, abre além da tela e volta a caber; a cena seguinte a esmaga por cima | Uma palavra empurra a outra |
| 11,4–13 | Letras caem uma a uma, param e escorrem | Entrada e saída são a mesma ideia |
| 13–14,2 | Palavra cheia e palavra em contorno; o preenchimento pula de uma para outra | Ritmo com um único recurso |
| 14,2–15,6 | Vogal repetida atravessa a tela | Som vira desenho |
| 15,6–20 | Nome + sabor em blocos com alturas diferentes que se encaixam; fruta real por cima com sombra | Único momento com imagem, por isso ela pesa |

## Pepsi, identidade nova
[Vídeo](https://youtu.be/UZZ5s_qhHMA) · 30 s · 16:9 · 30 fps · quadros vistos: 5 por segundo · cortes a cada ~1 s

| Tempo | O que acontece | O que aprender |
|---|---|---|
| 0–2,9 | Cinco macros da marca em 3D, letra preta brilhante, 0,45 a 0,8 s cada | Mostra matéria antes de mostrar o todo |
| 2,9–4,9 | A marca inteira aparece pequena no preto, com pontos de luz em anéis; depois versão plana | Do volume para o símbolo |
| 4,9–8,7 | Lata sempre no mesmo lugar; a cada ~1 s um corte seco troca a versão. Anéis com o contorno da lata pulsam para fora. Cada lata entra um pouco maior e recua | **O pulso é a assinatura do filme** |
| 8,7–11,7 | Embalagens giram e trocam no meio do giro | Mesma regra, outro objeto |
| 11,7–13,8 | Parede de embalagens; a câmera abre e fecha | Escala: um vira cem |
| 13,8–17,6 | Caminhão e painel na rua, com a mesma arte pulsando | O sistema funciona no mundo real |
| 17,6–22,2 | Mural de posts, ilustração, pessoa e estampa, sempre com a marca no centro | Tudo muda menos o centro |
| 22,2–26,1 | Painel de três telas; termina na palavra e nos pontos de luz | Volta ao começo |
| 26,1–30 | Data pequena no preto | Silêncio no final |

## Regras que saem das duas
1. **Três cores no máximo:** a da marca, preto e branco. Cor extra só para o sabor.
2. **Uma forma da marca manda no resto.** Anéis, molduras e cortes nascem do contorno do produto ou do logo.
3. **Centro fixo.** O produto não passeia; o mundo troca em volta dele.
4. **Troca seca na batida** e chegada com recuo curto (de 1,25x para 1x em 0,3 s).
5. **Tela cheia ou quase vazia.** Sem meio-termo.
6. **Letra larga, pesada, sem serifa**, tocando as bordas.
7. **Sem enfeite:** nada de textura de papel, ícone, mascote fofo, sombra em texto ou degradê decorativo.
8. **Esticar é ideia, não atalho.** O traço mantém a espessura. Nunca use escala diferente em X e Y.

## Escolher as palavras
Escreva 4 a 6 palavras curtas do conteúdo real e dê um gesto a cada uma. Se a palavra não sugere gesto, troque a palavra.

| Sentido | Gesto |
|---|---|
| Energia, gás, festa | Letras em alturas diferentes, vibrando |
| Força, pressão, foco | Espremer e abrir de uma vez |
| Gelado, refrescante | Escorrer, soltar e pingar |
| Muito, maior, dura mais | Esticar uma letra por vez |
| De novo, repetir, todo dia | Cheio e contorno se alternam na batida |
| Crescimento, resultado | Linha empurra linha para cima; o número ocupa a tela |
| Junto, time, todas as regionais | Muitas linhas iguais que se alinham no fim |

As três últimas linhas são proposta para vídeo de reunião, não aparecem nas referências.

## Código pronto (`demo-maxima.html`)
18 s, 9:16, grade de 120 BPM. Sem som.

| Função | Para que serve |
|---|---|
| `letra()` e `AL` | Alfabeto feito de traços: qualquer largura e altura com espessura constante. Aceita contorno. Tem A B C E F G I J L M N O P R S T V; as outras letras e os acentos precisam ser desenhados em `AL` |
| `palavra(texto, x, y, larg, alt, traço, cor, {peso, f, linha})` | `peso` estica letra por letra; `f` desloca e alonga cada uma |
| `aneis()` | Contornos que pulsam a partir do produto. Troque a forma pelo contorno da embalagem real |
| `lata()` | Produto com rótulo enrolado; use a arte plana oficial |
| cena da parede | Parede de produtos com câmera abrindo |
| última cena | Produto no centro, nome atrás e fruta girando na frente e atrás |
| `ORDEM` | Roteiro: troque a ordem e a duração das cenas em um lugar só |

Se a marca tem fonte oficial, ela vale. Com fonte variável oficial (eixo de largura), anime a largura dela. Sem isso, use a fonte oficial parada e guarde o alfabeto de traços para a palavra que estica.

## Estrutura de 15 a 18 s
Ponto de partida. Mude a ordem conforme a história da marca: repetir a sequência inteira de uma referência é cópia, não estudo.

| Parte | Tempo | Conteúdo |
|---|---|---|
| Nome | 0–2 s | Começa dentro da letra, assenta, inverte |
| Palavras | 2–10 s | 4 a 6 palavras, um gesto cada, entre 1 e 2,5 s |
| Produto | 10–13 s | Centro fixo, anéis, troca de versão na batida |
| Escala | 13–14 s | Um vira cem |
| Encaixe | 14–16,4 s | Nome + sabor ou frase em blocos, com um objeto real por cima |
| Selo | 16,4–18 s | Marca no centro, pulso final |

## Som
Medido, não escutado. A versão de identidade tem ataques regulares, um a cada ~0,5 s, e volume de −17 LUFS. A versão de letra está sem áudio útil no arquivo analisado. Proposta: trilha com batida marcada, um efeito por gesto e silêncio antes do selo.

---

# O que os votos ensinaram
50 vídeos avaliados em 21/12/2026: 24 aprovados e 26 recusados. As causas abaixo são **leitura minha dos dois grupos, a confirmar com a pessoa**.

**Aprovados:** Mirinda x Mat Voyce, Coca-Cola tipográfica, Sprite Real Magic, suco com faixas de cor, suco de laranja, Burger King, Fresco, dois de sabor com nome atrás da lata, Olipop com palavra repetida, Casamançaise, hambúrguer, pizza, Coca-Cola ilustrada, Pepsi (2), Beep, Hóra, SiPop, Piazzetta, tipografia laranja e preta, Hozier, Bauhaus, Red Hot Chili Peppers.
**Recusados:** Poppi (4), Ghia, Red Bull amador, Luar, suco com nome atrás, Olipop (2), Boom Chicka Pop, Pulp Up, Juice Up, Matcha Yuzu, Fanta (3), Sprite cinética, suco com faixas, Dr Pepper, Del Monte, suco em contorno, Tropicana, Lay's (2), Sahara.

| Tende a aprovar | Tende a recusar |
|---|---|
| Letra pesada como protagonista | Letra arredondada, serifada ou manuscrita com ar fofo |
| Sistema de marca completo, com regra visual | Efeitos soltos, um por cena |
| Repetição de palavra ou forma com ritmo | Lata parada com splash e fruta em volta |
| Cor chapada com preto e branco | Tom pastel e muitas cores juntas |
| Forma geométrica (Bauhaus, círculos, faixas) | Mascote e ilustração infantil |
| Lata 3D com luz bem feita | Produto pequeno no meio do fundo vazio |

Há exceções: estilos parecidos de "nome atrás da lata" aparecem nos dois grupos. Nesse caso, capriche no tamanho do produto e no acabamento e mostre antes de seguir.

---

# Nível 2 · Power Water + Celsius

Use quando o pedido for sabor, esporte, produto em close ou clima. Aproveite a técnica, não a frase, as cenas, a trilha ou a marca.
Base: 6 quadros por segundo vistos dos dois vídeos, mais detector de cortes. Tempos com precisão de cerca de 0,1 s. Som medido, não escutado.
Modelo em código com marca fictícia: `scripts/demo-principal.html`.

## Escolher o lado
| Pedido | Base |
|---|---|
| Sabores, linha, dia, esporte, frescor, verão | Power Water: claro, cor chapada, letra cheia |
| Energia, noite, lançamento, sabor único, desejo | Celsius: escuro, contraluz colorida, letra em contorno |
| Os dois juntos | Comece claro, vire para o escuro no drop e volte à cor no final. É o que a demo faz |

A ficha da marca vence: não use rosa, neon ou fundo colorido se o guia não permitir.

## Power Water, plano a plano
[Vídeo](https://youtube.com/shorts/VKwJtWkKHQg) · 15 s · 9:16 · 24 fps

| Tempo | O que acontece | Por que funciona |
|---|---|---|
| 0,0–1,3 | Fundo quase branco. Frase de 4 palavras, uma por vez; cada palavra nasce enorme e borrada e encolhe até o lugar. Garrafa inclinada desce por trás | O olho lê na velocidade que o vídeo manda |
| 1,3–3,6 | Garrafa endireita e cresce até quase encher a largura. Fundo em duas faixas diagonais da cor do sabor | O maior plano é o do rótulo, parado o bastante para ler |
| 3,6 / 4,8 / 5,8 | Troca de sabor: a garrafa não sai do lugar, só o rótulo gira borrado, passa pelo verso e para no novo sabor. Fundo troca junto. Cerca de 0,4 s de giro e 0,7 s de leitura | Um truque só, repetido três vezes, mostra a linha inteira |
| 7,1–9,3 | Fundo de uma cor. Pessoa correndo dentro de janela inclinada; cabeça e braço passam da moldura | Profundidade sem 3D |
| 9,3–10,5 | Mesma janela, outra pessoa, outra cor, produto em cena | Regra visual repetida vira linguagem |
| 10,5–12,0 | Janela no azul da marca; duas pessoas bebendo, com corte entre elas na mesma pose | Match cut simples: mesmo gesto, mesmo enquadramento |
| 12,0–15,0 | Nome do produto em duas colunas verticais de cima a baixo, garrafa inclinada por cima com sombra longa, marca no topo, assinatura embaixo | Funciona parado, como pôster |

**A regra escondida:** uma cor por ideia, um ângulo só (a mesma diagonal no fundo, na janela e no rótulo) e um movimento por plano.

## Celsius, plano a plano
[Vídeo](https://youtu.be/y-zQovGOmVI), Lunar Films · 13 s · 16:9 · 24 fps

| Tempo | O que acontece | Por que funciona |
|---|---|---|
| 0,0–1,1 | Silhueta com contraluz roxa; a luz acende e a lata recua | Curiosidade antes da marca |
| 1,1–2,3 | Corte para fundo claro; lata vem girando, com partículas | Choque escuro/claro |
| 2,3–3,7 | Macro lento do rótulo com gotas | Respiro e desejo |
| 3,7–5,0 | Framboesa em primeiro plano entra e o contorno dela abre a cena seguinte | O ingrediente é a transição |
| 5,0–6,2 | Duas latas, uma de cabeça para baixo, giram ao contrário. Nome em contorno neon sobe em linhas atrás | Letra vira cenário |
| 6,2–7,0 | Topo da lata no escuro; o anel levanta e solta névoa | Som e gesto que todo mundo reconhece |
| 7,0–8,5 | Lata inclinada servindo | Único plano de líquido |
| 8,5–10,4 | Macro com gotas; lata entra ao lado da fruta | Volta a respirar antes da rajada |
| 10,4–11,3 | Rajada: rótulo 0,33 s, fruta 0,21 s, mão 0,33 s | Acelera para o final parecer maior |
| 11,3–13,0 | Lata entra com borrão e para; marca e assinatura em contorno; no fim uma linha avança para a câmera | Sai em movimento |

**A regra escondida:** alternar macro e plano aberto, escuro e cor, lento e rápido. Nunca dois planos iguais seguidos.

## Movimentos em código
Funções prontas na demo. `t` em segundos, 30 fps.

| Movimento | Como fazer | Valores de partida | Função na demo |
|---|---|---|---|
| Palavra que pousa | Escala e desfoque caem juntos, saída quártica | 3x → 1x; blur 22 → 0; 0,22 s; uma palavra a cada 0,3 s | primeira cena, `texto()` |
| Giro de sabor | Rótulo plano enrolado em cilindro por fatias de 2 px; 28 amostras dão o borrão; troca de arte e fundo no pico | 0,4 s; 1 volta; corte na batida | `lata()`, `cenaSabores()` |
| Janela que vaza | Recorte = paralelogramo + tudo acima da base. O fundo só existe dentro da janela | inclinação de ~8°; vazar 10 a 15% da altura | `janela()` |
| Pessoa na janela | Vídeo com fundo removido por cima, mesmo recorte; fundo original só dentro | precisa de máscara limpa no cabelo e na mão | mesma `janela()` |
| Fruta que troca a cena | Forma em primeiro plano cobre a tela; o corte acontece quando está toda coberta | 0,4 a 0,5 s; usar foto recortada | fim de `seek()` |
| Letra em contorno subindo | Linhas entram de baixo, uma a cada 0,1 s, atrás das latas | traço de 7 px; brilho de 26 px | cena de 8,5 s |
| Latas em contrafluxo | Duas latas, uma a 180°, giros opostos | 0,12 volta por segundo | cena de 8,5 s |
| Rajada | Planos cada vez menores, trocando cor e escala | 0,35 / 0,2 / 0,2 / 0,4 s | 10,5 a 11,65 s |
| Pôster final | Duas colunas verticais, produto inclinado ~30°, sombra longa, giro residual | nome com 70% da altura; 2,5 s ou mais | última cena |

## Som
- Ataques medidos a cada 0,3 a 0,5 s nos dois. O detector não fechou um BPM confiável: não invente um.
- Volume medido: Power Water −17,3 LUFS, Celsius −12,4 LUFS. O alvo da skill continua em `qualidade.md`.
- Proposta (não é o que se ouve neles): batida seca na palavra, ar curto no giro, clique do anel, silêncio de 0,2 s antes do pôster.

## O que pedir
1. Arte plana do rótulo de cada sabor. É ela que permite o giro sem deformar.
2. Foto recortada da embalagem em alta, com e sem gotas.
3. Logo, fontes e cores oficiais.
4. Fruta ou ingrediente recortado.
5. Vídeo de pessoa com direito de uso, só se houver janela.
6. Trilha.

Garrafa transparente não é cilindro: use foto da garrafa sem rótulo e aplique o rótulo girando só na faixa dele.

## Aprovar quando
- Uma cor por ideia e a mesma diagonal em mais de um elemento.
- Todo rótulo fica parado ou quase por pelo menos 0,6 s.
- Existe um truque repetido três vezes e uma quebra depois.
- Macro e plano aberto se alternam.
- O último quadro serve de pôster.
- Nada de fonte fina, ícone genérico, gradiente roxo gratuito ou produto pequeno no meio do vazio.
