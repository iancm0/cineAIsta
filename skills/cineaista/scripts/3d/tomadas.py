"""Tomadas 3D do demo-lancamento.html, com fundo transparente. Da para parar e retomar.
uso: blender -b --python-exit-code 1 -P tomadas.py -- <tomada|todas> <pasta> [--amostras 56] [--escala 100] [--passo 1] [--parte 0/1] [--bpm 120]
Previa:  ... -- todas ../../saida/previa --escala 40 --passo 3 --amostras 24
Final em RTX:  CINEAISTA_GPU=1 ... -- todas ../../saida/3d --amostras 256
Dois computadores: --parte 0/2 em um e --parte 1/2 no outro. Depois ligue as pastas em SEQ, no HTML."""
import sys, os, math, json, time, glob, hashlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import argparse, bpy; from estudio3d import *; from produto import *
q = argparse.ArgumentParser(); q.add_argument('tomada'); q.add_argument('pasta'); q.add_argument('--amostras', type=int, default=56); q.add_argument('--escala', type=int, default=100); q.add_argument('--passo', type=int, default=1); q.add_argument('--parte', default='0/1'); q.add_argument('--bpm', type=float, default=120)
a = q.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []); P0, PN = map(int, a.parte.split('/')); BT = 60/a.bpm*30  # quadros por batida
sai = lambda k: 1-(1-min(1, max(0, k)))**4
BATIDAS = dict(hero=6, ben1=2, ben2=2, ben3=2, sabor=4, versoes=6, dupla=3); TROCA = 'oozzoz'; FR = FRENTE
def pose(t, f):
    """(largura em px, cx, cy) do produto na tela e, por versao: (giro em graus, inclinacao, deslocamento lateral em unidades)"""
    b = f/BT
    if t == 'hero': return 520, 540, 985, {'original': (FR-330*(1-sai(b/2.6))+9*math.sin(max(0, b-2.2)*.8), 6*(1-sai(b/2.2)), 0)}
    if t == 'ben1': return 900*(1+.02*b), 640+700*(1-sai(b/.7))+8*b, 1330, {'zero': (FR-20+14*b, -7+1.2*b, 0)}
    if t == 'ben2': return 760*(1+.02*b), 430-700*(1-sai(b/.7))+8*b, 1360, {'original': (FR+18-12*b, 9+1.2*b, 0)}
    if t == 'ben3': return 1050*(1+.02*b), 560+700*(1-sai(b/.7))+8*b, 1420, {'zero': (FR-16+12*b, 3+1.2*b, 0)}
    if t == 'sabor': return 430, 540, 1130, {'original': (FR-40*(1-sai(b/1.4))+4*b, 0, 0)}
    if t == 'versoes':
        i = min(len(TROCA)-1, int(b+1e-6)); ini = i
        while ini and TROCA[ini-1] == TROCA[i]: ini -= 1
        return 440, 540, 1100, {'original' if TROCA[i] == 'o' else 'zero': (FR-150*(1-sai((b-ini)/.95))+7*(b-ini), 0, 0)}
    if t == 'dupla': return 390, 540, 970, {'original': (FR+10-3*b, -5.2+.7*b, -.865), 'zero': (FR-12+3*b, 5.2-.7*b, .865)}
nomes = list(BATIDAS) if a.tomada == 'todas' else [a.tomada]
if any(n not in BATIDAS for n in nomes): raise SystemExit('tomadas: todas, '+', '.join(BATIDAS))
for T in nomes:
    limpa(); QT = math.ceil(BATIDAS[T]*BT-1e-6); G = {}
    for v in sorted({v for f in range(QT) for v in pose(T, f)[3]}):
        r, obs = produto(v); e = bpy.data.objects.new('eixo-'+v, None); bpy.context.scene.collection.objects.link(e); r.parent = e; r.location.z = -ALTURA/2; G[v] = (e, r, obs)
    estudio(a.amostras, a.escala); s = bpy.context.scene; Z = ALTURA/2; cam = camera((0, -15.5, Z), (0, 0, Z), 90); s.frame_start, s.frame_end = 0, QT-1; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .45
    for f in range(-1, QT+1):
        larg, cx, cy, V = pose(T, min(max(f, 0), QT-1) if T == 'versoes' else f); k = larg/LARGURA; cam.data.lens = k*36*15.5/1920; cam.data.keyframe_insert('lens', frame=f); cam.location = (-(cx-540)/k, -15.5, Z+(cy-960)/k); cam.keyframe_insert('location', frame=f)
        for v, (e, r, obs) in G.items():
            g, inc, dx = V.get(v, (0, 0, 0)); e.location = (dx, 0, Z); e.rotation_euler = (0, math.radians(inc), 0); r.rotation_euler = (0, 0, math.radians(g)); [x.keyframe_insert(c, frame=f) for x, c in ((e, 'location'), (e, 'rotation_euler'), (r, 'rotation_euler'))]
            for o in obs: o.hide_render = v not in V; o.keyframe_insert('hide_render', frame=f)
    r = s.render; r.image_settings.file_format = 'WEBP'; r.image_settings.color_mode = 'RGBA'; r.image_settings.quality = 96; D = os.path.join(os.path.abspath(a.pasta), T); os.makedirs(D, exist_ok=True)
    ficha = os.path.join(D, 'ajuste.json'); AQ3 = os.path.dirname(os.path.abspath(__file__)); marca = hashlib.md5(b''.join(open(x, 'rb').read().replace(b'\r', b'') for x in [os.path.join(AQ3, n) for n in ('produto.py', 'estudio3d.py', 'tomadas.py')]+sorted(glob.glob(os.path.join(AQ3, 'rotulos', '*.png'))))).hexdigest()  # mudou rotulo, forma ou luz: nao mistura com quadro antigo
    agora = dict(amostras=a.amostras, escala=a.escala, passo=a.passo, bpm=a.bpm, produto=marca); tem = any(x.endswith('.webp') for x in os.listdir(D))
    if tem and not (os.path.exists(ficha) and json.load(open(ficha)) == agora): raise SystemExit(D+' tem quadros de outro ajuste, rotulo ou forma; use outra pasta')
    json.dump(agora, open(ficha, 'w'))
    for f in range(0, QT, a.passo):
        alvo = os.path.join(D, f'{f:04d}.webp')
        if f//a.passo % PN != P0 or os.path.exists(alvo): continue
        if T == 'versoes': i = int(f/BT+1e-6); s.render.use_motion_blur = i == int((f-1)/BT+1e-6) and i == int((f+1)/BT+1e-6)  # sem borrao no corte: nao mistura versoes
        t0 = time.time(); s.frame_set(f); recorte([o for g in G.values() for o in g[2] if not o.hide_render], .03); tmp = os.path.join(D, f'_parcial-{f:04d}.webp'); r.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, alvo); print('QUADRO', T, f, round(time.time()-t0, 1), 's', flush=True)
