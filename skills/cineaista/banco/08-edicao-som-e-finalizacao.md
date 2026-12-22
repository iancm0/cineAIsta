# 03 — Edição, som e finalização de comerciais verticais

Referências consultadas em 21/12/2026. Fluxo principal para peças SDR de 15 a 30 s, 1080 × 1920.

## 1. Top 5

1. **Trave os acentos da trilha antes de fechar a montagem.** Marque ataques, pausas e drop. Reserve o acento mais forte para a revelação da embalagem.
2. **Corte por gesto e forma.** Faça o olho achar no próximo quadro a mesma ação, direção ou silhueta. Segure o plano de produto pelo tempo necessário para ler a embalagem.
3. **Construa o som com texturas reais.** Separe trilha, voz, ambiente, foley e efeitos. Preserve o estalo da tampa e o gás mesmo no alto-falante do celular.
4. **Escolha um plano de referência e case os demais com ele.** Acerte exposição, balanço, contraste e cor da marca. Corrija oscilação de brilho por plano e trate o grão por último.
5. **Feche pensando na publicação.** Confira o enquadramento com a interface da rede, revise legendas sem som e meça os picos no MP4 já comprimido.

## 2. Banco

| Tema e item | Para que serve e quando usar | Custo ou licença | Acesso |
|---|---|---|---|
| Ritmo e teoria • [Walter Murch, In the Blink of an Eye](https://www.thriftbooks.com/w/in-the-blink-of-an-eye-walter-murch/248161/) | Livro para decidir o momento do corte pelo que o público deve sentir, entender ou olhar. | Livro comercial | [aberto] |
| Continuidade • [Adobe, tipos de corte](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film) | Guia visual para match cut e pontes J/L. Use para planejar transições já na lista de planos. | Leitura gratuita | [aberto] |
| Tempo e batidas • [Time Remapping](https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html), [marcadores](https://helpx.adobe.com/premiere/desktop/organize-media/apply-labeling/add-a-marker-to-a-clip.html) | Rampa com keyframes divididos e mapa manual de acentos na timeline. | Docs grátis, Premiere comercial | [aberto] ambos |
| Curvas e sobreposição • [Joey Korenman, Graph Editor](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects), [Animation Bootcamp](https://schoolofmotion.com/courses/animation-bootcamp?trk=public_profile_certification-title) | Aula do canal School of Motion sobre curvas e defasagem de camadas. Curso para praticar antecipação, overshoot e impacto. | Aula pública, curso pago | [aberto] ambos |
| Kinetic type • [School of Motion, Kinetic Typography](https://schoolofmotion.com/blog/kinetic-typography-after-effects-part-2), [Adobe, Text Animators](https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html) | Use a aula para expressar o ritmo de uma frase e os seletores para animar só as palavras escolhidas. | Aula e docs grátis, After Effects comercial | [aberto] ambos |
| Som e cor • [Blackmagic Design, treinamento Resolve](https://www.blackmagicdesign.com/products/davinciresolve/training) | Procure Introduction to Sound Design, Introduction to Mixing, Introduction to Color e Color Management. Exercícios com material de projeto, scopes, automação e buses. | Treinamento público, Resolve gratuito e Studio pago | [aberto] |
| Medição • [AES, diretrizes OTT](https://www.aes.org/wp-content/uploads/2024/01/AESTD1006_1_17_10.pdf#page=8), [EBU R128](https://tech.ebu.ch/files/live/sites/tech/files/shared/r/r128.pdf), [Spotify](https://support.spotify.com/jo-en/artists/article/loudness-normalization/) | Diferencie preferência de playback, medição e padrão de entrega. | Leitura gratuita | [aberto] todos |
| Tratamento em lote • [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html), [licença FFmpeg](https://ffmpeg.org/legal.html) | Consulte `scale`, `fps`, `deflicker`, `minterpolate`, `noise`, `subtitles`, `loudnorm` e `ebur128`. | Código aberto, LGPL/GPL conforme a build | [aberto] ambos |
| Legendas • [Premiere, transcrição](https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/auto-transcribe-video-using-speech-to-text.html), [Remotion, Captions](https://www.remotion.dev/docs/captions) | Inspecione a transcrição no editor. Use dados de tempo para legendas estilizadas em código. | Docs grátis, apps com licenças próprias | [aberto] ambos |
| Exportação • [YouTube, recomendações de codificação](https://support.google.com/youtube/answer/1722171), [Remotion CLI](https://www.remotion.dev/docs/cli/render) | Confira MP4/H.264, áudio AAC a 48 kHz, taxa de quadros e configuração do render. | Docs grátis | [aberto] ambos |
| Timeline em código • [Sequence](https://www.remotion.dev/docs/sequence), [interpolate](https://www.remotion.dev/docs/interpolate), [Video](https://www.remotion.dev/docs/media/video), [Audio](https://www.remotion.dev/docs/media/audio) | Posicione clipes do mapa de tempo, componha tipografia e sobreponha camadas de som. | Docs grátis. Confira a [licença Remotion](https://www.remotion.dev/pricing) para uso corporativo | [aberto] todos |

### Zonas seguras em 1080 × 1920

| Posicionamento | O que usar | Acesso |
|---|---|---|
| Instagram Reels Ads | A Meta orienta reservar pelo menos 14% no topo, 35% embaixo e 6% de cada lado. Arredondando para preservar a margem, 269 px em cima, 672 px embaixo e 65 px de cada lado. [Meta Ads Guide](https://eventsmanager.facebook.com/business/ads-guide/update/video/instagram-reels?locale=en_GB) | [aberto] |
| TikTok Auction In-Feed Ads | Use o template vertical Standard LTR ou a variante com Anchor. A área muda com a legenda e os formatos adicionais. A doc é de junho de 2026. [TikTok Ads Manager](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=en) | [aberto] guia |
| YouTube Shorts Ads | Comece pelo PNG transparente **vertical** de 1080 × 1920 na seção de zonas seguras do Google Ads. Confira o preview no posicionamento Shorts. [Google Ads](https://support.google.com/google-ads/answer/13547298?hl=en-GB16) | [aberto] guia |

As três fontes acima tratam de anúncios. Em orgânico ou numa campanha com CTA, simule nome de perfil, texto expandido, botões e CTA na prévia disponível e confira no celular. Para o primeiro layout compartilhado, use como área de trabalho `x=120–850, y=300–1190` para logo, texto e frente do rótulo. É uma margem editorial de partida. Use o quadro inteiro para fundo, gelo, sombras, movimento e partes secundárias do produto. Suba as legendas se invadirem a área da embalagem.

## 3. Como aplicar

### Montagem e som — exemplo de 15 s

- Importe a trilha licenciada para a mídia e o território da peça. Na forma de onda, marque transientes visíveis e confirme de ouvido. Marque o primeiro tempo de cada compasso, viradas, pausas e o drop. Para grade constante, segundos por batida = `60 / BPM`. Some o deslocamento real do primeiro ataque. Converta cada marca com `Math.round(segundos * fps)` e acerte no áudio quando houver swing ou tempo variável.
- A 120 BPM, cada batida dura 0,5 s (15 frames a 30 fps) e cada compasso 4/4 dura 2 s (60 frames). Exemplo assume primeiro tempo em 0 s. Adapte ao drop da gravação escolhida e mantenha os ataques importantes mesmo se mover um corte.
- Para dar ritmo, alterne rajadas de 0,5–1 s com planos de 2–3 s. Use corte seco nos acentos fortes. Compare com um corte 1–2 frames antes para preparar a leitura do ataque visual. Deixe alguns acentos só para som. Veja uma vez sem música para avaliar continuidade e legibilidade.

| Tempo / frame inicial | Montagem | Camadas de som |
|---|---|---|
| 0 s / 0 | Comece no gesto de abrir a lata. Faça **corte na ação** no meio da puxada, da mão em plano médio para o macro com mesma direção e fase do gesto. | Clique metálico curto na tampa. Ambiente leve de fundo. |
| 2 s / 60 | **Match cut** do aro da lata ao aro do copo, com diâmetro na tela, posição e vetor de movimento parecidos. Quadros vizinhos precisam sustentar a leitura. | **J cut**: gás do copo começa 3 frames antes da imagem. |
| 4 s / 120 | Líquido em contraluz. **Speed ramp** em torno do gesto, ex. 100% → 180% na entrada → 65% no primeiro contato. Abra a transição dos keyframes em 4–8 frames como ponto de partida. Se houver fonte real de 60 fps, 50% em 30 fps usa um quadro capturado por quadro exibido. | Whoosh ligado à velocidade da câmera ou objeto. Gelo e líquido em canais separados. |
| 6 s / 180 | Passe do copo ao detalhe de condensação. | **L cut**: a cauda do líquido continua 4–8 frames no plano seguinte. Riser discreto desde 6 s. |
| 7,8 s / 234 | Retenha a imagem por 6 frames antes do drop. | Reduza música e efeitos por 0,2 s para abrir espaço. Deixe uma cauda de ambiente se o corte seco soar artificial. |
| 8 s / 240 | **Drop** com corte seco para produto grande, sombra de contato e rótulo de frente. Palavra curta entra e estabiliza. | Primeiro ataque da trilha + impacto curto. Use transiente audível no celular e grave curto em volume moderado. |
| 12 s / 360 | Trave o packshot. Logo e oferta com tempo para ler até 15 s. | Deixe a música resolver. Termine com fade curto se houver corte no meio da cauda. |

**Motion design.** Defina posição, escala e ponto de ancoragem no quadro final. Para a entrada de uma palavra, comece cerca de 90 px abaixo e desacelere em 8–12 frames. Teste um overshoot curto só se a palavra pedir energia. Desloque a entrada da segunda palavra ou camada em 2–3 frames. Com matte revisado quadro a quadro, pilha de baixo para cima: fundo → palavra gigante → recorte da embalagem → CTA. O recorte deixa a tipografia passar atrás do produto e mantém o logo visível. Sem matte confiável, coloque a palavra numa área livre. Use blur de movimento na entrada, imagem nítida no repouso.

**Mix.** Trabalhe com pistas separadas para voz, música, ambiente, foley e efeitos. Foley reproduz o gesto físico (unha no alumínio, gelo no vidro, abertura e gás). O whoosh segue o deslocamento, o riser antecipa, o impacto pontua e o ambiente une planos. Comece pela voz ou pelo som principal. Abaixe a trilha com automação na fala ou no estalo importante. Verifique em mono e no celular em volume moderado. Faça um teste com música e impactos desligados para ouvir a continuidade de ambiente.

**Volume de entrega.** LUFS integrados medem o nível percebido ao longo da peça. dBTP estima o maior pico do sinal reconstruído, incluindo picos entre amostras. A EBU R128 v5 (novembro de 2023) usa −23 LUFS e limite de −1 dBTP na produção de broadcast. Spotify documenta −14 LUFS no playback musical padrão. Para estas peças sociais, mire **−14 LUFS integrados** como ponto de partida de mix, com teto de **−1,5 dBTP** antes do AAC e confira **≤ −1 dBTP** no MP4. Preserve transientes e deixe o arquivo um pouco mais baixo se bater a meta exigir esmagar a mix. Os valores sociais aqui são critérios de trabalho. [AES](https://www.aes.org/wp-content/uploads/2024/01/AESTD1006_1_17_10.pdf#page=8) · [EBU](https://tech.ebu.ch/files/live/sites/tech/files/shared/r/r128.pdf) · [Spotify](https://support.spotify.com/jo-en/artists/article/loudness-normalization/)

### Unir planos gerados em ferramentas diferentes

1. **Inspecione quadro a quadro.** Veja posição, direção, perspectiva, linha do chão, reflexo, sombra e estabilidade de rótulo e logo. Corte antes da deriva ou componha a arte aprovada com tracking e perspectiva. Troque planos com geometria que muda.
2. **Normalize o formato.** Acerte taxa de quadros, crop e escala na timeline. Em projeto novo, 30 fps é uma escolha prática. Se a origem principal já estiver bem a 24/25 fps, compare a cadência antes de converter.
3. **Uniformize a cor antes do look.** Identifique as entradas SDR/HDR e faça a transformação de cada fonte para o espaço de trabalho. Para entrega SDR, use Rec.709. Compare um frame próximo ao corte com um plano de referência. Use waveform para pretos e altas luzes, RGB parade para desvios de balanço, vectorscope para saturação e matiz. Com correções secundárias, proteja cor do rótulo e preserve brancos de espuma e brilho especular. Aplique o look global só depois de casar os planos.
4. **Trate flicker e retiming localmente.** Corrija oscilação de luminância por plano, respeitando mudanças intencionais de luz. Aplique interpolação só onde precisar e examine bordas, dedos, espuma e texto. Compare com duplicação de quadros ou mantenha a velocidade se o fluxo óptico criar fantasmas.
5. **Escale uma vez e unifique textura.** Lanczos resolve redimensionamento determinístico. Upscale por IA pode inventar letras e contorno de vidro. Compare o rótulo a 100%. Adicione grão bem discreto depois de escala e gradação, com a mesma intensidade entre planos. Confira depois de comprimir.

### FFmpeg no PowerShell

Use uma pasta de trabalho própria, nomes ASCII e saídas novas. Os testes abaixo usaram FFmpeg 9.1 full build, fontes sintéticas de quatro segundos no total e codificação por CPU. Os comandos de criação das entradas e do SRT servem para reproduzir os testes.

**Entradas sintéticas [testado]**

```powershell
ffmpeg -hide_banner -loglevel error -f lavfi -i 'testsrc2=size=360x640:rate=24:duration=2' -an -c:v libx264 -pix_fmt yuv420p bruto-a.mp4
ffmpeg -hide_banner -loglevel error -f lavfi -i 'testsrc2=size=360x640:rate=30:duration=2' -vf hflip -an -c:v libx264 -pix_fmt yuv420p bruto-b.mp4
ffmpeg -hide_banner -loglevel error -f lavfi -i 'sine=frequency=440:sample_rate=48000:duration=4' -ac 2 trilha.wav
ffmpeg -hide_banner -loglevel error -f lavfi -i 'sine=frequency=220:sample_rate=48000:duration=0.3' -ac 2 foley.wav
```

**Normalize, redimensione e junte dois planos sem áudio [testado]**. O crop é central. Cheque o produto antes de aceitar o enquadramento.

```powershell
ffmpeg -hide_banner -loglevel error -i bruto-a.mp4 -vf 'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p' -an -c:v libx264 -preset fast -crf 16 plano-a.mp4
ffmpeg -hide_banner -loglevel error -i bruto-b.mp4 -vf 'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p' -an -c:v libx264 -preset fast -crf 16 plano-b.mp4
ffmpeg -hide_banner -loglevel error -i plano-a.mp4 -i plano-b.mp4 -filter_complex '[0:v]setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]' -map '[v]' -c:v libx264 -preset fast -crf 16 corte.mp4
```

**Intervenções opcionais [testado]**. Faça o tratamento temporal nos brutos antes de normalizar. O exemplo de interpolação supõe entrada de 2 s e clona a cauda para o filtro ter margem. Ajuste o `trim` à duração real. Se precisar de slow a 50%, interprete o resultado a 30 fps no editor. O último comando é um grão leve para o corte já fechado.

```powershell
ffmpeg -hide_banner -loglevel error -i bruto-a.mp4 -vf 'deflicker=size=5:mode=am' -an -c:v libx264 -crf 16 estabilizado.mp4
ffmpeg -hide_banner -loglevel error -i bruto-a.mp4 -vf 'tpad=stop_mode=clone:stop_duration=0.125,minterpolate=fps=60:mi_mode=mci,trim=end=2' -an -c:v libx264 -crf 16 movimento60.mp4
ffmpeg -hide_banner -loglevel error -i corte.mp4 -vf 'noise=alls=3:allf=t+u' -an -c:v libx264 -crf 16 com-grao.mp4
```

**Som em camadas e loudness em duas passagens [testado]**. O foley entra a 1.800 ms. O WAV de trilha determina a duração da mix nesta receita. Alinhe a duração do áudio e vídeo antes de exportar e deixe margem no bus para efeitos, voz e outros picos. Para uma trilha silenciosa que retorne `-inf`, revise as entradas antes da segunda passagem.

```powershell
ffmpeg -hide_banner -loglevel error -i trilha.wav -i foley.wav -filter_complex '[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.55[m];[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.75,adelay=1800:all=1[f];[m][f]amix=inputs=2:duration=first:normalize=0[a]' -map '[a]' -c:a pcm_s24le mix.wav
$analise = ffmpeg -hide_banner -i mix.wav -af 'loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json' -f null NUL 2>&1
if ($LASTEXITCODE -ne 0) { throw 'A medição falhou.' }
$saidaAnalise = ($analise | ForEach-Object { $_.ToString() }) -join "`n"
$json = [regex]::Match($saidaAnalise, '\{\s*"input_i"[\s\S]*?\}').Value
if (!$json) { throw 'O FFmpeg não retornou a medição JSON.' }
$med = $json | ConvertFrom-Json
ffmpeg -hide_banner -loglevel error -i mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=$($med.input_i):measured_LRA=$($med.input_lra):measured_TP=$($med.input_tp):measured_thresh=$($med.input_thresh):offset=$($med.target_offset):linear=true" -ar 48000 -c:a pcm_s24le mix-final.wav
```

**MP4 social SDR [testado]**. Esta saída assume vídeo já convertido para Rec.709 limitado. As opções de cor definem as tags do arquivo. Faça a conversão de HDR ou de outros espaços na origem. MP4 com `faststart`, H.264/yuv420p, AAC estéreo 48 kHz. Ajuste a qualidade ao detalhe de líquido e grão e às exigências do posicionamento. Guarde separadamente master de alta qualidade, WAV e arquivo de legenda.

```powershell
ffmpeg -hide_banner -loglevel error -i corte.mp4 -i mix-final.wav -map 0:v:0 -map 1:a:0 -vf 'setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709' -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -movflags +faststart social.mp4
ffmpeg -hide_banner -i social.mp4 -vn -af 'ebur128=peak=true' -f null NUL
```

No resumo do último comando, leia `Integrated loudness` e `True peak`. O MP4 sintético mediu **−14,1 LUFS e −7,7 dBTP**. Se o pico aumentar no AAC e ultrapassar o teto de entrega, reduza o teto na normalização e reexporte. Ouça também os cortes e caudas.

**Legenda gravada com SRT [testado]**. Revise pt-BR à mão, especialmente marca, produto, pontuação e acentos. Use quebras por frase, até duas linhas curtas e contraste em fundo claro. Legenda gravada garante a composição visual. Mantenha SRT revisado para entrega separada quando o destino aceitar. Confira a posição no celular. Os valores de estilo são da grade do arquivo de legenda, sem equivalência direta com pixels do vídeo.

```powershell
@'
1
00:00:00,300 --> 00:00:02,500
Abre. Gela. Serve.
'@ | Set-Content -Encoding utf8 -LiteralPath legendas.srt
ffmpeg -hide_banner -loglevel error -i social.mp4 -vf "subtitles=legendas.srt:force_style='FontName=Arial,FontSize=13,Alignment=2,MarginV=137,Outline=2,Shadow=0'" -c:v libx264 -preset fast -crf 18 -c:a copy social-legenda.mp4
```

**Computador sem placa NVIDIA.** As receitas testadas usam CPU. CUDA, filtros `*_cuda` e encoders `h264_nvenc`, `hevc_nvenc` e `av1_nvenc` exigem NVIDIA e não funcionam. `h264_amf` é a opção AMD se a GPU, o driver e a build oferecerem suporte. AMF e desempenho de render Remotion não foram medidos. No notebook corporativo, use as ferramentas já liberadas pela TI, por exemplo o editor aprovado para montar, colorir e exportar. [FFmpeg, NVENC](https://ffmpeg.org/ffmpeg-all.html#NVENC-encoders) [aberto] · [AMD, AMF](https://github.com/GPUOpen-LibrariesAndSDKs/AMF/wiki/FFmpeg-and-AMF-HW-Acceleration) [aberto]

### Remotion — timeline de 15 s [não testado]

Use num projeto Remotion 4.x já configurado com `@remotion/media` da mesma versão. No `public/`, coloque `abertura.mp4` (8 s), `hero.mp4` (7 s), `trilha.wav` (15 s), `gas.wav` (pré-entrada e cauda) e `impacto.wav` (até 1 s). Pré-corte os arquivos conforme o mapa e use 1080 × 1920. Para a fonte final, aplique a fonte condensada aprovada e verifique a licença. O exemplo mostra corte seco no drop, entrada tipográfica e J/L cut em torno dele.

```tsx
import { Audio, Video } from '@remotion/media';
import {
  AbsoluteFill, Composition, Easing, interpolate, registerRoot,
  Sequence, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';

const Titulo = () => {
  const frame = useCurrentFrame();
  return (
    <div style={{
      position: 'absolute', left: 120, top: 320, width: 730,
      font: '900 110px "Arial Narrow", Arial, sans-serif', color: '#fff',
      translate: interpolate(frame, [0, 10], ['0px 88px', '0px 0px'], {
        extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
        easing: Easing.bezier(0.2, 0.8, 0.2, 1),
      }),
      textShadow: '0 2px 12px #000a',
    }}>NO GELO.</div>
  );
};

const Comercial = () => {
  const { fps } = useVideoConfig();
  const tela = { width: '100%', height: '100%', objectFit: 'cover' } as const;
  return (
    <AbsoluteFill style={{ backgroundColor: '#111' }}>
      <Sequence durationInFrames={8 * fps} name="Abertura">
        <Video muted src={staticFile('abertura.mp4')} style={tela} />
      </Sequence>
      <Sequence from={8 * fps} durationInFrames={7 * fps} name="Produto">
        <Video muted src={staticFile('hero.mp4')} style={tela} />
      </Sequence>
      <Sequence from={8 * fps} durationInFrames={4 * fps} name="Título">
        <Titulo />
      </Sequence>
      <Audio src={staticFile('trilha.wav')} volume={(frame) =>
        interpolate(frame, [7.6 * fps, 7.8 * fps, 8 * fps], [0.55, 0.12, 0.55], {
          extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
        })
      } />
      <Sequence from={Math.round(7.8 * fps)} durationInFrames={Math.round(0.6 * fps)} name="Gás">
        <Audio src={staticFile('gas.wav')} volume={0.4} />
      </Sequence>
      <Sequence from={8 * fps} durationInFrames={fps} name="Impacto">
        <Audio src={staticFile('impacto.wav')} volume={0.7} />
      </Sequence>
    </AbsoluteFill>
  );
};

registerRoot(() => (
  <Composition id="Comercial" component={Comercial}
    durationInFrames={450} fps={30} width={1080} height={1920} />
));
```

A partir da raiz do projeto, com a CLI local já instalada, renderize **[não testado]** com `npx --no-install remotion render src/comercial.tsx Comercial out/comercial.mp4 --codec=h264`. Confira a mix pela receita de medição acima. Para legendas editáveis, leia o SRT com `parseSrt` de `@remotion/captions` e use os tempos de início e fim em milissegundos para posicionar os trechos em `Sequence`. Use a mesma regra de arredondamento nos dois limites e revise leitura e área segura.

## 4. Armadilhas

- Repetir um zoom em toda batida. Troque escala, direção, tamanho de plano e duração conforme o gesto.
- Dar speed ramp onde o texto da embalagem já oscila. A rampa e o fluxo óptico podem tornar a deformação mais visível.
- Aplicar uma LUT única sobre fontes com balanços e gamas diferentes. Equilibre as fontes primeiro e compare os planos nos pontos de corte.
- Somar música, riser e impacto sem espaço para o estalo. Reduza faixas concorrentes, escute em mono e cheque a reencodificação.
- Cobrir texto ou logo com legenda, CTA ou botões. Confira com overlay do posicionamento, descrição real e teste em celular.
- Renderizar e publicar sem assistir ao MP4 inteiro. Revise abertura, fechamento, grafia, duração, recorte, sincronia e áudio comprimido.

## 5. Não confirmei

- Meta universal oficial de LUFS/dBTP para Reels, TikTok e Shorts nem áreas seguras fixas para posts orgânicos nos três serviços.
- Dimensões dentro do PNG do Google e dos ZIPs do TikTok. Os guias oficiais foram abertos e apontam os modelos. As sobreposições precisam ser conferidas para a publicação real.
- Funcionamento de AMF nesta máquina, desempenho com material real e execução da receita Remotion. A validação local cobriu FFmpeg em CPU e mídia sintética.
