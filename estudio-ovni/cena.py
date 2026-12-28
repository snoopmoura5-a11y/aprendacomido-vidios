import os
# Biblioteca de cenários 3D da série "Causos do Seu Tonico" (Blender via bpy)
import bpy, math, random, bmesh
from mathutils import Vector, Euler

def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    r = s.render
    r.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = 24; s.cycles.use_adaptive_sampling = True
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 1
    s.cycles.transmission_bounces = 2; s.cycles.volume_bounces = 0
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Punchy'
    r.use_freestyle = True; r.line_thickness_mode = 'ABSOLUTE'; r.line_thickness = 1.6
    vl = s.view_layers[0]; vl.use_freestyle = True
    fs = vl.freestyle_settings; fs.crease_angle = math.radians(120)
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new('L')
    ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
    if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS')
    ls.linestyle.color = (0.05, 0.04, 0.06); ls.linestyle.thickness = 2.2
    r.film_transparent = False
    w = bpy.data.worlds.new('W'); s.world = w; w.use_nodes = True
    return s

def mat(nome, cor, rough=0.8, emis=None, ei=0.0, alpha=1.0, metal=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emis:
        b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = ei
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
    elif os.environ.get('PBR', '1') == '1': pbr(m, b, cor, rough)
    return m

def _sock(lst, ident):
    for x in lst:
        if x.identifier == ident: return x
    raise KeyError(ident)

def pbr(m, b, cor, rough):
    # textura PBR procedural: variação de cor (sujeira), rugosidade irregular e relevo (bump) em coordenadas do objeto
    nt = m.node_tree; N = nt.nodes; L = nt.links
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 0.9; n1.inputs['Detail'].default_value = 4
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 3.5; n2.inputs['Detail'].default_value = 6
    n3 = N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 14; n3.inputs['Detail'].default_value = 8
    for n in (n1, n2, n3): L.new(tc.outputs['Object'], n.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.8; mr.inputs['To Max'].default_value = 1.12
    L.new(n1.outputs['Fac'], mr.inputs['Value'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.0
    _sock(mx.inputs, 'A_Color').default_value = (*cor, 1)
    L.new(mr.outputs['Result'], _sock(mx.inputs, 'B_Color')); L.new(_sock(mx.outputs, 'Result_Color'), b.inputs['Base Color'])
    rr = N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = max(0.04, rough - 0.2); rr.inputs['To Max'].default_value = min(1, rough + 0.12)
    L.new(n2.outputs['Fac'], rr.inputs['Value']); L.new(rr.outputs['Result'], b.inputs['Roughness'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.18; bp.inputs['Distance'].default_value = 0.02
    L.new(n3.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])

def emissor(nome, cor, forca, alpha=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = (*cor, 1); e.inputs[1].default_value = forca
    if alpha is None:
        nt.links.new(e.outputs[0], o.inputs[0])
    else:
        t = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
        mx.inputs[0].default_value = alpha
        nt.links.new(t.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m

def sem_linha(o):
    # objetos que não devem ganhar contorno de quadrinho
    o.visible_shadow = o.visible_shadow
    for c in o.users_collection: pass
    o['semlinha'] = 1

def poe(o, m, liso=True):
    o.data.materials.clear(); o.data.materials.append(m)
    if liso and hasattr(o.data, 'polygons'):
        for p in o.data.polygons: p.use_smooth = True
    return o

def cubo(loc, esc, m, rot=(0, 0, 0), bev=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = esc
    if bev:
        bpy.ops.object.transform_apply(scale=True); md = o.modifiers.new('b', 'BEVEL'); md.width = bev; md.segments = 3
    return poe(o, m, liso=bool(bev))

def esfera(loc, esc, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=loc); o = bpy.context.object; o.scale = esc
    return poe(o, m)

def cil(loc, r, h, m, rot=(0, 0, 0), v=24, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    return poe(bpy.context.object, m, liso=False)

def junta(objs, nome):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = nome
    return o

def grupo(nome, objs, loc=(0, 0, 0), rot=0.0, esc=1.0):
    e = bpy.data.objects.new(nome, None); bpy.context.collection.objects.link(e)
    for o in objs: o.parent = e
    e.location = loc; e.rotation_euler = (0, 0, rot); e.scale = (esc, esc, esc)
    return e

# ---------------- céu e luz ----------------
def ceu_noite(top=(0.015, 0.02, 0.07), hor=(0.06, 0.09, 0.2), forca=1.6, estrelas=True, lua=True):
    w = bpy.context.scene.world; nt = w.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    o = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs[2], cr.inputs[0])
    cr.color_ramp.elements[0].position = 0.5; cr.color_ramp.elements[0].color = (*hor, 1)
    cr.color_ramp.elements[1].position = 0.85; cr.color_ramp.elements[1].color = (*top, 1)
    if estrelas:
        vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 260
        vo.feature = 'F1'
        nt.links.new(tc.outputs['Generated'], vo.inputs['Vector'])
        mp = nt.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value = 0.0; mp.inputs[2].default_value = 0.07
        mp.inputs[3].default_value = 1.0; mp.inputs[4].default_value = 0.0
        nt.links.new(vo.outputs['Distance'], mp.inputs[0])
        mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'POWER'; mt.inputs[1].default_value = 6
        nt.links.new(mp.outputs[0], mt.inputs[0])
        gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.52
        nt.links.new(sep.outputs[2], gt.inputs[0])
        ml = nt.nodes.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'
        nt.links.new(mt.outputs[0], ml.inputs[0]); nt.links.new(gt.outputs[0], ml.inputs[1])
        mx = nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'ADD'
        nt.links.new(ml.outputs[0], mx.inputs[0]); nt.links.new(cr.outputs[0], mx.inputs[1]); mx.inputs[2].default_value = (6, 6, 7, 1)
        nt.links.new(mx.outputs[0], bg.inputs[0])
    else:
        nt.links.new(cr.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = forca; nt.links.new(bg.outputs[0], o.inputs[0])
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-35)))
    s = bpy.context.object; s.data.energy = 1.7; s.data.color = (0.6, 0.7, 1.0); s.data.angle = math.radians(3)

def ceu_dia(top=(0.25, 0.5, 0.95), hor=(0.85, 0.85, 0.75), sol=4.0):
    ceu_noite(top, hor, forca=1.0, estrelas=False)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'SUN':
            o.data.energy = sol; o.data.color = (1.0, 0.93, 0.8); o.rotation_euler = (math.radians(40), 0, math.radians(-40))

def luz_ponto(loc, cor, w, raio=0.2):
    bpy.ops.object.light_add(type='POINT', location=loc); l = bpy.context.object
    l.data.energy = w; l.data.color = cor; l.data.shadow_soft_size = raio; return l

def luz_spot(loc, alvo, cor, w, ang=40, raio=0.3):
    bpy.ops.object.light_add(type='SPOT', location=loc); l = bpy.context.object
    l.data.energy = w; l.data.color = cor; l.data.spot_size = math.radians(ang); l.data.shadow_soft_size = raio
    mira(l, alvo); return l

def mira(o, alvo):
    d = Vector(alvo) - o.location; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def camera(loc, alvo, lente=35):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lente
    mira(c, alvo); bpy.context.scene.camera = c; c.data.clip_end = 600; c['alvo'] = list(alvo); return c

# ---------------- terreno e plantação ----------------
def chao(cor=(0.12, 0.28, 0.08), tam=400, ondas=1.2, buraco=None):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=160, y_subdivisions=160, size=tam)
    o = bpy.context.object
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y; d = math.hypot(x, y)
        h = ondas * (math.sin(x * 0.045) * math.cos(y * 0.038) + 0.5 * math.sin(x * 0.11 + y * 0.07))
        h *= min(1, max(0, (d - 18) / 40))
        if d > 90: h += (d - 90) * 0.12 * (1 + 0.5 * math.sin(math.atan2(y, x) * 5))
        v.co.z = h
    m = mat('chao', cor, 0.95)
    return poe(o, m)

def trigo(cx, cy, larg, comp, cor=(0.78, 0.6, 0.18), dens=2.2, circulos=None, seed=3, alt=1.0):
    """Lavoura de trigo: muitas hastes num só objeto. circulos = lista de (x,y,r_in,r_out) amassados."""
    rnd = random.Random(seed); bm = bmesh.new(); nx = int(larg * dens); ny = int(comp * dens)
    def amassado(x, y):
        if not circulos: return False
        for (a, b, ri, ro) in circulos:
            d = math.hypot(x - a, y - b)
            if ri <= d <= ro: return True
        return False
    bd = bmesh.new()
    for i in range(nx):
        for j in range(ny):
            x = cx - larg / 2 + (i + rnd.random()) / dens; y = cy - comp / 2 + (j + rnd.random()) / dens
            if amassado(x, y):
                # haste deitada, girando em espiral em volta do centro do círculo
                for (a, b, ri, ro) in circulos:
                    if ri <= math.hypot(x - a, y - b) <= ro: break
                ang = math.atan2(y - b, x - a) + math.pi / 2 + 0.35
                for k in range(2):
                    xx = x + rnd.uniform(-.2, .2); yy = y + rnd.uniform(-.2, .2); L = alt * 0.9; ca, sa = math.cos(ang), math.sin(ang)
                    v1 = bd.verts.new((xx - sa * 0.07, yy + ca * 0.07, 0.04)); v2 = bd.verts.new((xx + sa * 0.07, yy - ca * 0.07, 0.04))
                    v3 = bd.verts.new((xx + ca * L, yy + sa * L, 0.1 + rnd.random() * 0.05)); bd.faces.new((v1, v2, v3))
                continue
            h = alt * (0.85 + rnd.random() * 0.3); lx = rnd.uniform(-0.08, 0.08); ly = rnd.uniform(-0.08, 0.08)
            w = 0.06
            v1 = bm.verts.new((x - w, y, 0)); v2 = bm.verts.new((x + w, y, 0)); v3 = bm.verts.new((x + lx, y + ly, h))
            v4 = bm.verts.new((x, y - w, 0)); v5 = bm.verts.new((x, y + w, 0))
            bm.faces.new((v1, v2, v3)); bm.faces.new((v4, v5, v3))
            e1 = bm.verts.new((x + lx - 0.07, y + ly, h - 0.05)); e2 = bm.verts.new((x + lx + 0.07, y + ly, h - 0.05))
            e3 = bm.verts.new((x + lx * 1.2, y + ly * 1.2, h + 0.28)); bm.faces.new((e1, e2, e3))
    me = bpy.data.meshes.new('trigo'); bm.to_mesh(me); o = bpy.data.objects.new('trigo', me); bpy.context.collection.objects.link(o)
    o['semlinha'] = 1
    poe(o, mat('trigo', cor, 0.7), liso=False)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, cy, 0.01)); pl = bpy.context.object; pl.scale = (larg, comp, 1); pl['semlinha'] = 1
    poe(pl, mat('basetrigo', (cor[0] * 0.55, cor[1] * 0.45, cor[2] * 0.3), 0.95), liso=False)
    if circulos:
        # chão de palha por baixo + hastes deitadas
        me2 = bpy.data.meshes.new('deitado'); bd.to_mesh(me2); o2 = bpy.data.objects.new('deitado', me2); bpy.context.collection.objects.link(o2)
        o2['semlinha'] = 1; poe(o2, mat('deitado', (min(1, cor[0] * 1.12), min(1, cor[1] * 1.1), cor[2] * 0.9), 0.6), liso=False)
        mm = mat('palhachao', (cor[0] * 0.75, cor[1] * 0.68, cor[2] * 0.5), 0.95)
        for (a, b, ri, ro) in circulos:
            bm3 = bmesh.new(); N = 96
            for t in range(N):
                a0 = t / N * 6.2832; a1 = (t + 1) / N * 6.2832
                p = [(a + math.cos(a0) * ri, b + math.sin(a0) * ri), (a + math.cos(a0) * ro, b + math.sin(a0) * ro), (a + math.cos(a1) * ro, b + math.sin(a1) * ro), (a + math.cos(a1) * ri, b + math.sin(a1) * ri)]
                vv = [bm3.verts.new((px, py, 0.02)) for (px, py) in p]
                if ri == 0: bm3.faces.new((vv[0], vv[1], vv[2]))
                else: bm3.faces.new(vv)
            me3 = bpy.data.meshes.new('cc'); bm3.to_mesh(me3); o3 = bpy.data.objects.new('cc', me3); bpy.context.collection.objects.link(o3); o3['semlinha'] = 1; poe(o3, mm, liso=False)
    return o

def capim(n=900, raio=40, cor=(0.18, 0.4, 0.1), seed=5, centro=(0, 0), livre=None):
    rnd = random.Random(seed); bm = bmesh.new()
    for _ in range(n):
        a = rnd.random() * 6.283; d = math.sqrt(rnd.random()) * raio; x = centro[0] + math.cos(a) * d; y = centro[1] + math.sin(a) * d
        if livre and any(math.hypot(x - p[0], y - p[1]) < p[2] for p in livre): continue
        for k in range(3):
            an = rnd.random() * 6.283; h = rnd.uniform(0.25, 0.55)
            v1 = bm.verts.new((x + math.cos(an) * 0.05, y + math.sin(an) * 0.05, 0)); v2 = bm.verts.new((x - math.cos(an) * 0.05, y - math.sin(an) * 0.05, 0))
            v3 = bm.verts.new((x + rnd.uniform(-.1, .1), y + rnd.uniform(-.1, .1), h)); bm.faces.new((v1, v2, v3))
    me = bpy.data.meshes.new('capim'); bm.to_mesh(me); o = bpy.data.objects.new('capim', me); bpy.context.collection.objects.link(o)
    o['semlinha'] = 1; return poe(o, mat('capim', cor, 0.9), liso=False)

def arvore(loc, esc=1.0, cor=(0.1, 0.3, 0.09), seed=1):
    rnd = random.Random(seed); x, y, z = loc
    t = cil((x, y, z + 1.2 * esc), 0.22 * esc, 2.4 * esc, mat('tronco', (0.25, 0.15, 0.08)))
    fs = [esfera((x + rnd.uniform(-.6, .6) * esc, y + rnd.uniform(-.6, .6) * esc, z + (2.8 + rnd.uniform(0, 1.0)) * esc), (1.3 * esc,) * 3, mat('folha', cor, 0.9), seg=12) for _ in range(4)]
    return [t] + fs

def montanhas(cor=(0.06, 0.12, 0.08), dist=160, n=9, seed=2, alt=28):
    rnd = random.Random(seed); m = mat('serra', cor, 1.0); out = []
    for i in range(n):
        a = math.radians(-70 + i * 140 / (n - 1)) + rnd.uniform(-.1, .1)
        x = math.sin(a) * dist; y = math.cos(a) * dist
        o = cil((x, y, 0), rnd.uniform(35, 60), rnd.uniform(.6, 1.1) * alt * 2, m, v=8, r2=rnd.uniform(2, 8)); o.rotation_euler.z = rnd.random()
        out.append(o)
    return out

# ---------------- construções ----------------
def casa(loc=(0, 0, 0), rot=0.0, janelas_acesas=True):
    pa = mat('parede', (0.92, 0.86, 0.72), 0.85); te = mat('telha', (0.62, 0.2, 0.1), 0.7)
    ma = mat('madeira', (0.38, 0.22, 0.1), 0.8); ja = emissor('janela', (1.0, 0.72, 0.35), 6) if janelas_acesas else mat('vidro', (0.1, 0.15, 0.2), 0.2)
    ob = []
    ob.append(cubo((0, 0, 1.6), (4.2, 3.0, 1.6), pa))
    # telhado de duas águas
    bm = bmesh.new(); L, W, H = 4.8, 3.6, 1.9
    vs = [bm.verts.new(p) for p in [(-L, -W, 3.15), (L, -W, 3.15), (L, W, 3.15), (-L, W, 3.15), (-L, 0, 3.15 + H), (L, 0, 3.15 + H)]]
    bm.faces.new((vs[0], vs[1], vs[5], vs[4])); bm.faces.new((vs[3], vs[4], vs[5], vs[2])); bm.faces.new((vs[0], vs[4], vs[3])); bm.faces.new((vs[1], vs[2], vs[5]))
    me = bpy.data.meshes.new('telhado'); bm.to_mesh(me); t = bpy.data.objects.new('telhado', me); bpy.context.collection.objects.link(t); poe(t, te, liso=False)
    sl = t.modifiers.new('s', 'SOLIDIFY'); sl.thickness = 0.18; ob.append(t)
    # empena (oitão)
    for sx in (-1, 1):
        bm = bmesh.new(); vv = [bm.verts.new((sx * 4.2, -3.0, 3.2)), bm.verts.new((sx * 4.2, 3.0, 3.2)), bm.verts.new((sx * 4.2, 0, 4.95))]
        bm.faces.new(vv); me = bpy.data.meshes.new('oit'); bm.to_mesh(me); oo = bpy.data.objects.new('oit', me); bpy.context.collection.objects.link(oo); poe(oo, pa, liso=False); ob.append(oo)
    # porta e janelas (frente = -Y)
    ob.append(cubo((0, -3.02, 1.15), (0.6, 0.05, 1.15), ma))
    for x in (-2.5, 2.5):
        ob.append(cubo((x, -3.03, 1.9), (0.7, 0.04, 0.6), ja))
        ob.append(cubo((x, -3.06, 1.9), (0.82, 0.02, 0.07), ma)); ob.append(cubo((x, -3.06, 1.9), (0.05, 0.02, 0.62), ma))
    # varanda
    ob.append(cubo((0, -4.6, 0.12), (4.6, 1.5, 0.12), ma))
    for x in (-4.3, 0 - 1.5, 1.5, 4.3):
        ob.append(cil((x, -5.8, 1.6), 0.1, 3.0, ma))
    ob.append(cubo((0, -4.6, 3.12), (4.8, 1.6, 0.08), te))
    return grupo('casa', ob, loc, rot)

def celeiro(loc=(0, 0, 0), rot=0.0):
    ve = mat('celeiro', (0.62, 0.1, 0.08), 0.8); br = mat('branco', (0.95, 0.93, 0.88), 0.8); te = mat('telhacel', (0.2, 0.2, 0.22), 0.7)
    ob = [cubo((0, 0, 2.6), (3.5, 4.5, 2.6), ve)]
    bm = bmesh.new(); L, W = 3.9, 4.9
    vs = [bm.verts.new(p) for p in [(-L, -W, 5.1), (L, -W, 5.1), (L, W, 5.1), (-L, W, 5.1), (-2.2, -W, 6.9), (2.2, -W, 6.9), (2.2, W, 6.9), (-2.2, W, 6.9), (0, -W, 7.8), (0, W, 7.8)]]
    for f in [(0, 4, 7, 3), (1, 2, 6, 5), (4, 8, 9, 7), (5, 6, 9, 8)]: bm.faces.new([vs[i] for i in f])
    me = bpy.data.meshes.new('tc'); bm.to_mesh(me); t = bpy.data.objects.new('tc', me); bpy.context.collection.objects.link(t); poe(t, te, liso=False)
    t.modifiers.new('s', 'SOLIDIFY').thickness = 0.2; ob.append(t)
    bm = bmesh.new()
    for sy in (-4.52, 4.52):
        vv = [bm.verts.new(p) for p in [(-3.5, sy, 5.2), (3.5, sy, 5.2), (2.1, sy, 6.85), (0, sy, 7.7), (-2.1, sy, 6.85)]]; bm.faces.new(vv)
    me = bpy.data.meshes.new('oc'); bm.to_mesh(me); o2 = bpy.data.objects.new('oc', me); bpy.context.collection.objects.link(o2); poe(o2, ve, liso=False); ob.append(o2)
    ob.append(cubo((0, -4.53, 1.8), (1.6, 0.05, 1.8), ve))
    for a in (1, -1):
        ob.append(cubo((0, -4.6, 1.8), (1.75, 0.04, 0.09), br, rot=(0, a * math.atan2(3.6, 3.2), 0)))
    ob.append(cubo((0, -4.6, 3.65), (1.75, 0.04, 0.1), br)); ob.append(cubo((-1.7, -4.6, 1.8), (0.1, 0.04, 1.85), br)); ob.append(cubo((1.7, -4.6, 1.8), (0.1, 0.04, 1.85), br))
    ob.append(cubo((0, -4.6, 5.9), (0.6, 0.04, 0.45), emissor('jc', (1, .75, .4), 3)))
    return grupo('celeiro', ob, loc, rot)

def cerca(p0, p1, n=None, cor=(0.4, 0.27, 0.15), eletrica=False):
    m = mat('cerca', cor, 0.85); ob = []; p0 = Vector(p0); p1 = Vector(p1); L = (p1 - p0).length; n = n or max(2, int(L / 2.5))
    for i in range(n + 1):
        p = p0.lerp(p1, i / n); ob.append(cil((p.x, p.y, 0.6), 0.07, 1.3, m, v=8))
    ang = math.atan2(p1.y - p0.y, p1.x - p0.x); mid = (p0 + p1) / 2
    fio = mat('fio', (0.75, 0.75, 0.8), 0.3, metal=1.0) if eletrica else m
    for h in ((0.55, 1.05) if not eletrica else (0.45, 0.8, 1.15)):
        r = 0.05 if not eletrica else 0.012
        ob.append(cil((mid.x, mid.y, h), r, L, fio, rot=(0, math.pi / 2, ang), v=6))
    return ob

# ---------------- personagens ----------------
def vaca(loc=(0, 0, 0), rot=0.0, esc=1.0, nome='vaca', cabeca_baixa=False):
    br = mat('vbranco', (0.93, 0.92, 0.88), 0.8); pr = mat('vpreto', (0.06, 0.05, 0.05), 0.8); ro = mat('vrosa', (0.95, 0.6, 0.62), 0.7)
    ob = [esfera((0, 0, 1.25), (1.25, 0.62, 0.62), br)]
    for (x, y, z, s) in [(0.4, -0.5, 1.4, .32), (-0.5, 0.45, 1.2, .38), (-0.2, -0.55, 1.0, .25), (0.7, 0.4, 1.5, .25)]:
        ob.append(esfera((x, y, z), (s, s * 0.35, s), pr, seg=16))
    hz = 1.35 if not cabeca_baixa else 0.7
    ob.append(esfera((1.35, 0, hz), (0.42, 0.36, 0.4), br)); ob.append(esfera((1.68, 0, hz - 0.12), (0.22, 0.3, 0.2), ro))
    for s in (-1, 1):
        ob.append(esfera((1.45, s * 0.2, hz + 0.18), (0.09, 0.09, 0.09), pr, seg=12))
        ob.append(cil((1.25, s * 0.32, hz + 0.38), 0.05, 0.3, mat('chifre', (0.9, 0.85, 0.7)), rot=(s * 0.6, 0, 0), v=8, r2=0.015))
        ob.append(esfera((1.2, s * 0.45, hz + 0.18), (0.12, 0.2, 0.07), br, seg=12))
    for (x, y) in [(0.75, 0.32), (0.75, -0.32), (-0.75, 0.32), (-0.75, -0.32)]:
        ob.append(cil((x, y, 0.4), 0.13, 0.8, br, v=12)); ob.append(cil((x, y, 0.06), 0.14, 0.12, pr, v=12))
    ob.append(esfera((-0.3, 0, 0.66), (0.25, 0.22, 0.14), ro, seg=12))
    ob.append(cil((-1.3, 0, 1.0), 0.04, 0.9, br, rot=(0, 0.25, 0), v=6)); ob.append(esfera((-1.42, 0, 0.55), (0.08, 0.08, 0.14), pr, seg=10))
    return grupo(nome, ob, loc, rot, esc)

def tonico(loc=(0, 0, 0), rot=0.0, esc=1.0, pose='pe', boca='fechada', olhos='normal', lanterna=False, braco_cima=False, sentado=False, telefone=False, chapeu_na_mao=False, bracos_abertos=False, camisa=None, bigode=True, chapeu='palha', pele_cor=(0.82, 0.55, 0.38), calca_cor=(0.15, 0.22, 0.42)):
    """Seu Tonico: fazendeiro de chapéu de palha, bigode branco, camisa xadrez."""
    pele = mat('pele', pele_cor, 0.6); ca = xadrez() if camisa is None else mat('camisa', camisa, 0.8); ja = mat('calca', calca_cor, 0.85)
    pa = mat('palha', {'palha': (0.88, 0.74, 0.42), 'cowboy': (0.45, 0.3, 0.16), 'quepe': (0.08, 0.1, 0.25)}.get(chapeu, (0.88, 0.74, 0.42)), 0.8); bi = mat('bigode', (0.95, 0.95, 0.93) if bigode != 'preto' else (0.12, 0.08, 0.05), 0.9); pr = mat('olho', (0.03, 0.03, 0.03), 0.3)
    bo = mat('bota', (0.25, 0.14, 0.07), 0.6); fa = mat('faixa', (0.45, 0.12, 0.08), 0.7); bc = mat('olhob', (1, 1, 1), 0.3)
    ob = []; z0 = 0 if not sentado else -0.45
    # pernas
    for s in (-1, 1):
        if sentado:
            ob.append(cil((0.3, s * 0.17, 0.62), 0.13, 0.7, ja, rot=(0, math.pi / 2, 0), v=12))
            ob.append(cil((0.62, s * 0.17, 0.32), 0.13, 0.65, ja, v=12)); ob.append(cubo((0.72, s * 0.17, 0.06), (0.2, 0.1, 0.07), bo, bev=0.04))
        else:
            ob.append(cil((0, s * 0.17, 0.5), 0.13, 0.95, ja, v=12)); ob.append(cubo((0.08, s * 0.17, 0.06), (0.2, 0.1, 0.07), bo, bev=0.04))
    zc = 1.0 + z0 + (0.42 if sentado else 0)
    zt = zc  # cintura
    ob.append(esfera((0, 0, zt + 0.45), (0.38, 0.42, 0.55), ca))  # tronco (barriguinha)
    ob.append(esfera((0, 0, zt + 0.78), (0.3, 0.5, 0.2), ca))  # ombros
    ob.append(cil((0, 0, zt + 0.02), 0.36, 0.12, mat('cinto', (0.2, 0.1, 0.05)), v=20))
    # braços
    for s in (-1, 1):
        if lanterna and s == -1:
            ob.append(cil((0.3, s * 0.45, zt + 0.72), 0.09, 0.6, ca, rot=(0, math.radians(75), 0), v=10))
            ob.append(esfera((0.62, s * 0.45, zt + 0.78), (0.11,) * 3, pele, seg=12))
            ob.append(cil((0.78, s * 0.45, zt + 0.8), 0.06, 0.32, mat('lant', (0.75, 0.1, 0.08), 0.4), rot=(0, math.pi / 2, 0), v=10))
            ob.append(cil((0.95, s * 0.45, zt + 0.8), 0.07, 0.03, emissor('lanterna', (1, .95, .75), 30), rot=(0, math.pi / 2, 0), v=12))
        elif telefone and s == 1:
            ob.append(cil((0.12, s * 0.42, zt + 0.95), 0.09, 0.5, ca, rot=(math.radians(-15), math.radians(-35), 0), v=10))
            ob.append(esfera((0.16, s * 0.36, zt + 1.2), (0.11,) * 3, pele, seg=12))
            ob.append(cubo((0.17, s * 0.33, zt + 1.28), (0.05, 0.02, 0.11), mat('cel', (.05, .05, .07), .3)))
        elif bracos_abertos:
            ob.append(cil((0.1, s * 0.68, zt + 0.95), 0.09, 0.62, ca, rot=(s * math.radians(-60), 0, 0), v=10))
            ob.append(esfera((0.12, s * 0.95, zt + 1.13), (0.11,) * 3, pele, seg=12))
        elif braco_cima and s == 1:
            ob.append(cil((0.05, s * 0.5, zt + 1.15), 0.09, 0.7, ca, rot=(math.radians(-25), 0, 0), v=10))
            ob.append(esfera((0.05, s * 0.62, zt + 1.5), (0.11,) * 3, pele, seg=12))
        else:
            ob.append(cil((0.05, s * 0.47, zt + 0.48), 0.09, 0.62, ca, rot=(s * 0.18, 0.25 if sentado else 0, 0), v=10))
            ob.append(esfera((0.1 if sentado else 0.05, s * 0.52, zt + 0.15), (0.11,) * 3, pele, seg=12))
    # cabeça
    zh = zt + 1.25
    ob.append(cil((0, 0, zt + 0.95), 0.12, 0.2, pele, v=12))
    ob.append(cil((0.18, 0, zt + 0.9), 0.15, 0.02, fa, rot=(0, math.pi / 2, 0), v=3))  # lenço
    ob.append(esfera((0, 0, zh), (0.36, 0.34, 0.38), pele))
    ob.append(esfera((0.34, 0, zh - 0.04), (0.11, 0.1, 0.1), pele, seg=16))  # nariz
    for s in (-1, 1):
        ob.append(esfera((0.0, s * 0.34, zh), (0.06, 0.04, 0.1), pele, seg=12))  # orelha
        if olhos == 'arregalado':
            ob.append(esfera((0.29, s * 0.13, zh + 0.1), (0.05, 0.08, 0.1), bc, seg=16)); ob.append(esfera((0.33, s * 0.13, zh + 0.1), (0.03, 0.04, 0.045), pr, seg=12))
        elif olhos == 'fechado':
            ob.append(cubo((0.32, s * 0.13, zh + 0.08), (0.01, 0.06, 0.012), pr))
        else:
            ob.append(esfera((0.29, s * 0.13, zh + 0.08), (0.05, 0.07, 0.08), bc, seg=16)); ob.append(esfera((0.335, s * 0.12, zh + 0.07), (0.025, 0.035, 0.045), pr, seg=12))
        ob.append(cubo((0.32, s * 0.13, zh + 0.19 + (0.04 if olhos == 'arregalado' else 0)), (0.02, 0.08, 0.02), bi, rot=(s * -0.15, 0, 0)))  # sobrancelha
        if bigode: ob.append(esfera((0.34, s * 0.12, zh - 0.15), (0.06, 0.14, 0.05), bi, seg=12))  # bigode
    for s2 in (-1, 1): ob.append(esfera((0.27, s2 * 0.22, zh - 0.08), (0.06, 0.08, 0.06), mat('boch', (0.9, 0.45, 0.35), 0.6), seg=12))
    if boca == 'aberta':
        ob.append(esfera((0.32, 0, zh - 0.25), (0.04, 0.09, 0.07), mat('boca', (0.35, 0.05, 0.05), 0.5), seg=12))
    elif boca == 'sorriso':
        ob.append(esfera((0.32, 0, zh - 0.24), (0.03, 0.1, 0.03), mat('boca', (0.35, 0.05, 0.05), 0.5), seg=12))
    # chapéu de palha
    if chapeu_na_mao:
        hx, hy, hz2 = 0.05, 0.62, zt + 1.62
        ob.append(cil((hx, hy, hz2), 0.62, 0.04, pa, rot=(math.radians(-70), 0, 0), v=32)); ob.append(cil((hx, hy + 0.12, hz2 + 0.05), 0.3, 0.3, pa, rot=(math.radians(-70), 0, 0), v=24, r2=0.26))
        ob.append(esfera((0, 0, zh + 0.22), (0.3, 0.3, 0.2), mat('careca', (0.86, 0.6, 0.43), 0.4)))
        ob.append(esfera((-0.05, 0, zh + 0.12), (0.33, 0.35, 0.22), bi))
    elif chapeu == 'quepe':
        ob.append(cil((0, 0, zh + 0.3), 0.36, 0.2, pa, v=24)); ob.append(cil((0.25, 0, zh + 0.21), 0.2, 0.03, mat('aba', (0.05, 0.05, 0.05), 0.3), v=16))
    elif chapeu is None:
        ob.append(esfera((-0.04, 0, zh + 0.12), (0.36, 0.35, 0.3), mat('cabelo', (0.1, 0.07, 0.05), 0.9)))
    else:
        ob.append(cil((0, 0, zh + 0.27), 0.62, 0.04, pa, v=32)); ob.append(cil((0, 0, zh + 0.42), 0.3, 0.3, pa, v=24, r2=0.26))
        ob.append(cil((0, 0, zh + 0.33), 0.305, 0.08, fa, v=24))
    if boca == 'fechada':
        ob.append(esfera((0.32, 0, zh - 0.25), (0.03, 0.085, 0.06), mat('boca', (0.35, 0.05, 0.05), 0.5), seg=12))
    g = grupo('tonico', ob, (0, 0, 0), 0, 1.0)
    rig_tonico(g, zt, sentado)
    g.location = loc; g.rotation_euler = (0, 0, rot); g.scale = (esc, esc, esc); g['sentado'] = int(sentado)
    return g

def _pivo(g, nome, p, filhos):
    e = bpy.data.objects.new(nome, None); bpy.context.collection.objects.link(e)
    e.parent = g; e.location = p
    for c in filhos:
        c.parent = e; c.location = Vector(c.location) - Vector(p)
    return e

def rig_tonico(g, zt, sentado):
    kids = list(g.children); cab, pe, pd, be, bd = [], [], [], [], []
    for c in kids:
        x, y, z = c.location
        if c.data and c.data.materials and c.data.materials[0].name.startswith('boca'): c.name = 'boca'
        if z > zt + 0.93: cab.append(c)
        elif not sentado and z < zt - 0.06 and abs(y) < 0.3: (pe if y < 0 else pd).append(c)
        elif abs(y) > 0.36 and z > zt - 0.05: (be if y < 0 else bd).append(c)
    _pivo(g, 'cabeca', (0, 0, zt + 0.95), cab)
    if pe: _pivo(g, 'perna_e', (0, -0.17, zt - 0.02), pe)
    if pd: _pivo(g, 'perna_d', (0, 0.17, zt - 0.02), pd)
    if be: _pivo(g, 'braco_e', (0.05, -0.45, zt + 0.78), be)
    if bd: _pivo(g, 'braco_d', (0.05, 0.45, zt + 0.78), bd)

def xadrez():
    m = bpy.data.materials.new('xadrez'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); ch = nt.nodes.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 3.2
    ch.inputs['Color1'].default_value = (0.72, 0.1, 0.08, 1); ch.inputs['Color2'].default_value = (0.35, 0.05, 0.05, 1)
    nt.links.new(tc.outputs['Generated'], ch.inputs['Vector']); nt.links.new(ch.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.85; return m

def et(loc=(0, 0, 0), rot=0.0, esc=1.0, cor=(0.35, 0.82, 0.3), segura=None):
    """ET verdinho de cabeça grande e olhos pretos."""
    pe = mat('etpele', cor, 0.45); ol = mat('etolho', (0.02, 0.02, 0.03), 0.05); br = mat('etbrilho', (1, 1, 1), 0.1)
    ro = mat('etroupa', (0.75, 0.78, 0.85), 0.3, metal=0.6)
    ob = [esfera((0, 0, 0.55), (0.22, 0.2, 0.3), ro), esfera((0, 0, 1.05), (0.4, 0.37, 0.36), pe), esfera((0, 0, 0.88), (0.2, 0.2, 0.15), pe)]
    for s in (-1, 1):
        ob.append(esfera((0.3, s * 0.15, 1.05), (0.08, 0.13, 0.17), ol, seg=16)); ob.append(esfera((0.36, s * 0.12, 1.12), (0.02, 0.03, 0.03), br, seg=8))
        ob.append(cil((0, s * 0.12, 1.5), 0.02, 0.3, pe, rot=(s * 0.35, 0, 0), v=6)); ob.append(esfera((0, s * 0.18, 1.67), (0.06,) * 3, emissor('etant', (1, .3, .8), 8), seg=12))
        ob.append(cil((0, s * 0.1, 0.18), 0.06, 0.36, pe, v=8)); ob.append(esfera((0.04, s * 0.1, 0.02), (0.1, 0.07, 0.04), pe, seg=10))
        ob.append(cil((0.05, s * 0.27, 0.5), 0.045, 0.4, pe, rot=(s * 0.4, 0, 0), v=8))
    if segura == 'chapeu':
        pa = mat('palha2', (0.88, 0.74, 0.42), 0.8)
        ob.append(cil((0.32, 0.3, 0.38), 0.26, 0.02, pa, rot=(0, math.radians(70), 0), v=24)); ob.append(cil((0.36, 0.3, 0.38), 0.13, 0.13, pa, rot=(0, math.radians(70), 0), v=16))
    if segura == 'camera':
        ob.append(cubo((0.3, 0, 0.6), (0.08, 0.16, 0.1), mat('cam', (.1, .1, .12), 0.3)))
        ob.append(cil((0.4, 0, 0.6), 0.05, 0.08, mat('lente', (.05, .05, .2), 0.1), rot=(0, math.pi / 2, 0), v=12))
    if segura == 'lanterna':
        ob.append(cil((0.3, 0.25, 0.55), 0.04, 0.22, mat('lant2', (.6, .6, .65), .3, metal=1), rot=(0, math.pi / 2, 0), v=10))
    return grupo('et', ob, loc, rot, esc)

def disco(loc=(0, 0, 10), esc=1.0, rot=(0, 0, 0), luzes=True, feixe=False, feixe_alt=10, cor_luz=(0.4, 1.0, 0.7)):
    me = mat('disco', (0.6, 0.63, 0.68), 0.25, metal=0.9); cu = mat('cupula', (0.5, 0.9, 1.0), 0.05, emis=(0.3, 0.9, 1.0), ei=2.5)
    ob = [esfera((0, 0, 0), (3.2, 3.2, 0.55), me, seg=48), esfera((0, 0, 0.35), (1.4, 1.4, 0.95), cu), cil((0, 0, -0.5), 1.2, 0.3, me, v=32, r2=0.9)]
    if luzes:
        cores = [(1, .3, .2), (1, .9, .3), (.3, 1, .5), (.3, .6, 1)]
        for i in range(12):
            a = i / 12 * 6.283; ob.append(esfera((math.cos(a) * 2.9, math.sin(a) * 2.9, -0.05), (0.18,) * 3, emissor(f'l{i}', cores[i % 4], 25), seg=12))
        ob.append(cil((0, 0, -0.68), 0.85, 0.05, emissor('base', cor_luz, 12), v=32))
    if feixe:
        f = cil((0, 0, -0.7 - feixe_alt / 2), 0.9, feixe_alt, emissor('feixe', cor_luz, 1.2, alpha=0.38), v=48, r2=None)
        bpy.ops.object.select_all(action='DESELECT'); f.select_set(True); bpy.context.view_layer.objects.active = f
        bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(f.data)
        for v in bm.verts:
            if v.co.z < 0: v.co.x *= 3.2; v.co.y *= 3.2
        bmesh.update_edit_mesh(f.data); bpy.ops.object.mode_set(mode='OBJECT'); f['semlinha'] = 1; f.visible_shadow = False
        ob.append(f)
    for o in ob: o.rotation_euler = o.rotation_euler
    g = grupo('disco', ob, loc, 0, esc); g.rotation_euler = rot
    if luzes:
        bpy.ops.object.light_add(type='POINT', location=(loc[0], loc[1], loc[2] - 1.5 * esc)); l = bpy.context.object
        l.data.energy = 4000 * esc * esc; l.data.color = cor_luz; l.data.shadow_soft_size = 2
    return g

def orb(loc, cor, forca=40, r=0.5, luz=800):
    o = esfera(loc, (r,) * 3, emissor('orb', cor, forca), seg=16); o['semlinha'] = 1
    if luz: luz_ponto(loc, cor, luz, r)
    return o

def cadeira_balanco(loc, rot=0.0):
    ma = mat('cadeira', (0.35, 0.2, 0.09), 0.75); ob = []
    ob.append(cubo((0, 0, 0.55), (0.35, 0.33, 0.05), ma)); ob.append(cubo((-0.36, 0, 1.05), (0.05, 0.33, 0.5), ma, rot=(0, -0.15, 0)))
    for s in (-1, 1):
        ob.append(cil((0, s * 0.33, 0.12), 0.55, 0.06, ma, rot=(math.pi / 2, 0, 0), v=32))
        ob.append(cubo((0, s * 0.35, 0.8), (0.32, 0.04, 0.04), ma))
    # recorte do arco: só o de baixo aparece porque o resto fica escondido sob o assento
    return grupo('cadeira', ob, loc, rot)

def lampiao(loc):
    o = cil(loc, 0.12, 0.28, emissor('lamp', (1, .7, .3), 12), v=12); luz_ponto((loc[0], loc[1], loc[2]), (1, .62, .3), 120, 0.15)
    cil((loc[0], loc[1], loc[2] + 0.2), 0.14, 0.06, mat('ferro', (.1, .1, .1), .4), v=12); return o

def finaliza_linhas():
    """Tira o contorno de quadrinho dos objetos marcados (capim, trigo, feixe)."""
    s = bpy.context.scene; vl = s.view_layers[0]; ls = vl.freestyle_settings.linesets[0]
    col = bpy.data.collections.new('semlinha'); s.collection.children.link(col)
    for o in list(bpy.data.objects):
        if o.get('semlinha'):
            col.objects.link(o)
    ls.select_by_collection = True; ls.collection = col; ls.collection_negation = 'EXCLUSIVE'

def render(path, w=1080, h=1080, amostras=None):
    s = bpy.context.scene; finaliza_linhas()
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    if amostras: s.cycles.samples = amostras
    s.render.filepath = path; s.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)


def pessoa(loc, rot=0.0, camisa=(0.2, 0.4, 0.8), pele=(0.8, 0.55, 0.4), cabelo=(0.1, 0.07, 0.05), esc=1.0, celular=False, seed=0):
    rnd = random.Random(seed)
    pm = mat('pp', pele, .6); cm = mat('pc', camisa, .8); ca = mat('pca', (0.15, 0.18, 0.28), .85); hm = mat('ph', cabelo, .9)
    ob = []
    for s2 in (-1, 1): ob.append(cil((0, s2 * 0.14, 0.45), 0.11, 0.9, ca, v=10))
    ob.append(cil((0, 0, 1.25), 0.3, 0.75, cm, v=16, r2=0.25)); ob.append(esfera((0, 0, 1.62), (0.26, 0.3, 0.1), cm, seg=12))
    ob.append(esfera((0, 0, 1.95), (0.25, 0.24, 0.28), pm, seg=20)); ob.append(esfera((-0.04, 0, 2.06), (0.25, 0.25, 0.2), hm, seg=16))
    for s2 in (-1, 1):
        ob.append(esfera((0.21, s2 * 0.09, 1.97), (0.03, 0.035, 0.045), mat('po', (.02, .02, .02), .3), seg=10))
        if celular and s2 == 1:
            ob.append(cil((0.25, s2 * 0.3, 1.45), 0.07, 0.5, cm, rot=(0, math.radians(80), 0), v=8)); ob.append(cubo((0.55, s2 * 0.3, 1.5), (0.02, 0.07, 0.12), emissor('tela', (.7, .85, 1), 3)))
        else:
            ob.append(cil((0, s2 * 0.36, 1.2), 0.07, 0.6, cm, rot=(s2 * 0.15, 0, 0), v=8))
    return grupo('pessoa', ob, loc, rot, esc)

def carro(loc, rot=0.0, cor=(0.8, 0.15, 0.1)):
    m = mat('carro', cor, 0.3, metal=0.3); v = mat('vid', (0.1, 0.15, 0.2), 0.1); p = mat('pneu', (0.03, 0.03, 0.03), 0.8)
    ob = [cubo((0, 0, 0.7), (2.0, 0.85, 0.4), m, bev=0.15), cubo((-0.2, 0, 1.3), (1.1, 0.78, 0.35), v, bev=0.12)]
    for x in (-1.3, 1.3):
        for y in (-0.85, 0.85): ob.append(cil((x, y, 0.38), 0.38, 0.25, p, rot=(math.pi / 2, 0, 0), v=16))
    return grupo('carro', ob, loc, rot)

def balde(loc, brilho=True):
    m = mat('balde', (0.7, 0.72, 0.75), 0.25, metal=1.0)
    o = cil(loc, 0.38, 0.75, m, v=32, r2=0.45)
    l = cil((loc[0], loc[1], loc[2] + 0.33), 0.43, 0.04, emissor('leite', (0.55, 1.0, 0.55), 18 if brilho else 0.5), v=32)
    if brilho: luz_ponto((loc[0], loc[1], loc[2] + 0.8), (0.5, 1, 0.5), 220, 0.3)
    return [o, l]

def moita(loc, esc=1.0, olhos=False, seed=0):
    rnd = random.Random(seed); m = mat('moita', (0.05, 0.16, 0.06), 0.9); ob = []
    for i in range(5):
        ob.append(esfera((loc[0] + rnd.uniform(-1, 1) * esc, loc[1] + rnd.uniform(-.5, .5) * esc, loc[2] + rnd.uniform(.4, 1.1) * esc), (rnd.uniform(.8, 1.2) * esc,) * 3, m, seg=12))
    if olhos:
        for (dx, dz) in olhos:
            for s2 in (-1, 1):
                e = esfera((loc[0] + dx + s2 * 0.13, loc[1] - 1.05 * esc, loc[2] + dz), (0.07, 0.04, 0.05), emissor('olhom', (1, .95, .3), 25), seg=10); e['semlinha'] = 1
    return ob


def trator(loc, rot=0.0, farol=True):
    ve = mat('trator', (0.8, 0.15, 0.08), 0.4); pr = mat('pneut', (0.04, 0.04, 0.04), 0.9); me = mat('metal', (0.3, 0.3, 0.32), 0.4, metal=0.8)
    ob = [cubo((0.4, 0, 1.1), (1.1, 0.5, 0.45), ve, bev=0.08), cubo((-0.6, 0, 1.5), (0.5, 0.55, 0.15), ve, bev=0.05), cil((0.9, 0.25, 1.85), 0.06, 0.8, me, v=8)]
    ob.append(cubo((-0.7, 0, 2.0), (0.04, 0.6, 0.04), me)); ob.append(cubo((-0.7, 0, 2.6), (0.6, 0.65, 0.05), ve))
    for y in (-0.6, 0.6):
        ob.append(cil((-0.8, y * 1.15, 0.8), 0.8, 0.4, pr, rot=(math.pi / 2, 0, 0), v=24)); ob.append(cil((1.1, y, 0.45), 0.45, 0.3, pr, rot=(math.pi / 2, 0, 0), v=20))
    ob.append(cubo((-1.0, 0, 1.25), (0.15, 0.08, 0.3), mat('banco', (.1, .1, .1), .5)))
    g = grupo('trator', ob, loc, rot)
    if farol:
        for y in (-0.3, 0.3): o = cil((1.52, y, 1.25), 0.1, 0.05, emissor('farol', (1, .95, .8), 30), rot=(0, math.pi / 2, 0), v=12); o.parent = g
    return g

def nave_ovo(loc, esc=1.0, luz=True):
    me = mat('ovo', (0.72, 0.74, 0.78), 0.2, metal=0.9); ob = [esfera((0, 0, 2.2), (2.6, 2.0, 1.4), me)]
    ob.append(cil((0, 0, 3.6), 1.2, 0.5, mat('cupula2', (.5, .5, .55), .2, metal=1.0), v=24, r2=0.7))
    ob.append(esfera((2.5, 0, 2.3), (0.3,) * 3, emissor('vermelho', (1, .1, .05), 60), seg=16))
    for a in (0, 2.09, 4.19):
        ob.append(cil((math.cos(a) * 1.4, math.sin(a) * 1.2, 0.6), 0.08, 1.4, me, rot=(math.sin(a) * 0.3, -math.cos(a) * 0.3, 0), v=8))
    g = grupo('ovo', ob, loc, 0, esc)
    if luz: luz_ponto((loc[0] + 3.5 * esc, loc[1], loc[2] + 2.3 * esc), (1, .15, .1), 2500 * esc, 0.5)
    return g

def ser_capacete(loc, rot=0.0, esc=1.0):
    ma = mat('macacao', (0.55, 0.57, 0.6), 0.5); ca = mat('capacete', (0.7, 0.72, 0.75), 0.15, metal=0.7); vi = mat('visor', (0.05, 0.1, 0.25), 0.05)
    ob = [cil((0, 0, 1.05), 0.28, 0.75, ma, v=16), esfera((0, 0, 1.75), (0.32, 0.3, 0.34), ca), esfera((0.22, 0, 1.72), (0.12, 0.22, 0.13), vi, seg=16)]
    for s in (-1, 1):
        ob.append(cil((0, s * 0.14, 0.38), 0.1, 0.76, ma, v=10)); ob.append(cil((0.05, s * 0.36, 1.05), 0.07, 0.65, ma, rot=(s * 0.2, -0.3, 0), v=8))
        ob.append(esfera((0.27, s * 0.09, 1.76), (0.03, 0.05, 0.03), emissor('olhoazul', (0.3, 0.6, 1), 12), seg=10))
    return grupo('ser', ob, loc, rot, esc)

def coruja(loc, rot=0.0, esc=1.0):
    pe = mat('coruja', (0.42, 0.3, 0.18), 0.9); cl = mat('corujac', (0.75, 0.62, 0.45), 0.9)
    ob = [esfera((0, 0, 0.35), (0.28, 0.25, 0.38), pe), esfera((0.05, 0, 0.78), (0.24, 0.24, 0.2), pe), esfera((0.15, 0, 0.3), (0.15, 0.18, 0.25), cl)]
    for s in (-1, 1):
        ob.append(esfera((0.2, s * 0.1, 0.8), (0.05, 0.08, 0.08), emissor('olhocor', (1, .8, .1), 20), seg=12))
        ob.append(cil((0.02, s * 0.13, 1.02), 0.06, 0.18, pe, rot=(s * 0.3, 0, 0), v=6, r2=0.0))
    ob.append(cil((0.27, 0, 0.72), 0.04, 0.1, mat('bico', (.2, .2, .2), .5), rot=(0, math.pi / 2, 0), v=6, r2=0))
    return grupo('coruja', ob, loc, rot, esc)

def duende(loc, rot=0.0, esc=1.0):
    """Criatura do relato de Kelly: pequena, orelhas pontudas grandes, olhos amarelos, braços compridos."""
    pe = mat('duende', (0.6, 0.65, 0.68), 0.25, metal=0.5)
    ob = [esfera((0, 0, 0.55), (0.2, 0.2, 0.32), pe), esfera((0, 0, 1.05), (0.3, 0.3, 0.3), pe)]
    for s in (-1, 1):
        ob.append(esfera((0.24, s * 0.12, 1.08), (0.05, 0.08, 0.09), emissor('olhoam', (1, .85, .1), 25), seg=12))
        ob.append(cil((0, s * 0.42, 1.22), 0.1, 0.45, pe, rot=(s * -1.1, 0, 0), v=8, r2=0.0))
        ob.append(cil((0.05, s * 0.25, 0.45), 0.04, 0.8, pe, rot=(s * 0.25, 0, 0), v=8))
        ob.append(cil((0, s * 0.1, 0.15), 0.05, 0.3, pe, v=8))
    return grupo('duende', ob, loc, rot, esc)

def chao_cor(cor, tam=400, ondas=1.0):
    return chao(cor=cor, tam=tam, ondas=ondas)

def destrocos(cx, cy, raio=6, n=60, seed=1):
    rnd = random.Random(seed); al = mat('aluminio', (0.85, 0.86, 0.9), 0.15, metal=1.0); bo = mat('borracha', (0.25, 0.22, 0.2), 0.7); ma = mat('vareta', (0.75, 0.6, 0.38), 0.8)
    for i in range(n):
        x = cx + rnd.uniform(-raio, raio); y = cy + rnd.uniform(-raio, raio); t = rnd.random()
        if t < 0.5: o = cubo((x, y, 0.03), (rnd.uniform(.1, .35), rnd.uniform(.1, .3), 0.01), al, rot=(rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.uniform(0, 3)))
        elif t < 0.75: o = cubo((x, y, 0.04), (rnd.uniform(.1, .3), rnd.uniform(.08, .2), 0.02), bo, rot=(0, 0, rnd.uniform(0, 3)))
        else: o = cil((x, y, 0.05), 0.025, rnd.uniform(.6, 1.4), ma, rot=(math.pi / 2, 0, rnd.uniform(0, 3)), v=6)

def baloes(base, n=12, seed=2):
    rnd = random.Random(seed); bx, by, bz = base; br = mat('balao', (0.9, 0.9, 0.88), 0.3)
    for i in range(n):
        z = bz + i * 2.2; x = bx + math.sin(i * 0.5) * 1.5
        esfera((x, by, z), (0.9, 0.9, 1.1), br, seg=20)
        if i % 3 == 1: cubo((x + 0.3, by, z - 1.1), (0.25, 0.25, 0.25), mat('refletor', (.8, .8, .85), .1, metal=1.0), rot=(0.6, 0.6, 0))
    cil((bx, by, bz + n * 1.1 - 1), 0.012, n * 2.2, mat('corda2', (.3, .3, .3), .8), v=6)

def jornal_3d(): pass
