# Os 11 vídeos de referência analisados (21/12/2026)

Preferidos: Powerade e Celsius.

Base: folha de 30 quadros por vídeo, vista uma a uma, e dois detectores de corte. O som não foi escutado. Contagem de planos é aproximada: clarão, piscada e giro rápido enganam o detector, e corte de escuro para escuro escapa. Uso: estudar técnica, não copiar a obra. Arquivos de estudo não são para republicar.

## O padrão que se repete
1. Estúdio escuro ou fundo de cor chapada, com contraluz recortando a embalagem.
2. Revelação: silhueta no escuro, a luz acende, o rótulo aparece.
3. Alternância macro (gotas, anel, rótulo) e plano aberto, com cerca de 1 a 1,6 s por plano nos energéticos.
4. Produto flutua, gira e atravessa a tela; ingrediente flutua junto.
5. Um elemento de energia: fogo, fumaça, líquido, raio, faísca.
6. Pouquíssimo texto, em contorno, passando atrás do produto.
7. Final limpo: packshot e assinatura.

## Fichas
| Vídeo | O que vale copiar | Ritmo medido | Em código |
|---|---|---|---|
| [Powerade Power Water](https://youtube.com/shorts/VKwJtWkKHQg) 15 s, 9:16 | Frase entra palavra por palavra com a garrafa por trás. A garrafa fica no mesmo lugar e troca de sabor com desfoque rápido, junto com o fundo. Pessoa sai para fora de uma janela inclinada. Nome gigante na vertical atrás da garrafa no fim | Troca de cor a cada ~1 s; cortes em 7,1 / 9,3 / 10,5 / 12,0 s | **Quase todo**, com foto da garrafa por sabor e vídeo ou foto recortada das pessoas |
| [Beats Energy](https://youtu.be/AUey7mkQSVI) 13 s, 16:9 | Lata pulsa com onda sonora; latas cruzam a tela em sentidos opostos com neon atrás; raio na abertura; lata se monta em fatias no fim | ~7 cortes, 1,6 s por plano | **Quase todo**, com lata 3D ou foto recortada; a mão precisa de filmagem |
| [Celsius, Lunar Films](https://youtu.be/y-zQovGOmVI) 13 s, 16:9 | Acende do escuro; macro do rótulo; framboesas flutuando; letra em contorno atrás da lata; aceleração dos cortes no fim | ~10 cortes; entre 10,4 e 11,3 s os planos caem para 0,2 a 0,35 s | **Boa parte**; líquido saindo da lata e mão pedem filmagem |
| [The Scandalist](https://youtube.com/shorts/RcqC8ZFS7nw) 23 s, 9:16 | Silhueta com brilho vermelho no horizonte; luz acende; fogo, fumaça colorida e jato; trio no fim com logo | ~1 s por plano | **Metade**: luz, giro, macro e final em código; fogo, fumaça e jato com vídeo real em camada |
| [Go Good Drinks](https://youtu.be/CBxgZxjdJyk) 20 s, 16:9 | Uma cor de fundo por sabor; fruta na água; gelo e copo enchendo; abertura gira e revela | Começo em grade regular de 0,96 s (1,20 / 2,16 / 3,12 / 4,08 / 5,04) | **Estrutura e cor sim**; fruta, gelo e copo são filmagem |
| [Nanuk 950](https://youtu.be/BBZ6WAg4Mbk) 30 s, 16:9 | Produto preto no preto, luz de borda, linha fina apontando um atributo por plano | Um plano a cada ~3,3 s | **Quase todo**, com boas fotos; ótimo para equipamento, rack e geladeira |
| [Headphones, Unreal](https://youtube.com/shorts/iadFWjfTdyo) 18 s, 4:5 | Luz que varre a textura; vista explodida das camadas; uma só família de cor | Planos de ~2,2 s | **Sim, em 3D**, se houver modelo; sem modelo, só a luz |
| [Skincare, GRAFF.s](https://youtu.be/EpcpWFw_dTs) 59 s, 16:9 com faixas | Blocos geométricos como cenário; luz e sombra andando; tudo preto e cinza | Lento, com apagões | **Sim, em 3D simples**; longo demais para rede social |
| [Futebol em câmera lenta](https://youtu.be/L3374C3OyrY) 15 s, 16:9 | Só 3 planos: preparar, chutar, produto. Contraluz de refletor | Cortes em 2,6 e 7,9 s | **Não**: é filmagem em alta velocidade. Dá para editar por código com vídeo de banco |
| [Powerade Copa 2026](https://youtu.be/_T6t1gY4krA) 30 s, 16:9 | História: campo de bairro, vestiário, estádio, mural. Nome pequeno na tela; packshot no gramado | ~1 s por plano | **Não** nas cenas; **sim** no packshot final e nos letreiros |
| [Energy Drink Showcase](https://youtube.com/shorts/wpH7N5iyEQI) 10 s, 9:16 | Neon verde e roxo, névoa e gotas | 4 cenas | **Exemplo do que evitar**: letras de rótulo deformadas, marcas concorrentes juntas e sem ideia. Parece gerado por IA (impressão, não confirmado) |

## Decisão técnica para bebidas
- **Lata em 3D por código (Three.js):** corpo cilíndrico com a arte oficial plana do rótulo aplicada. Gira, recebe luz de borda e gotas, e o texto não deforma. Precisa do arquivo do rótulo planificado.
- **Sem a arte plana:** foto recortada em alta, movimento curto e varredura de luz. Não gira 360 graus.
- **Fogo, fumaça, líquido e gelo:** vídeo real com licença, fundo preto ou canal alfa, somado por código. Shader só para fundo ou detalhe.
- **Mão, atleta e serviço no copo:** filmagem própria ou banco. Código edita, recorta e trata, não inventa.

## Receita-síntese: energético, 15 s, 9:16
| Tempo | Plano |
|---|---|
| 0,0–1,5 | Silhueta; brilho de cor no horizonte; batimento |
| 1,5–3,0 | Luz de borda acende; rótulo aparece na batida |
| 3,0–6,0 | Três macros: gotas, anel, garra ou logo |
| 6,0–8,0 | Drop: lata gira, elemento de energia explode atrás |
| 8,0–10,5 | Duas latas em sentidos opostos; letra gigante em contorno passa atrás |
| 10,5–12,0 | Rajada de cortes de 0,2 a 0,35 s |
| 12,0–15,0 | Silêncio curto, packshot e assinatura |

## Limites do analisador vistos aqui
`analisar_referencia.py` perdeu cortes em vídeos escuros (deu zero em três). Regra da skill: cruzar com `scdet` do ffmpeg e conferir a folha de quadros antes de afirmar o ritmo.
