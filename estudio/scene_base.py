import bpy, numpy as np, math, sys, os, time
from mathutils import Matrix, Vector, Quaternion
from skimage.measure import marching_cubes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timing
rng = np.random.default_rng(7)
A = np.array

# ---------------------------------------------------------------- helpers
def smooth(t, a, b):
    x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def pop(t, a, d=.35):
    x = min(1, max(0, (t - a) / d))
    if x <= 0: return 0.
    c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def srgb(h):
    h = h.lstrip('#'); c = A([int(h[i:i+2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def keyed(t, ks):
    if t <= ks[0][0]: return A(ks[0][1], float)
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if t <= b: return A(va, float) + (A(vb, float) - A(va, float)) * smooth(t, a, b)
    return A(ks[-1][1], float)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; COL = S.collection

def mat(name, col, rough=.5, metal=0., emit=0., sss=0., coat=0., attr=None, spec=.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    c = (*(srgb(col) if isinstance(col, str) else col), 1)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.12, .05, .03); b.inputs['Subsurface Scale'].default_value = .5
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08
    if attr:
        n = m.node_tree.nodes.new('ShaderNodeAttribute'); n.attribute_name = attr
        m.node_tree.links.new(n.outputs['Color'], b.inputs['Base Color'])
    m['b'] = b.name; return m
def setcol(m, c, emit=None):
    b = m.node_tree.nodes[m['b']]; c = (*c, 1)
    b.inputs['Base Color'].default_value = c
    if emit is not None: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit

def mesh(name, v, f, m, parent=None, flat=False):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v], [], [tuple(int(i) for i in x) for x in f]); me.update()
    if not flat: me.shade_smooth()
    if m: me.materials.append(m)
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, parent=None):
    o = bpy.data.objects.new(name, None); COL.objects.link(o)
    if parent: o.parent = parent
    return o
def vis(o, on):
    on = bool(on)
    for x in [o] + list(o.children_recursive): x.hide_render = not on

def sphere(name, r, m, parent=None, loc=(0, 0, 0), seg=32, ring=16, scale=(1, 1, 1)):
    th = np.linspace(0, math.pi, ring + 1); ph = np.arange(seg) * 2 * math.pi / seg
    v = [(r*scale[0]*math.sin(a)*math.cos(p), r*scale[1]*math.sin(a)*math.sin(p), r*scale[2]*math.cos(a)) for a in th for p in ph]
    f = [(i*seg+j, (i+1)*seg+j, (i+1)*seg+(j+1) % seg, i*seg+(j+1) % seg) for i in range(ring) for j in range(seg)]
    o = mesh(name, v, f, m, parent); o.location = loc; return o
def lathe(name, prof, m, parent=None, loc=(0, 0, 0), seg=48):
    ph = np.arange(seg) * 2 * math.pi / seg; n = len(prof)
    v = [(r*math.cos(p), r*math.sin(p), z) for r, z in prof for p in ph]
    f = [(i*seg+j, i*seg+(j+1) % seg, (i+1)*seg+(j+1) % seg, (i+1)*seg+j) for i in range(n-1) for j in range(seg)]
    o = mesh(name, v, f, m, parent); o.location = loc; return o
def box(name, c, h, m, parent=None, bevel=.03):
    x, y, z = h
    v = [(sx*x, sy*y, sz*z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    f = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o = mesh(name, v, f, m, parent, True); o.location = c
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3
    return o
def tube(name, pts, r, m, parent=None, closed=False):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = closed; s.use_smooth = True
    r = np.broadcast_to(r, len(pts))
    for p, q, k in zip(s.points, pts, r): p.co = (*q, 1); p.radius = k
    c.materials.append(m); o = bpy.data.objects.new(name, c); COL.objects.link(o)
    if parent: o.parent = parent
    return o
FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def text(name, s, size, m, parent, loc, rot=(math.pi/2, 0, 0), ext=.008):
    c = bpy.data.curves.new(name, 'FONT'); c.body = s; c.size = size; c.font = FONT; c.extrude = ext
    c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.space_line = .85; c.materials.append(m)
    o = bpy.data.objects.new(name, c); COL.objects.link(o); o.parent = parent; o.location = loc; o.rotation_euler = rot; return o
def hairs(name, P, rad, m, parent):
    """P: (n,k,3)"""
    n, k, _ = P.shape
    h = bpy.data.hair_curves.new(name); h.add_curves([k] * n)
    h.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel())
    a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT')
    r = np.broadcast_to(np.linspace(1, .45, k) * rad, (n, k))
    a.data.foreach_set('value', r.astype(np.float32).ravel()); h.materials.append(m)
    o = bpy.data.objects.new(name, h); COL.objects.link(o); o.parent = parent; return o

# ---------------------------------------------------------------- SDF
def ell(p, c, r):
    q = (p - A(c)) / A(r); k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / A(r), axis=-1) + 1e-9
    return k0 * (k0 - 1) / k1
def cap(p, a, b, r, r2=None):
    a, b = A(a, float), A(b, float); r2 = r if r2 is None else r2
    ba = b - a; h = np.clip(((p - a) @ ba) / (ba @ ba), 0, 1)
    return np.linalg.norm(p - a - h[..., None] * ba, axis=-1) - (r + (r2 - r) * h)
def su(a, b, k): h = np.clip(.5 + .5*(b-a)/k, 0, 1); return b*(1-h)+a*h - k*h*(1-h)
def ss(a, b, k): return -su(-a, b, k)
def iso(name, fn, lo, hi, step, m, parent, level=0.):
    ax = [np.arange(l, h + step, step) for l, h in zip(lo, hi)]
    g = np.stack(np.meshgrid(*ax, indexing='ij'), -1); d = fn(g)
    v, f, _, _ = marching_cubes(d, level, spacing=(step,) * 3); v = v + A(lo)
    return mesh(name, v, f[:, ::-1], m, parent), v, f

def head(p):
    q = p.copy(); q[..., 0] = np.abs(q[..., 0])
    d = ell(q, (0, .06, .27), (.79, .88, .84))
    d = su(d, ell(q, (0, -.12, -.38), (.575, .66, .62)), .28)
    d = su(d, ell(q, (.34, -.46, -.20), (.25, .27, .24)), .16)
    d = su(d, ell(q, (0, -.60, -.78), (.23, .17, .15)), .16)
    d = su(d, cap(q, (.12, -.76, .36), (.44, -.62, .37), .07), .13)
    d = ss(d, ell(q, (.30, -.92, .11), (.20, .20, .17)), .10)
    n = cap(q, (0, -.72, .22), (0, -.92, -.07), .055, .10)
    n = su(n, ell(q, (0, -.95, -.10), (.125, .115, .10)), .05)
    n = su(n, ell(q, (.115, -.86, -.13), (.08, .09, .068)), .05)
    d = su(d, n, .09)
    e = ell(q, (.83, .08, .02), (.085, .19, .25)); e = ss(e, ell(q, (.91, .03, .04), (.06, .11, .16)), .04)
    d = su(d, e, .05)
    d = su(d, cap(q, (0, .16, -.6), (0, .22, -1.7), .33, .36), .14)
    return d
def grad(fn, p, e=1e-3):
    g = np.stack([fn(p + e*A(u)) - fn(p - e*A(u)) for u in ((1,0,0),(0,1,0),(0,0,1))], -1)
    return g / (np.linalg.norm(g, axis=-1, keepdims=True) + 1e-9)
def front(x, z):
    x, z = np.broadcast_arrays(A(x, float), A(z, float)); y = np.full(x.shape, -1.6)
    for _ in range(60): y = y + .8 * head(np.stack([x, y, z], -1))
    return y

# ---------------------------------------------------------------- materials
M = dict(
    skin=mat('skin', '#B87E50', .48), white=mat('eye', '#FFFFFF', .12, attr='Col', coat=1), dark=mat('dark', '#120A08', .5),
    brow=mat('brow', '#1A100B', .6), beard=mat('beard', '#1C110C', .6), hair=mat('hair', (.8, .5, .1), .42),
    lip=mat('lip', '#A35E50', .35), teeth=mat('teeth', '#FFFDF6', .2, emit=.12), tongue=mat('tongue', '#C4555A', .4),
    tee=mat('tee', '#17181C', .8), polo=mat('polo', '#1F2126', .75), logo=mat('logo', '#F2F2EE', .5, emit=.25), green=mat('green', '#1F6B38', .6), xred=mat('xred', '#D01424', .3, emit=.12, coat=1), lampa=mat('lampa', '#FFC860', emit=7.), giz=mat('giz', '#C8102E', .4, emit=.1), apron=mat('apron', '#23262C', .6), gold=mat('gold', '#E2A93B', .25, 1.), glint=mat('glint', '#FFFFFF', emit=3.),
    strand=mat('strand', (0, 0, 0), .35, coat=.5), inner=mat('inner', '#F0D9C2', .6), rim=mat('rim', '#D9A98B', .55),
    pd=mat('pd', '#24110B', .22, coat=1), py=mat('py', '#FFB400', .22, emit=.25, coat=1), pw=mat('pw', '#7B2FF7', .22, emit=.35, coat=1),
    bl=mat('bl', '#8FE3FF', .15, emit=.7, coat=1),
    wall=mat('wall', '#17464B', .8), wall2=mat('wall2', '#0F3337', .7), wood=mat('wood', '#7A4A28', .5), mirror=mat('mirror', '#9FC6C8', .12, .9),
    led=mat('led', '#FFDCA8', emit=5.), red=mat('red', '#C9252D', .35, emit=.25), blue=mat('blue', '#1E50C8', .35, emit=.25), pole=mat('pole', '#F7F7F7', .35, emit=.25),
    b1=mat('b1', '#E8A33A', .2, coat=1), b2=mat('b2', '#D9DDD8', .2, coat=1), b3=mat('b3', '#2E8C84', .2, coat=1),
    purple=mat('purple', '#6A28D9', .22, coat=1), purpled=mat('purpled', '#3A1480', .3), label=mat('label', '#FFFFFF', .5, emit=.25),
    drop=mat('drop', '#35B4F5', .08, emit=.25, coat=1), sun=mat('sun', '#FFB81C', .5, emit=1.3), tile=mat('tile', '#F4F7F7', .4), steel=mat('steel', '#D5DADD', .18, .95, emit=0), gelo=mat('gelo', '#BFEAFF', .15, emit=.55, coat=1), tela=mat('tela', '#FFFFFF', .3, emit=.4), ok=mat('ok', '#16A34A', .3, emit=.25), snow=mat('snow', '#FFFFFF', .5, emit=.8),
    water=mat('water', '#18B8D8', .06, emit=.35, coat=1), cream=mat('cream', '#F6B7C9', .3, coat=1), black=mat('black', '#0B0B0D', .3), cal=mat('cal', '#FFFFFF', .5, emit=.15), grey=mat('grey', '#CBD3D6', .6),
)

# ---------------------------------------------------------------- character
ROOT = empty('root'); HEAD = empty('head', ROOT)
iso('headm', head, (-1.05, -1.2, -1.75), (1.05, 1.15, 1.25), .028, M['skin'], HEAD)

def eyeball(x):
    e = empty('eye', HEAD); e.location = (x, -.60, .11)
    o = sphere('ball', .235, M['white'], e, seg=96, ring=64)
    v = A([w.co[:] for w in o.data.vertices]); ang = np.degrees(np.arccos(np.clip(-v[:, 1] / .235, -1, 1)))
    a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    c = np.ones((len(v), 4)); c[:, :3] = srgb('#F6F2EC')
    iris = srgb('#5B3216'); c[ang < 27, :3] = iris * .35; c[ang < 24, :3] = iris * 1.4; c[ang < 13.5, :3] = .003
    a.data.foreach_set('color', c.astype(np.float32).ravel())
    sphere('gl', .026, M['glint'], e, (.06, -.222, .075), 12, 8)
    n = 32; ph = np.linspace(0, 2*math.pi, 49)[:-1]; th = np.linspace(0, math.pi/2, 13); r = .252
    vv = [(r*math.sin(a_)*math.cos(p), r*math.sin(a_)*math.sin(p), r*math.cos(a_)) for a_ in th for p in ph]
    ff = [(i*48+j, (i+1)*48+j, (i+1)*48+(j+1) % 48, i*48+(j+1) % 48) for i in range(12) for j in range(48)]
    up = mesh('lidU', vv, ff, M['skin'], HEAD); up.location = e.location
    lash = tube('lash', [(r*math.cos(p), r*math.sin(p), 0) for p in np.linspace(math.pi*1.04, math.pi*1.96, 30)], .013, M['dark'], up)
    lo = mesh('lidL', [(a_, b_, -c_) for a_, b_, c_ in vv], [f[::-1] for f in ff], M['skin'], HEAD); lo.location = e.location
    lo.rotation_euler = (math.radians(38), 0, 0)
    return e, up, lo
def irisnodes(m):
    nt = m.node_tree; b = nt.nodes[m['b']]
    for l in list(b.inputs['Base Color'].links): nt.links.remove(l)
    tc = nt.nodes.new('ShaderNodeTexCoord'); nm = nt.nodes.new('ShaderNodeVectorMath'); nm.operation = 'NORMALIZE'
    sp = nt.nodes.new('ShaderNodeSeparateXYZ'); ac = nt.nodes.new('ShaderNodeMath'); ac.operation = 'ARCCOSINE'; mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = -1
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    nt.links.new(tc.outputs['Object'], nm.inputs[0]); nt.links.new(nm.outputs[0], sp.inputs[0]); nt.links.new(sp.outputs['Y'], mu.inputs[0]); nt.links.new(mu.outputs[0], ac.inputs[0]); nt.links.new(ac.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    ir = srgb('#6B3C1A'); st = [(.225, (.003,)*3), (.25, ir*.7), (.36, ir*1.7), (.43, ir*.5), (.465, ir*.25), (.49, srgb('#F6F2EC'))]
    e[0].position, e[1].position = st[0][0], st[-1][0]; e[0].color = (*st[0][1], 1); e[1].color = (*st[-1][1], 1)
    for p_, c_ in st[1:-1]: q = e.new(p_); q.color = (*c_, 1)
irisnodes(M['white'])
EYES = [eyeball(-.30), eyeball(.30)]

# sobrancelhas
BROWS = []
for sgn in (-1, 1):
    n = 420; u = rng.random(n); w = rng.normal(0, 1, n).clip(-1.6, 1.6)
    x = .13 + .40*u; z = .435 + .075*np.sin(u*2.6) - .055*u + w*.028*(1 - .55*u)
    y = front(x, z); p0 = np.stack([x, y, z], -1); nn = grad(head, p0)
    d = np.stack([np.ones(n), 0*u, .45 - 1.1*u], -1) + nn*.35; d /= np.linalg.norm(d, axis=-1, keepdims=True)
    P = np.stack([p0 + d*.09*s + nn*(.012*math.sin(s*3)) for s in (0, .5, 1)], 1); P[..., 0] *= sgn
    if sgn < 0: P = P[~((u > .68) & (u < .80))]
    BROWS.append(hairs('brow', P, .0075, M['brow'], HEAD))

def on_head(n):
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); o = A((0, .05, .1)); s = np.full(n, 1.7)
    for _ in range(50): s = s - .8*head(o + d*s[:, None])
    p = o + d*s[:, None]; return p, grad(head, p)
# barba
p, nn = on_head(60000); x, y, z = p.T; ax = np.abs(x)
MZ = -.40
chin = (ax < .26 - .1*np.abs(z + .86)/.1*.3) & (z < -.74) & (z > -.97) & (y < -.3) & (rng.random(len(z)) < .33)
must = (ax < .34) & (np.abs(z - (-.262 - .16*ax)) < .024) & (y < -.5) & (rng.random(len(z)) < 0)
k = chin | must
p, nn = p[k][:9000], nn[k][:9000]; n = len(p)
d = nn*.7 + A((0, -.1, -.8)) + rng.normal(0, .25, (n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
hairs('beard', np.stack([p + d*.04*s for s in (0, .5, 1)], 1), .0055, M['beard'], HEAD)
# cabelo nevou com degradê
p, nn = on_head(150000); x, y, z = p.T; ax = np.abs(x)
f = np.clip((-y)/.75, 0, 1); line = np.where(ax < .60 + .02*np.sin(y*9), .665 - .05*(ax/.6)**2, .16); line = np.where(y > -.38, .10 - .30*np.clip((y + .2)/.7, 0, 1), line)
line = np.where((y > -.38) & (y < -.10), .02, line)
ear = (ax > .72) & (np.abs(y - .08) < .24) & (z < .30)
h = z - line; k = (h > 0) & ~ear; p, nn, h, z = p[k], nn[k], h[k], z[k]
fade = np.clip((z - .10)/.62, 0, 1); keep = rng.random(len(p)) < .06 + np.clip(fade*2.6, 0, 1); p, nn, h, z, fade = p[keep], nn[keep], h[keep], z[keep], fade[keep]
p, nn, h, fade = p[:46000], nn[:46000], h[:46000], fade[:46000]; n = len(p)
L = (.010 + .150*fade**1.7) * np.clip(.35 + h/.12, 0, 1) * rng.uniform(.8, 1.1, n)
cl = np.sin(p[:, 0]*13 + 2*np.sin(p[:, 1]*9))[:, None]*A((.2, .1, 0)) + np.sin(p[:, 1]*14 + 2*np.sin(p[:, 0]*8))[:, None]*A((0, .2, .05))
dr = nn*1. + A((0, .22, .60)) + rng.normal(0, .16, (n, 3)); dr /= np.linalg.norm(dr, axis=1, keepdims=True)
P = np.stack([p - nn*.01 + dr*(L*s)[:, None] + cl*(L*s*s*.9)[:, None] for s in np.linspace(0, 1, 5)], 1)
hairs('hair', P, .0085, M['hair'], HEAD)

# boca: reconstruída a cada quadro
NU, NV = 41, 9
def mesh_grid(name, m, nu, nv, closed=False):
    f = [(i*nv+j, i*nv+j+1, ((i+1) % nu)*nv+j+1, ((i+1) % nu)*nv+j) for i in range(nu if closed else nu-1) for j in range(nv-1)]
    return mesh(name, np.zeros((nu*nv, 3)), f, m, HEAD)
def upd(o, v): o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); o.data.update()
mCav, mTeeU, mTon = mesh_grid('cav', M['dark'], NU, NV), mesh_grid('teeU', M['teeth'], NU, NV), mesh_grid('ton', M['tongue'], NU, NV)
RT = 10
mLU = mesh('lipU', np.zeros((NU*RT, 3)), [(i*RT+j, i*RT+(j+1) % RT, (i+1)*RT+(j+1) % RT, (i+1)*RT+j) for i in range(NU-1) for j in range(RT)], M['lip'], HEAD)
mLL = mesh('lipL', np.zeros((NU*RT, 3)), [(i*RT+j, i*RT+(j+1) % RT, (i+1)*RT+(j+1) % RT, (i+1)*RT+j) for i in range(NU-1) for j in range(RT)], M['lip'], HEAD)
def mouth(o, w, smile):
    hw = .235 + .045*w + .035*smile*(1 if w > -.3 else .3); u = np.linspace(-1, 1, NU); x = u*hw
    corner = smile*.075*np.abs(u)**2
    arch = np.sqrt(np.clip(1 - np.abs(u)**2.4, 0, 1))
    top = MZ + corner + .045*o*arch; bot = MZ + corner - (.215*o + .006)*arch
    def patch(ob, a, b, off):
        s = np.linspace(0, 1, NV)[None]; z = a[:, None]*(1-s) + b[:, None]*s; X = np.repeat(x[:, None], NV, 1)
        upd(ob, np.stack([X, front(X, z) - off, z], -1).reshape(-1, 3))
    patch(mCav, top, bot, .006)
    hgt = top - bot; patch(mTeeU, top, top - np.minimum(hgt*.42, .07), .012)
    t0 = bot + np.minimum(hgt*.38, .075)*np.clip(1.15 - (u*1.35)**2, 0, 1); patch(mTon, t0, bot, .010)
    a = np.arange(RT)*2*math.pi/RT
    for ob, c, r, sg in ((mLU, top, .030, 1), (mLL, bot, .038, -1)):
        R = (r*np.sqrt(np.clip(1 - np.abs(u)**3, 0, 1)) + .007)[:, None]; c = c + sg*R[:, 0]*.55
        X = np.repeat(x[:, None], RT, 1); Z = c[:, None] + np.sin(a)[None]*R; Y = front(x, c)[:, None] - .008 + np.cos(a)[None]*R*.75
        upd(ob, np.stack([X, Y, Z], -1).reshape(-1, 3))

# corpo
def torso(p):
    q = p.copy(); q[..., 0] = np.abs(q[..., 0])
    d = ell(q, (0, .25, -2.75), (1.12, .62, 1.35)); d = su(d, cap(q, (0, .22, -1.72), (.98, .25, -1.88), .30, .33), .3)
    return d
def shirt(p): return ss(torso(p), ell(p, (0, .10, -1.30), (.50, .56, .34)), .04)
iso('tee', shirt, (-1.6, -.8, -4.1), (1.6, 1.2, -1.2), .045, M['tee'], ROOT)
def tfront(x, z, off):
    x, z = np.broadcast_arrays(x, z); y = np.full(x.shape, -1.6)
    for _ in range(80): y = y + .7*(torso(np.stack([x, y, z], -1)) - off)
    return y
def grid(name, V, m, th=.03):
    a, b, _ = V.shape
    o = mesh(name, V.reshape(-1, 3), [(i*b+j, i*b+j+1, (i+1)*b+j+1, (i+1)*b+j) for i in range(a-1) for j in range(b-1)], m, ROOT)
    q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = th; q.offset = 0; return o
zz = np.linspace(-1.62, -2.50, 40)[:, None]; X = np.linspace(-.095, .095, 9)[None] + 0*zz
grid('placket', np.stack([X, tfront(X, zz + 0*X, .03), zz + 0*X], -1), M['polo'], .03)
for z0 in (-1.95, -2.28):
    y0 = float(tfront(A([0.]), A([z0]), .055)[0]); o = sphere('btn', .035, M['black'], ROOT, (0, y0, z0), 24, 12, (1, .4, 1))
# gola: em pé + dobrada
f0 = .16; ph = np.linspace(f0, 2*math.pi - f0, 90); q = (1 - np.cos(ph))/2     # 0 frente, 1 nuca
def ringp(rx, ry, z): return np.stack([rx*np.sin(ph), .20 - ry*np.cos(ph), z], -1)
top_ = ringp(.44, .47, -1.50 + .20*q); bas = ringp(.42, .45, -1.74 + .16*q)
fr = np.exp(-((np.minimum(ph, 2*math.pi - ph) - .16)/.42)**2)
low = ringp(.66 - .10*fr, .62 + .12*fr, -1.72 + .10*q - .25*fr)
S1 = np.linspace(0, 1, 7)[None, :, None]; grid('gola1', bas[:, None]*(1-S1) + top_[:, None]*S1, M['tee'])
S2 = np.linspace(0, 1, 14)[None, :, None]; V = top_[:, None]*(1-S2) + low[:, None]*S2; V[..., 2] += .05*np.sin(S2[..., 0]*math.pi)
for _ in range(12):
    d = torso(V); n_ = grad(torso, V); V += n_*np.clip(.055 - d, 0, .1)[..., None]
grid('gola2', V, M['polo'], .035)
# logos da camisa (geometria pronta)
_lg=np.load('logos.npz'); LG=(_lg['v1'],_lg['f1']); MG=(_lg['v2'],_lg['f2'])
def onshirt(L, x, z, h):
    v, f = L; X, Z = x + v[:, 0]*h, z + v[:, 2]*h; Y = tfront(X, Z, .008) - v[:, 1]*.02
    mesh('lg', np.stack([X, Y, Z], -1), f, M['logo'], ROOT, True)
onshirt(LG, .56, -2.10, .27); onshirt(MG, -.56, -2.08, .30)
def limb(name, ra, rb, L, m):
    return iso(name, lambda p: cap(p, (0, 0, 0), (0, 0, L), ra, rb), (-ra-.05,)*3, (ra+.05, ra+.05, L+rb+.06), .04, m, ROOT)[0]
def handsdf(pose):
    def fn(p):
        d = cap(p, (-.09, 0, .12), (-.07, 0, .32), .085); d = su(d, cap(p, (.09, 0, .12), (.08, 0, .32), .085), .08)
        d = su(d, cap(p, (0, 0, -.12), (0, 0, .1), .10), .08)
        for i, xx in enumerate((-.125, -.04, .045, .125)):
            ln = (.24, .30, .28, .20)[i]; b = (xx, 0, .36); sp = xx*.45
            if pose == 'open' or (pose == 'point' and i == 0) :
                l = ln*(1.15 if pose == 'point' else 1); m1 = (xx+sp*.5, -.02, .36+l*.55); e = (xx+sp, -.05, .36+l)
                c = np.minimum(cap(p, b, m1, .052, .05), cap(p, m1, e, .05, .043))
            else:
                m1 = (xx, -.13, .43); e = (xx, -.15, .27); c = np.minimum(cap(p, b, m1, .056), cap(p, m1, e, .054, .048))
            d = su(d, c, .035)
        if pose == 'open': c = np.minimum(cap(p, (-.10, -.02, .10), (-.23, -.06, .24), .06, .053), cap(p, (-.23, -.06, .24), (-.27, -.08, .38), .053, .045))
        else: c = np.minimum(cap(p, (-.10, -.03, .10), (-.17, -.12, .25), .06, .053), cap(p, (-.17, -.12, .25), (-.03, -.19, .33), .053, .045))
        return su(d, c, .05)
    return fn
def mkhand(pose, mirror):
    fn = handsdf(pose); g = (lambda p: fn(p*A((-1, 1, 1)))) if mirror else fn
    return iso('hand'+pose, g, (-.45, -.35, -.28), (.45, .2, .85), .018, M['skin'], ROOT)[0]
LU, LF = .95, .92
class Arm:
    def __init__(s, sg):
        s.sg = sg; s.sh = Vector((sg*1.12, .22, -1.95))
        s.u = limb('up', .27, .245, LU*.75, M['tee']); s.u2 = limb('up2', .17, .165, LU, M['skin']); s.f = limb('fo', .175, .115, LF, M['skin'])
        s.h = {k: mkhand(k, sg < 0) for k in ('open', 'point')}
    def pose(s, wrist, hdir, kind, roll=0.):
        w = Vector(wrist); d = w - s.sh; L = min(d.length, LU+LF-.02); d.normalize(); w = s.sh + d*L
        a = (LU**2 - LF**2 + L**2)/(2*L); hh = math.sqrt(max(LU**2 - a*a, 0))
        pole = Vector((s.sg*.9, .35, -1)); pole = (pole - d*pole.dot(d)).normalized(); e = s.sh + d*a + pole*hh
        z = Vector((0, 0, 1))
        for o, p, q in ((s.u, s.sh, e), (s.u2, s.sh, e), (s.f, e, w)):
            o.matrix_world = Matrix.Translation(p) @ z.rotation_difference((q-p).normalized()).to_matrix().to_4x4()
        zz = Vector(hdir).normalized(); yy = Vector((math.sin(roll), 1, 0)); yy = (yy - zz*yy.dot(zz)).normalized(); xx = yy.cross(zz)
        R = Matrix((xx, yy, zz)).transposed().to_4x4()
        for k, o in s.h.items(): o.hide_render = k != kind; o.matrix_world = Matrix.Translation(w) @ R
ARM_L, ARM_R = Arm(-1), Arm(1)      # esquerda/direita da TELA

base = {k: sphere(k, 1, M[k], None, seg=28, ring=16) for k in ('snow',)}
for o in base.values(): o.hide_render = True
def inst(k, parent):
    o = bpy.data.objects.new(k, base[k].data); COL.objects.link(o); o.parent = parent; return o
SNOW = [(inst('snow', None), rng.random(3), rng.uniform(.018, .045)) for _ in range(110)]

# ---------------------------------------------------------------- objetos
def logo3d(name, L, h, d, m, parent, loc):
    v, f = L; o = mesh(name, np.stack([v[:, 0]*h, -v[:, 1]*d, v[:, 2]*h], -1), f, m, parent, True); o.location = loc; return o
CAL = empty('cal'); box('cb', (0, .05, 0), (.86, .07, .80), M['cal'], CAL, .06); box('ch', (0, .0, .60), (.86, .09, .24), M['giz'], CAL, .05)
text('ct', 'DEZEMBRO', .24, M['label'], CAL, (0, -.10, .59)); text('cn', '24', .98, M['giz'], CAL, (0, -.045, -.20), ext=.03)
for sx in (-1, 1): tube('an', [(sx*.45, .05 + .09*math.cos(a), .84 + .11*math.sin(a)) for a in np.linspace(0, 2*math.pi, 24)[:-1]], .028, M['gold'], CAL, True)
PLACA = empty('placa'); box('pb', (0, .10, 0), (1.42, .07, .60), M['black'], PLACA, .08)
tube('pl', [(x, .02, z) for x, z in ((-1.36, -.54), (1.36, -.54), (1.36, .54), (-1.36, .54))], .028, M['led'], PLACA, True)
logo3d('l1', LG, .80, .10, M['logo'], PLACA, (.40, -.03, 0)); logo3d('l2', MG, .74, .10, M['gold'], PLACA, (-.86, -.03, 0))
# tesoura
TES = empty('tes'); TA, TB = empty('ta', TES), empty('tb', TES)
for e, sg in ((TA, 1), (TB, -1)):
    v = [(-.045, 0, -.10), (.045, 0, -.10), (.055*1, 0, .15), (sg*-.01, 0, .92)]; v = [(x, y + sg*.015 + dy, z) for dy in (-.014, .014) for x, y, z in v]
    mesh('lam', v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['steel'], e, True)
    tube('cabo', [(0, 0, -.08), (sg*.06, 0, -.25), (sg*.13, 0, -.38)], .035, M['gold'], e)
    tube('anel', [(sg*.17 + .13*math.cos(a), 0, -.53 + .17*math.sin(a)) for a in np.linspace(0, 2*math.pi, 40)[:-1]], .036, M['gold'], e, True)
sphere('paraf', .05, M['gold'], TES, (0, -.03, 0), 20, 10)
# maquininha
MAQ = empty('maq'); box('mc', (0, 0, -.12), (.19, .13, .50), M['black'], MAQ, .10); box('mg', (0, -.12, -.05), (.05, .03, .16), M['gold'], MAQ, .02)
box('mt', (0, -.01, .43), (.21, .09, .08), M['gold'], MAQ, .03)
for i in range(11): box('dt', (-.19 + .038*i, -.03, .55), (.012, .03, .055), M['steel'], MAQ, 0)
# floco
FLO = empty('flo')
for i in range(6):
    a = i*math.pi/3; e = empty('fe', FLO); e.rotation_euler = (0, a, 0); tube('fh', [(0, 0, 0), (0, 0, .52)], .036, M['gelo'], e)
    for z, l in ((.24, .16), (.38, .11)):
        for sg in (-1, 1): tube('fr', [(0, 0, z), (sg*l*.8, 0, z + l*.7)], .027, M['gelo'], e)
# relógio
REL = empty('rel'); o = lathe('rf', [(0, 0), (.72, 0), (.72, .12), (0, .12)], M['cal'], REL, seg=72); o.rotation_euler = (math.pi/2, 0, 0); o.location = (0, .12, 0)
tube('ra', [(.74*math.cos(a), .02, .74*math.sin(a)) for a in np.linspace(0, 2*math.pi, 73)[:-1]], .075, M['giz'], REL, True)
for i in range(12):
    a = i*math.pi/6; e = empty('rt', REL); e.rotation_euler = (0, a, 0); box('rm', (0, -.015, .58), (.022, .015, .055 if i % 3 else .085), M['black'], e, 0)
PM, PHH = empty('pm', REL), empty('ph', REL); box('p1', (0, -.04, .22), (.024, .014, .28), M['black'], PM, .01); box('p2', (0, -.065, .15), (.033, .014, .19), M['giz'], PHH, .01); sphere('pc', .055, M['gold'], REL, (0, -.07, 0), 20, 10)
# celular com agenda
CEL = empty('cel'); box('c1', (0, 0, 0), (.40, .05, .78), M['black'], CEL, .07); box('c2', (0, -.05, 0), (.36, .008, .72), M['tela'], CEL, .02)
box('c3', (0, -.065, .53), (.36, .01, .15), M['giz'], CEL, .02); text('c4', 'AGENDA', .15, M['label'], CEL, (0, -.082, .53))
text('c5', '24/12', .235, M['giz'], CEL, (0, -.066, .17))
BOT = empty('bot', CEL); BOT.location = (0, -.07, -.36); box('c6', (0, 0, 0), (.30, .025, .135), M['ok'], BOT, .05); text('c7', 'AGENDAR', .112, M['label'], BOT, (0, -.035, 0))
OKK = empty('ok'); o = lathe('o1', [(0, 0), (.30, 0), (.30, .08), (0, .08)], M['ok'], OKK, seg=48); o.rotation_euler = (math.pi/2, 0, 0); tube('o2', [(-.14, -.10, .0), (-.04, -.10, -.11), (.15, -.10, .12)], .036, M['label'], OKK)
# presente
PRE = empty('pre'); box('g1', (0, 0, 0), (.34, .30, .28), M['giz'], PRE, .03); box('g2', (0, 0, .27), (.37, .33, .07), M['giz'], PRE, .03)
box('g3', (0, 0, .03), (.06, .315, .30), M['gold'], PRE, .01); box('g3b', (0, 0, .27), (.065, .345, .075), M['gold'], PRE, .01)
for sg in (-1, 1): tube('g4', [(sg*(.15 - .15*math.cos(a)), 0, .40 + .10*math.sin(a) + .10*(.5 - .5*math.cos(a))) for a in np.linspace(0, math.pi*2, 26)], .035, M['gold'], PRE)

# ---------------------------------------------------------------- luz e câmera
def area(loc, tgt, size, e, col):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = e; l.color = col
    o = bpy.data.objects.new('a', l); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
area((-3.6, -5, 3.6), (0, 0, .4), 2.6, 420, (1, .93, .84)); area((4, -4, 1.2), (0, 0, 0), 3, 130, (.75, .88, 1))
area((2.6, 2.6, 3.2), (0, 0, .4), 1.6, 330, (1, .8, .55)); area((-2.8, 2.4, 2.4), (0, 0, .3), 1.4, 170, (.6, .85, 1))
area((0, -5, 5), (0, 0, 2.3), 2, 150, (1, 1, 1)); area((0, 1.2, 5), (0, 3.2, .5), 2.5, 170, (1, .85, .65))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.55, .7, .8, 1); bg.inputs[1].default_value = .35
cd = bpy.data.cameras.new('c'); CAM = bpy.data.objects.new('c', cd); COL.objects.link(CAM); S.camera = CAM
cd.sensor_fit = 'VERTICAL'; cd.angle = math.radians(24); cd.dof.use_dof = True; cd.dof.aperture_fstop = .22

R = S.render; R.engine = 'CYCLES'; C = S.cycles; C.device = 'CPU'
R.resolution_x, R.resolution_y = 608, 1080; S.cycles_curves.shape = 'RIBBONS'; R.use_persistent_data = True
C.samples = 5; C.use_adaptive_sampling = False; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'
C.max_bounces = 2; C.diffuse_bounces = 1; C.glossy_bounces = 1; C.denoising_quality = 'FAST'; C.denoising_prefilter = 'FAST'; C.caustics_reflective = C.caustics_refractive = False; C.seed = 3; C.sample_clamp_indirect = 3
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = 0
R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 95


K=os.environ['V']
def sstep(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def hairf(p):
    ax=np.abs(p[...,0]); y,z=p[...,1],p[...,2]; fr=sstep(-y,.34,.42)*(1-sstep(ax,.60,.66)); line=.60*fr+.10*(1-fr)
    e=((ax>.70)&(np.abs(y-.08)<.27)&(z<.33)); th=.17*sstep(z-line,0,.10)*(.35+.65*sstep(z,.1,.6)); sh=.03+.22*(1-sstep(z-line,-.02,.03)); return head(p)-np.where(e,-.25,th-sh)
def chinf(p):
    ax=np.abs(p[...,0]); th=.05*sstep(.27-ax,0,.05)*sstep(-.74-p[...,2],0,.04)*sstep(p[...,2]+1.02,0,.05)*(p[...,1]<-.3); return head(p)-(th-.02-.15*(th<.004))
CURV=[o for o in HEAD.children if o.type=='CURVES']
for o in CURV: o.hide_render=True
NEW=[]
if 1:
    NEW.append(iso('hcap',hairf,(-1.2,-1.2,-.1),(1.2,1.3,1.4),.03,M['hair'],HEAD)[0]); NEW.append(iso('gcap',chinf,(-.4,-1.,-1.1),(.4,0,-.7),.02,M['beard'],HEAD)[0])
    for sg in(-1,1):
        u=np.linspace(0,1,16); x=.13+.40*u; z=.46+.075*np.sin(u*2.6)-.055*u; NEW.append(tube('bt',[(sg*a,b-.01,c) for a,b,c in zip(x,front(x,z),z)],.045*(1-.55*u),M['brow'],HEAD))
setcol(M['hair'],srgb('#F4F6FB'),.06)

BROWS=[o for o in HEAD.children if o.name.startswith('bt')]
setcol(M['hair'],srgb('#C3CBD8'),0.)
def pr(m,**k):
    b=m.node_tree.nodes[m['b']]
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
PAPEL=bool(os.environ.get('PAPEL'))
for o in(mCav,mTeeU,mTon,mLU,mLL): o.location.y=-.05
for o in list(ROOT.children_recursive) if PAPEL else []:
    if o.type!='MESH' or not o.data.materials: continue
    m=o.data.materials[0]
    r=None
    if m in(M['skin'],M['tee'],M['polo'],M['hair'],M['beard']) and len(o.data.polygons)>1500: r=max(.006,(1100 if m is M['skin'] else 800 if m is M['hair'] else 420)/len(o.data.polygons)/2)
    elif m is M['polo'] and len(o.data.polygons)>300: r=.10
    if r: q_=o.modifiers.new('d','DECIMATE'); q_.ratio=r
    if m is not M['white']: o.data.shade_flat()
dg=bpy.context.evaluated_depsgraph_get()
for o in list(ROOT.children_recursive) if PAPEL else []:
    if o.type=='MESH' and any(q.type=='DECIMATE' for q in o.modifiers):
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; me.shade_flat()
if PAPEL:
    for m in M.values(): pr(m,Roughness=.7,Coat_Weight=0)
else:
    for o in NEW: bpy.data.objects.remove(o)
    NEW=[]; exec(open('cinema.py').read())
# ---- objetos de papel
def L(prof,m,p,loc=(0,0,0),seg=10): o=lathe('pp',prof,m,p,loc,seg if PAPEL else 56); o.data.shade_flat(); return o
def mk(n,c,**k): M[n]=mat(n,c,.7 if PAPEL else .36,**k); return M[n]
mk('verm','#E5484D',emit=.08); mk('azul','#2E7BE6',emit=.08); mk('laranja','#FF8A3C',emit=.08); mk('amar','#FFC02E',emit=.08); mk('pele2','#C08552'); mk('cab','#22201F'); mk('meio','#6E5140'); mk('papel','#F4F1EA',emit=.1); mk('agua','#4FC3F7',emit=.25); mk('cinza','#8B98A5'); mk('roxo','#8B5CF6',emit=.1)
def cal(head,big,sz,col):
    e=empty('cal'); box('cb',(0,.05,0),(.86,.07,.80),M['papel'],e,.03); box('ch',(0,0,.60),(.86,.09,.24),M[col],e,.02)
    text('ct',head,.24,M['papel'],e,(0,-.10,.59)); text('cn',big,sz,M['cab'],e,(0,-.045,-.20),ext=.03)
    for sx in(-1,1): tube('an',[(sx*.45,.05+.09*math.cos(a),.84+.11*math.sin(a)) for a in np.linspace(0,2*math.pi,24)[:-1]],.028,M['cinza'],e,True)
    return e
def mini(p,line,fade,loc=(0,0,0),s=1.,cor='cab',barba=False):
    """cabecinha: cabelo acima de line; degrade entre fade e line"""
    e=empty('mini',p); e.location=loc; e.scale=(s,)*3
    pf=lambda z:(.40*max(0,1-((z-.05)/.55)**2)**.5)
    zs=np.linspace(-.5,.6,12); L([(pf(z),z) for z in zs],M['pele2'],e,seg=14); L([(.14,-.75),(.15,-.42)],M['pele2'],e,seg=10)
    def casca(lo,hi,off,m,nz):
        na=28 if PAPEL else 72; v=[]
        for j in range(nz):
            for a_ in np.arange(na)*2*math.pi/na:
                k_=float(np.clip((-math.sin(a_)-.50)/.22,0,1)); l_=lo*(1-k_)+max(lo,.30)*k_; h_=.05+.55+off if hi is None else hi*(1-k_)+max(hi,.30)*k_
                z=l_+(h_-l_)*j/(nz-1); R_=(.40+off)*max(0,1-((z-.05)/(.55+off))**2)**.5; v.append((R_*math.cos(a_),R_*math.sin(a_),z))
        mesh('casca',v,[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(nz-1) for i in range(na)],m,e,True)
    if fade<line: casca(fade,line+.02,.012,M['meio'],4)
    casca(line,None,.05,M[cor],8)
    for sx in(-1,1):
        sphere('or',.09,M['pele2'],e,(sx*.40,0,-.02),8,6,(.5,1,1.3)).data.shade_flat(); sphere('ol',.038,M['cab'],e,(sx*.14,-.385,.02),10,8)
    o=sphere('na',.05,M['pele2'],e,(0,-.41,-.09),6,4,(1,1,1.4)); o.data.shade_flat()
    if barba: L([(pf(z)+.035,z) for z in np.linspace(-.5,-.2,5)],M['cab'],e,seg=14)
    else: tube('bo',[(x,-.36+.1*x*x,-.25+.9*x*x) for x in np.linspace(-.1,.1,8)],.014,M['cab'],e)
    return e
P_={}
def reg(n,f): 
    e=f() ; e.name=n; P_[n]=e; vis(e,False); return e
def bone():
    e=empty('b'); r=.72; L([(r,0),(r*.99,.16),(r*.9,.36),(r*.68,.54),(r*.36,.66),(0,.70)],M['verm'],e,seg=12); sphere('bt_',.07,M['papel'],e,(0,0,.71),8,6).data.shade_flat()
    n=14; an=np.linspace(math.pi*1.08,math.pi*1.92,n); v=[]; 
    for dz in(.0,.05): v+=[(r*.98*math.cos(a),r*.98*math.sin(a),.02+dz) for a in an]+[(.74*math.cos(a),r*.98*math.sin(a)-.55*abs(math.sin((a-math.pi*1.08)/(math.pi*.84)*math.pi))**.6,-.08+dz) for a in an]
    f=[]
    for i in range(n-1): f+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(n+i,n+i+1,3*n+i+1,3*n+i),(i,2*n+i,2*n+i+1,i+1)]
    mesh('aba',v,f,M['laranja'],e,True); logo3d('lb',MG,.36,.05,M['papel'],e,(0,-.73,.30)); return e
def gotas(cor='agua',n=7):
    e=empty('g'); r_=np.random.default_rng(4)
    for i in range(n):
        q=empty('gt',e); s=r_.uniform(.8,1.3); L([(0,.20*s),(.045*s,.09*s),(.095*s,-.02*s),(.08*s,-.10*s),(0,-.14*s)],M[cor],q,seg=7); q['x']=float(-.62+1.24*i/(n-1)); q['f']=float(r_.random())
    return e
def chuv():
    e=empty('c'); tube('cn',[(.95,0,1.0),(.45,0,1.04),(.1,0,.98),(0,0,.80)],.06,M['cinza'],e); L([(0,.80),(.14,.80),(.62,.56),(.62,.48),(0,.48)],M['cinza'],e,seg=12); return e
def termo():
    e=empty('t'); box('t1',(0,0,.1),(.15,.08,.62),M['papel'],e,.10); sphere('t2',.23,M['verm'],e,(0,-.02,-.55),10,8).data.shade_flat(); box('t3',(0,-.10,-.1),(.06,.03,.36),M['verm'],e,.01); T3=box('t4',(0,-.10,.30),(.06,.03,.30),M['verm'],e,.01); T3.name='merc'
    for z in(-.1,.1,.3,.5): box('t5',(.10,-.09,z),(.03,.02,.012),M['cab'],e,0)
    return e
def pente():
    e=empty('p'); box('p1',(0,0,.17),(.62,.05,.09),M['azul'],e,.02)
    for i in range(15): box('p2',(-.58+i*.083,0,-.10),(.022,.035,.20),M['azul'],e,0)
    return e
def pomada():
    e=empty('p'); L([(0,-.3),(.40,-.3),(.42,.08),(0,.08)],M['cab'],e,seg=12); L([(0,.10),(.45,.10),(.45,.28),(0,.28)],M['amar'],e,seg=12); logo3d('lp',MG,.26,.04,M['papel'],e,(0,-.44,-.10)); return e
def fone():
    e=empty('f'); box('c1',(0,0,0),(.52,.05,.92),M['cab'],e,.05); box('c2',(0,-.05,0),(.46,.008,.84),M['agua'],e,.02); mini(e,.20,.0,(0,-.12,-.12),.88); return e
def navalha():
    e=empty('n'); box('n1',(-.28,0,.22),(.42,.02,.10),M['steel'],e,.01); o=box('n2',(.38,0,-.10),(.40,.05,.07),M['cab'],e,.03); o.rotation_euler=(0,.75,0); sphere('n3',.06,M['amar'],e,(.12,-.04,.16),8,6); return e
def xis():
    e=empty('x'); 
    for s in(-1,1): o=box('x1',(0,0,0),(.42,.07,.10),M['verm'],e,.02); o.rotation_euler=(0,s*math.pi/4,0)
    return e
def okk():
    e=empty('o'); o=L([(0,0),(.32,0),(.32,.08),(0,.08)],M['ok'],e,seg=12); o.rotation_euler=(math.pi/2,0,0); tube('o2',[(-.15,-.10,0),(-.04,-.10,-.12),(.16,-.10,.13)],.04,M['papel'],e); return e
def balao():
    e=empty('b'); box('b1',(0,0,.1),(.80,.07,.46),M['papel'],e,.10); mesh('b2',[(-.42,-.06,-.30),(-.08,-.06,-.30),(-.48,-.06,-.66),(-.42,.06,-.30),(-.08,.06,-.30),(-.48,.06,-.66)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],M['papel'],e,True)
    for i in range(3): sphere('b3',.10,M['verm'],e,((i-1)*.36,-.09,.1),8,6).data.shade_flat()
    return e
def marca():
    e=empty('s'); mesh('s1',[(x,y,z) for y in(-.07,.07) for x,z in((-.42,.62),(.42,.62),(.42,-.62),(0,-.25),(-.42,-.62))],[(0,1,3),(1,2,3),(0,3,4),(8,6,5),(8,7,6),(9,8,5),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],M['amar'],e,True); return e
def trio():
    e=empty('t')
    for i,(fd,ln) in enumerate(((-.16,.0),(-.10,.17),(-.02,.34))): mini(e,ln,fd,((i-1)*1.0,0,0),1.).name=f'mh{i}'
    return e
reg('bone',bone); reg('gotas',gotas); reg('quente',lambda:gotas('laranja')); reg('chuv',chuv); reg('termo',termo); reg('pente',pente); reg('pomada',pomada); reg('fone',fone); reg('navalha',navalha); reg('xis',xis); reg('ok',okk); reg('balao',balao); reg('marca',marca); reg('trio',trio)
reg('cal15',lambda:cal('A CADA','15 DIAS',.42,'verm')); reg('cal1',lambda:cal('1X POR','MÊS',.60,'azul')); reg('calm',lambda:cal('TODO','MÊS',.60,'roxo')); reg('cals',lambda:cal('TODA','SEMANA',.36,'laranja'))
reg('mdeg',lambda:mini(None,.17,-.10)); reg('msoc',lambda:mini(None,.02,.02)); reg('mnev',lambda:mini(None,.17,.0,cor='papel')); reg('mbar',lambda:mini(None,.17,-.05,barba=True)); reg('mcre',lambda:mini(None,-.16,-.16))
P_['tes']=TES; P_['maq']=MAQ; P_['rel']=REL; P_['placa']=PLACA
for e in(CAL,PLACA,TES,MAQ,FLO,REL,CEL,OKK,PRE): vis(e,False)
for o in COL.objects:
    if o.name.startswith('snow'): o.hide_render=True
