"""O PRODUTO em um lugar so. Troque PERFIL, a faixa do rotulo e as artes; tomadas.py e exemplo_produto.py usam daqui.
Medir o perfil: python ../material.py silhueta packshot.png. Garrafa transparente: veja a receita em referencias/3d.md."""
import os, math
import bpy, numpy as np
from estudio3d import *
AQ = os.path.dirname(os.path.abspath(__file__))
# (raio, altura) de baixo para cima, por fora
PERFIL = [(0, .10), (.50, .10), (.56, .03), (.62, .0), (.68, .04), (.78, .20), (.80, .30), (.80, 3.256), (.78, 3.356), (.66, 3.576), (.65, 3.636), (.67, 3.676), (.66, 3.706), (.62, 3.696), (.60, 3.596), (0, 3.596)]
ROTULO = (.803, .30, 3.256)   # raio, base e topo. Volta = 2*pi*raio: a arte plana precisa ter a mesma proporcao, senao estica
FRENTE = 90   # giro, em graus, que traz o logo para a camera. O meio da arte (metade da largura) olha para a frente em 0; logo a 1/4 da largura = 90
ALTURA = 3.706; LARGURA = 1.606
def raio(y): p = PERFIL[5:10]; return float(np.interp(y, [a[1] for a in p], [a[0] for a in p]))+(.003 if ROTULO[1] < y < ROTULO[2] else 0)
def produto(versao, molhado=True, arte=None):
    """devolve (eixo, objetos). versao = nome do PNG em rotulos/"""
    raiz = bpy.data.objects.new('produto-'+versao, None); bpy.context.scene.collection.objects.link(raiz); obs = []
    met = bpy.data.materials.get('aluminio') or mat('aluminio', Base_Color=(.90, .90, .92, 1), Metallic=1., Roughness=.19)[0]
    o = torno('corpo', PERFIL, 512); solda(o); o.modifiers.new('macio', 'BEVEL').limit_method = 'ANGLE'; o.data.materials.append(met); o.parent = raiz; obs.append(o)
    im = bpy.data.images.load(os.path.abspath(arte or os.path.join(AQ, 'rotulos', versao+'.png')), check_existing=True); volta = 2*math.pi*ROTULO[0]/(ROTULO[2]-ROTULO[1]); prop = im.size[0]/im.size[1]
    if abs(prop/volta-1) > .02: raise SystemExit(f'arte {versao}: proporcao {prop:.3f}, a volta do rotulo pede {volta:.3f}. Ajuste a arte ou ROTULO; nunca estique')
    m, p = mat('rotulo-'+versao, Roughness=.30, Metallic=.25, Coat_Weight=.4, Coat_Roughness=.12); t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Cubic'; m.node_tree.links.new(t.outputs[0], p.inputs['Base Color'])
    o = torno('rotulo', [(ROTULO[0], ROTULO[1]), (ROTULO[0], ROTULO[2])], 512); o.data.materials.append(m); o.parent = raiz; obs.append(o)
    if molhado: gotas(raiz, obs, raio, .32, 3.40, sum(map(ord, versao)))
    return raiz, obs
