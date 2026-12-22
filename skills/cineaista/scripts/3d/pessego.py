"""Pessego branco v2, modelado sobre foto real: dois gomos desiguais, sulco fundo, casca rosada com pintinhas e penugem de verdade,
folha serrilhada com nervuras; metade com polpa creme umida e caroco vermelho enrugado. inteiro()/metade() -> (empty, [objetos])."""
import bpy, math, numpy as np
from mathutils import Vector, noise
from estudio3d import mat
R = .62
def _liga(o): bpy.context.scene.collection.objects.link(o); return o
def _malha(nome, V, F, attrs=None):
    me = bpy.data.meshes.new(nome); me.from_pydata(np.asarray(V).tolist(), [], F); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    for k, v in (attrs or {}).items(): a = me.attributes.new(k, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(v, np.float32).ravel())
    me.update(); return _liga(bpy.data.objects.new(nome, me))
def _grade(n, m, fecha):
    return [(i*m+j, (i+1)*m+j, (i+1)*m+(j+1) % m, i*m+(j+1) % m) for i in range(n-1) for j in range(m if fecha else m-1)]
def forma(T, P, s=0.):
    """T=0 e o sulco (frente, -y); P=0 e o topo. Devolve xyz, mascara do sulco e da cova do cabo."""
    T = np.asarray(T, float); P = np.asarray(P, float); Tw = (T+math.pi) % (2*math.pi)-math.pi; sp = np.sin(P); cp = np.cos(P)
    perto = np.sqrt(Tw**2+.0011); desce = np.clip(1.12-(P/math.pi)**2.2*.95, 0, 1)
    sul = (.125*np.exp(-perto/.15)+.055*np.exp(-(Tw/.55)**2))*desce*sp**.6
    lobo = .030*np.tanh(Tw/.35)*np.exp(-(Tw/1.3)**2)*sp                                             # um gomo maior que o outro
    org = .016*np.sin(2*T+s+.6)+.011*np.sin(3*T+2*s)*sp+.012*np.sin(3*P+s)
    r = R*(1-sul+lobo+org); rho = r*sp; z = r*cp*.93; cima = np.clip((cp-.05)/.45, 0, 1); cima = cima*cima*(3-2*cima)
    larg = .205*(1+.55*np.exp(-(Tw/.55)**2)); cova = cima*np.exp(-(rho/larg)**1.35)
    z = z-.285*cova+.022*np.exp(-((rho-.30)/.13)**2)*cima
    z = z-.030*np.where(cp < 0, np.exp(-(rho/.055)**2), 0)+.02*np.where(cp < 0, np.exp(-(rho/.2)**2), 0)  # biquinho embaixo
    return np.stack([rho*np.sin(T), -rho*np.cos(T), z], -1), np.exp(-perto/.10)*desce, cova
def _no(T, tipo, **k):
    n = T.nodes.new('ShaderNode'+tipo)
    for a, v in k.items():
        if hasattr(n, a) and a not in n.inputs: setattr(n, a, v)
        else: n.inputs[a.replace('_', ' ')].default_value = v
    return n
def _conta(T, op, a, b=0., c=0., clamp=False):
    n = T.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: T.links.new(v, n.inputs[i])
    return n.outputs[0]
def _mistura(T, f, a, b):
    n = T.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'
    for i, v in ((0, f), (6, a), (7, b)):
        if isinstance(v, (int, float, tuple)): n.inputs[i].default_value = v
        else: T.links.new(v, n.inputs[i])
    return n.outputs[2]
def _faixa(T, v, a, b): 
    n = T.nodes.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; T.links.new(v, n.inputs[0]); n.inputs[1].default_value = a; n.inputs[2].default_value = b; return n.outputs[0]
def _atr(T, nome): n = T.nodes.new('ShaderNodeAttribute'); n.attribute_name = nome; return n.outputs['Fac']
def _ruido(T, vet, esc, det=4, rug=.55, estica=None):
    n = T.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rug
    if estica: mp = T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estica; T.links.new(vet, mp.inputs[0]); vet = mp.outputs[0]
    T.links.new(vet, n.inputs['Vector']); return n.outputs['Fac']
