# 10 — Melhores exemplos públicos de vídeo feito por código

Pesquisa verificada em **21/12/2026**. Links marcados `[aberto]` responderam HTTP 200 na leitura direta de hoje; `[não aberto]` só apareceu em busca ou deu erro de acesso. **Não inclui geradores de vídeo por IA**: foco em código (HTML/CSS/GSAP, Remotion, Three.js/WebGL, Canvas) escrito por agentes (**Opus/Claude**, **GPT/Codex**, **Gemini/Antigravity**).

## 1. Top 5 — o que realmente muda o resultado

1. **Estude os vídeos de lançamento da HeyGen em `hyperframes-launches`.** Cada pasta traz `index.html`, `compositions/`, `STORYBOARD.md` e link para assistir. Dá para copiar a estrutura inteira de ritmo, corte e camadas — inclusive [`liquid-brand-refraction`](https://github.com/heygen-com/hyperframes-launches/tree/main/liquid-brand-refraction) `[aberto]` e [`heygen-apple-motion`](https://github.com/heygen-com/hyperframes-launches/tree/main/heygen-apple-motion) `[aberto]`.
2. **Não peça "um vídeo bonito": copie prompts que já funcionaram.** O [`awesome-opus-5.5-video-prompts`](https://github.com/Li-Evan/awesome-opus-5.5-video-prompts) `[aberto]` reúne 334 prompts literais com prévia e guia de direção. O segredo é travar tempo, tipografia, transição e beat antes de pedir o código.
3. **Para comercial com foto real de produto + batida, use `video-shotcraft` ou `herk-edit-kit`.** São os kits mais próximos de edição de agência em código: receitas de câmera 2.5D, cortes na grade de BPM (ex.: 129 BPM no showreel de 15 s) e GSAP/Remotion.
4. **No notebook corporativo onde só o navegador renderiza, vá de HTML + GSAP + Mediabunny.** Sem Node nem FFmpeg: uma timeline pausada (`tl.time(t)`) desenhada no Canvas e exportada em MP4 direto no navegador via WebCodecs (`Vanilagy/mediabunny`).
5. **Só o Gemini (entre os 3 com doc oficial aberta hoje) assiste vídeo de referência direto.** Na API do Claude, vídeo não entra: é obrigatório extrair quadros em imagem (e transcrição de áudio). A doc oficial da OpenAI sobre `video_read` deu 404 na checagem direta.

---

## 2. Banco — 22 exemplos e referências abertas (sem encher com fracos)

### A. Opus / Claude (código + prompts publicados)

| Item / link | Autor | Modelo citado | Técnica | Licença (código) | O que copiar do método | Status |
|---|---|---|---|---|---|---|
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) · [galeria](https://lemomo-ai.github.io/lemo-opuscar/) | Lemomo / LemoLab (SecondFirst) | Claude Code / Opus | 99 estilos de filme em código (Canvas/WebGL + áudio) | **Mista:** docs/prompts `CC BY-NC 4.0` (não comercial!); demos `CC BY 4.0` | Separar direção visual (`STYLE.md`) do roteiro; usar o código para render quadro a quadro sem gerar pixel | `[aberto]` |
| [awesome-opus-5.5-video-prompts](https://github.com/Li-Evan/awesome-opus-5.5-video-prompts) · [galeria](https://li-evan.github.io/awesome-opus-5.5-video-prompts/) | Li-Evan (302 criadores) | Claude Opus 5.5 | 334 prompts verificados na fonte + prévia | `CC BY 4.0` | Ver como o texto do prompt especifica ritmo, paleta, câmera e duração sem adjetivo vago | `[aberto]` |
| [awesome-opus-5-6-videos](https://github.com/BeatAPI/awesome-opus-5-6-videos) | BeatAPI (curadoria) | Claude Opus 5.6 / 5.5 Extra | Remotion, HyperFrames, Three.js, SVG, GSAP | Sem arquivo `LICENSE` | Comparar o que sai em código puro em cada stack (SVG vs Three.js vs GSAP) | `[aberto]` |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Vincentwei1021 | Claude Code e Codex | Remotion + cartões de receita, câmera 2.5D e beat sync | `Apache-2.0` | Trocar "inventa cena" por um cardápio fechado de planos testados com som | `[aberto]` |
| [remocn](https://github.com/Remocn/remocn) | Remocn | Agentes (plugin/MCP) | Componentes Remotion (tipo, shaders, transições) | `MIT` | Montar peças a partir de blocos prontos e editáveis em vez de reescrever do zero | `[aberto]` |
| [claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | haidrrrry | Claude Code / Desktop | Skill de motion graphics em Remotion | `MIT` | Regras curtas para o agente não quebrar timing, texto e áudio no React | `[aberto]` |
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | Artem Novitckii | Claude Code | Estilos verticais (ex.: `/vox`, `/low-poly`, `/graph`) | `MIT` | Um comando = um estilo visual travado em formato vertical (9:16) | `[aberto]` |
| [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Tejashmakwana | Agentes (skill) | GSAP + HyperFrames com auditoria de easing e peso | `Apache-2.0` | Diagnosticar visual "sem graça" (fonte padrão, ease linear, zero hierarquia) antes de renderizar | `[aberto]` |
| [prompt2video](https://github.com/jeromeetienne/prompt2video) | Jerome Etienne | Claude Code | Prompt → projeto Remotion narrado → MP4 | `MIT` | Fluxo curto de automação para vídeos explicativos/internos de abertura | `[aberto]` |
| [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | zhuyansen | Claude Code / Codex | Índice de skills e kits open source | `CC0-1.0` | Mapa atualizado para achar novas receitas sem garimpar do zero | `[aberto]` |

### B. HyperFrames / HeyGen (HTML + CSS + GSAP — código real + vídeo)

| Item / link | Autor | Modelo citado | Técnica | Licença (código) | O que copiar do método | Status |
|---|---|---|---|---|---|---|
| [hyperframes-launches](https://github.com/heygen-com/hyperframes-launches) | HeyGen | Multi-agente (HyperFrames) | Coleção de lançamentos reais com `index.html` + `STORYBOARD.md` | `Apache-2.0` (mídia/fontes fora) | Estrutura de pasta limpa: `index.html`, `compositions/`, `STORYBOARD.md` e `meta.json` | `[aberto]` |
| [heygen-apple-motion](https://github.com/heygen-com/hyperframes-launches/tree/main/heygen-apple-motion) | HeyGen | Multi-agente | 4 templates de lançamento estilo Apple motion | `Apache-2.0` (código) | Tipografia seca e ritmo rápido de corte reaproveitável em outra marca | `[aberto]` |
| [liquid-brand-refraction](https://github.com/heygen-com/hyperframes-launches/tree/main/liquid-brand-refraction) | HeyGen | Multi-agente | Refração líquida de marca em web | `Apache-2.0` (código) | Estudo direto de luz/líquido/reflexo útil para bebida (adaptar com foto real) | `[aberto]` |
| [codex-five-hour-limit-replica](https://github.com/heygen-com/hyperframes-launches/tree/main/codex-five-hour-limit-replica) | HeyGen | Referência ao Codex | Réplica HTML/GSAP com MP4 no repositório | `Apache-2.0` (código) | Bom exemplo de engenharia reversa: pegar vídeo de referência e refazer em código | `[aberto]` |
| [herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | Nate Herk | Codex e Claude Code | HyperFrames + GSAP; showreel 15 s, 60 fps, 129 BPM | `MIT` | Unir corte em vídeo real com motion graphics em código na grade exata da batida | `[aberto]` |

### C. GPT / Codex, Gemini / Antigravity e Remotion oficial

| Item / link | Autor | Modelo citado | Técnica | Licença (código) | O que copiar do método | Status |
|---|---|---|---|---|---|---|
| [codex-plugin](https://github.com/remotion-dev/codex-plugin) | Remotion | OpenAI Codex | Plugin oficial com skills de vídeo em React | Licença Remotion (ver corporate) | Padrão de comando `/remotion-create` para estruturar cenas no Codex | `[aberto]` |
| [antigravity-plugin](https://github.com/remotion-dev/antigravity-plugin) | Remotion | Google Antigravity | Plugin oficial Remotion para Antigravity | Licença Remotion | Mesmo fluxo no Antigravity: criar e ajustar vídeo por conversa | `[aberto]` |
| [make-pictures-studio](https://github.com/make-pictures/make-pictures-studio) | make.pictures | Agentes IA (incl. Gemini/Antigravity na busca) | Remotion 4 + React 19, 60 fps, foco em −14 LUFS | `MIT` | Arquitetura determinística (sem `Math.random`/`Date.now`) e áudio padronizado | `[aberto]` |
| [RemotionVidCreator](https://github.com/OthmaneBlial/RemotionVidCreator) | Othmane Blial | Agentes IA | Roteiro + plano visual + render vertical/horizontal | `MIT` | Separar geração do plano (JSON/roteiro) da renderização das telas | `[aberto]` |
| [github-unwrapped-2021](https://github.com/remotion-dev/github-unwrapped-2021) | Remotion | Código humano (referência) | Campanha personalizada *GitHub Unwrapped* | Sem arquivo `LICENSE` | Modelo ouro para vídeo de abertura de reunião com números e gráficos | `[aberto]` |

### D. Galerias abertas, tipografia e exportação no navegador

| Item / link | Autor | Modelo citado | Técnica | Licença (código) | O que copiar do método | Status |
|---|---|---|---|---|---|---|
| [TextCharacterAnimations](https://github.com/codrops/TextCharacterAnimations) | Codrops | Código humano | 19 animações caractere a caractere (GSAP SplitText + 4 em WebGL) | `MIT` | Biblioteca pronta de entradas de título sem cara de PowerPoint | `[aberto]` |
| [BreakingGlassTransitions](https://github.com/codrops/BreakingGlassTransitions) | Codrops | Código humano | Transição de vidro quebrando (Three.js WebGPU/TSL + GSAP) | `MIT` | Exemplo de transição própria por cena com impacto físico (ideal p/ energia/gelado) | `[aberto]` |
| [mediabunny](https://github.com/Vanilagy/mediabunny) | Vanilagy | Biblioteca | Toolkit JS/TS (WebCodecs) que exporta Canvas → MP4 sem FFmpeg | `MPL-2.0` | Peça-chave para o notebook corporativo exportar vídeo direto do navegador | `[aberto]` |
| Galerias oficiais | Remotion / HeyGen / GSAP | Diversos | [Remotion Showcase](https://www.remotion.dev/showcase) · [HyperFrames Inspiration](https://hyperframes.heygen.com/examples) · [GSAP Showcase](https://gsap.com/showcase) | Varia por projeto | Régua de qualidade real para apontar referência ao agente antes de gerar código | `[aberto]` |

---

### Comparação: Opus/Claude vs GPT/Codex vs Gemini/Antigravity

*(Síntese só do que aparece em documentação e projetos públicos consultados — sem inventar ranking fechado.)*

| Critério | Opus / Claude | GPT / Codex | Gemini / Antigravity |
|---|---|---|---|
| **Onde mais brilha (evidência publicada)** | Ecossistema público mais rico de skills, galerias e prompts prontos para Remotion e vídeo puro em código (`lemo-opuscar`, `awesome-opus-5.5-video-prompts`, `claude-animation-skills`). Arquitetura multi-arquivo limpa e timing consistente em React/Remotion. | Forte como agente de terminal e suporte em kits híbridos (`herk-edit-kit`, `video-shotcraft`, `remotion-dev/codex-plugin`). Relatos da comunidade destacam bom desempenho em matemática 3D/shaders e scripts rápidos. | Integração nativa com o fluxo no Antigravity (`remotion-dev/antigravity-plugin`). Contexto longo e custo/velocidade competitivos para ler docs grandes e iterar HTML/GSAP. |
| **Vídeo de referência direto?** | **Não.** A [doc oficial de Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) `[aberto]` lista só JPEG, PNG, GIF (só 1º quadro) e WebP. **Precisa extrair quadros.** | **Inconclusivo na doc oficial hoje.** A URL `developers.openai.com/api/docs/guides/video-understanding` deu 404; buscas citam `video_read` agêntico na Responses API, mas fluxos legados/GPT-5 ainda extraem quadros. | **Sim.** A [doc oficial de Video Understanding](https://ai.google.dev/gemini-api/docs/video-understanding) `[aberto]` aceita vídeo direto (e URLs do YouTube) com leitura de imagem e som. |
| **Limites oficiais confirmados** | Até **100 imagens** por request em modelos com janela de 200k tokens e **600 imagens** nos demais. Peso: 5 MB (base64) no Bedrock e 10 MB no claude.ai. GIF animado: só o 1º quadro. | Não confirmei limites numéricos em página oficial aberta hoje. | **Inline:** `< 100 MB` (`< 1 min`). **YouTube:** até 8 h/dia no tier grátis; sem limite de duração no pago. **Modos:** *Static* (1 FPS padrão ou `fps` em `(0, 24]`) e *Agentic* (padrão nos modelos mais novos, escolhe quadros sob demanda). |

> **Regra prática:** quando entregar um vídeo de referência ao **Claude/Opus**, rode antes um corte de quadros (ex.: 1–2 quadros/s em JPG) + transcrição da trilha/fala. No **Gemini/Antigravity**, dá para apontar o arquivo/link direto quando a política da empresa permitir.

---

## 3. Como aplicar — Antigravity no notebook corporativo (só navegador renderiza)

Quando a TI não deixa instalar Node, Remotion CLI ou FFmpeg no notebook:

1. **Prévia em HTML puro (`index.html`).** Peça ao Antigravity uma única pasta local com `index.html`, `assets/` (fotos reais do produto, logo em PNG/SVG, fonte aprovada, trilha em MP3/WAV) e **GSAP local revisado** (sem depender de CDN bloqueada pelo proxy). Abra no Edge ou Chrome com duplo clique (ou preview HTML do editor).
2. **Timeline travada por tempo (obrigatório).** Faça `const tl = gsap.timeline({ paused: true })` e uma função `renderFrame(t)` que avança `tl.time(t)` e desenha no `<canvas>` (1080×1920). Nada de `Math.random()`, `Date.now()` ou transição CSS solta — senão o vídeo engasga ou sai diferente da prévia.
3. **Exportar em MP4 direto no navegador (sem FFmpeg).** Use **WebCodecs** + [`mediabunny`](https://github.com/Vanilagy/mediabunny) `[aberto]` (`CanvasSource` + `Mp4OutputFormat` + `BufferTarget`), avançando quadro a quadro (`frame / 30`) e baixando o `.mp4` via `Blob`. Antes de rodar, teste `if ('VideoEncoder' in window)`.
4. **Plano B de gravação.** Se o navegador/política bloquear WebCodecs, use um botão "Play limpo em tela cheia" (sem barra nem cursor) e grave a aba com **MediaRecorder** (`.webm` nativo) ou com a ferramenta de gravação já autorizada pela TI no Windows.
5. **Levar o rascunho pronto para o PC pessoal.** Como o `index.html` e a `STORYBOARD.md` são só texto, o mesmo projeto entra depois no HyperFrames/FFmpeg no PC pessoal para finalizar cor, som em camadas e loudness (−14 LUFS).

### Prompt pronto para colar no Antigravity (ou Claude/Codex)

```text
Atue como diretor de motion design. Crie um comercial vertical 1080x1920 (30 fps, 15 s)
em UM arquivo index.html (HTML + Canvas + GSAP) que rode direto no Edge/Chrome, sem Node
e sem FFmpeg, pronto para prévia e exportação quadro a quadro.

Ativos reais que estou fornecendo em ./assets/:
- produto.png (recorte limpo; NÃO deformar, NÃO redesenhar o rótulo nem o logo)
- logo.svg
- trilha.mp3 (120 BPM; drop em 8.0 s)

Estrutura na batida (120 BPM = 0,5 s por batida):
- 0.0–2.0 s: silhueta enorme do produto com contraluz e corte seco
- 2.0–6.0 s: revelação + tipografia condensada gigante atrás do produto
- 6.0–7.8 s: macro do produto + movimento lateral seco
- 7.8–8.0 s: pausa curta de tensão antes do drop
- 8.0–12.0 s: drop com produto em destaque, sombra de contato e frase curta
- 12.0–15.0 s: packshot travado + logo + CTA legível na zona segura central

Regras técnicas:
- Timeline GSAP pausada (paused: true), guiada só por tl.time(t).
- Proibido Math.random(), Date.now() ou animação CSS livre.
- Inclua botão "Prévia" e botão "Exportar MP4" (usando WebCodecs se disponível,
  com fallback para aviso claro caso bloqueado no navegador).
- Use só fontes locais ou fallback condensado forte. Sem cara de template/slide.
- Entregue também STORYBOARD.md com timecode, ação e transição de cada cena.
```

---

## 4. Armadilhas

- **Licença de código ≠ licença da peça.** No `lemo-opuscar`, os arquivos `.md` e prompts são **`CC BY-NC 4.0`** (uso não comercial!). No `hyperframes-launches`, o código é Apache-2.0, mas **mídia, logos e fontes dentro do repo não são livres**. No Remotion, validar a licença corporativa para empresas acima do limite gratuito.
- **CDN bloqueada em notebook corporativo.** `index.html` que puxa GSAP/Google Fonts da internet abre quebrado atrás de firewall. Guarde JS e fonte local na pasta (com aprovação).
- **Código "que só funciona em tempo real".** Se o agente usar `requestAnimationFrame` solto ou `Math.random()`, o vídeo exportado pula quadros e sai fora da batida.
- **Rótulo e logo redesenhados.** Em exemplos de código puro (Canvas/Three.js), o modelo pode tentar "desenhar" a lata ou o texto em SVG. Proíba no prompt: produto, rótulo e logo entram sempre como imagem real (`<img>` / textura).
- **Áudio fora do MP4 no navegador.** Exportar só o `<canvas>` via WebCodecs gera vídeo mudo se você não adicionar faixa de áudio (`AudioBufferSource` no Mediabunny) ou não juntar a trilha depois no PC pessoal.
- **Vazamento de referência confidencial.** Não suba vídeo interno ou campanha não lançada para APIs externas sem liberação de TI/compliance.

---

## 5. Não confirmei

- **Doc oficial da OpenAI sobre vídeo (`video_read`):** `developers.openai.com/api/docs/guides/video-understanding` e `/video` retornaram **404** no acesso direto em 21/12/2026; os detalhes de `video_read` e `gpt-6.3-astra` vieram só de resultados de busca.
- **Limites de tamanho da Files API do Gemini (2 GB free / 20 GB pago):** apareceram na busca, mas não extrai literal do trecho HTML aberto de `ai.google.dev/gemini-api/docs/video-understanding`.
- **Demo ao vivo de `TextCharacterAnimations`:** `tympanus.net/Demos/TextCharacterAnimations/` deu HTTP **403** no fetch; o repositório no GitHub abriu normalmente (`200`).
- **Política exata do notebook corporativo:** se o Edge/Chrome permite `VideoEncoder` (WebCodecs), download de `Blob` `.mp4`, scripts locais JS e gravação de aba depende das regras da TI local.
- **Licença de `BeatAPI/awesome-opus-5-6-videos` e `remotion-dev/github-unwrapped-2021`:** ambos não tinham arquivo `LICENSE` na raiz na checagem de hoje.
