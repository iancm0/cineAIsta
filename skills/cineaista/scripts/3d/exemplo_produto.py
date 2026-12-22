"""Exemplo completo: lata ficticia + pessego, com quadro parado ou giro.
uso: blender -b -P exemplo_produto.py -- <saida.png|pasta> [quadros=1] [amostras=56] [escala%=100] [rotulo.png]
O rotulo e a arte plana da volta inteira (largura = 2*pi*raio). Produto e perfil ficam em produto.py."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np; from estudio3d import *; from produto import *; import pessego
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not a: print(__doc__); sys.exit(2)
sai = os.path.abspath(a[0]); n = int(a[1]) if len(a) > 1 else 1; am = int(a[2]) if len(a) > 2 else 56; esc = int(a[3]) if len(a) > 3 else 100; arte = a[4] if len(a) > 4 else None
if arte and not os.path.isfile(arte): sys.exit('rotulo nao encontrado: '+arte)
limpa(); raiz, lata = produto('original', arte=arte)
e, obs = pessego.inteiro(1.); e.location = (-1.15, -.85, .62); e.rotation_euler = (.28, 0, .5)
h, ob2 = pessego.metade(); h.location = (1.15, -.95, .64); h.rotation_euler = (-.12, 0, .30)
estudio(am, esc); camera((0, -15.5, 1.85), (0, 0, 1.85), 92); s = bpy.context.scene
if n > 1:  # so retoma se nada mudou
    import json; os.makedirs(sai, exist_ok=True); ficha = os.path.join(sai, 'parametros.json')
    agora = dict(quadros=n, amostras=am, escala=esc, rotulo=[os.path.basename(arte), os.path.getsize(arte), os.path.getmtime(arte)] if arte else None)
    tem = any(x.endswith('.png') for x in os.listdir(sai))
    if tem and not (os.path.exists(ficha) and json.load(open(ficha)) == agora): sys.exit('a pasta tem quadros de outro ajuste; use outra pasta')
    json.dump(agora, open(ficha, 'w'))
for f in range(n):
    alvo = sai if n == 1 else os.path.join(sai, f'{f:04d}.png')
    if n > 1 and os.path.exists(alvo): continue   # da para parar e retomar
    raiz.rotation_euler = (0, 0, math.radians(FRENTE)+2*math.pi*f/max(1, n)); recorte(lata+obs+ob2, .03); tmp = os.path.join(os.path.dirname(alvo), '_parcial-'+os.path.basename(alvo)); s.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, alvo); print('QUADRO', f, flush=True)