def pele(s=0.):
    m, p = mat('casca-pessego', Roughness=.58, Subsurface_Weight=.30, Subsurface_Scale=.06, Specular_IOR_Level=.30, Sheen_Weight=.10, Sheen_Roughness=.5)
    p.inputs['Subsurface Radius'].default_value = (1, .42, .28); p.inputs['Sheen Tint'].default_value = (1, .88, .84, 1); T = m.node_tree; tc = T.nodes.new('ShaderNodeTexCoord').outputs['Object']
    mv = T.nodes.new('ShaderNodeVectorMath'); mv.inputs[1].default_value = (s*3.1, s*1.7, s*.9); T.links.new(tc, mv.inputs[0]); v = mv.outputs[0]
    sep = T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(tc, sep.inputs[0]); X, Z = sep.outputs['X'], sep.outputs['Z']; cv, sl = _atr(T, 'cova'), _atr(T, 'sulco')
    comb = T.nodes.new('ShaderNodeCombineXYZ'); T.links.new(_atr(T, 'ss'), comb.inputs[0]); T.links.new(_atr(T, 'cc'), comb.inputs[1]); T.links.new(_conta(T, 'MULTIPLY_ADD', _atr(T, 'alt'), .16, s), comb.inputs[2])
    risco = _ruido(T, comb.outputs[0], 6.5, 5, .62); mancha = _ruido(T, v, 1.7, 5, .6); fino = _ruido(T, v, 34, 3, .65); pinta = _ruido(T, v, 95, 2, .6)
    # quanto de rosa: mancha grande + risco que desce do cabo + lado do sol - cova - base
    b = _conta(T, 'MULTIPLY_ADD', mancha, 2.7, -1.20); b = _conta(T, 'MULTIPLY_ADD', risco, 1.35, b); b = _conta(T, 'MULTIPLY_ADD', X, .55, b); b = _conta(T, 'MULTIPLY_ADD', cv, -1.0, b)
    b = _conta(T, 'MULTIPLY_ADD', _faixa(T, Z, -.25, -.62), -.42, b); b = _conta(T, 'MULTIPLY_ADD', sl, .12, b); b = _conta(T, 'MULTIPLY_ADD', _conta(T, 'SUBTRACT', fino, .5), .55, b)
    creme, rosa, forte = (.93, .68, .40, 1), (.88, .27, .215, 1), (.62, .050, .070, 1)
    c = _mistura(T, _faixa(T, b, .22, .66), creme, rosa); c = _mistura(T, _faixa(T, b, .66, 1.15), c, forte)
    c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, pinta, .56, .72), .50), c, (.95, .66, .52, 1)); c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, pinta, .42, .30), .30), c, (.62, .09, .085, 1))
    c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, cv, .45, .95), .7), c, (.62, .56, .22, 1)); T.links.new(c, p.inputs['Base Color'])
    bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .22; bp.inputs['Distance'].default_value = .006; T.links.new(_conta(T, 'MULTIPLY_ADD', fino, .8, pinta), bp.inputs['Height']); T.links.new(bp.outputs[0], p.inputs['Normal']); return m
def _penugem(pontos, normais, s):
    """pelinhos curtos e finos: e o que da a borda aveludada da fruta de verdade"""
    rg = np.random.default_rng(int(s*10)+3); n = len(pontos); cur = bpy.data.hair_curves.new('penugem'); cur.add_curves([3]*n); d = normais+rg.normal(0, .45, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d2 = d+rg.normal(0, .5, (n, 3))+np.array([0, 0, -.35])
    d2 /= np.linalg.norm(d2, axis=1)[:, None]; c = rg.uniform(.004, .0105, (n, 1)); pos = np.stack([pontos, pontos+d*c*.5, pontos+d*c*.5+d2*c*.5], 1).reshape(-1, 3)
    cur.attributes['position'].data.foreach_set('vector', pos.astype(np.float32).ravel()); a = cur.attributes.get('radius') or cur.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.tile([.00055, .00042, .00012], n).astype(np.float32))
    o = _liga(bpy.data.objects.new('penugem', cur)); m, p = mat('penugem', Base_Color=(.97, .74, .64, 1), Roughness=.6, Specular_IOR_Level=.3, Alpha=.34); p.inputs['Transmission Weight'].default_value = .25; o.data.materials.append(m); return o
def _normais(T, P, s):
    h = 1e-3; a = forma(T+h, P, s)[0]-forma(T-h, P, s)[0]; b = forma(T, P+h, s)[0]-forma(T, P-h, s)[0]; n = np.cross(b, a); n /= np.linalg.norm(n, axis=1)[:, None]+1e-12; c = forma(T, P, s)[0]; n[(n*c).sum(1) < 0] *= -1; return n
