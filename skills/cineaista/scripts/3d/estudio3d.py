"""Estudio 3D para produto no Blender/Cycles. Sem marca: serve para lata, garrafa, pote, frasco e fruta.
torno() cria corpo de revolucao; mat()/deixa_luz() criam material; estudio()/camera()/recorte() montam luz, camera e area de render.
Com placa RTX: defina a variavel de ambiente CINEAISTA_GPU=1 (usa OptiX)."""
import os, math, random
import bpy
import numpy as np
from mathutils import Vector, Matrix
def sm(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def torno(nome, pts, seg=512, dr=None, dy=None, fecha=False):
    """pts: lista (r,y) de baixo para cima por fora; eixo Z. th=0 aponta para -Y (camera)."""
    pts = np.array(pts, float); n = len(pts); th = np.linspace(-math.pi, math.pi, seg, endpoint=False)
    R, T = np.meshgrid(pts[:, 0], th); Y = np.meshgrid(pts[:, 1], th)[0]
    r = R+(dr(Y, T, R) if dr else 0); y = Y+(dy(Y, T, R) if dy else 0)
    r = np.where(R < 1e-4, 0, r)
    v = np.stack([r*np.sin(T), -r*np.cos(T), y], -1).reshape(-1, 3)
    i = np.arange(seg)[:, None]; j = np.arange(n-1)[None, :]; a = i*n+j; b = ((i+1) % seg)*n+j
    f = np.stack([a, b, b+1, a+1], -1).reshape(-1, 4)
    if fecha:
        a = np.arange(seg)*n+n-1; b = ((np.arange(seg)+1) % seg)*n+n-1
        f = np.vstack([f, np.stack([a, b, b-n+1, a-n+1], -1)])
    me = bpy.data.meshes.new(nome); me.from_pydata(v.tolist(), [], f.tolist()); 
    uv = me.uv_layers.new(name='UV'); 
    co = v.reshape(seg, n, 3); vv = (Y-Y.min())/(Y.max()-Y.min()+1e-9)
    li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li)
    uu = (li//n)/seg; poly = np.arange(len(li))//4; mx = uu.reshape(-1, 4).max(1)[poly]; uu = np.where((mx > .9) & (uu < .1), uu+1, uu)
    uv.data.foreach_set('uv', np.stack([uu, vv.reshape(-1)[li]], -1).ravel().astype(np.float32))
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.validate(); me.update()
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def solda(o, d=1e-4):
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=d); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()

def mat(nome, **k):
    m = bpy.data.materials.new(nome); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    for n, v in k.items(): p.inputs[n.replace('_', ' ')].default_value = v
    return m, p
def deixa_luz(m, tinta=(.97, .975, .97, 1)):
    # plastico/agua nao bloqueiam a luz direta (raio de sombra passa); reflexo e refracao continuam reais
    T = m.node_tree; out = T.nodes['Material Output']; p = T.nodes['Principled BSDF']; lp = T.nodes.new('ShaderNodeLightPath'); tr = T.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = tinta
    mx = T.nodes.new('ShaderNodeMixShader'); T.links.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); T.links.new(p.outputs[0], mx.inputs[1]); T.links.new(tr.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], out.inputs['Surface'])
def rng(a, b, s): return np.linspace(a, b, max(2, int(round((b-a)/s))+1))

def gotas(raiz, obs, raio, y0, y1, semente=3, n=4000):
    """condensacao: calotas achatadas na superficie, muitas pequenas e poucas grandes. raio(y) = raio externo na altura y."""
    rnd = random.Random(semente); ag, _ = mat('agua', Base_Color=(1, 1, 1, 1), Roughness=0.0, IOR=1.20, Transmission_Weight=1.0); deixa_luz(ag, (.93, .93, .93, 1))
    V, F_ = [], []; NU, NV = 16, 6; pos = []
    def sup(y, th):
        r = float(raio(y))
        return Vector((r*math.sin(th), -r*math.cos(th), y))
    tent = 0; G = {}; C = .08
    while len(pos) < n and tent < n*6:
        tent += 1; y = rnd.uniform(y0, y1); th = rnd.uniform(-math.pi, math.pi); s = min(.030, .0042*(1-rnd.random())**(-.48))
        p = sup(y, th)
        c = tuple(int(math.floor(v/C)) for v in p)
        if any((p-q).length < (s+k)*1.12 for a in(-1, 0, 1) for b in(-1, 0, 1) for d in(-1, 0, 1) for q, k in G.get((c[0]+a, c[1]+b, c[2]+d), ())): continue
        G.setdefault(c, []).append((p, s)); pos.append((p, s)); e = 1e-3; tu = (sup(y, th+e)-p).normalized(); tv = (sup(y+e, th)-p).normalized(); nn = tu.cross(tv).normalized()
        if nn.dot(Vector((p.x, p.y, 0))) < 0: nn = -nn
        al = 1+rnd.random()*.25+(rnd.random()*1.1 if s > .02 else 0); b0 = len(V); hh = s*rnd.uniform(.30, .44)
        fa = [rnd.uniform(0, 6.28) for _ in range(2)]
        for j in range(NV+1):
            ph = j/NV*math.pi/2; rr = math.cos(ph)
            for i in range(NU):
                a = i/NU*2*math.pi; w = 1+.07*math.sin(2*a+fa[0])+.04*math.sin(3*a+fa[1])
                q = p+tu*(s*rr*w*math.cos(a))+tv*(s*rr*w*al*math.sin(a))+nn*(hh*math.sin(ph)-.0006)
                V.append(q[:])
        for j in range(NV):
            for i in range(NU): F_.append((b0+j*NU+i, b0+j*NU+(i+1) % NU, b0+(j+1)*NU+(i+1) % NU, b0+(j+1)*NU+i))
    me = bpy.data.meshes.new('gotas'); me.from_pydata(V, [], F_); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.update()
    o = bpy.data.objects.new('gotas', me); bpy.context.scene.collection.objects.link(o); solda(o, 1e-5); o.data.materials.append(ag); o.parent = raiz; obs.append(o)


