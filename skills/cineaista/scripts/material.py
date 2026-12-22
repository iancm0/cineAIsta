"""Confere e prepara as imagens que a pessoa mandou. Precisa de Pillow e numpy.
  python material.py conferir <pasta> [--saida saida]              tabela, paleta e folha de contato
  python material.py silhueta <packshot> [--altura 5] [--saida saida]   perfil (raio, altura) para o torno do Blender
  python material.py desenrolar <packshot> --topo 0.42 --base 0.66 [--saida saida]   desfaz a curva do rotulo
Packshot = produto de frente, reto, fundo transparente ou liso. topo/base = fracao da altura do PRODUTO, de cima para baixo."""
import argparse, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageOps
EXT = {'.png', '.jpg', '.jpeg', '.webp', '.tif', '.tiff', '.bmp'}

def abre(f): return ImageOps.exif_transpose(Image.open(f)).convert('RGBA')
def mascara(im):
    """produto = pixels opacos; sem transparencia, o que difere da cor dos cantos. None se o fundo nao for liso."""
    a = np.asarray(im).astype(int)
    if (a[..., 3] < 20).mean() > .05: return a[..., 3] > 128
    h, w = a.shape[:2]; k = max(3, min(h, w)//40); C = np.concatenate([a[y, x, :3].reshape(-1, 3) for y in (slice(0, k), slice(h-k, h)) for x in (slice(0, k), slice(w-k, w))])
    if C.std(0).max() > 14: return None
    return np.abs(a[..., :3]-np.median(C, 0)).max(-1) > 22
def caixa(m):
    if m.all(): return None
    y = np.flatnonzero(m.mean(1) > .01); x = np.flatnonzero(m.mean(0) > .01)
    return (x[0], y[0], x[-1]+1, y[-1]+1) if len(x) and len(y) else None
def paleta(im, m, n=5):
    p = np.asarray(im)[..., :3]; p = p[m] if m is not None and m.any() else p.reshape(-1, 3); p = p[::max(1, len(p)//40000)]
    q = Image.fromarray(p.reshape(1, -1, 3).astype('uint8')).quantize(n, method=Image.Quantize.MEDIANCUT); c = sorted(q.getcolors(), reverse=True); P = q.getpalette()
    return ['#%02X%02X%02X' % tuple(P[i*3:i*3+3]) for _, i in c]
def le(f):
    im = abre(f); m = mascara(im); b = caixa(m) if m is not None else None
    if b and np.asarray(im)[..., 3].min() >= 20 and (b[2]-b[0] >= im.width*.97 or b[3]-b[1] >= im.height*.985): return im, None, None  # encosta nas bordas: e cena, nao packshot
    return im, m, b

def conferir(a):
    fs = sorted(f for f in pathlib.Path(a.alvo).iterdir() if f.suffix.lower() in EXT)
    if not fs: sys.exit('nenhuma imagem na pasta')
    L = ['| Imagem | Tamanho | Fundo | Altura do produto | Serve para | Cores |', '|---|---|---|---|---|---|']; mini = []
    for f in fs:
        try: im, m, b = le(f)
        except Exception as e: L.append(f'| {f.name} | não abriu ({type(e).__name__}) | | | pedir de novo | |'); continue
        fundo = 'transparente' if np.asarray(im)[..., 3].min() < 20 else ('liso' if m is not None else 'cena'); alt = b[3]-b[1] if b else 0
        if fundo == 'cena': uso = 'referência de clima, texto e luz' + ('' if min(im.size) >= 900 else '; pequena para aparecer no vídeo')
        elif alt >= 1500: uso = 'produto em tela cheia e base do 3D'
        elif alt >= 800: uso = 'produto médio ou medida do 3D; pedir maior para close'
        else: uso = 'só referência: pedir em alta'
        L.append(f'| {f.name} | {im.width}x{im.height} | {fundo} | {alt or "não medida"} | {uso} | {" ".join(paleta(im, m))} |')
        q = Image.new('RGB', (300, 380), 'white'); t = im.copy(); t.thumbnail((290, 340)); q.paste(t, ((300-t.width)//2, 4), t); ImageDraw.Draw(q).text((6, 354), f.name[:44], fill='black'); mini.append(q)
    S = pathlib.Path(a.saida); S.mkdir(parents=True, exist_ok=True); (S/'material.md').write_text('\n'.join(L)+'\n\nConfira a olho: a medida automática não lê texto, não reconhece logo oficial e não sabe quem tem o direito de uso.\n', encoding='utf8')
    if mini:
        F = Image.new('RGB', (1200, 380*-(-len(mini)//4)), 'white'); [F.paste(q, (i % 4*300, i//4*380)) for i, q in enumerate(mini)]; F.save(S/'material.png')
    print('\n'.join(L)); print('salvo em', S)

def bordas(im, m, b):
    r = m[b[1]:b[3]]; e = r.argmax(1).astype(float); d = r.shape[1]-r[:, ::-1].argmax(1).astype(float); ok = r.any(1); y = np.arange(len(r)); return np.interp(y, y[ok], e[ok]), np.interp(y, y[ok], d[ok])
def silhueta(a):
    im, m, b = le(a.alvo)
    if not b: sys.exit('fundo nao e liso nem transparente: recorte o produto antes')
    e, d = bordas(im, m, b); n = len(e); r = (d-e)/2; eixo = float(np.median((d+e)/2)); torto = float(np.percentile(np.abs((d+e)/2-eixo), 90)/r.max())
    pts = [(float(r[i]), n-1-i) for i in range(n)][::-1]
    def simplifica(P, tol):  # Douglas-Peucker sem recursao
        fica = {0, len(P)-1}; pilha = [(0, len(P)-1)]; A = np.array(P)
        while pilha:
            i, j = pilha.pop()
            if j-i < 2: continue
            v = A[j]-A[i]; w = A[i+1:j]-A[i]; q = np.abs(v[0]*w[:, 1]-v[1]*w[:, 0])/(np.hypot(*v)+1e-9); k = int(q.argmax())
            if q[k] > tol: k += i+1; fica.add(k); pilha += [(i, k), (k, j)]
        return [P[i] for i in sorted(fica)]
    P = simplifica(pts, max(.8, n*.0012)); k = a.altura/(n-1); print('PERFIL =', [(round(x*k, 4), round(y*k, 4)) for x, y in P]); print(f'{len(P)} pontos; desvio do eixo {torto:.1%}'+(' (ATENCAO: produto torto, de lado ou assimetrico)' if torto > .04 else ''))
    print('A foto tem perspectiva: topo e base saem curvos. Achate as pontas a mao e compare o render com o packshot.')
    S = pathlib.Path(a.saida); S.mkdir(parents=True, exist_ok=True); o = Image.new('RGBA', im.size, 'white'); o.alpha_composite(im); g = ImageDraw.Draw(o); L = max(2, im.height//500)
    for s in (-1, 1): g.line([(eixo+s*x, b[3]-1-y) for x, y in P], fill='#00A0FF', width=L)
    o.convert('RGB').save(S/'silhueta.png'); print('confira', S/'silhueta.png')
def desenrolar(a):
    im, m, b = le(a.alvo)
    if not b: sys.exit('fundo nao e liso nem transparente: recorte o produto antes')
    if not 0 <= a.topo < a.base <= 1: sys.exit('use 0 <= topo < base <= 1')
    e, d = bordas(im, m, b); y0, y1 = int(a.topo*len(e)), int(a.base*len(e)); R = float(np.median((d-e)[y0:y1])/2); cx = float(np.median((d+e)[y0:y1])/2); A = np.asarray(im).astype(float)
    th = np.radians(np.linspace(-72, 72, int(R*np.radians(144)))); X = cx+R*np.sin(th); i = np.clip(np.floor(X).astype(int), 0, im.width-2); f = (X-i)[None, :, None]; F = A[b[1]+y0:b[1]+y1]
    S = pathlib.Path(a.saida); S.mkdir(parents=True, exist_ok=True); Image.fromarray((F[:, i]*(1-f)+F[:, i+1]*f).round().astype('uint8')).save(S/'rotulo-plano.png')
    print(S/'rotulo-plano.png', '144 graus da volta. Serve para medir posicoes e redesenhar em vetor; nao substitui a arte oficial.')

q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument('acao', choices=['conferir', 'silhueta', 'desenrolar']); q.add_argument('alvo'); q.add_argument('--saida', default='saida'); q.add_argument('--altura', type=float, default=5); q.add_argument('--topo', type=float, default=.4); q.add_argument('--base', type=float, default=.65)
a = q.parse_args(); {'conferir': conferir, 'silhueta': silhueta, 'desenrolar': desenrolar}[a.acao](a)