def _casca(s, t0=-math.pi, t1=math.pi, seg=560, an=330, pelos=70000):
    fecha = t1-t0 > 6.2; th = np.linspace(t0, t1, seg, endpoint=not fecha); T, P = np.meshgrid(th, np.linspace(.0004, math.pi-.0004, an)); V, sl, cv = forma(T, P, s)
    o = _malha('casca', V.reshape(-1, 3), _grade(an, seg, fecha), dict(sulco=sl, cova=cv, ss=np.sin(T), cc=np.cos(T), alt=P)); o.data.materials.append(pele(s)); rg = np.random.default_rng(int(s*7)+1)
    t = rg.uniform(t0, t1, pelos); f = np.arccos(rg.uniform(-.995, .97, pelos)); return o, _penugem(forma(t, f, s)[0], _normais(t, f, s), s)
def folha(comp=.98, larg=.150, cai=1.05, s=0.):
    """folha de pessegueiro: comprida, ponta fina, serrilha miuda, nervura funda, arqueada"""
    n, w = 260, 40; t = np.linspace(0, 1, n+1)[:, None]; q = np.linspace(-1, 1, w+1)[None, :]; L = larg*np.sin(math.pi*np.clip(t, 0, 1)**.80)**.85*(1-.18*t); L = np.maximum(L, .004)
    dente = 1+.045*((t*46) % 1-.35)*(np.abs(q) > .97)*(t > .06); y = q*L*dente; A = cai*t**1.15; dx = np.cos(.42-A*1.25); dz = np.sin(.42-A*1.25); cx = np.cumsum(dx, 0)*comp/n; cz = np.cumsum(dz, 0)*comp/n
    nerv = np.sin((t*15-np.abs(q)*1.7)*2*math.pi); alto = .34*np.abs(y)+.0030*nerv*np.abs(q)**.5*(1-np.abs(q))*2.2+.011*np.sin(t*15+q*2.2+s)*np.abs(q)**2; gi = .35*np.sin(t*2.4+s)
    V = np.stack([cx-np.sin(.42-A*1.25)*alto, y*np.cos(gi)-alto*np.sin(gi)*.5, cz+np.cos(.42-A*1.25)*alto+y*np.sin(gi)], -1)
    o = _malha('folha', V.reshape(-1, 3), _grade(n+1, w+1, False), dict(fq=np.broadcast_to(q, y.shape), ft=np.broadcast_to(t, y.shape))); so = o.modifiers.new('esp', 'SOLIDIFY'); so.thickness = .0045
    m, p = mat('folha-v2', Roughness=.34, Subsurface_Weight=.25, Subsurface_Scale=.02, Specular_IOR_Level=.5, Coat_Weight=.25, Coat_Roughness=.25); T = m.node_tree; Q = _conta(T, 'ABSOLUTE', _atr(T, 'fq')); t_ = _atr(T, 'ft')
    f = _conta(T, 'MULTIPLY_ADD', t_, 15, _conta(T, 'MULTIPLY', Q, -1.7)); f = _conta(T, 'ABSOLUTE', _conta(T, 'SUBTRACT', _conta(T, 'FRACT', f), .5)); lado = _conta(T, 'MULTIPLY', _faixa(T, f, .055, .0), _faixa(T, Q, 1., .5)); meio = _faixa(T, Q, .055, .02)
    tc = T.nodes.new('ShaderNodeTexCoord').outputs['Object']; r1 = _ruido(T, tc, 5, 5); r2 = _ruido(T, tc, 70, 3); c = _mistura(T, _faixa(T, r1, .3, .75), (.045, .150, .018, 1), (.115, .270, .035, 1)); c = _mistura(T, _conta(T, 'MULTIPLY', lado, .45), c, (.25, .42, .10, 1)); c = _mistura(T, meio, c, (.42, .55, .20, 1)); T.links.new(c, p.inputs['Base Color'])
    bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .004; T.links.new(_conta(T, 'MULTIPLY_ADD', lado, -1.2, r2), bp.inputs['Height']); T.links.new(bp.outputs[0], p.inputs['Normal']); o.data.materials.append(m); return o
def _cabo(base, topo, r=.024):
    n, w = 60, 40; t = np.linspace(0, 1, n)[:, None]; a = np.linspace(0, 2*math.pi, w, endpoint=False)[None, :]; b, c = np.array(base), np.array(topo); C = b+(c-b)*t+np.array([.03, 0, 0])*np.sin(t*math.pi)
    rr = r*(1+.35*np.exp(-((t-1)/.10)**2)+.55*np.exp(-(t/.14)**2)+.10*np.sin(a*5+t*9)+.06*np.sin(t*60)); V = np.stack([C[:, :1]+rr*np.cos(a), C[:, 1:2]+rr*np.sin(a), C[:, 2:3]+0*a], -1); V = np.concatenate([V.reshape(-1, 3), [C[-1]+[0, 0, .004]]])
    F = _grade(n, w, True)+[((n-1)*w+j, len(V)-1, (n-1)*w+(j+1) % w) for j in range(w)]; o = _malha('cabo', V, F); m, p = mat('cabo-v2', Roughness=.75, Specular_IOR_Level=.3); T = m.node_tree; tc = T.nodes.new('ShaderNodeTexCoord').outputs['Object']; q = _ruido(T, tc, 40, 5, .7, (1, 1, .3))
    T.links.new(_mistura(T, _faixa(T, q, .35, .7), (.085, .045, .02, 1), (.23, .22, .10, 1)), p.inputs['Base Color']); bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .006; T.links.new(q, bp.inputs['Height']); T.links.new(bp.outputs[0], p.inputs['Normal']); o.data.materials.append(m); return o
