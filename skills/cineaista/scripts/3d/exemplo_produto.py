"""Exemplo completo: lata ficticia + pessego, com quadro parado ou giro.
uso: blender -b -P exemplo_produto.py -- <saida.png|pasta> [quadros=1] [amostras=56] [escala%=100] [rotulo.png]
O rotulo e a arte plana da volta inteira (largura = 2*pi*raio). Troque PERFIL pela silhueta medida no packshot oficial."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np; from estudio3d import *; import pessego
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not a: print(__doc__); sys.exit(2)
sai = os.path.abspath(a[0]); n = int(a[1]) if len(a) > 1 else 1; am = int(a[2]) if len(a) > 2 else 56; esc = int(a[3]) if len(a) > 3 else 100; arte = a[4] if len(a) > 4 else None
if arte and not os.path.isfile(arte): sys.exit('rotulo nao encontrado: '+arte)
# (raio, altura) de baixo para cima, por fora
PERFIL = [(0, .10), (.50, .10), (.56, .03), (.62, .0), (.68, .04), (.78, .20), (.80, .30), (.80, 3.70), (.78, 3.80), (.66, 4.02), (.65, 4.08), (.67, 4.12), (.66, 4.15), (.62, 4.14), (.60, 4.04), (0, 4.04)]
limpa(); raiz = bpy.data.objects.new('lata', None); bpy.context.scene.collection.objects.link(raiz)
met, _ = mat('aluminio', Base_Color=(.80, .80, .82, 1), Metallic=1., Roughness=.24); o = torno('corpo', PERFIL, 512); solda(o); o.data.materials.append(met); o.parent = raiz
o.modifiers.new('macio', 'BEVEL').limit_method = 'ANGLE'
rot, p = mat('rotulo', Base_Color=(.95, .24, .05, 1), Roughness=.32, Metallic=.35, Coat_Weight=.4, Coat_Roughness=.12); r = torno('rotulo', [(.803, .30), (.803, 3.70)], 512); r.data.materials.append(rot); r.parent = raiz
if arte: t = rot.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(arte)); rot.node_tree.links.new(t.outputs[0], p.inputs['Base Color'])
e, obs = pessego.inteiro(1.); e.location = (-1.15, -.85, .62); e.rotation_euler = (.28, 0, .5)
h, ob2 = pessego.metade(); h.location = (1.15, -.95, .64); h.rotation_euler = (-.12, 0, .30)
estudio(am, esc); camera((0, -15.5, 2.05), (0, 0, 2.05), 92); s = bpy.context.scene
if n > 1:  # so retoma se nada mudou
    import json; os.makedirs(sai, exist_ok=True); ficha = os.path.join(sai, 'parametros.json')
    agora = dict(quadros=n, amostras=am, escala=esc, rotulo=[os.path.basename(arte), os.path.getsize(arte), os.path.getmtime(arte)] if arte else None)
    tem = any(x.endswith('.png') for x in os.listdir(sai))
    if tem and not (os.path.exists(ficha) and json.load(open(ficha)) == agora): sys.exit('a pasta tem quadros de outro ajuste; use outra pasta')
    json.dump(agora, open(ficha, 'w'))
for f in range(n):
    alvo = sai if n == 1 else os.path.join(sai, f'{f:04d}.png')
    if n > 1 and os.path.exists(alvo): continue   # da para parar e retomar
    raiz.rotation_euler = (0, 0, 2*math.pi*f/max(1, n)); recorte([o, r]+obs+ob2, .03); tmp = os.path.join(os.path.dirname(alvo), '_parcial-'+os.path.basename(alvo)); s.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, alvo); print('QUADRO', f, flush=True)
