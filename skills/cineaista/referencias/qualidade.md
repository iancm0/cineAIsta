# Qualidade

## Sinais de amador, com correção
| Sinal | Correção |
|---|---|
| Ícone fino, caixas iguais, fundo parado | Forma da marca em movimento, camadas, textura real |
| Produto flutuando sem motivo | Sombra de contato, reflexo e contraluz |
| Mesma entrada em toda cena | Uma transição por corte, ligada ao conteúdo |
| Tudo centrado e simétrico | Corte agressivo, produto sangrando a borda, assimetria |
| Texto demais | Uma ideia por tela, tempo de leitura medido |
| Efeito sem função | Tire. Se o plano piorar, volte com ele |
| Contexto WebGL perdido (branco ou quadro repetido) | Render completo e conferência de todos os trechos |

### 3.5 Grade de batidas (30 fps)
120 BPM: 1 batida = 0,5 s = 15 quadros. 15 s = 30 batidas; 30 s = 60 batidas. Em outra trilha: quadros por batida = 1800 ÷ BPM.

**15 s (7 a 9 planos):** 0–2 s gancho (2 planos) · 2–6 s tensão (2) · 6–10 s virada com produto (2) · 10–12,5 s herói · 12,5–15 s assinatura.
**30 s (12 a 18 planos):** 0–3 s gancho · 3–10 s mundo e problema (4) · 10–14 s virada · 14–23 s recompensa (5) · 23–26 s herói · 26–30 s assinatura e aviso legal.


### 3.8 Nota de qualidade (0 a 100) para o agente avaliador
**Antes de pontuar**, rode `scripts/conferir_video.py`. À mão, os comandos são:
```
ffmpeg -i v.mp4 -vf "fps=2,scale=270:-1,tile=5x6" -frames:v 1 folha.png          # folha de contato (até 15 s; 30 s: tile=6x10)
ffmpeg -i v.mp4 -vf "scdet=threshold=10" -an -f null -              # tempos dos cortes
ffmpeg -i v.mp4 -vf "freezedetect=n=-60dB:d=0.5,blackdetect=d=0.05" -an -f null - # parado e preto
ffmpeg -i v.mp4 -af ebur128=peak=true -vn -f null -                              # volume e pico
```
Os comandos foram testados em arquivo sintético. O `freezedetect` só acusa o quadro inteiro parado; fundo parado atrás de algo em movimento se vê na folha de contato. Depois olhar quadro a quadro os planos com produto, rosto e mão, e comparar o rótulo lado a lado com a arte oficial.

**Reprovação automática (nota = REPROVADO, qualquer uma):**
1. Logo, rótulo ou texto deformado, inventado ou diferente da arte, em qualquer quadro legível. Em marca fictícia autorizada, compare com a arte aprovada do próprio projeto.
2. Dedo/membro extra, rosto ou corpo derretendo, visível em 2 quadros ou mais.
3. Álcool: ingestão mostrada ou sugerida, pessoa que pareça ter menos de 25, ou falta da advertência.
4. Pessoa real, marca de terceiro, música ou imagem sem autorização.
5. Informação falsa ou afirmação de produto não comprovada.
6. Texto essencial fora da zona segura.
7. Cara de slide/template, ou fundo congelado acusado pelo `freezedetect` fora do cartão final; bipe sintético.

| Bloco (pts) | Critério objetivo |
|---|---|
| Produto e marca (25) | arte idêntica (10) · cor da marca (3) · herói com 45 a 75% da altura (4) · sombra de contato, reflexo e contraluz (5) · nitidez no herói (3) |
| Imagem e física (20) | zero tremulação/"fervura" (7) · peso e contato corretos (7) · anatomia limpa (6) |
| Consistência (15) | personagem (5) · produto entre planos (5) · direção de luz e cenário (5) |
| Direção e ritmo (15) | gancho até 1,5 s (4) · cortes a ±1 quadro da batida (5) · transições variadas, sem repetir em sequência (3) · todo plano com função (3) |
| Tipografia (10) | até 5 palavras por tela (3) · ≥ 0,4 s por palavra (3) · hierarquia e camadas (2) · ortografia (2) |
| Som (10) | trilha com pulso claro e timbre convincente; sintetizada só como provisória (3) · foley nas ações (3) · −14 LUFS ±1 e pico ≤ −1 dBTP (2) · locução natural ou nenhuma (2) |
| Entrega (5) | 1080x1920, 30 fps constante (2) · sem quadro preto acidental (1) · nome, versão e lista de arquivos (2) |

Esta tabela é a referência única: se outro arquivo da skill disser diferente, vale o que está aqui (packshot final: até 3 palavras). Os limites de 45%, 5 palavras, 0,4 s e −14 LUFS são metas internas que proponho, não norma.
**Zona segura Meta 9:16:** livre 14% no topo (269 px), 35% embaixo (672 px; 40% = 768 px se houver aviso legal) e 6% de cada lado (65 px). Percentuais de 14/35/6 vieram de resumos da busca; a página oficial aberta confirma a zona e os 40%.
**Arte parada:** usar Produto (35), Imagem (25), Composição e direção (20), Tipografia (20).
**Decisão:** ≥ 85 e nenhum bloco abaixo de 70% = entregar · ≥ 85 com algum bloco abaixo de 70% = corrigir esse bloco · 70–84 = corrigir os itens listados e reavaliar · < 70 = refazer o plano. Quem gerou não é o único avaliador. Acabaram as rodadas e ainda falta algo: entregar como prévia, dizendo o que ficou pendente.
**Saída do agente:** `{"nota":0,"reprovacoes":[],"blocos":{},"correcoes":[{"plano":1,"quadro":0,"problema":"","acao":""}],"decisao":""}`