def _gotas(s, n=46):
    rg = np.random.default_rng(int(s*5)+11); V, F = [], []; U = 20; W = 10; m, p = mat('gota-pessego', Base_Color=(1, 1, 1, 1), Roughness=.0, IOR=1.33); p.inputs['Transmission Weight'].default_value = 1
    t = rg.uniform(-1.7, 1.7, n); f = rg.uniform(.75, 2.2, n); c = forma(t, f, s)[0]; N = _normais(t, f, s)
    for k in range(n):
        r = float(np.clip(rg.lognormal(-4.35, .5), .006, .032)); nn = Vector(N[k]); u = nn.orthogonal().normalized(); v = nn.cross(u); b = len(V); al = rg.uniform(1, 1.25)
        for i in range(W+1):
            for j in range(U): a = i/W*math.pi; q = j/U*2*math.pi; V.append(tuple(Vector(c[k])+nn*(.006+r*.42+r*.62*math.cos(a))+u*r*math.sin(a)*math.cos(q)+v*r*al*math.sin(a)*math.sin(q)))
        F += [(b+i*U+j, b+(i+1)*U+j, b+(i+1)*U+(j+1) % U, b+i*U+(j+1) % U) for i in range(W) for j in range(U)]
    o = _malha('gotas-pessego', V, F); o.data.materials.append(m); return o
def inteiro(semente=0., com_folha=True, gotas=True):
    e = _liga(bpy.data.objects.new('pessego', None)); obs = list(_casca(semente)); fundo = float(forma(0., .0004, semente)[0][2]); obs.append(_cabo((0, 0, fundo-.01), (.035, .01, fundo+.215)))
    if com_folha: f = folha(s=semente); f.location = (.035, 0, fundo+.195); f.rotation_euler = (.30, 0, -.42); obs.append(f)
    if gotas: obs.append(_gotas(semente))
    for o in obs: o.parent = e
    return e, obs
def _caroco():
    n, w = 260, 300; P = np.linspace(.001, math.pi-.001, n); th = np.linspace(0, 2*math.pi, w, endpoint=False); V = np.zeros((n, w, 3)); H = np.zeros((n, w))
    for i, f in enumerate(P):
        for j, t in enumerate(th):
            a, b, c = math.sin(f)*math.cos(t), math.sin(f)*math.sin(t), math.cos(f); q = Vector((a*1.7, b*1.7, c*.95)); wq = noise.noise_vector(q*1.6)*.75
            g = 0.; am = 1.
            for k, es in enumerate((2.3, 4.7, 9.5)): g += am*min(1, abs(noise.noise((q+wq)*es+Vector((k*7, 3, k))))*3.4); am *= .48     # 0 = fundo da ruga
            H[i, j] = 1-g/1.71
    H = np.clip(H, 0, 1)**1.5
    T, Pp = np.meshgrid(th, P); s = np.sin(Pp); c = np.cos(Pp); perfil = s**.92*(1+.10*c); rr = 1-.27*H*s**.5
    V[..., 0] = (.200)*perfil*rr*np.cos(T); V[..., 1] = .150*perfil*rr*np.sin(T); V[..., 2] = .300*np.sign(c)*np.abs(c)**1.12*(1-.05*H)
    o = _malha('caroco', V.reshape(-1, 3), _grade(n, w, True), dict(fundo=H)); m, p = mat('caroco-v2', Roughness=.42, Specular_IOR_Level=.45, Coat_Weight=.20, Coat_Roughness=.25, Subsurface_Weight=.12, Subsurface_Scale=.02); T = m.node_tree; h = _atr(T, 'fundo'); tc = T.nodes.new('ShaderNodeTexCoord').outputs['Object']; r = _ruido(T, tc, 28, 5, .65)
    c = _mistura(T, _faixa(T, h, .70, .12), (.085, .006, .010, 1), (.40, .034, .032, 1)); c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, r, .52, .72), .45), c, (.62, .20, .12, 1)); T.links.new(c, p.inputs['Base Color'])
    bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .006; T.links.new(r, bp.inputs['Height']); T.links.new(bp.outputs[0], p.inputs['Normal']); o.data.materials.append(m); return o
