# Briefing com imagens

**Trava:** não modele, não anime e não escreva código de cena antes de ter as respostas e as imagens marcadas com ★, e o OK na devolutiva. A pessoa pode responder com fotos, prints, vídeo, áudio ou "ok" na sugestão. Se ela disser "decide você", registre a escolha como sua e siga.

## 1. Mande esta mensagem (adapte a marca e ponha uma sugestão sua em cada item)

> Para acertar de primeira, preciso de algumas imagens e respostas curtas. Pode responder com foto, print ou "ok" na minha sugestão.
>
> **Imagens**
> 1. ★ Produto de frente, em alta, de **cada versão** (fundo branco ou transparente).
> 2. ★ Logo em PDF, SVG ou AI. Se o vídeo muda um logo no outro, mande os dois.
> 3. ★ De 1 a 3 referências de estilo (link, vídeo ou print), dizendo **o que gostou** em cada uma.
> 4. Rótulo aberto (arte plana). É o que permite girar o produto sem inventar nada.
> 5. Peças da campanha que já existem: cartaz, post, tabela de benefícios.
> 6. Foto do sabor ou ingrediente do jeito que você imagina.
> 7. Selos e patrocínios em arquivo oficial.
>
> **Respostas**
> 1. ★ O que é o lançamento, e quantas versões existem (sabor, zero, tamanho)?
> 2. ★ Quem vai ver e onde (Reels, telão, reunião, loja)? Com som?
> 3. ★ Qual frase e quais benefícios não podem faltar? De onde vem cada número?
> 4. ★ Se a marca fosse uma pessoa, como ela entraria na sala? E o que ela nunca faria?
> 5. ★ Que música tem a cara dela? Mande uma, ou escolha entre as 3 direções que eu propuser.
> 6. O que é proibido ou precisa de aprovação (jurídico, patrocínio, data de lançamento)?
> 7. Duração, data de entrega e assinatura final.
> 8. Tem um computador com placa RTX que eu possa usar para o 3D?

Marca com ficha em `marcas/`: não repita o que já está lá. Mande só o que falta.

## 2. Leia as imagens antes de perguntar de novo
1. Junte tudo em uma pasta e rode `python scripts/material.py conferir <pasta>`. Ele mede tamanho, fundo, altura do produto e cores, e diz para que cada imagem serve.
2. Abra cada imagem e **transcreva todo texto que aparece**: benefício, frase, selo, versão, sabor, volume, aviso. Texto que está na peça da campanha e não está no roteiro vira pergunta: "isto entra?".
3. Separe por papel:

| Papel | Vale para | Não vale para |
|---|---|---|
| Verdade do produto (packshot, arte plana, vetor) | Forma, cor, rótulo, logo | Estilo do vídeo |
| Conteúdo (cartaz, tabela, post) | Frases, benefícios, hierarquia | Copiar layout pequeno em baixa |
| Estilo (referência) | Ritmo, letra, transição, câmera, cor | Marca, frase, cena ou trilha dela |
| Desejo (foto do ingrediente, clima) | Textura, luz, sensação | Usar a foto sem licença |

4. Imagem pequena serve de informação, não de matéria-prima. Procure o packshot oficial maior ou peça.
5. Conflito entre imagens (duas cores, dois nomes, dois selos): mostre lado a lado e pergunte qual vale.

## 3. Se faltar
| Falta | Faça |
|---|---|
| Arte plana | **Padrão:** foto oficial recortada, com deriva e varredura de luz, sem girar. **Se a pessoa aprovar reconstruir:** `material.py desenrolar` no packshot (cobre só uns 140° da frente), redesenhe em vetor, preencha o resto da volta com a cor do rótulo e limite o giro a ±45°; a entrada pode girar só se vier borrada e parar de frente. O verso nunca aparece legível. Liste o que foi reconstruído |
| Packshot | Peça foto de frente, na altura do meio do produto, de longe e com zoom, luz de janela, fundo liso |
| Logo em vetor | Peça. Selo ou logo nunca é desenhado de memória |
| Referência | Ofereça 3 fichas de `estilos.md`, com uma frase cada |
| Número sem fonte | Fica fora ou entra marcado como pendente na prévia |
| Música | 3 direções, conforme `musica.md` |

## 4. Devolva e espere o OK
Em até 12 linhas: ideia em uma frase; o que li em cada imagem; versões, sabor e benefícios que vão entrar, com o texto exato; estilo escolhido e por quê; música; lista de planos com tempos; o que falta; previsão de prazo separando o tempo do computador.

## O que cada resposta muda
| Resposta | Decisão no vídeo |
|---|---|
| Intensa ou provocadora | Cortes secos na batida, contraste alto, tipo gigante, câmera avança |
| Premium ou elegante | Menos planos e mais longos, vazio, luz lateral, parada precisa |
| Divertida ou popular | Cor aberta, elasticidade curta, objetos que reagem à música |
| Técnica | Macro, linhas e medidas, números animados, movimento exato |
| Acolhedora | Luz quente, continuidade, ritmo de respiração, pessoas antes do produto |
| Assistido sem som | A história se entende só com imagem e texto; confira o vídeo mudo |
| Telão ou reunião | Texto maior, margens largas, mais tempo de leitura |
| PDV | Produto e benefício no primeiro segundo, loop sem emenda |
| Mais de uma versão | Cena de troca com o produto parado, e todas juntas no fim |
| Protagonista é um número | O número ocupa a tela e é o único texto do plano |
| Protagonista é o produto | 60 a 75% da altura, sombra de contato, reflexo e contraluz |

São pontos de partida. Brandbook e referência vencem a tabela.
