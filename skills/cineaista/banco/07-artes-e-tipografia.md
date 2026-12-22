# Arte estática feita com código (KV, pôster, post, PDV, slide)

Pesquisado em 21/12/2026. [aberto] = abri a página. [não aberto] = só vi na busca. Preços e versões são desta data.
Como funciona: você entrega **referência + conteúdo real**; o agente (Opus, GPT ou Gemini) escreve HTML/CSS/SVG e exporta PNG/PDF. Produto, logo, rótulo e texto são sempre os arquivos verdadeiros. O molde da seção 3.2 foi testado em um computador com uma garrafa desenhada no lugar da foto; os modelos não foram comparados entre si.

## 1. Top 5 (em ordem)

1. **Foto real recortada, boa e grande.** O código posiciona e faz sombra e reflexo, mas não salva foto escura, torta ou de baixa resolução.
2. **Ficha de direção antes do código** (modelo em `05-referencias-visuais.md`): o que copiar da referência em escala, camadas, luz, cor e tipografia, sem copiar a obra.
3. **Uma hierarquia, poucas palavras, condensada gigante**, com o produto passando na frente de um pedaço do título sem esconder letra inteira.
4. **Conar antes do layout** (seção 2.6).
5. **Exportar, olhar e corrigir.** O agente abre cada PNG e confere. No teste, a 1ª versão escondia uma letra e o PDF saiu com página extra; só apareceu olhando.

## 2. Banco

### 2.1 Ferramentas