def caixa(nome, loc, alvo, tx, ty, forca, cor=(1, 1, 1), macio=.42):
    l = bpy.data.lights.new(nome, 'AREA'); l.use_nodes = True; T = l.node_tree; em = T.nodes.get('Emission') or T.nodes.new('ShaderNodeEmission')
    g = T.nodes.new('ShaderNodeNewGeometry'); sp = T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Parametric'], sp.inputs[0]); fs = []
    for e in 'XY':
        q = T.nodes.new('ShaderNodeMath'); q.operation = 'PINGPONG'; q.inputs[1].default_value = .5; T.links.new(sp.outputs[e], q.inputs[0])
        k = T.nodes.new('ShaderNodeMapRange'); k.interpolation_type = 'SMOOTHERSTEP'; k.inputs['From Max'].default_value = macio; T.links.new(q.outputs[0], k.inputs[0]); fs.append(k)
    mu = T.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; T.links.new(fs[0].outputs[0], mu.inputs[0]); T.links.new(fs[1].outputs[0], mu.inputs[1]); T.links.new(mu.outputs[0], em.inputs['Strength'])
    l.shape = 'RECTANGLE'; l.size = tx; l.size_y = ty; l.energy = forca; l.color = cor
    o = bpy.data.objects.new(nome, l); o.location = loc; o.rotation_euler = (Vector(alvo)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def estudio(amostras, escala):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = amostras; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.adaptive_min_samples = 24; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    if os.environ.get('CINEAISTA_GPU'):   # PC com RTX: OptiX, mais amostras e menos tolerancia a ruido
        pf = bpy.context.preferences.addons['cycles'].preferences; pf.compute_device_type = 'OPTIX'; pf.get_devices(); us = [d.name for d in pf.devices if d.type == 'OPTIX']
        for d in pf.devices: d.use = d.type == 'OPTIX'
        if not us: raise SystemExit('sem placa OptiX')
        c.device = 'GPU'; c.adaptive_threshold = .01; c.denoising_use_gpu = True; print('GPU', us, flush=True)
    try: c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
    except Exception as e: print(e)
    c.max_bounces = 10; c.transmission_bounces = 9; c.glossy_bounces = 4; c.diffuse_bounces = 3; c.transparent_max_bounces = 8; c.caustics_reflective = False; c.caustics_refractive = True; c.sample_clamp_indirect = 6; c.film_transparent_glass = True; c.film_transparent_roughness = .1
    r = s.render; r.film_transparent = True; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, escala; r.fps = 30; r.use_persistent_data = True
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '8'; r.image_settings.compression = 20
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    w = s.world or bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background'); b.inputs[0].default_value = (1, 1, 1, 1); b.inputs[1].default_value = .24
    # luz de bebida: caixas grandes e macias nas laterais, contraluz fino e topo
    caixa('esq', (-5.0, -5.2, 3.4), (0, 0, 2.5), 4.2, 9, 1020); caixa('dir', (5.8, -3.4, 3.2), (0, 0, 2.5), 2.6, 9, 560)
    caixa('contra-e', (-4.2, 4.0, 3.0), (0, 0, 2.5), 2.4, 9, 420); caixa('contra-d', (4.2, 4.0, 3.0), (0, 0, 2.5), 2.4, 9, 520); caixa('topo', (0, -2.2, 9), (0, 0, 4), 5, 5, 300)
def camera(loc, alvo, lente=85):
    cd = bpy.data.cameras.new('cam'); cd.lens = lente; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; o = bpy.data.objects.new('cam', cd); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; aponta(o, loc, alvo); return o
def aponta(o, loc, alvo, rolar=0):
    o.location = loc; o.rotation_euler = ((Vector(alvo)-Vector(loc)).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(rolar, 3, 'Z')).to_euler()
def recorte(objs, folga=.012):
    # calcula so a area onde o produto aparece (o resto e transparente)
    from bpy_extras.object_utils import world_to_camera_view as w2c
    s = bpy.context.scene; bpy.context.view_layer.update(); X, Y = [], []
    for o in objs:
        for c in o.bound_box: q = w2c(s, s.camera, o.matrix_world @ Vector(c)); X.append(q.x); Y.append(q.y)
    r = s.render; r.use_border = True; r.use_crop_to_border = False
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = max(0, min(X)-folga), min(1, max(X)+folga), max(0, min(Y)-folga), min(1, max(Y)+folga)
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