def metade(semente=2.):
    """metade: casca de tras + polpa umida com fibras, cavidade e caroco"""
    s = semente; e = _liga(bpy.data.objects.new('metade', None)); casca, pen = _casca(s, math.pi/2, 3*math.pi/2, 320, 330, 50000)
    f = np.linspace(.0004, math.pi-.0004, 330); d = forma(np.full(330, math.pi/2), f, s)[0]; g = forma(np.full(330, 3*math.pi/2), f, s)[0]; borda = np.concatenate([d, g[::-1]]); w = len(borda); C = np.array([0, 0, -.02])
    n = 150; u = np.linspace(0, 1, n)**.8; V = np.zeros((n, w, 3)); D = np.zeros((n, w)); A = np.zeros((n, w)); ang = np.arctan2(borda[:, 0]-C[0], borda[:, 2]-C[2])
    for i, k in enumerate(u): V[i] = C+(borda-C)*k
    dp = np.sqrt((V[..., 0]/.200)**2+((V[..., 2]-C[2])/.285)**2)-1; D = dp; A[:] = np.cos(ang); beira = np.clip((u-.955)/.045, 0, 1)[:, None]
    y = .020*beira**2.2-.020-.022*np.sin(u*math.pi)[:, None]+.055*np.exp(-np.clip(dp, 0, 9)/.10); 
    for i in range(0, n):
        for j in range(w): x, _, z = V[i, j]; y[i, j] += (.0030*noise.noise((x*2.2, z*2.2, 1.))+.0005*noise.noise((x*40, z*40, 4.)))*(1-beira[i, 0])
    V[..., 1] = y; pol = _malha('polpa', V.reshape(-1, 3), _grade(n, w, True), dict(dcar=dp, beira=np.broadcast_to(u[:, None], dp.shape), sa=np.broadcast_to(np.sin(ang), dp.shape), ca=np.broadcast_to(np.cos(ang), dp.shape)))
    m, p = mat('polpa-v2', Roughness=.36, Subsurface_Weight=.6, Subsurface_Scale=.07, Specular_IOR_Level=.4, Coat_Weight=.22, Coat_Roughness=.16); p.inputs['Subsurface Radius'].default_value = (1, .62, .42); T = m.node_tree; tc = T.nodes.new('ShaderNodeTexCoord').outputs['Object']; dc = _atr(T, 'dcar'); be = _atr(T, 'beira')
    cb = T.nodes.new('ShaderNodeCombineXYZ'); T.links.new(_atr(T, 'sa'), cb.inputs[0]); T.links.new(_atr(T, 'ca'), cb.inputs[1]); T.links.new(_conta(T, 'MULTIPLY', be, .30), cb.inputs[2]); fib = _ruido(T, cb.outputs[0], 17, 5, .62); fib2 = _ruido(T, cb.outputs[0], 46, 3, .6); nuv = _ruido(T, tc, 3.2, 4)
    c = _mistura(T, _faixa(T, nuv, .35, .72), (1., .81, .60, 1), (1., .72, .56, 1)); c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, fib2, .5, .75), .35), c, (1., .90, .75, 1))
    alc = _conta(T, 'MULTIPLY_ADD', fib, -1.15, _conta(T, 'ADD', dc, .42)); c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, alc, .42, -.02), .85), c, (.80, .20, .15, 1)); c = _mistura(T, _faixa(T, dc, .10, -.02), c, (.42, .025, .03, 1))
    c = _mistura(T, _conta(T, 'MULTIPLY', _faixa(T, be, .965, .995), .75), c, (.84, .33, .27, 1)); T.links.new(c, p.inputs['Base Color'])
    bp = T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .22; bp.inputs['Distance'].default_value = .007; T.links.new(_conta(T, 'MULTIPLY_ADD', fib2, .6, fib), bp.inputs['Height']); T.links.new(bp.outputs[0], p.inputs['Normal']); pol.data.materials.append(m)
    k = _caroco(); k.location = (0, .012, -.02); k.rotation_euler = (0, .05, .4); fu = float(forma(math.pi, .0004, s)[0][2]); cb = _cabo((0, .02, .22), (.015, .02, fu+.05), .020); obs = [casca, pen, pol, k, cb]
    for o in obs: o.parent = e
    return e, obs
