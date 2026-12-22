# 11 · Técnicas de motion de agência em código

Pesquisa e testes de 21/12/2026. As receitas são próprias; os links são para estudar o princípio. Licença anotada é a do **material de estudo**, não um pedido para copiar o código de lá.
Demo que usa quase tudo daqui: [demo-tecnicas.html](../scripts/demo-tecnicas.html) (marca fictícia TOMBO, 15 s, 120 BPM, JavaScript puro, um arquivo só, sem internet).

## 1. Top 5: o que mais muda o resultado

1. **Uma forma da marca manda em tudo.** Na demo, o "O" caído do logo vira laranja, tampa, copo, zero do gráfico e fundo do packshot. É isso que tira a cara de template, mais do que qualquer efeito.
2. **Movimento com peso.** Queda acelera (`t²`), pouso para seco, e quem reage é o resto: letras pulam, chão solta partículas, câmera treme. O produto **nunca** achata nem estica.
3. **Palavra gigante em camadas.** Atrás do produto, sangrando a borda, com uma letra na frente. Conferir que a letra da frente não cobre o rótulo.
4. **Cada passagem com motivo próprio.** Corte seco na batida é o padrão. As outras 13 transições (seção 3.8) entram uma vez cada, puxadas pela cena.
5. **O quadro é uma função do tempo.** `seek(t)` desenha qualquer instante, em qualquer ordem. Sem isso o render falha de um jeito que a prévia não mostra.

## 2. Banco de fontes

