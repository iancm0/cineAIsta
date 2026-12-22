# Direção criativa e como tirar a cara de IA

Vários casos citados usaram geradores; aqui servem só para mostrar os defeitos a evitar e o processo de aprovação.
Pesquisa feita em 21/12/2026. **[aberto]** = página lida; **[não aberto]** = só vi na busca ou citada por outra página.

## 1. Top 5 (o que mais muda o resultado)
1. **Travar a imagem antes de animar.** Personagem, produto, cenário e luz aprovados como foto parada. Nos casos publicados, os que travaram antes gastaram 3 a 6 gerações por plano; o filme da Kalshi, feito sem etapa de desenho separada, 20 a 27 ([First December](https://1stdecember.com/blog/how-ai-commercials-are-made) [aberto]).
2. **Rótulo e logo nunca saem do modelo de vídeo no plano que se lê.** Entra a arte real na montagem ou em 3D ([Nasravi, texto de embalagem](https://nasravi.com/ai-creative-insights/ai-packaging-text-wrong/) [aberto]).
3. **O filme nasce na montagem.** Planos curtos, corte na batida, transições feitas na edição, cor única, som de verdade. "Áudio ainda entrega que é IA" ([Erica Gorochow](https://medium.com/@gorociao/the-ai-directors-playbook-where-traditional-filmmaking-instincts-meet-generative-workflows-414632651815) [aberto]).
4. **Uma ideia e uma mensagem.** Cada plano tem função escrita antes de ser bonito ([Nasravi, fluxo de 6 dias](https://nasravi.com/ai-creative-insights/ai-ad-production-workflow/) [aberto]).
5. **Portão de qualidade antes de entregar.** Um erro grave reprova o plano, por mais bonito que seja (notas na seção 3.7).

## 2. Banco

### 2.1 Fontes que valem a leitura
| Item | Para que serve | Quando usar | Custo |
|---|---|---|---|
| [Como se faz comercial com IA, First December (out/2026)](https://1stdecember.com/blog/how-ai-commercials-are-made) [aberto] | 7 etapas, travas, gerações por plano, tempo e equipe | Montar cronograma e defender prazo | Grátis (é blog de produtora) |
| [Fluxo de 6 dias em FMCG, Nasravi](https://nasravi.com/ai-creative-insights/ai-ad-production-workflow/) [aberto] | Marca de alimento, com números | Modelo de processo para bebida | Grátis (blog comercial) |
| [Rótulo errado e como corrigir, Nasravi (21/12/2026)](https://nasravi.com/ai-creative-insights/ai-packaging-text-wrong/) [aberto] | Quem desenha a embalagem em cada plano | Antes da shot list | Grátis |
| [Playbook de direção, Erica Gorochow (fev/2026)](https://medium.com/@gorociao/the-ai-directors-playbook-where-traditional-filmmaking-instincts-meet-generative-workflows-414632651815) [aberto] | Making of de anúncio no Google: "cânone" de imagens, fundo azul, Photoshop e After | Consistência com prazo curto | Grátis |
| [Kalshi por PJ Accetturo, The CBO](https://www.thecbo.world/newspost/from-prompt-to-primetime-pj-ace-s-ai-breakout) [aberto] | 300–400 gerações para 15 clipes em 2 dias; redescrever tudo em cada prompt | Peça rápida de internet, humor | Grátis |
| [Coca-Cola 2025, VP Land](https://www.vp-land.com/stories/coca-cola-s-ai-holiday-ad-how-70-000-generated-clips-built-a-familiar-yet-new-commercial) [aberto] | Desenho à mão, imagem→vídeo, inpaint, logo composto, upscale; 70 mil+ clipes | Referência de pipeline de marca | Grátis |
| [McDonald's Holanda retirado do ar](https://www.wfmynews2.com/article/news/nation-world/mcdonalds-pulls-ai-generated-christmas-ad/507-0db86f78-adbf-4d71-881c-7837cdab69ed) [aberto] | "Milhares de takes", 10 pessoas, e o público rejeitou | Lembrar que esforço não salva ideia nem estranheza | Grátis |
| [Reflexões sobre a Coca, Dan Taylor-Watt](https://dantaylorwatt.substack.com/p/reflections-on-coca-colas-ai-assisted) [aberto] | Ou a IA é estilo assumido, ou não pode ser percebida; marca grande é mais cobrada | Escolher o caminho criativo | Grátis |
| [Guia para distinguir imagem de IA (Northwestern)](https://arxiv.org/pdf/2406.08651) [aberto, p. 1–8 de 54] | 5 famílias de defeito: anatomia, estilo, função, física, sociocultural | Revisar key visual | Grátis |
| [VBench](https://github.com/Vchitect/VBench) [aberto] | Dimensões objetivas de vídeo (consistência, tremulação, fluidez) | Base da nota; não precisa instalar | Licença não confirmei |
| [Código CONAR, anexos A, P e T](https://www.conar.org.br/codigos) [aberto] | Regras de bebida alcoólica | Obrigatório em peça com álcool | Grátis |
| [Zona segura Meta](https://www.facebook.com/business/help/980593475366490) [aberto] | Onde o texto não é coberto | Toda peça 9:16 | Grátis |


## 3. Como aplicar

### 3.1 Sinais de "cara de IA" no vídeo, com correção
| Sinal | Correção concreta |
|---|---|
| Forma que derrete ou muda no meio do plano | Cortar em 1–2 s antes do defeito; uma ação por plano; primeiro + último quadro |
| Rosto, roupa ou produto muda entre planos | Ficha de referência e mesma descrição em todo prompt (3.3) |
| Rótulo, logo ou letra deformados ("quase certos") | Arte real composta na montagem ou em 3D; conferir pausando no tamanho real |
| Peso falso: roda que desliza, pé que patina, objeto que flutua | Pedir contato e peso ("apoia e para"); cortar na ação; filmar o real |
| Mão segurando ou abrindo errado | Enquadrar sem os dedos, ou filmar a mão de verdade (celular + luz casada) |
| Líquido, gelo e condensação "de gel", gotas iguais | Macro curtíssimo; melhor ainda, plano real filmado composto |
| Câmera lenta "boiando" sem pedido | Acelerar para 130–200% na montagem (a Shy Kids precisou reacelerar muito) |
| Câmera passeando sem motivo em todo plano | Começar o prompt com câmera travada; no máximo 1 movimento com intenção |
| Todo plano com a mesma duração do gerador (5 ou 8 s) | Usar 0,5–2 s de cada clipe, na grade de batidas (3.5) |
| Transição "morph" do próprio modelo | Gerar planos separados; fazer match cut, wipe por objeto e corte seco na edição |
| Luz muda de lado; sombra some | Bíblia de luz (3.3), sombra de contato desenhada, um grade único no fim |
| Reflexo impossível, perspectiva que entorta | Reenquadrar; compor o reflexo; cortar |
| Figurantes e fundo que "fervem" | Desfocar o fundo, fundo limpo, inpaint, passada final só de limpeza |
| Visual de desenho 3D "fofo" que aparece sozinho | Fixar o estilo na imagem inicial; partir sempre do original, não da cópia da cópia |
| Voz plana, bipe, música sem pulso | Locução humana ou voz bem dirigida, trilha real, foley (lata, gelo, chuva) |

### 3.2 Sinais na arte parada (key visual, PDV, slide)
| Sinal | Correção |
|---|---|
| Pele e superfícies de plástico | Pedir lente, luz e **uma** imperfeição; grão leve no fim; conferir a 100% |
| "Cinematização": tudo pôr do sol, bokeh, laranja e azul | Dizer a luz real ("sol duro de meio-dia"), usar a paleta da marca |
| Hiper-detalhe por igual, nada em primeiro plano | Um ponto focal; resto simplificado |
| Composição centrada e simétrica, tudo limpo | Corte agressivo, produto sangrando a borda, camadas, assimetria |
| Texto e logo gerados | Tipografia montada em Figma, Canva ou Remotion, com fonte e arquivo oficiais |
| Produto flutuando | Sombra de contato + reflexo + contraluz na borda |
| Objeto sem função (alça solta, canudo duplo) | Listar os objetos da cena e checar um a um; remover |
| Cara de template: ícone fino, caixas iguais, fundo chapado | Palavra gigante em camada atrás e na frente do produto; textura real |

### 3.3 Consistência (cole o "cânone" numa pasta por projeto)
- **Personagem:** folha com frente, 3/4 dos dois lados, perfil, costas, expressão neutra e figurino. Bloco de texto fixo (idade, cabelo, roupa, marca visual) repetido **em todo prompt**, como se o modelo não soubesse do plano anterior. Rosto de pessoa real só com consentimento escrito.
- **Produto:** foto frontal em cor real + arte final em arquivo + 3/4 e topo. Coluna "quem desenha a embalagem" na shot list: close e final = arte real; produto girando = 3D; na mão = filmar ou cobrir letra miúda; fundo distante = modelo pode, mas conferir logo.
- **Luz:** uma ficha de 5 linhas: direção (relógio: "key às 10h, contraluz às 2h"), dureza, temperatura (K), contraste, cor do reflexo. Muda só se o roteiro mandar.
- **Cenário:** um quadro mestre por locação; os outros ângulos são derivados dele. Guardar camadas separadas (fundo, neon, objetos) para recompor.
- **Personagem sobre fundo azul/verde** quando houver risco de nota: troca o cenário sem perder a boa atuação (técnica de Gorochow).
- **Versão:** 9:16 pede geração ou enquadramento próprio; não confiar em recorte de 16:9.

### 3.4 Processo completo (cada etapa só avança se passar)
| Etapa | O que fazer | Aprovado quando |
|---|---|---|
| 1. Ideia | 1 página: público, 1 mensagem, onde roda, o que a marca recusa; 3 caminhos (seguro, ousado, cultural) | Frase única "depois de ver, a pessoa pensa ___"; dá para contar sem falar de IA |
| 2. Roteiro | Gancho em até 1,5 s, virada, produto, assinatura | Lido em voz alta cabe no tempo; funciona sem som |
| 3. Tratamento | Modelo 3.6 | Quem decide aprova o visual em 1 rodada |
| 4. Referências (mundo) | Cânone de 3.3; 5–10 quadros de estilo | Arquivos oficiais da marca na pasta; direitos conferidos |
| 5. Shot list | Modelo 3.6; marcar cada plano: código, filmar ou compor | Todo plano tem função; planos difíceis já têm plano B |
| 6. Animatic | Stills + trilha real na duração certa | Entende sem explicar; cortes caem na batida; texto cabe na zona segura |
| 7. Trava de imagem | Um still final por plano (início; e fim se preciso) | Rótulo, luz, figurino aprovados; daqui em diante não se redesenha |
| 8. Execução | Montar cada plano em código, foto ou vídeo real | Todos os planos cobertos com material verdadeiro |
| 9. Seleção | Folha de contato (3.8); escolher pelo serviço à história | Nenhuma reprovação automática (3.7) nos escolhidos |
| 10. Montagem | Corte na batida; lista de buracos → refazer só o que falta | Filme inteiro funciona; cada transição tem motivo |
| 11. Finalização | Composição do rótulo, limpeza, upscale, grade, tipografia, som, versões | Nota ≥ 85 e zero reprovação; conferido por outro modelo ou pessoa |

Triagem de pedidos de mudança: **verde** (movimento, tempo, câmera) resolve na geração; **amarelo** (ação, ângulo, expressão) pode exigir novo still; **vermelho** (personagem, roupa, cenário) volta à etapa 7 e reabre prazo.

### 3.5 Grade de batidas (30 fps)
120 BPM: 1 batida = 0,5 s = 15 quadros. 15 s = 30 batidas; 30 s = 60 batidas. Em outra trilha: quadros por batida = 1800 ÷ BPM.

**15 s (7 a 9 planos):** 0–2 s gancho (2 planos) · 2–6 s tensão (2) · 6–10 s virada com produto (2) · 10–12,5 s herói · 12,5–15 s assinatura.
**30 s (12 a 18 planos):** 0–3 s gancho · 3–10 s mundo e problema (4) · 10–14 s virada · 14–23 s recompensa (5) · 23–26 s herói · 26–30 s assinatura e aviso legal.

### 3.6 Modelos para preencher
**Tratamento (1 página)**
```
TÍTULO · duração · formato · onde roda
Mensagem única:
Sinopse (3 linhas):
Tom (3 palavras) e o que NÃO é (3 palavras):
Referências (com link) e o que copiar de cada: ritmo / tipografia / luz
Luz · paleta (hex) · lente · textura
Produto: como aparece, tamanho, quando
Tipografia: família, tamanho, camadas, palavras na tela
Som: trilha (BPM, licença), foley, locução
Transições (uma por corte, sem repetir em sequência)
Riscos e o que será filmado ou composto
```
**Shot list (uma linha por plano)**
```
nº | entra(s) | dura(s) | batida | função | enquadramento | ação (1) | câmera | luz |
texto na tela | som | transição de saída | método (código/filmar/compor) | embalagem (quem) | referências | plano B | takes | status
```
**Animatic (ffmpeg):** `animatic.txt` com `file 'p01.png'` + `duration 1.0` por plano, repetindo o último `file` no fim. `-t` é a duração total (15 ou 30).
```
ffmpeg -f concat -safe 0 -i animatic.txt -i trilha.wav -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -t 15 animatic.mp4
```
### 3.7 Exemplo original: "Caiu o TORÓ" (15 s, 9:16, 120 BPM)
TORÓ é uma bebida **fictícia**, sem álcool, água com gás de cajá e gengibre (não conferi registro do nome). Ideia: o calor só acaba quando cai o toró. Paleta: ocre estourado → azul-chuva + amarelo cajá. Adultos com mais de 25 anos; ninguém bebe em cena.
| # | Tempo | Imagem e ação | Texto | Som | Saída | Método |
|---|---|---|---|---|---|---|
| 1 | 0,0–1,0 | Macro do asfalto tremendo de calor, câmera travada | "40°" gigante, atrás do horizonte | zumbido, 1º golpe | corte seco | gerar |
| 2 | 1,0–2,0 | Nuca de pessoa adulta com suor, sol duro | — | respiração, bumbo | corte seco | gerar |
| 3 | 2,0–3,0 | Toldo de bar, bandeirola parada, um papel mal se mexe | "NEM VENTO" | silêncio, 1 estalo | chicote para baixo | gerar |
| 4 | 3,0–4,0 | Uma gota enorme bate no asfalto e solta vapor | — | impacto grave | match cut: círculo da gota → tampa da lata | gerar |
| 5 | 4,0–6,0 | Topo da lata visto de cima; o anel abre; gás | — | abertura real (foley) | jato cobre a tela | still real + compor anel e gás (ou filmar) |
| 6 | 6,0–8,0 | Chuva grossa em camadas; lata sobe entre elas | "CAIU" ocupando a tela, atrás e na frente da lata | trilha entra cheia | gota no visor vira wipe | compor (chuva + lata 3D/real) |
| 7 | 8,0–10,0 | Duas pessoas adultas erguem o rosto para a chuva e riem, latas fechadas na mão baixa | — | risada, chuva | corte no salto | gerar; rótulo composto ou fora de foco |
| 8 | 10,0–12,5 | Lata enorme (60% da altura), contraluz, reflexo no chão molhado, gotas reais | "TORÓ" atrás | batida forte, 1 trovão | zoom por dentro do O | arte real + fundo gerado |
| 9 | 12,5–15,0 | Lata + assinatura sobre fundo vivo com chuva caindo | "CAIU, REFRESCOU." | assinatura sonora | fim | montar em Remotion |

Se a bebida fosse alcoólica: manter sem ingestão (nem sugerida), todos parecendo ter mais de 25, sem animais "humanizados" ou animação que atraia criança, e cláusula de advertência em áudio e vídeo no final de vídeo de internet (CONAR, anexos A, P, T [aberto]).

### 3.8 Nota de qualidade (0 a 100) para o agente avaliador
**Antes de pontuar**, medir:
```
ffmpeg -i v.mp4 -vf "fps=2,scale=270:-1,tile=5x6" -frames:v 1 folha.png          # folha de contato (até 15 s; 30 s: tile=6x10)
ffmpeg -i v.mp4 -vf "select='gt(scene,0.3)',showinfo" -an -f null -              # tempos dos cortes
ffmpeg -i v.mp4 -vf "freezedetect=n=-60dB:d=0.5,blackdetect=d=0.05" -an -f null - # parado e preto
ffmpeg -i v.mp4 -af ebur128=peak=true -vn -f null -                              # volume e pico
```
Os comandos foram testados em arquivo sintético no computador de teste. O `freezedetect` só acusa o quadro inteiro parado; fundo parado atrás de algo em movimento se vê na folha de contato. Depois olhar quadro a quadro os planos com produto, rosto e mão, e comparar o rótulo lado a lado com a arte oficial.

**Reprovação automática (nota = REPROVADO, qualquer uma):**
1. Logo, rótulo ou texto deformado, inventado ou diferente da arte, em qualquer quadro legível.
2. Dedo/membro extra, rosto ou corpo derretendo, visível em 2 quadros ou mais.
3. Álcool: ingestão mostrada ou sugerida, pessoa que pareça ter menos de 25, ou falta da advertência.
4. Pessoa real, marca de terceiro, música ou imagem sem autorização; marca-d'água de gerador.
5. Informação falsa ou afirmação de produto não comprovada.
6. Texto essencial fora da zona segura.
7. Cara de slide/template, ou fundo congelado acusado pelo `freezedetect` fora do cartão final; bipe sintético.

| Bloco (pts) | Critério objetivo |
|---|---|
| Produto e marca (25) | arte idêntica (10) · cor da marca (3) · herói ≥ 45% da altura (4) · sombra de contato, reflexo e contraluz (5) · nitidez no herói (3) |
| Imagem e física (20) | zero tremulação/"fervura" (7) · peso e contato corretos (7) · anatomia limpa (6) |
| Consistência (15) | personagem (5) · produto entre planos (5) · direção de luz e cenário (5) |
| Direção e ritmo (15) | gancho até 1,5 s (4) · cortes a ±2 quadros da batida (5) · transições variadas, sem repetir em sequência (3) · todo plano com função (3) |
| Tipografia (10) | até 5 palavras por tela (3) · ≥ 0,4 s por palavra (3) · hierarquia e camadas (2) · ortografia (2) |
| Som (10) | trilha real com pulso (3) · foley nas ações (3) · −14 LUFS ±1 e pico ≤ −1 dBTP (2) · locução natural ou nenhuma (2) |
| Entrega (5) | 1080x1920, 30 fps constante (2) · sem quadro preto acidental (1) · nome, versão e registro de prompts (2) |

Os limites de 45%, 5 palavras, 0,4 s e −14 LUFS são metas internas que proponho, não norma.
**Zona segura Meta 9:16:** livre 14% no topo (269 px), 35% embaixo (672 px; 40% = 768 px se houver aviso legal) e 6% de cada lado (65 px). Percentuais de 14/35/6 vieram de resumos da busca; a página oficial aberta confirma a zona e os 40%.
**Arte parada:** usar Produto (35), Imagem (25), Composição e direção (20), Tipografia (20).
**Decisão:** ≥ 85 e nenhum bloco abaixo de 70% = entregar · 70–84 = corrigir os itens listados e reavaliar · < 70 = refazer o plano. Quem gerou não é o único avaliador.
**Saída do agente:** `{"nota":0,"reprovacoes":[],"blocos":{},"correcoes":[{"plano":1,"quadro":0,"problema":"","acao":""}],"decisao":""}`

## 4. Armadilhas
- Começar a gerar sem board travado: dobra o material e aproveita pouco (relato de Nasravi).
- Aprovar clipe por clipe. Quem aprova precisa ver o filme.
- Revisar só no celular pequeno. O quadro vira thumbnail e pôster; pausar em tamanho real.
- Vender "feito com IA" ou "deu muito trabalho" como argumento. O público julga o resultado.
- Refazer imagem a partir de imagem gerada várias vezes: perde definição e puxa o estilo.
- Prometer prazo de "1 dia" para filme de marca: os publicados levaram de dias a meses.
- Licença e indenização mudam conforme o plano da ferramenta; conferir antes de veicular.

## 5. Não confirmei
- Making of do filme da Secret Level e releases originais (Toys"R"Us, Silverside/Svedka): não abri; números vêm de páginas que os citam.
- Guia Northwestern: li só as primeiras 8 páginas (sumário e categorias).
- Página de revisão de trabalho de IA do Nasravi: o site bloqueou.
- Norma oficial de volume para Reels/TikTok; −14 LUFS é prática de mercado, não verifiquei.
- Regras de rotulagem de IA de cada plataforma e eventual norma CONAR específica de IA além do guia de influenciadores ([resumo na Lexology](https://www.lexology.com/library/detail.aspx?g=48c3aab8-0ff9-4f84-8cd0-2a1b97c4cb98) [aberto]).
- Duração/limites do Gemini Omni no app (10 s, 5 fotos) vi só na [página do Gemini](https://gemini.google/overview/video-generation/) [não aberto].
- Frases e formato da advertência do CONAR: conferir a resolução vigente com o jurídico antes de veicular.
