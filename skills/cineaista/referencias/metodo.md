# 09 · Da referência ao código
21/12/2026 · Guia para o agente que recebe a referência e o material da campanha.

## 1. Top 5

1. **Meça onde o olho muda de assunto.** Veja a folha inteira e depois os três frames de cada corte. Uma troca de palavra pode ocorrer dentro do mesmo plano.
2. **Separe o que viu do que decidiu.** “A forma circular continua no mesmo ponto” é observação. “Ligar uma gota ao topo da lata” é uma proposta para outra história.
3. **Escolha o som de destino antes de fechar os tempos.** Use ataques conferidos pelo ouvido na trilha aprovada. A música da referência fica fora do projeto.
4. **Desenhe o momento de leitura de cada plano.** Monte uma tira com imagens reais, texto final e eixo do movimento. Só desenvolva a animação quando essa tira contar a história.
5. **Reanalise o arquivo exportado.** Compare tempos e provas com a especificação. Um quadro correto no editor pode sair deslocado no MP4.

## 2. Banco

|Fonte e acesso|O que aproveitar e quando|Custo ou licença|
|---|---|---|
|[Google · compreensão de vídeo](https://ai.google.dev/gemini-api/docs/video-understanding) [aberto]|A amostragem estática padrão de 1 fps pode omitir detalhes rápidos. Forneça quadros adjacentes quando uma palavra pisca ou a câmera chicoteia.|Leitura pública. Preço de API não confirmado.|
|[HeyGen · processo de produção](https://www.heygen.com/en-in/blog/heygen-july-2026-release) [aberto]|A equipe descreve revisão de storyboard, esboços e keyframes. Adapte essas etapas ao trabalho local antes do render caro.|Relato público. Nenhum serviço da página é necessário.|
|[HyperFrames · repositório oficial](https://github.com/heygen-com/hyperframes) [aberto]|Agente escreve HTML e usa inspeção e render locais. Bom para texto, recortes, máscaras e produto em camadas.|Apache-2.0 no repositório; conferir cada componente.|
|[EditDuet · artigo dos autores](https://arxiv.org/abs/2509.10761) [aberto]|Separação entre editor e crítico. Passe a montagem pronta ao avaliador para ele localizar falhas e devolver ações concretas.|Resumo público. Não usei código do artigo.|
|[FFmpeg · filtros](https://ffmpeg.org/ffmpeg-filters.html) [aberto]|Use select para conferir frames pelo índice e scale para miniaturas. scdet é uma segunda leitura possível quando houver dúvida sobre um corte.|Instalação existente. Licença da compilação local não conferida.|

O fluxo abaixo é uma síntese prática. As metas de revisão são internas. Motor, som e avaliação estão nos outros arquivos desta pasta.

## 3. Como aplicar

### A entrada certa

- **Vídeo local** → rode o analisador. **Link** → use apenas o que puder acessar com autorização. Se só houver miniatura, declare isso e trabalhe como imagem até receber a mídia.
- **Print ou foto** → marque eixo, margens, proporção ocupada pelo produto, luz, contraste, planos de profundidade e ordem de leitura. Proponha dois movimentos e escolha pelo conteúdo. Tempo, BPM e curva ficam como “propostos”.
- **Conteúdo** → confira textos literais, fonte e data dos números, logo, foto recortada, trilha, autorização de uso, canal, formato, duração e restrições. Identifique cada arquivo por um ID. Separe referência de assets exportáveis.
- No notebook restrito, use somente arquivos e ferramentas permitidos. Sem execução local, prepare a especificação e a lista de provas. Não envie materiais internos a serviços externos.

### Análise local no PowerShell

Na pasta `cineaista`, com Python 3.10+ e FFmpeg recente no PATH, execute

```powershell
python .\scripts\analisar_referencia.py "D:\Vídeos da campanha\Referência 01.mp4" --destino "$env:TEMP"
```

A pasta pai precisa existir. Sem --destino, vale a pasta atual. Cada execução cria uma pasta analise-* exclusiva e imprime o caminho. Comece pelo resumo e pela folha. Não aceite uma pasta incompleta sem resumo.json.

|Arquivo|Como interpretar|
|---|---|
|resumo.json e tecnica.json|Resumo para o modelo e metadados completos do ffprobe. Tempos relativos ao primeiro quadro de vídeo. O resumo limita a lista a 80 cortes e 64 ataques.|
|contato.png|Até 30 miniaturas espaçadas por índice. O número embaixo é o frame original, começando em zero. folha_frames_s liga cada número ao tempo real.|
|cortes.json e f0000060.png etc.|Cada candidato i traz i−1, i e i+1 em resolução original quando existem. i é o primeiro quadro novo. Em corte seco não existe quadro intermediário.|
|paleta_aproximada no resumo|Oito grupos RGB mais frequentes e suas frações da amostra, quantizados em passos de 32. Use só como direção de cor.|
|volume.csv e ataques.json|RMS mono em dBFS a cada 10 ms, piso −120, e todos os ataques candidatos em segundos. Sem áudio, audio fica null e esses arquivos não são criados.|

O detector mede a diferença média absoluta RGB entre vizinhos reduzidos a 48×48, dividida por 255. Também compara as cores e o que acontece nos quadros vizinhos, para achar corte em cena escura. Use `--sensibilidade 1.5` se faltarem cortes ou `--sensibilidade 0.7` se houver clarões demais. Confira visualmente. Para uma fusão, localize início, meio e fim à mão.

O áudio usa a subida do RMS contra os 50 ms anteriores e separa picos por pelo menos 220 ms. O BPM vem do grupo de intervalos mais recorrente entre 300 e 1.000 ms, com tolerância de 30 ms, mínimo de três intervalos e 40% do total. Sem consenso, retorna null. Voz, síncope e subdivisões enganam. Marque os acentos úteis ouvindo a trilha.

### Modelo de especificação preenchido

Exemplo de trecho de 3 s a 30 fps. Substitua os nomes fictícios pelos arquivos aprovados. Repita a estrutura de plano até cobrir o filme. Intervalos [início, fim) excluem o fim. Keyframes são globais. Coordenadas em px desde o alto à esquerda. Âncora no centro, escala uniforme. A curva indicada em cada segmento vale até a chave seguinte.

```yaml
projeto: exemplo
tela: [1080, 1920]
fps: 30
total_frames: 90
zona_segura_xyxy: [65, 269, 1015, 1248]  # Meta 9:16; ver qualidade.md
assets:
  lata: {arquivo: lata.png, uso: produto, status: verificar}
  marca: {arquivo: marca.svg, uso: logo, status: verificar}
  tipo: {arquivo: condensada.woff2, status: verificar}
  musica: {arquivo: faixa.wav, status: verificar}
som:
  - {id: musica, inicio_f: 0, fim_f: 90, offset_s: 0, ganho_db: -6, acentos_f: [15, 30, 60], fade_out_f: 6}
planos:
  - id: P01
    faixa: [0, 30]
    funcao: criar expectativa
    quadro_guia: "f18 · arco de luz contorna a palavra"
    camera: fixa
    camadas:
      - {z: 0, tipo: gradiente, cor: "#132C32", angulo_f_graus: [[0, 0], [29, 20]], curva: linear}
      - {z: 1, tipo: arco_svg, centro: [540, 780], raio: 320, traco_px: 18, revelacao: [[0, 0], [15, 1]], curva: easeOutCubic}
      - {z: 2, texto: "GELA", fonte: tipo, tamanho_px: 260, cor: "#FFFFFF", xy: [540, 780], escala: [[0, 0.8], [6, 1]], curva: easeOutCubic}
    saida: {tipo: corte_seco, frame: 30, duracao_f: 0, elo: centro_do_arco}
  - id: P02
    faixa: [30, 90]
    funcao: revelar produto e assinar
    quadro_guia: "f60 · lata com rótulo livre e marca acima"
    camera: fixa
    camadas:
      - {z: 0, tipo: luz_radial, cor: "#639DA0", x_f_px: [[30, 350], [89, 620]], curva: linear}
      - {z: 1, tipo: sombra_elipse, xy: [540, 1130], tamanho: [340, 35], blur_px: 16, opacidade: 0.5}
      - {z: 2, id: lata, ancora: base_central, xy: [540, 1130], altura_f_px: [[30, 560], [40, 700]], curva: easeOutCubic}
      - {z: 3, id: marca, xy: [540, 360], largura_px: 240, opacidade: [[55, 0], [60, 1]], curva: linear}
    saida: {tipo: fim, frame_exclusivo: 90}
provas: [0, 6, 15, 18, 29, 30, 31, 40, 60, 89]
```

Para transição com sobreposição, registre plano de origem e destino, intervalo, camada superior, máscara e curva. Conte a sobreposição uma única vez. Converta cada acento por `floor(segundos × fps + 0.5)` sem acumular arredondamentos. Para vídeo com fps variável use os tempos medidos na origem. No destino, mantenha fps fixo.

### Sete pedidos para colar em sequência

**1 · Analisar**

> Leia resumo.json, contato.png e os trios relevantes. Entregue uma tabela com frame, tempo, evidência visível, ação, escala relativa, hierarquia, troca sonora, hipótese e confiança. Separe movimento de câmera de movimento de camada. Marque cortes falsos, mudanças omitidas e o que exige outro quadro. Se só tiver uma foto, deixe o tempo indeterminado.

**2 · Traduzir em princípios**

> Escolha três relações que expliquem o efeito da referência. Para cada uma, mostre evidência, princípio, aplicação original ao meu conteúdo e o que vai mudar. Crie outra ideia central, ordem de revelação e composição. Preserve só relações gerais de ritmo, contraste e continuidade. Exclua frames, frases, trilha e símbolos exclusivos da referência do render.

**3 · Especificar e desenhar**

> Confira os assets e a faixa de destino. Preencha o modelo acima e desenhe uma tira numerada com um quadro de leitura por plano, feito em SVG ou HTML com os arquivos reais. Declare o primeiro e último frame, função, curva, som, transição e prova de cada plano. Valide cobertura, legibilidade e autorização. Se faltar algo, marque o espaço na prova e bloqueie a exportação final desse material.

**4 · Codar**

> Implemente a especificação em pasta nova usando o motor escolhido na SKILL.md. Separe dados, planos e composição. Faça o estado depender do frame ou de uma timeline pausada posicionada em frame/fps. Aguarde fontes e imagens, fixe a semente de partículas e preserve a proporção do produto. Sem gerador de vídeo. Registre o comando de render e a versão do ambiente.

**5 · Produzir provas**

> Exporte os frames listados, todos os limites i−1/i/i+1 válidos, o meio de cada transição e os extremos de escala. Faça um MP4 leve com áudio e uma folha numerada. Abra os arquivos, verifique fontes, sombra, recortes e números em tamanho real. Rode o analisador no MP4. Informe o que realmente abriu, mediu e ouviu.

**6 · Criticar**

> Como avaliador, examine primeiro a montagem sem ler a justificativa do editor. Pareie momentos pela função narrativa. Compare a referência e o resultado em ocupação do produto, contraste, tempo de leitura, curva e distância ao acento. Compare o rótulo com a arte oficial. Para cada falha entregue plano, frame, evidência, valor esperado, observado e ajuste. Aplique a nota de qualidade.md. Sinalize qualquer semelhança específica que deva ser redesenhada.

**7 · Corrigir e fechar**

> Corrija a causa de cada falha em uma nova versão. Gere as mesmas provas, compare antes e depois e revise os planos vizinhos. Renderize o filme completo, confira duração, áudio, início e fim e repita a análise no arquivo final. Entregue MP4, código, especificação, relação de assets, provas e relatório de pendências. Respeite a regra de parada abaixo.

**Parada proposta.** Uma versão inicial e até duas rodadas de correção. Exija nota ≥85/100, cada bloco ≥70%, nenhuma reprovação de qualidade.md, duração exata em frames e cortes secos destinados a acentos a até um frame do alvo confirmado. Para aprovar, confira o filme inteiro com som e obtenha revisão independente. Se persistir falha ou faltar validação, entregue a melhor prévia identificada como pendente, com frame, motivo e decisão necessária.

### Prova local reproduzível

Windows, Python 3.12.10, FFmpeg e ffprobe 9.1. Na raiz do banco, este teste cria material descartável em uma pasta inédita e preserva as execuções anteriores.

```powershell
$d=Join-Path $env:TEMP ("Prova vídeo "+[guid]::NewGuid())
New-Item -ItemType Directory $d | Out-Null
$v=Join-Path $d "Café código.mkv"
ffmpeg -v error -n -f lavfi -i "color=red:s=180x320:r=30:d=2" -f lavfi -i "color=blue:s=180x320:r=30:d=3" -f lavfi -i "color=yellow:s=180x320:r=30:d=3" -f lavfi -i "aevalsrc=if(lt(mod(t+0.25\,0.5)\,0.04)\,0.7*sin(2*PI*800*t)\,0):s=48000:d=8" -filter_complex "[0:v][1:v][2:v]concat=n=3:v=1:a=0[v]" -map "[v]" -map 3:a -c:v ffv1 -c:a pcm_s16le $v
$r=python scripts/analisar_referencia.py $v --destino $d
Get-Content "$r/resumo.json" -Encoding UTF8
```

|Medição|Esperado|Obtido e erro|
|---|---|---|
|Cortes a 30 fps|60 e 150|60 e 150, erro máximo 0 frame. Nenhum extra.|
|Ataques|16 de 0,25 a 7,75 s a cada 0,5 s|16, erro absoluto máximo 0 ms na grade de 10 ms.|
|Andamento|120 BPM|120 BPM, erro 0 BPM.|

Conferi os seis PNGs por assinatura de cor e os números de uma amostra da folha. Repeti em pasta com espaço e acento. Um vídeo cinza de 1 s sem áudio retornou zero cortes e áudio nulo.

**Fechamento do ciclo.** Fiz uma segunda montagem por código com dois fundos, moldura central e aproximação contínua. Escolhi o ataque de 2,25 s do teste e programei a troca de cor em f68. A reanálise encontrou apenas f68 a 2,267 s, erro de programação zero e desvio de cerca de 17 ms do pulso por arredondamento. É uma prova de sincronismo. A qualidade criativa depende da revisão visual.

## 4. Armadilhas

- Um flash pode gerar dois candidatos. Um corte entre produtos quase idênticos pode passar despercebido. Confira o movimento entre amostras.
- A paleta é global e aproximada. Não use esses hexadecimais para reproduzir cor oficial. RMS não substitui medição de loudness.
- O script usa o primeiro vídeo e o primeiro áudio, carrega miniaturas e áudio em memória e salva PNGs para cada corte. Use trechos curtos sem capa como primeira faixa. Muitos candidatos consomem disco.
- Não compartilhe tecnica.json sem conferir os metadados e caminhos. Em falha, a pasta parcial permanece disponível.
- Uma prova estática não valida ritmo. Assista em velocidade normal e reveja devagar apenas os pontos suspeitos.

## 5. Não confirmei

Precisão com música comercial, fala sobreposta, flashes, HDR, vídeos longos ou múltiplas faixas. Execução em FFmpeg anterior ao 7 (há caminho alternativo, não testado) e políticas do notebook corporativo. Não avaliei um comercial real com os arquivos da marca.