| Fonte | Para que serve | Licença |
|---|---|---|
| [HyperFrames, determinismo](https://hyperframes.heygen.com/concepts/determinism) [aberto] | Regras: sem relógio real, sorteio sem semente ou download no render | Doc; repo Apache-2.0 (ver 02) |
| [HyperFrames, GSAP](https://hyperframes.heygen.com/guides/gsap-animation) [aberto] | Timeline pausada e registrada em `window.__timelines`; preferir `fromTo` | idem |
| [GSAP CustomEase](https://gsap.com/docs/v3/Eases/CustomEase) · [timeScale](https://gsap.com/docs/v3/GSAP/Timeline/timeScale()) · [SplitText](https://gsap.com/docs/v3/Plugins/SplitText/) · [MorphSVG](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/) [aberto] | Curvas, rampa de velocidade, letras, metamorfose de forma | [Licença própria](https://gsap.com/standard-license/) [aberto]: uso comercial grátis; proíbe ferramenta visual sem código que concorra com a Webflow |
| [Remotion, transições](https://www.remotion.dev/docs/transitions/presentations) · [efeitos](https://www.remotion.dev/docs/effects) · [motion blur](https://www.remotion.dev/docs/motion-blur) · [random](https://www.remotion.dev/docs/random) · [spring](https://www.remotion.dev/docs/spring) [aberto] | 21 passagens prontas, desfoque real, sorteio com semente | [Grátis para pessoa física e empresa com até 3 funcionários](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) [aberto]; acima disso, licença paga |
| [GL Transitions](https://github.com/gl-transitions/gl-transitions) [aberto] | Coleção de transições em shader | MIT |
| [Inigo Quilez, artigos](https://iquilezles.org/articles/) [aberto] · [smooth min](https://iquilezles.org/articles/smin/) [aberto] · [formas 2D](https://iquilezles.org/articles/distfunctions2d/) [aberto] | Matemática de gota, líquido e forma | Trechos técnicos MIT; a **arte** em shader é protegida |
| [Book of Shaders, ruído](https://thebookofshaders.com/11/) · [fBm](https://thebookofshaders.com/13/) [aberto] | Entender textura e líquido | Todos os direitos reservados: só estudar |
| [Codrops, chuva no vidro](https://tympanus.net/codrops/2015/11/04/rain-water-effect-experiments/) [aberto] · [código](https://github.com/codrops/RainEffect) [aberto] | Por que a gota mostra o fundo invertido | Livre dentro de projeto; não republicar como está |
| [Codrops, foto 3D falsa](https://tympanus.net/codrops/2019/02/20/how-to-create-a-fake-3d-image-effect-with-webgl/) [aberto] · [código](https://github.com/akella/fake3d) [aberto o README] | Mapa de profundidade | Livre dentro de projeto; não revender como está |
| [Codrops, máscaras SVG (mar/2026)](https://tympanus.net/codrops/2026/03/11/svg-mask-transitions-on-scroll-with-gsap-and-scrolltrigger/) [aberto, li o resumo] | Persianas e grades | [Demos MIT, salvo aviso](https://tympanus.net/codrops/licensing/) [aberto] |
| [CSS-Tricks, grão](https://css-tricks.com/grainy-gradients/) · [Josh Comeau, sombras](https://www.joshwcomeau.com/css/designing-shadows/) [aberto] | Textura e sombra em camadas | Não confirmei; só estudar |
| [PRNGs, bryc](https://github.com/bryc/code/blob/master/jshash/PRNGs.md) [aberto] | Sorteio repetível (mulberry32) | Domínio público |
| [StudioBinder, match cut](https://www.studiobinder.com/blog/match-cuts-creative-transitions-examples/) [aberto] | Casar forma, cor e ação entre planos | Leitura |

MDN ([clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/clip-path), [mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image), [mix-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mix-blend-mode), [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective), [feDisplacementMap](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)) [aberto]: exemplos de código em [CC0](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license) [aberto].

## 3. Como aplicar

### 3.0 Base obrigatória (todas as receitas usam)

```js
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,p)=>a+(b-a)*p;
const E={lin:x=>x, in2:x=>x*x, in3:x=>x**3, out3:x=>1-(1-x)**3, out5:x=>1-(1-x)**5,
         io3:x=>x<.5?4*x**3:1-(-2*x+2)**3/2};
const P=(t,a,b,e=E.lin)=>e(clamp((t-a)/(b-a)));                    // progresso 0..1 entre a e b
const baque=(t,t0,k=9)=>t<t0?0:Math.exp(-(t-t0)*k);                // golpe que decai
const quica=(t,t0,amp,f=10,k=5)=>t<t0?0:amp*Math.abs(Math.sin((t-t0)*f))*Math.exp(-(t-t0)*k);
function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);
  t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}   // mulberry32: mesma semente, mesmo sorteio
const batida=(n,bpm=120,inicio=0)=>inicio+n*60/bpm;                // corte n na grade da trilha
```

**Ligar um `seek(t)` ao HyperFrames** (ponte testada com GSAP 3.13 local; não rodei o render do HyperFrames):
```js
const cab={_t:0,get t(){return this._t},set t(v){this._t=v;seek(v)}};
const tl=gsap.timeline({paused:true});
tl.fromTo(cab,{t:0},{t:15,duration:15,ease:'none'},0);
window.__timelines=window.__timelines||{}; window.__timelines['ID-DA-COMPOSICAO']=tl;
```
Não troque por `onUpdate`: no teste, `tl.seek()` **não** disparou o `onUpdate`; a propriedade acima funcionou com `seek()` e `totalTime()`.
**No Remotion:** `const t=useCurrentFrame()/fps`, as mesmas funções, e o resultado vai no `style`. Sorteio: `random('semente-'+i)`.

### 3.1 Tipografia gigante atrás e na frente
**Quando:** revelação do produto; 1 palavra de até 5 letras. **Fonte:** [MDN mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image), CC0.
```html
<h1 class="tras">TOMBO</h1><img class="produto" src="lata.png"><h1 class="frente" aria-hidden="true">TOMBO</h1>
<style>.tras,.frente{position:absolute;inset:auto 0;font-size:620px;line-height:.8;letter-spacing:-.03em}
.produto{position:absolute}.frente{clip-path:inset(0 0 0 78%)} /* só a última letra passa na frente */</style>
```
**Valores:** altura da letra 30–45% da tela; largura 95–110%; ao pousar, `translateY(-quica(t,t0+i*.03,70))` por letra; deriva 1–2% por segundo.
**Erro comum:** a camada da frente cobrir o rótulo, ou o produto tapar a letra que dá sentido à palavra. Leia o quadro parado sem saber o texto.

### 3.2 Máscara de texto (imagem dentro da letra)
**Quando:** mostrar líquido, fruta ou textura. **Fonte:** [MDN background-clip](https://developer.mozilla.org/en-US/docs/Web/CSS/background-clip) [aberto], CC0.
```html
<svg viewBox="0 0 1080 1920"><defs><mask id="m"><rect width="1080" height="1920" fill="#fff"/>
<g id="furo"><text x="540" y="1100" text-anchor="middle" font-size="600" fill="#000">GÁS</text></g></mask></defs>
<rect width="1080" height="1920" fill="#fff1df" mask="url(#m)"/></svg> <!-- vídeo ou canvas fica embaixo -->
```
Abrir de dentro da letra: `escala=Math.exp(mix(Math.log(17),0,P(t,a,a+.55,E.out5)))`, com origem num ponto **cheio** de uma haste.
**Valores:** escala 14–20 → 1 em 0,5 s. **Erro comum:** interpolar a escala em linha reta (corre no fim) e usar textura parada. Escala grande sempre em logaritmo.

### 3.3 Match cut por forma
**Quando:** ligar ingrediente, embalagem e consumo. **Fonte:** [StudioBinder](https://www.studiobinder.com/blog/match-cuts-creative-transitions-examples/).
```js
const FORMA={x:540,y:900,r:430}, planos=['laranja','tampa','copo'];     // MESMO centro e raio em todos
const i=Math.min(2,Math.floor((t-t0)/.5)), giro=(t-t0)*62;              // o giro continua através do corte
planos.forEach((id,k)=>{const e=document.getElementById(id);e.style.display=k===i?'':'none';
  e.style.transform=`translate(540px,900px) rotate(${giro}deg) scale(${1+.07*baque(t,t0+i*.5,10)})`});
```
**Valores:** 3 a 4 imagens, 0,4–0,5 s cada; diferença de raio ≤ 2%; fundo muda de cor em cada corte. Em foto, alinhe centro e diâmetro medidos em pixels.
**Erro comum:** dissolver. Match cut é seco; o olho faz a ligação.

### 3.4 Corte seco na batida
**Quando:** padrão da peça. **Fonte:** receitas de ritmo em `03-edicao-som-finalizacao.md`.
```js
const cortes=[0,2,3,4,6,11,15,18,22,25,26,27].map(n=>batida(n));     // em batidas; edite pela trilha real
const plano=cortes.filter(c=>c<=t+1e-6).length-1, desde=t-cortes[plano];
cena.style.transform=`scale(${1+.06*Math.exp(-desde*10)+.02*desde})`;   // chega forte e segue viva
```
**Valores:** rajadas de 1 batida intercaladas com planos de 3–5; 1º quadro do plano já é bom sozinho. Com BPM que não casa com 30 fps, arredonde **cada corte** a partir do tempo absoluto; não some durações arredondadas.
**Erro comum:** cortar em toda batida por 15 s. Sem pausa, o drop some.

### 3.5 Speed ramp
**Quando:** queda, giro, abertura de lata. **Fonte:** [GSAP timeScale](https://gsap.com/docs/v3/GSAP/Timeline/timeScale()) e [CustomEase](https://gsap.com/docs/v3/Eases/CustomEase).
```js
function rampa(u){ // u=0..1 na tela → 0..1 na ação: rápido, quase para, rápido
  return u<.34?mix(0,.42,E.out3(u/.34)):u<.8?mix(.42,.56,(u-.34)/.46):mix(.56,1,E.in3((u-.8)/.2));}
const r=rampa(P(t,11,12.5)); // UM valor guia produto, câmera, gotas e fundo
```
**Valores:** 35% do tempo entrando, 45% lento, 20% saindo. Em vídeo real use fonte de 60/120 fps no trecho lento.
**Erro comum:** cada elemento com sua rampa: o mundo perde a física. Outro: animar `timeScale` no render; calcule a posição direto.

### 3.6 Câmera 2.5D com foto recortada
**Quando:** só há foto parada. **Fonte:** [MDN perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective) (CC0); [Codrops foto 3D](https://tympanus.net/codrops/2019/02/20/how-to-create-a-fake-3d-image-effect-with-webgl/).
```js
// CSS: .mundo{perspective:1200px} .camada{position:absolute;inset:0}
const camadas=[['fundo',-900],['meio',-520],['produto',60],['frente',430]];
const cam=`translate3d(${mix(150,-130,r)}px,${mix(-120,140,r)}px,${mix(-260,330,r)}px) rotateY(${mix(9,-8,r)}deg)`;
camadas.forEach(([id,z])=>document.getElementById(id).style.transform=`${cam} translateZ(${z}px) scale(${1-z/1200})`);
// scale(1 - z/perspectiva) devolve cada camada ao tamanho do layout original
```
**Valores:** 4–6 camadas; giro até ±9°; frente com `blur(10–16px)`; fundo pintado além da borda (sobra ≥ 30%).
**Erro comum:** buraco atrás do recorte (complete o fundo antes) e `overflow:hidden`/`filter` no elemento com `preserve-3d`, que achata o 3D. Rótulo: rotação pequena, nunca mapa de profundidade em cima das letras.

### 3.7 Produto: contato, reflexo e luz
**Quando:** todo plano de produto. **Fonte:** [Josh Comeau, sombras](https://www.joshwcomeau.com/css/designing-shadows/).
```js
// alt = altura do produto acima do chão, em px. A sombra conta onde ele está.
const k=clamp(1-alt/900);
contato.style.cssText+=`;opacity:${.95*k**5};filter:blur(7px)`;                      // fina e escura, colada na base
ambiente.style.cssText+=`;opacity:${.25+.55*k};filter:blur(34px);transform:scaleX(${mix(.45,1,k)})`;
reflexo.style.cssText+=`;transform:translateY(${alt}px) scaleY(-1);opacity:${.5*k}`; // máscara some em 1/3 da altura
luz.style.transform=`translateX(${mix(-140,860,P(t,a,a+.6,E.io3))}px) skewX(-16deg)`; // recortada na silhueta do produto
```
**Valores:** contato com 80% da largura e 5% de altura; reflexo 35–50% e sumindo; varredura de 0,5–0,7 s, **uma vez** por plano; filete quente na borda oposta à luz (contraluz). Pouso: balanço de 3° que morre em 0,8 s, girando na base.
**Erro comum:** `drop-shadow` genérico, que faz o produto flutuar; luz varrendo fora do recorte; reflexo sem inverter a altura durante a queda.

### 3.8 Quatorze transições (uma vez cada)
`A` sai, `B` entra e fica **por cima**; `p` vai de 0 a 1. Testadas em Chrome headless. **Estudo:** [Remotion Presentations](https://www.remotion.dev/docs/transitions/presentations), [GL Transitions](https://gl-transitions.com/) [aberto], MIT.
```js
const T={
 seco:     (A,B,p)=>{B.style.visibility=p>=.5?'visible':'hidden'},
 iris:     (A,B,p,x=540,y=900)=>{B.style.clipPath=`circle(${E.in3(p)*2100}px at ${x}px ${y}px)`},
 forma:    (A,B,p,w=140,h=660)=>{const s=Math.exp(E.in3(p)*Math.log(16));                    // atravessa o miolo do zero
            B.style.clipPath=p>=1?'none':`inset(${960-h*s/2}px ${540-w*s/2}px round ${w*s*.46}px)`},
 faixas:   (A,B,p)=>{const w=1080*E.in3(p),a=1080-w;B.style.clipPath=p>=1?'none':
            `path("M${a} 0H1080V640H${a}ZM0 640H${w}V1280H0ZM${a} 1280H1080V1920H${a}Z")`},
 persiana: (A,B,p,n=9)=>{let d='';for(let i=0;i<n;i++){const q=E.io3(clamp(p*1.6-i*.6/n));
            d+=`M${i*1080/n} 0h${1080/n*q+.6*(q>0)}V1920H${i*1080/n}Z`}B.style.clipPath=`path("${d||'M0 0Z'}")`},
 diagonal: (A,B,p)=>{const x=mix(-700,1780,E.io3(p));B.style.clipPath=`polygon(-800px 0,${x}px 0,${x-700}px 1920px,-800px 1920px)`},
 chicote:  (A,B,p)=>{const e=E.io3(p),v=Math.sin(p*Math.PI)*26;                              // empurra + desfoque
            A.style.transform=`translateX(${-1080*e}px)`;B.style.transform=`translateX(${1080*(1-e)}px)`;A.style.filter=B.style.filter=`blur(${v}px)`},
 queda:    (A,B,p)=>{A.style.transform=`translateY(${1920*E.in2(p)}px)`;B.style.transform=`translateY(${-1920*(1-E.in2(p))}px)`},
 mergulho: (A,B,p)=>{A.style.transform=`scale(${Math.exp(E.in3(clamp(p*2))*2)})`;             // zoom entra, zoom sai
            B.style.visibility=p>=.5?'visible':'hidden';B.style.transform=`scale(${mix(1.55,1,E.out5(clamp(p*2-1)))})`},
 porta:    (A,B,p)=>{const w=540*(1-E.io3(p));B.style.clipPath=`inset(0 ${w}px)`;B.style.transform=`scale(${mix(1.25,1,E.out3(p))})`},
 giro:     (A,B,p)=>{const a=E.io3(p)*Math.PI*2;let d='M540 960L540 -1500';                  // ponteiro de relógio
            for(let i=0;i<=40;i++){const q=a*i/40;d+=`L${540+2460*Math.sin(q)} ${960-2460*Math.cos(q)}`}B.style.clipPath=p>=1?'none':`path("${d}Z")`},
 grade:    (A,B,p)=>{const r=rng(7);let d='M0 0Z';for(let y=0;y<16;y++)for(let x=0;x<9;x++)if(r()<p*1.001)d+=`M${x*120} ${y*120}h120.6v120.6h-120.6Z`;
            B.style.clipPath=p>=1?'none':`path("${d}")`},
 clarao:   (A,B,p)=>{B.style.visibility=p>=.35?'visible':'hidden';A.style.filter=`brightness(${1+6*p})`;B.style.filter=`brightness(${1+3*(1-P(p,.35,1,E.out3))})`},
 liquido:  (A,B,p)=>{let d='M0 1920';const s=2000-2200*E.in2(p);for(let x=0;x<=1080;x+=30)       // versão sem shader
            d+=`L${x} ${s+60*Math.sin(x*.0062+p*7)+30*Math.sin(x*.015-p*11)}`;B.style.clipPath=`path("${d}L1080 1920Z")`}
};
```
**Duração:** seco 0; chicote e clarão 0,2–0,3 s; demais 0,35–0,5 s. O meio da passagem cai na batida, exceto íris e travessia, que **terminam** nela.
**Motivo:** íris sai de um círculo da cena; travessia usa um buraco real de letra; líquido vem de bebida; faixas seguem as linhas do texto; queda só se algo caiu. Sem motivo na imagem, corte seco.
**Erro comum:** frestas de 1 px entre blocos (por isso os `+.6`), esquecer de limpar `clipPath`/`filter`/`transform` ao trocar, e repetir a mesma passagem.

### 3.9 Gotas e condensação (shader)
**Quando:** macro de bebida gelada, 1–2 s. **Fonte:** [Codrops RainEffect](https://tympanus.net/codrops/2015/11/04/rain-water-effect-experiments/).
```glsl
// base(p) lê a arte REAL do rótulo; d vai de -1 a 1 dentro da gota
void gota(inout vec3 c, vec2 p, vec2 ctr, float r, float sd){
  vec2 d=(p-ctr)/r; float an=atan(d.y,d.x);
  float l=length(d)*(1.+.07*sin(an*3.+sd)+.04*sin(an*5.+sd*2.));       // contorno irregular
  float m=smoothstep(1.,1.-2.2/r,l); if(m<=0.) return;
  vec3 k=base(ctr-d*r*(1.5+l*2.2));                                    // refração: fundo invertido e ampliado
  k*=1.-.62*smoothstep(.68,1.,l)*smoothstep(.7,-.8,d.y);               // borda escura do lado da luz
  k+=.95*smoothstep(.2,.1,length((d-vec2(-.34,-.44))*vec2(1.,1.35)));  // ponto de brilho duro
  c=mix(c,k,m); }
```
**Valores:** 4 tamanhos de grade (26, 46, 96 e 210 px) com raio sorteado por célula; sombra curta embaixo; 3–4 gotas escorrendo com rastro limpo, velocidade desigual (`y` soma um `sin`).
**Erro comum:** gotas iguais e translúcidas (parecem gel), ou refratar uma cor chapada: sem arte atrás, não há refração visível. Gota passa **sobre** o rótulo nítido só no macro; no packshot, gotas pequenas.

### 3.10 Líquido (shader)
**Quando:** transição ou dentro da letra. **Fonte:** [Book of Shaders, fBm](https://thebookofshaders.com/13/) (só estudo).
```glsl
vec2 q=p/620.; float w=fbm(q*1.7+vec2(0.,t*.55));                       // ruído que empurra outro ruído
float n=fbm(q*2.1+vec2(w*2.2,-t*.8)+w);
vec3 c=mix(vec3(.82,.13,0.),vec3(1.,.36,.03),smoothstep(.22,.55,n)); c=mix(c,vec3(1.,.66,.12),smoothstep(.5,.78,n));
c+=vec3(1.,.72,.3)*.5*pow(1.-abs(2.*fract(n*2.6+w)-1.),14.);            // veios de luz
float nivel=1980.-subida*2200.+60.*sin(p.x*.0062+t*9.)+34.*sin(p.x*.015-t*13.); // superfície
```
**Valores:** 3 cores da própria bebida; bolhas em 3 camadas subindo a 250–510 px/s; filete claro de 20–26 px na superfície; subida em 0,6 s com aceleração.
**Erro comum:** uma senoide só (parece bandeira) e degradê liso sem bolha nem veio. Respingo realista em câmera lenta continua sendo melhor filmado ou em simulação 3D.

### 3.11 Partículas com impacto
**Quando:** pouso, tampa, drop. **Fonte:** [PRNGs](https://github.com/bryc/code/blob/master/jshash/PRNGs.md).
```js
const r=rng(12), ps=Array.from({length:60},()=>({x:(r()-.5)*2,v:(r()-.5)*2,u:.35+r()*.65,s:.25+r()*r()}));
function pos(p,t,t0,x,y,g=3200){const d=t-t0;                          // fórmula fechada: nada é acumulado
  return d<0||d>1.6?null:{x:x+p.x*300+p.v*1300*d, y:y-p.u*1500*d+.5*g*d*d, s:p.s};}
```
**Valores:** 40–70 por golpe, saindo da largura da base; tamanho com `r()*r()` (muitas pequenas, poucas grandes); vida 0,8–1,6 s; forma da marca (gota, folha), não bolinha.
**Erro comum:** `x+=v` a cada quadro: muda se o render pular ou paralelizar. Confete sem causa.

### 3.12 Número e gráfico com peso
**Quando:** resultado de vendas, comparação. **Fonte:** [Remotion interpolate](https://www.remotion.dev/docs/interpolate) [aberto].
```js
const cai=P(t,a,a+.28,E.in2), v=39*(1-cai), topo=1560-v/39*1090;        // barra e número: MESMO valor
barra.style.transform=`translateY(${topo}px)`; numero.style.transform=`translateY(${topo-346}px)`;
const un=v%10, dez=Math.floor(v/10)+clamp(un-9);                        // colunas rolantes, o 9 puxa a dezena
colUn.style.transform=`translateY(${-un*250}px)`; colDez.style.transform=`translateY(${-dez*250}px)`; // 0–9 e 0 empilhados
```
**Valores:** segurar o número parado 0,3 s, recuo de 0,15 s, golpe de 0,25–0,3 s; final parado ≥ 0,7 s; dois itens, no máximo quatro.
**Erro comum:** contagem suave de 2 s em todos os números; barra que não começa do zero; efeito que muda a proporção. **O último quadro mostra o valor exato da fonte** (escreva o texto final, não o arredondamento da animação). Dígitos de largura fixa: `font-variant-numeric:tabular-nums`.

### 3.13 Grão, aberração e tremor
**Quando:** grão sempre, discreto; aberração e tremor só no golpe. **Fonte:** [CSS-Tricks](https://css-tricks.com/grainy-gradients/).
```js
const q=Math.floor(t*30+1e-6), h=n=>rng(n*7919+13)();
grao.style.transform=`translate(${h(q+900)*128|0}px,${h(q+1900)*128|0}px)`; // ladrilho 256 px, 128 px de sobra
const f=30*baque(t,t0,9); camera.style.transform=`translate(${(h(q*2)-.5)*2*f}px,${(h(q*2+1)-.5)*2*f}px) scale(${1+f*.0022})`;
const ab=Math.round(14*baque(t,t0,9)); // separe R e B com feColorMatrix, desloque ±ab com feOffset e some com feBlend screen
```
**Valores:** grão `overlay` a 25–35% (no MP4, 3–5% de ruído percebido); aberração 8–16 px que zera em 0,3 s; tremor 12–34 px, com zoom para não abrir a borda.
**Erro comum:** aberração o tempo todo (vira filtro de aplicativo) e em cima de texto pequeno. Se o ffmpeg já põe grão, tire o da página.

### 3.14 Abertura com logo pulsando
**Quando:** 0–1 s; o 1º quadro já tem a marca cheia. **Fonte:** [LottieFiles, skill](https://github.com/LottieFiles/motion-design-skill), ver 02.
```js
const b=t<.5?0:.5, inv=t>=.5;                         // cada batida: golpe + inversão de cor
logo.style.transform=`scale(${(1+.075*baque(t,b,9))*mix(1.5,1,P(t,0,.2,E.out5))})`;
ondas.forEach((c,i)=>{const p=clamp((t-b)*1.5-i*.1);c.setAttribute('r',420+p*1000);c.setAttribute('stroke-width',(1-p)*70)});
```
**Valores:** pulso de 6–8%, caindo em 0,25 s; 2 ou 3 batidas; depois **uma peça do logo age** (cai, abre, rola) e puxa a cena 2.
**Erro comum:** logo surgindo com `opacity` em fundo vazio; pulso senoidal (parece carregando). Escala sempre uniforme.

### 3.15 Packshot e tela final
**Quando:** últimos 2–3 s. **Fonte:** nota de qualidade em `06-direcao-criativa.md`.
```js
const d=t-t0, alt=d<0?1700*(1-P(t,t0-.24,t0)**2):quica(t,t0+.04,40,13,7);   // cai na batida e assenta
produto.style.transform=`translateY(${-alt}px) rotate(${d<0?9:2.6*Math.cos(d*12)*Math.exp(-d*4.2)}deg)`; // origem: base
fundo.style.transform=`scale(${1+.05*P(t,t0,t0+1.5)})`;                       // fundo nunca congela
```
**Valores:** produto com 45–60% da altura; 1 frase de até 3 palavras; texto entre y=269 e y=1248 e x=65–1015 (zona Meta); leitura limpa ≥ 1,2 s; movimento residual só no fundo e na luz.
**Erro comum:** raios de sol girando atrás (cara de template; troquei na demo pela forma da marca), 5 informações na tela, fade para preto no fim.

### 3.16 Ordem de trabalho para o agente
1. Escolha a **forma da marca** e escreva a lista de cortes em batidas. 2. Monte `seek(t)` com a base 3.0 e retângulos. 3. Aprove quadros-chave parados. 4. Ponha técnica só onde a cena pede; 6 a 8 por 15 s. 5. Rode a conferência abaixo.
```python
# captura com o Chrome instalado; não baixa navegador. Na demo, use quadro(t), não seek(t).
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file:///C:/.../demo-tecnicas.html?ui=0'); pg.wait_for_function('window.__pronto')
    for i in range(450): pg.evaluate('t=>quadro(t)',i/30); pg.screenshot(path=f'q/{i:04d}.jpg',type='jpeg',quality=92)
```
Depois: `ffmpeg -framerate 30 -i q/%04d.jpg -c:v libx264 -crf 16 -pix_fmt yuv420p sem-som.mp4`, folha de contato e `freezedetect` (comandos em 06).

### 3.17 Mapa da demo
| Tempo | Técnica | Tempo | Técnica |
|---|---|---|---|
| 0–1,5 | Logo no pulso, inversão, O que cai | 7,5–9,2 | Líquido dentro do texto; faixas alternadas |
| 1,5–3 | Match cut: laranja, tampa, copo; íris | 9,2–11 | Número + barra que cai; travessia pelo zero |
| 3–5,5 | Pouso, camadas, sombra, reflexo, luz; mergulho | 11–12,5 | 2.5D com speed ramp |
| 5,5–7,5 | Condensação; líquido sobe | 12,5–15 | Cortes secos, packshot, tela final |

Teclas: espaço toca, setas andam 1 quadro. Endereço com `?t=6.3` abre parado; `?ui=0` tira os controles.

## 4. Armadilhas

- **WebGL na captura (aconteceu aqui, duas vezes).** (a) A foto logo após `seek(t)` saiu com o quadro anterior do canvas: espere dois `requestAnimationFrame`. (b) O contexto caiu na abertura e 3,7 s de vídeo saíram **brancos sem erro**. A demo agora se recupera sozinha e `quadro(t)` acusa erro se não conseguir.
- **Quadro solto engana.** O defeito (b) só apareceu no render completo. Confira os 450 quadros com folha de contato e `freezedetect`.
- **Prévia bonita, render diferente:** relógio real, `Math.random()`, transição CSS e partícula acumulada são os culpados. Teste a mesma lista de tempos de frente para trás e compare as imagens.
- **Fonte do sistema muda de PC para PC.** A demo desenha as letras grandes em SVG; textos pequenos usam Bahnschrift, com Arial Narrow de reserva. Em peça real, empacote a fonte licenciada.
- **`filter` em tela cheia pesa** e pode achatar o 3D. Ligue só nos quadros do golpe.
- **Licença:** nem todo shader público é livre. Shadertoy e a arte do Inigo Quilez não são banco de cópia; o Book of Shaders reserva direitos.
- **Remotion na empresa:** com mais de 3 funcionários, precisa de licença paga. HTML puro e HyperFrames não têm essa trava.

## 5. Não confirmei

- Render da demo dentro do HyperFrames e versão em Remotion: não rodei. Testei a ponte GSAP e a captura por Chrome headless.
- Tocar em tempo real num notebook simples: aqui o WebGL rodou por software e a cena de gotas levou cerca de 0,8 s por quadro. A gravação não depende disso; a prévia pode engasgar.
- A causa exata da queda do contexto WebGL: não se repetiu em testes curtos. Testei a recuperação provocando a queda.
- Igualdade perfeita de pixels: 17 de 18 quadros idênticos de frente para trás; em 10,03 s sobra uma coluna de 1 px com diferença de até 4 em 255, invisível.
- Licença dos textos da CSS-Tricks e do Josh Comeau; termos da [Shadertoy](https://www.shadertoy.com/terms) [não aberto, bloqueou acesso].
- Sincronia com trilha: a demo não tem som; usa grade fixa de 120 BPM.
- Se já existe bebida ou marca registrada com o nome TOMBO. É só exemplo.