| Ferramenta | Para quê e quando | Custo / licença |
|---|---|---|
| [Playwright: screenshot](https://playwright.dev/docs/screenshots) e [PDF](https://playwright.dev/docs/api/class-page#page-pdf) [aberto] | **Padrão**: PNG em qualquer tamanho e PDF a partir do HTML. `omitBackground` dá PNG transparente | Grátis |
| [Chrome DevTools, "Capture node screenshot"](https://developer.chrome.com/docs/devtools/dom#screenshot) [aberto] | **Sem instalar nada** (notebook corporativo): botão direito no elemento e capturar | Grátis |
| [Remotion still](https://www.remotion.dev/docs/cli/still) [não aberto] | Quando a peça já existe no vídeo em Remotion: sai PNG/PDF do mesmo código | [Grátis para pessoa ou empresa de até 3 pessoas](https://www.remotion.dev/docs/license/pricing) [aberto]; acima disso é pago (Creators US$ 25 por pessoa/mês) |
| [Satori](https://github.com/vercel/satori) [aberto] | HTML → SVG em lote (centenas de preços ou lojas). Só parte do CSS; fonte variável sai no peso padrão | Aberto |
| [WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/common_use_cases.html) [aberto] | PDF para gráfica com CMYK (`device-cmyk()`), perfil ICC, PDF/X e [sangria e marcas](https://doc.courtbouillon.org/weasyprint/stable/api_reference.html) [aberto]. Não é navegador: efeitos podem não sair | Aberto |
| [Paged.js](https://pagedjs.org/en/documentation/5-web-design-for-print/) [aberto] | Sangria e marcas de corte no Chrome (`bleed`, `marks: crop`) | Aberto |
| [Ghostscript](https://ghostscript.readthedocs.io/en/latest/VectorDevices.html) [aberto] | Converter o PDF para CMYK / PDF/X-3 | Conferir licença (não conferi) |
| [rembg](https://github.com/danielgatis/rembg) [aberto] | Recortar o fundo da foto no próprio PC: `rembg i foto.jpg produto.png` (Python 3.12+). Alternativas: remover fundo do Adobe, Canva ou PhotoCraft | MIT (o modelo de recorte pode ter outra licença) |
| [canvas-design (Anthropic)](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) [aberto] | Referência de acabamento; puxa para arte abstrata, então não mande "seguir à risca" em peça de produto | Apache-2.0 |

Skills já instaladas (taste, impeccable, Remotion, HyperFrames): ver `02-skills-e-repositorios.md`.

### 2.2 Recursos de código que dão cara de foto

| Efeito | Recurso |
|---|---|
| Sombra que segue o recorte | [`filter: drop-shadow()`](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/drop-shadow) [aberto] (o `box-shadow` faz um retângulo) |
| Reflexo que desaparece | cópia com `scale: 1 -1` + [`mask-image`](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image) [aberto] em degradê |
| Luz, gotas e textura sobre a foto | [`mix-blend-mode`](https://developer.mozilla.org/en-US/docs/Web/CSS/mix-blend-mode) [aberto]: `screen` para luz, `overlay` para grão, `multiply` para sombra |
| Grão de filme sem arquivo | [SVG `feTurbulence`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) [aberto] com `seed` fixo |
| Contato com o chão | elipse com `radial-gradient`, pequena e escura, na base |
| Fundo com profundidade | dois `radial-gradient` (luz atrás do produto + escurecer as bordas) |

### 2.3 Foto de bebida: o que pedir ao fotógrafo e o que o código faz

Fontes: [Canon SNAPSHOT](https://snapshot.asia.canon/en/article/tips-for-photographing-a-cold-beverage-in-a-glass) [aberto] e [Steve Giralt na PetaPixel](https://petapixel.com/2020/10/27/five-tips-for-better-beverage-photos-from-steve-giralt/) [aberto]. A coluna do código é sugestão minha.

| Assunto | Na foto real | No código |
|---|---|---|
| Líquido aceso | contraluz difusa ou cartão refletor atrás | brilho radial atrás do produto |
| Contorno | tiras de luz laterais atrás, cartões pretos | `drop-shadow` quente fino nas bordas, sem virar halo branco |
| Rótulo | rebatedor branco na frente, sem brilho em cima | **não aplicar efeito sobre o rótulo** |
| Condensação | névoa de água; glicerina para gota grande | foto real de gotas em `screen`, só no vidro |
| Gelo | gelo de acrílico | gelo fotografado à parte, recortado, na frente e atrás |
| Fundo | degradê muda a cor do líquido | cor do fundo escolhida junto com a do líquido |

Peça sempre: foto em alta, fundo liso, mesma altura de câmera da peça, e uma versão com contraluz.

### 2.4 Composição, cor e tipografia

| Referência | Para quê |
|---|---|
| [Practical Typography, regras-chave](https://practicaltypography.com/summary-of-key-rules.html) [aberto] | Caixa alta pequena com 5 a 12% de espaçamento extra; entrelinha 120 a 145% no corpo |
| [Google Fonts Knowledge](https://fonts.google.com/knowledge) [aberto] | Escolher e combinar fontes |
| [Fonts In Use](https://fontsinuse.com/) [aberto] | Fontes em campanhas reais |
| [Ads of the World](https://www.adsoftheworld.com/) [aberto] | Campanhas por categoria |
| [The Dieline](https://thedieline.com/) [aberto] | Rótulo e embalagem |
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) [aberto] | Contraste mínimo 4,5:1 (texto normal) e 3:1 (grande) |
| [Müller-Brockmann, Grid Systems](https://niggli.ch/en/products/rastersysteme-fur-die-visuelle-gestaltung) [não aberto] | O livro de grid |
| [Ellen Lupton, Thinking with Type](https://mitpressbookstore.mit.edu/book/9781568989693) [não aberto] | Hierarquia |

**Receita (prática minha):** grid de 6 ou 12 colunas, margem de 6 a 8% da largura; produto com 50 a 70% da altura; título de até 4 palavras, entrelinha 0,85 a 0,95; 1 cor dominante, 1 de destaque em um lugar só; até 2 famílias de fonte.

### 2.5 Fontes grátis, uso comercial, com todos os acentos do português

Conferi os arquivos do [google/fonts](https://github.com/google/fonts) em 21/12/2026: todas as abaixo são **SIL OFL 1.1**, link da licença [aberto] (`…/ofl/<pasta>/OFL.txt`).

- Título: [Anton](https://raw.githubusercontent.com/google/fonts/main/ofl/anton/OFL.txt), [Bebas Neue](https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/OFL.txt) (só caixa alta), [League Gothic](https://raw.githubusercontent.com/google/fonts/main/ofl/leaguegothic/OFL.txt), [Oswald](https://raw.githubusercontent.com/google/fonts/main/ofl/oswald/OFL.txt), [Big Shoulders](https://raw.githubusercontent.com/google/fonts/main/ofl/bigshoulders/OFL.txt), [Sofia Sans Extra Condensed](https://raw.githubusercontent.com/google/fonts/main/ofl/sofiasansextracondensed/OFL.txt)
- Família completa: [Barlow Condensed](https://raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/OFL.txt) (pesos fixos, boa para PDF), [Archivo](https://raw.githubusercontent.com/google/fonts/main/ofl/archivo/OFL.txt) (variável em largura e peso)
- Texto: [Inter](https://raw.githubusercontent.com/google/fonts/main/ofl/inter/OFL.txt), [Instrument Sans](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt)
- Toque manual, pouco: [Caveat Brush](https://raw.githubusercontent.com/google/fonts/main/ofl/caveatbrush/OFL.txt), [Kaushan Script](https://raw.githubusercontent.com/google/fonts/main/ofl/kaushanscript/OFL.txt)
- Evite em texto com "º/ª": Sedgwick Ave Display não tem esses sinais.

Baixe o arquivo e use com `@font-face`; não dependa de fonte instalada nem de internet.

### 2.6 Conar (bebida alcoólica)

[Códigos do Conar](https://www.conar.org.br/codigos) [aberto]; [PDF 2026](https://conar.wpenginepowered.com/wp-content/uploads/2026/08/Codigo_CONAR_2026.pdf) [não aberto]. Anexos A (destilados), P (cerveja e vinho) e T (ices).

- Sem "beba já", sem exagero de unidades, sem cena de ingestão (nem sugerida).
- Pessoas com mais de 25 anos, de fato e na aparência; nada infantil nem bicho "humanizado".
- Sem ligar a sucesso, sedução, coragem, direção, esporte ou trabalho.
- Advertência obrigatória (ex.: "BEBA COM MODERAÇÃO"); copie a opção do anexo certo.
- **PDV:** advertência **mais** "VENDA E CONSUMO PROIBIDOS PARA MENORES DE 18 ANOS", com contraste.
- **Rua/outdoor:** só produto, marca e/ou slogan, mais advertência. O código tem tabela de corpo mínimo (16 pt até 250 cm², subindo até 48 pt na faixa de 4.001 a 5.000 cm²); confira no original.

### 2.7 Gerador de imagem (opcional, só fundo e textura)

Nunca para produto, logo, rótulo ou texto. Opções: [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/), [GPT Image 2.6](https://developers.openai.com/api/docs/guides/image-prompting), [FLUX 3.1](https://bfl.ai/blog/flux-3-1) (US$ 0,015 a 0,030 por 1 MP) e [Midjourney V9](https://www.midjourney.com/updates/version-9/) [todos aberto]. Midjourney exige plano Pro ou Mega de empresa com receita acima de US$ 1 milhão/ano ([termos](https://docs.midjourney.com/hc/en-us/articles/32083055291277-Terms-of-Service) [aberto]). No Google corporativo, veja a [indenização de IA](https://cloud.google.com/terms/generative-ai-indemnified-services) [aberto] e confirme o plano com a TI.
Prompt: `Empty wet black stone surface, warm backlight through haze, deep green background, no objects, no text, no logo.`

## 3. Como aplicar

### 3.1 Fluxo

1. Monte a pasta: `ref/` (referência), `conteudo/` (textos.md, números), `fotos/` (PNG recortado), `fontes/`, `saida/`.
2. O agente escreve a ficha de direção e você aprova.
3. Ele faz o KV mestre em HTML, exporta e **abre as imagens** para conferir.
4. Depois desdobra os formatos. Impressão por último.

### 3.2 Molde testado (`peca.html` + `exportar.py`)

```html
<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<style>
@font-face{font-family:Titulo;src:url(fontes/Anton-Regular.ttf)}
@font-face{font-family:Apoio;src:url(fontes/BarlowCondensed-SemiBold.ttf)}
*{margin:0;box-sizing:border-box}
body{width:100vw;height:100vh;overflow:hidden;position:relative;isolation:isolate;
  background:radial-gradient(ellipse 70% 45% at 50% 50%,#2a7a5c,#0F3D2E 50%,#04120d)}
body>*{position:absolute}
.chao{inset:86% 0 0 0;background:linear-gradient(#0a2a1f,#010604)}
.titulo{top:6%;width:100%;text-align:center;font:400 min(25vw,17vh)/.9 Titulo;color:#f4efe6;text-transform:uppercase}
.produto,.reflexo,.sombra{left:50%;translate:-50% 0}
.produto{bottom:14%;height:54%;filter:drop-shadow(-.8vmin 0 1.2vmin #ffb45a88) drop-shadow(.8vmin 0 1.2vmin #ffe2b055)}
.reflexo{top:86%;height:54%;scale:1 -1;opacity:.4;filter:blur(3px);mask-image:linear-gradient(to top,#000,transparent 40%)}
.sombra{top:84.8%;width:36vmin;height:2.6vmin;background:radial-gradient(closest-side,#000,transparent)}
.grao{inset:0;width:100%;height:100%;opacity:.18;mix-blend-mode:overlay}
.legal{bottom:2.5%;width:100%;text-align:center;font:600 2.3vmin Apoio;letter-spacing:.06em;color:#fff}
@media (orientation:landscape){
  .titulo{top:26%;left:4%;width:56%;font-size:min(14vw,27vh)}
  .produto,.reflexo,.sombra{left:76%}
}
@media (max-aspect-ratio:3/5){ /* 9:16 com aviso legal: nada importante nos 40% de baixo */
  .titulo{top:9%;font-size:12vh}  .chao{top:58%}
  .produto{bottom:42%;height:30%} .reflexo{top:58%;height:30%}
  .sombra{top:57.3%}              .legal{bottom:40.3%}
}
</style>
<div class="chao"></div>
<h1 class="titulo">Frio de<br>verdade</h1>
<img class="reflexo" src="fotos/produto.png" alt="">
<div class="sombra"></div>
<img class="produto" src="fotos/produto.png" alt="Produto">
<svg class="grao"><filter id="r"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#r)"/></svg>
<p class="legal">BEBA COM MODERAÇÃO. VENDA E CONSUMO PROIBIDOS PARA MENORES DE 18 ANOS.</p>
```

```python
import pathlib
from playwright.sync_api import sync_playwright

raiz = pathlib.Path(__file__).parent
(raiz / "saida").mkdir(exist_ok=True)

def abrir(nav, w, h, escala=1):
    pg = nav.new_page(viewport={"width": w, "height": h}, device_scale_factor=escala)
    pg.goto((raiz / "peca.html").as_uri())
    pg.evaluate("document.fonts.ready")
    return pg

with sync_playwright() as p:
    nav = p.chromium.launch(channel="chrome", headless=False)
    for nome, w, h in [("vertical", 1080, 1920), ("retrato", 1080, 1350),
                       ("quadrado", 1080, 1080), ("horizontal", 1920, 1080)]:
        abrir(nav, w, h).screenshot(path=raiz / "saida" / f"{nome}.png")
    # A3 com 3 mm de sangria (303 x 426 mm) em 300 dpi
    abrir(nav, 1145, 1610, 3.125).screenshot(path=raiz / "saida" / "cartaz-a3-300dpi.png")
    nav.close()
    nav = p.chromium.launch(channel="chrome")  # PDF: RGB e sem marcas de corte
    abrir(nav, 1145, 1610).pdf(path=raiz / "saida" / "cartaz-a3.pdf", width="303mm",
                               height="426mm", print_background=True, page_ranges="1")
    nav.close()
```

### 3.3 Formatos

| Formato | Tamanho | Como recompor |
|---|---|---|
| Stories/Reels | 1080×1920 | título em cima, produto no centro, respiro em cima, embaixo e nas laterais |
| Feed retrato / quadrado | 1080×1350 / 1080×1080 | produto grande, título atrás |
| Slide / tela | 1920×1080 | produto em um terço, título nos outros dois |
| PDV | medida real + sangria | 1 frase, produto enorme, legais do PDV |

A Meta [recomenda](https://www.facebook.com/business/help/980593475366490) [aberto] topo, base e laterais livres no 9:16 e, **em anúncio de Reels com aviso legal, os 40% de baixo sem texto, logo ou elemento importante**. Não publica margem em pixel: confira no "Safe zone guardrail" do Gerenciador.

### 3.4 Impressão

Base: [guia da Printi](https://www.printi.com.br/assets/final/pdf/Guia-de-impressao.pdf) e [perfis da ECI](https://eci.org/doku.php?id=en:downloads) [aberto]. **O manual da sua gráfica vale mais.**

- Sangria 3 mm e margem de segurança 3 mm; marcas de corte; CMYK; 300 dpi no tamanho final.
- Preto de texto pequeno só K100; preto grande composto conforme a gráfica; nunca 400%. Linha acima de 2 pt.
- Fontes em curvas ou embutidas; PDF/X-1a. Perguntar o perfil (FOGRA51 revestido, FOGRA52 não revestido).
- **O PDF do Chrome não é arte-final.** No teste: partes com sombra, desfoque e máscara viraram imagem de 72 dpi, e a fonte variável virou Type 3. Saídas: mandar o **PNG de 300 dpi** (a gráfica converte) ou fazer os efeitos dentro da foto e usar fonte de peso fixo. E o [MDN do `@page`](https://developer.mozilla.org/en-US/docs/Web/CSS/@page) [aberto] não lista `bleed` nem `marks` entre o que os navegadores implementam.
- Conversão para CMYK (comando da documentação, não testei; exige `PDFX_def.ps` apontando para o perfil ICC):
  `gs -dPDFX=3 -dBATCH -dNOPAUSE -sColorConversionStrategy=CMYK -sDEVICE=pdfwrite -sOutputFile=saida-x3.pdf PDFX_def.ps entrada.pdf`
- Depois de converter, revise verdes, laranjas e azuis vivos da marca.

### 3.5 Dez pedidos prontos para o agente

Cole antes: *"Faça em HTML/CSS/SVG e exporte com o script. Use só as fotos, logo e fontes da pasta; não redesenhe rótulo nem logo; não invente preço, número ou frase; siga o Conar; abra os PNG, confira e corrija antes de me mostrar."*

1. **Ficha:** "Analise `ref/` e escreva a ficha de direção (grid, escala do produto, camadas, luz, paleta em HEX, tipografia). Mostre 3 esboços cinza diferentes e espere eu escolher."
2. **KV mestre:** "Crie o KV 1080×1350 da [marca]: produto de `fotos/` com 60% da altura, título '[até 4 palavras]' gigante atrás dele, sombra de contato, reflexo e contraluz."
3. **Desdobramento:** "Do KV aprovado, gere 1080×1920, 1080×1080 e 1920×1080 recompondo cada um. Me mostre os quatro lado a lado."
4. **Só tipografia:** "Pôster sem cenário: palavra '[X]' em condensada ocupando a largura, produto na frente cobrindo no máximo um quarto de duas letras, 2 cores da marca."
5. **Preços em lote:** "Leia `conteudo/precos.csv` (produto, volume, preço, validade, loja) e gere uma peça por linha. Pare e avise se algum campo faltar ou não couber."
6. **Cartaz A3 de PDV:** "A3 com 3 mm de sangria, frase legível a 3 metros, advertência e proibição a menores. Entregue PNG 300 dpi e PDF, e liste o que falta para a gráfica."
7. **Faixa ou wobbler:** "Peça de [L×A mm] para gôndola, com linha de corte especial numa camada SVG separada em magenta, 3 mm de sangria."
8. **Slide de número:** "Slide 1920×1080 com o número '[valor exato]' enorme, rótulo de uma linha e fonte no rodapé. Copie o número exatamente; no máximo um gráfico simples."
9. **Carrossel:** "3 telas 1080×1350 com uma ideia cada e um elemento que continua de uma para a outra (líquido, linha ou palavra cortada)."
10. **Tratar foto:** "Recorte `fotos/original.jpg`, confira a borda a 200%, iguale a temperatura de cor ao fundo e monte sombra e reflexo. Mostre antes e depois; não altere o rótulo."

**Revisão final (o agente responde item a item):** título inteiro legível? rótulo intacto? produto encosta no chão? luz do fundo bate com a da foto? acentos certos? legível no celular? advertência presente? margens respeitadas?

**Sem instalar nada:** abrir o `peca.html` no Chrome, ajustar o tamanho na barra de dispositivo do DevTools e usar "Capture node screenshot" no `body` (o ajuste de tamanho eu não testei).

## 4. Armadilhas

- Produto cobrindo uma letra inteira do título ("VERDADE" vira outra coisa).
- Fonte não carregada: o navegador troca por outra sem avisar. Esperar `document.fonts.ready` e olhar o PNG.
- PDF com página extra por causa do reflexo (use `page_ranges="1"`) e efeitos em baixa resolução.
- Recorte com borda clara, halo branco, sombra ausente ou luz do fundo vinda de outro lado.
- Só escalar o KV para outro formato em vez de recompor.
- Peça em HTML que puxa fonte ou imagem da internet e quebra no notebook corporativo.
- Ícone fino genérico, tudo centralizado, fundo chapado: cara de template.

## 5. Não confirmei

- Qual modelo (Opus, GPT, Gemini) desenha melhor em código: não comparei.
- Molde testado só em um computador, com garrafa desenhada e uma palavra curta; título longo pode estourar e pede ajuste.
- WeasyPrint, Paged.js, Ghostscript, rembg, Satori e Remotion still não foram testados.
- Se o notebook corporativo deixa rodar Python/Playwright.
- Margens da Meta em pixel; resolução ideal para impressão grande vista de longe.
- Regra do Conar específica sobre IA: não vi menção no texto lido.
