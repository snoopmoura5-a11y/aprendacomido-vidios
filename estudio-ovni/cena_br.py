# Peças 3D extras para os causos brasileiros (Varginha, Noite dos OVNIs, Colares, Morenão, Campo Largo, Bichara, Máscaras, Trenzinho)
import bpy, math, random, os
from mathutils import Vector
from cena import *
R = math.radians
TEX = '/tmp/claude-0/s/600753034898/scratchpad/hq/tex/'; os.makedirs(TEX, exist_ok=True)

def move(o, d, bob=0.0):
    """marca o objeto para a animação andar (dx,dy,dz) durante o plano"""
    o['mov'] = list(d); o['bob'] = bob; return o

def mat_img(nome, path, emis=0.0, rough=0.7):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if emis:
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emis
    return m

def plano_img(loc, w, h, path, rot=(R(90), 0, 0), emis=0.0):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object
    o.scale = (w, h, 1); bpy.ops.object.transform_apply(scale=True)
    poe(o, mat_img('img', path, emis), liso=False); o['semlinha'] = 1; return o

def pessoa_br(loc, rot=0.0, camisa=(0.2, 0.4, 0.8), cabelo=(0.1, 0.07, 0.05), esc=1.0, longo=False, pele=(0.8, 0.55, 0.4), seed=0, celular=False):
    g = pessoa(loc, rot, camisa=camisa, pele=pele, cabelo=cabelo, esc=esc, celular=celular, seed=seed)
    if longo:
        hm = mat('cab2', cabelo, 0.9)
        o = esfera((-0.12, 0, 1.78), (0.2, 0.27, 0.35), hm, seg=16); o.parent = g
    return g

def soldado(loc, rot=0.0, cor=(0.25, 0.3, 0.18), fuzil=False, **kw):
    g = tonico(loc, rot, camisa=cor, chapeu='quepe', bigode=False, calca_cor=cor, **kw)
    if fuzil:
        b = None
        for c in g.children:
            if c.name.startswith('braco_d'): b = c
        f = cil((0.35, 0.45, 1.7), 0.035, 1.0, mat('fuzil', (0.08, 0.08, 0.08), 0.4), rot=(0, R(70), 0), v=8)
        f.parent = b or g
        if b: f.location = Vector((0.35, 0.0, -0.1))
    return g

def muro(p0, p1, alt=2.0, cor=(0.78, 0.74, 0.66), esp=0.2):
    a = Vector(p0); b = Vector(p1); c = (a + b) / 2; d = b - a
    return cubo((c.x, c.y, alt / 2), (d.length / 2, esp / 2, alt / 2), mat('muro', cor, 0.95), rot=(0, 0, math.atan2(d.y, d.x)))

def criatura(loc, rot=0.0, esc=1.0, agachada=True):
    """criatura descrita pelas jovens de Varginha: pele escura e oleosa, cabeça grande com 3 calombos, olhos vermelhos"""
    pe = mat('oleosa', (0.22, 0.14, 0.09), 0.18); ol = emissor('olhoverm', (1, 0.08, 0.03), 18)
    z = 0.6 if agachada else 1.0
    ob = [esfera((0, 0, z), (0.22, 0.2, 0.32), pe), esfera((0.05, 0, z + 0.55), (0.32, 0.3, 0.33), pe)]
    for k, y in enumerate((-0.12, 0, 0.12)): ob.append(esfera((-0.02, y, z + 0.86), (0.1, 0.08, 0.1), pe, seg=12))
    for s in (-1, 1):
        ob.append(esfera((0.3, s * 0.12, z + 0.58), (0.06, 0.07, 0.08), ol, seg=12))
        if agachada:
            ob.append(cil((0.15, s * 0.16, 0.3), 0.06, 0.55, pe, rot=(0, R(55), 0), v=8)); ob.append(cil((0.3, s * 0.16, 0.12), 0.05, 0.3, pe, v=8))
        else:
            ob.append(cil((0, s * 0.12, 0.35), 0.06, 0.7, pe, v=8))
        ob.append(cil((0.15, s * 0.28, z + 0.05), 0.04, 0.6, pe, rot=(s * 0.3, R(30), 0), v=8))
    return grupo('et', ob, loc, rot, esc)

def caminhao(loc, rot=0.0, cor=(0.22, 0.28, 0.16), lona=True):
    m = mat('cam', cor, 0.6); p = mat('pneu', (0.03, 0.03, 0.03), 0.8); v = mat('vid', (0.1, 0.15, 0.2), 0.1)
    ob = [cubo((2.2, 0, 1.4), (0.9, 1.1, 0.9), m, bev=0.1), cubo((2.9, 0, 1.75), (0.15, 0.95, 0.4), v), cubo((-0.8, 0, 1.0), (2.2, 1.15, 0.15), m)]
    if lona: ob.append(cubo((-0.8, 0, 2.0), (2.2, 1.15, 0.9), mat('lona', tuple(c * 0.8 for c in cor), 0.9), bev=0.25))
    for x in (-2.2, -0.6, 2.2):
        for y in (-1.05, 1.05): ob.append(cil((x, y, 0.5), 0.5, 0.35, p, rot=(R(90), 0, 0), v=16))
    for y in (-0.7, 0.7): ob.append(cil((3.12, y, 1.1), 0.13, 0.05, emissor('farol', (1, .95, .8), 20), rot=(0, R(90), 0), v=12))
    return grupo('carro', ob, loc, rot)

def caixa_disco(loc):
    me = mat('caixa', (0.82, 0.84, 0.88), 0.3, metal=0.5)
    ob = [cil((0, 0, 9), 0.7, 18, me, v=24), esfera((0, 0, 18.5), (5, 5, 1.3), me, seg=40), esfera((0, 0, 19.4), (2.2, 2.2, 1.2), mat('cup', (0.4, 0.75, 0.95), 0.1, emis=(0.3, .7, 1), ei=0.6))]
    return grupo('caixa', ob, loc, 0)

def cidade(n=10, seed=4, raio=(18, 45), evita=None):
    rnd = random.Random(seed); cores = [(0.9, 0.85, 0.7), (0.85, 0.6, 0.45), (0.7, 0.8, 0.85), (0.95, 0.9, 0.6), (0.8, 0.7, 0.8)]
    for i in range(n):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(*raio); x, y = math.cos(a) * r, math.sin(a) * r
        if evita and evita(x, y): continue
        w, d, h = rnd.uniform(2.5, 4.5), rnd.uniform(2.5, 4), rnd.uniform(2.5, 6)
        cubo((x, y, h / 2), (w, d, h / 2), predio_mat(rnd.choice(cores), rnd.random()), rot=(0, 0, rnd.uniform(0, 3)))
        cubo((x, y, h + 0.25), (w + 0.2, d + 0.2, 0.25), mat('telh', (0.6, 0.25, 0.15), 0.8), rot=(0, 0, 0))

def torre_controle(loc):
    co = mat('concreto', (0.75, 0.74, 0.72), 0.9)
    ob = [cil((0, 0, 6), 1.2, 12, co, v=16), cil((0, 0, 12.8), 3.0, 1.6, emissor('vidro', (0.5, 0.9, 1.0), 2.2), v=8), cil((0, 0, 13.9), 3.3, 0.5, co, v=8)]
    return grupo('torre', ob, loc, 0)

def aviao(loc, rot=0.0, esc=1.0, cor=(0.92, 0.92, 0.95), luzes=True):
    m = mat('av', cor, 0.3, metal=0.3)
    ob = [cil((0, 0, 0), 0.6, 7, m, rot=(0, R(90), 0), v=16), esfera((3.5, 0, 0), (0.9, 0.6, 0.6), m), cubo((0.2, 0, -0.2), (1.0, 4.2, 0.08), m),
          cubo((-3.2, 0, 0.9), (0.6, 0.08, 0.9), m), cubo((-3.3, 0, 0.2), (0.5, 1.6, 0.06), m), cubo((3.6, 0, 0.35), (0.4, 0.45, 0.2), mat('vid', (0.1, 0.15, 0.25), 0.1))]
    if luzes:
        ob.append(esfera((0.2, 4.2, -0.2), (0.12,) * 3, emissor('lv', (0.2, 1, 0.3), 40), seg=8)); ob.append(esfera((0.2, -4.2, -0.2), (0.12,) * 3, emissor('lr', (1, 0.1, 0.1), 40), seg=8))
    return grupo('aviao', ob, loc, rot, esc)

def jato(loc, rot=0.0, esc=1.0):
    m = mat('jato', (0.45, 0.48, 0.5), 0.4, metal=0.4)
    ob = [cil((0, 0, 0), 0.5, 7, m, rot=(0, R(90), 0), v=16, r2=0.4), cil((4.2, 0, 0), 0.5, 1.6, m, rot=(0, R(90), 0), v=16, r2=0.0),
          cubo((-0.5, 0, 0), (1.6, 2.8, 0.06), m, rot=(0, 0, 0)), cubo((-3.0, 0, 0.8), (0.7, 0.06, 0.8), m), cubo((2.2, 0, 0.45), (0.8, 0.3, 0.2), mat('cockpit', (0.1, 0.2, 0.3), 0.05)),
          cil((-3.8, 0, 0), 0.38, 0.6, emissor('pos', (1, 0.55, 0.2), 60), rot=(0, R(90), 0), v=16), cil((-4.6, 0, 0), 0.32, 1.6, emissor('chama', (1, 0.45, 0.15), 18, alpha=0.6), rot=(0, R(90), 0), v=16, r2=0.02)]
    ob[-1]['semlinha'] = 1
    return grupo('jato', ob, loc, rot, esc)

def radar_png(path, blips, ang=0.6):
    from PIL import Image, ImageDraw
    W = 512; im = Image.new('RGB', (W, W), (0, 12, 4)); d = ImageDraw.Draw(im)
    for r in range(60, 260, 60): d.ellipse((256 - r, 256 - r, 256 + r, 256 + r), outline=(0, 120, 40), width=2)
    d.line((256, 6, 256, 506), fill=(0, 90, 30), width=1); d.line((6, 256, 506, 256), fill=(0, 90, 30), width=1)
    for k in range(40):
        a = ang - k * 0.012; d.line((256, 256, 256 + 250 * math.cos(a), 256 + 250 * math.sin(a)), fill=(0, max(0, 200 - k * 5), max(0, 70 - k)), width=3)
    for (x, y) in blips: d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(160, 255, 160))
    im.save(path)

def mesa(loc, larg=3.0, prof=1.0, cor=(0.35, 0.22, 0.12), alt=0.95):
    m = mat('mesa', cor, 0.6); x, y, z = loc
    ob = [cubo((x, y, z + alt), (larg / 2, prof / 2, 0.05), m)]
    for sx in (-1, 1):
        for sy in (-1, 1): ob.append(cubo((x + sx * (larg / 2 - 0.1), y + sy * (prof / 2 - 0.1), z + alt / 2), (0.05, 0.05, alt / 2), m))
    return ob

def texto_png(path, linhas, w=900, h=650, fundo=(245, 240, 220), cor=(30, 30, 70), fonte='ComicNeue-Bold.ttf', tam=44, carimbo=None):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (w, h), fundo); d = ImageDraw.Draw(im); f = ImageFont.truetype('/tmp/claude-0/s/600753034898/scratchpad/hq/fonts/' + fonte, tam)
    for i in range(0, h, 52): d.line((0, i + 40, w, i + 40), fill=(200, 205, 225), width=2)
    y = 40
    for l in linhas: d.text((50, y), l, font=f, fill=cor); y += int(tam * 1.25)
    if carimbo:
        g = ImageFont.truetype('/tmp/claude-0/s/600753034898/scratchpad/hq/fonts/Anton-Regular.ttf', 70)
        d.rectangle((w - 420, h - 170, w - 40, h - 60), outline=(200, 20, 20), width=8); d.text((w - 230, h - 115), carimbo, font=g, fill=(200, 20, 20), anchor='mm')
    im.save(path)

def agua(cor=(0.05, 0.18, 0.25), z=0.05, tam=400):
    bpy.ops.mesh.primitive_plane_add(size=tam, location=(0, 0, z)); o = bpy.context.object
    poe(o, mat('agua', cor, 0.08, metal=0.2), liso=False); o['semlinha'] = 1; return o

def canoa(loc, rot=0.0):
    m = mat('canoa', (0.4, 0.24, 0.12), 0.7)
    o = esfera((0, 0, 0.25), (2.2, 0.55, 0.35), m); o2 = cubo((0, 0, 0.55), (2.3, 0.6, 0.25), mat('vazio', (0, 0, 0)))
    md = o.modifiers.new('b', 'BOOLEAN'); md.object = o2; md.operation = 'DIFFERENCE'
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(o2)
    return grupo('carro', [o], loc, rot)

def arquibancada(cx, cy, larg, rot, degraus=14, seed=0):
    from PIL import Image, ImageDraw
    rnd = random.Random(seed); p = f'{TEX}torcida{seed}.png'
    im = Image.new('RGB', (600, 200), (40, 40, 45)); d = ImageDraw.Draw(im)
    for i in range(1700):
        x, y = rnd.randint(0, 600), rnd.randint(0, 200); c = rnd.choice([(230, 230, 230), (20, 20, 20), (200, 30, 30), (240, 240, 240), (30, 30, 30), (230, 200, 160), (120, 80, 50)])
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=c)
    im.save(p); mt = mat_img('torc', p, 0.15)
    ob = []
    for k in range(degraus):
        ob.append(cubo((0, k * 1.4 + 0.7, k * 1.0 + 0.5), (larg / 2, 0.7, 0.5), mt))
    g = grupo('arq', ob, (cx, cy, 0), rot)
    return g

def campo_futebol(loc=(0, 0, 0)):
    from PIL import Image, ImageDraw
    p = f'{TEX}campo.png'
    if not os.path.exists(p):
        im = Image.new('RGB', (1050, 680), (40, 120, 40)); d = ImageDraw.Draw(im)
        for i in range(0, 1050, 75): d.rectangle((i, 0, i + 37, 680), fill=(48, 135, 46))
        L = (235, 235, 235); d.rectangle((20, 20, 1030, 660), outline=L, width=6); d.line((525, 20, 525, 660), fill=L, width=6); d.ellipse((435, 250, 615, 430), outline=L, width=6)
        d.rectangle((20, 180, 180, 500), outline=L, width=6); d.rectangle((870, 180, 1030, 500), outline=L, width=6); im.save(p)
    return plano_img((loc[0], loc[1], 0.03), 105, 68, p, rot=(0, 0, 0))

def refletor(loc, alvo=(0, 0, 0)):
    me = mat('metal', (0.35, 0.35, 0.38), 0.5, metal=0.7)
    ob = [cil((loc[0], loc[1], 12), 0.25, 24, me, v=8), cubo((loc[0], loc[1], 24.5), (1.6, 0.3, 1.0), emissor('refl', (1, 0.97, 0.85), 25))]
    luz_spot((loc[0], loc[1], 24), alvo, (1, 0.97, 0.88), 120000, ang=70, raio=1.0)
    return ob

def bola(loc):
    return move(esfera(loc, (0.22,) * 3, mat('bola', (0.95, 0.95, 0.95), 0.4), seg=16), (0, 0, 0))

def arco(g):
    """põe um arco na mão esquerda do boneco"""
    b = None
    for c in g.children:
        if c.name.startswith('braco_e'): b = c
    bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.03, location=(0, 0, 0)); o = bpy.context.object
    poe(o, mat('arco', (0.4, 0.25, 0.1), 0.6)); o.scale = (0.35, 1, 1); o.rotation_euler = (R(90), 0, 0)
    o.parent = b or g; o.location = (0.2, -0.05, -0.45); return o

def paiol(loc, rot=0.0):
    co = mat('paiolc', (0.55, 0.57, 0.5), 0.95)
    ob = [cubo((0, 0, 1.6), (3, 2.2, 1.6), co), cubo((0, 0, 3.3), (3.3, 2.5, 0.15), mat('laje', (0.4, 0.42, 0.38), 0.9)), cubo((3.02, 0, 1.1), (0.05, 0.7, 1.1), mat('portaferro', (0.25, 0.25, 0.22), 0.5, metal=0.6))]
    return grupo('paiol', ob, loc, rot)

def poste(loc, aceso=True):
    me = mat('poste', (0.3, 0.3, 0.3), 0.6)
    cil((loc[0], loc[1], 3), 0.08, 6, me, v=8)
    l = esfera((loc[0], loc[1], 6.1), (0.25, 0.25, 0.15), emissor('lamp', (1, 0.85, 0.55), 30 if aceso else 0.0), seg=12)
    if aceso: luz_ponto((loc[0], loc[1], 5.9), (1, 0.8, 0.5), 700, 0.3)
    return l

def escada(base, topo, larg=0.8):
    a = Vector(base); b = Vector(topo); m = mat('escada', (0.8, 0.82, 0.86), 0.3, metal=0.7); d = b - a; L = d.length
    ob = []
    for s in (-1, 1):
        c = (a + b) / 2 + Vector((0, s * larg / 2, 0)); o = cil(c, 0.04, L, m, v=8)
        o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ob.append(o)
    for k in range(1, int(L / 0.4)):
        p = a + d * (k * 0.4 / L); ob.append(cil(p, 0.03, larg, m, rot=(R(90), 0, 0), v=6))
    return ob

def ser_cor(loc, rot=0.0, cor=(0.95, 0.5, 0.1), capacete=True, esc=1.0):
    g = ser_capacete(loc, rot, esc)
    for c in g.children:
        if c.data and c.data.materials and c.data.materials[0].name.startswith('macacao'): c.data.materials[0] = mat('macab', cor, 0.6)
        if not capacete and c.data and c.data.materials and c.data.materials[0].name.startswith(('capacete', 'visor')):
            c.data.materials[0] = mat('pelecinza', (0.6, 0.6, 0.62), 0.5)
    return g

def pipa(loc, linha_de):
    m = mat('pipa', (0.95, 0.2, 0.2), 0.6)
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.scale = (0.5, 0.7, 1); o.rotation_euler = (R(80), R(45), 0); poe(o, m, liso=False)
    a = Vector(linha_de); b = Vector(loc); d = b - a
    l = cil((a + b) / 2, 0.008, d.length, mat('linha', (0.9, 0.9, 0.9), 0.5), v=4); l.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); l['semlinha'] = 1
    return [move(o, (0.4, 0, 0.5), bob=0.3), l]

def deitado(loc, rot=0.0, **kw):
    """boneco deitado de costas (terno, máscara de chumbo nos olhos)"""
    g = tonico((0, 0, 0), 0, chapeu=None, bigode=False, camisa=(0.12, 0.12, 0.15), calca_cor=(0.12, 0.12, 0.15), **kw)
    cab = None
    for c in g.children:
        if c.name.startswith('cabeca'): cab = c
    mk = cubo((0.34, 0, 0.38), (0.04, 0.3, 0.09), mat('chumbo', (0.38, 0.38, 0.4), 0.35, metal=0.9), bev=0.02); mk.parent = cab or g
    g.rotation_euler = (0, R(-90), rot); g.location = (loc[0], loc[1], loc[2] + 0.4)
    return g

def telescopio(loc, rot=0.0):
    m = mat('tel', (0.9, 0.9, 0.92), 0.3); p = mat('tripe', (0.15, 0.15, 0.15), 0.5)
    ob = [cil((0, 0, 1.6), 0.16, 1.4, m, rot=(0, R(50), 0), v=16)]
    for a in (0, 2.1, 4.2): ob.append(cil((math.cos(a) * 0.3, math.sin(a) * 0.3, 0.6), 0.03, 1.3, p, rot=(math.sin(a) * 0.3, -math.cos(a) * 0.3, 0), v=6))
    return grupo('tel', ob, loc, rot)

def terra(loc, r=20):
    o = esfera(loc, (r,) * 3, mat('terra', (0.1, 0.3, 0.7), 0.5), seg=64)
    nt = o.data.materials[0].node_tree; b = nt.nodes['Principled BSDF']
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.5; n.inputs['Detail'].default_value = 6
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.47; cr.color_ramp.elements[0].color = (0.05, 0.2, 0.6, 1)
    cr.color_ramp.elements[1].position = 0.5; cr.color_ramp.elements[1].color = (0.15, 0.45, 0.12, 1)
    nt.links.new(n.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    return o

def satelite(loc, esc=0.3, brilho=0):
    m = mat('sat', (0.85, 0.85, 0.88), 0.3, metal=0.8); pn = mat('painel', (0.1, 0.15, 0.4), 0.2, metal=0.5)
    ob = [cubo((0, 0, 0), (0.6, 0.3, 0.1), m), cubo((0, 1.3, 0), (0.5, 0.9, 0.02), pn)]
    if brilho: ob.append(esfera((0, 0, 0), (0.25,) * 3, emissor('satb', (1, 1, 0.95), brilho), seg=8))
    return grupo('sat', ob, loc, 0, esc)


# ---------------- prédios com janelas emissivas (geração procedural) ----------------
def predio_mat(cor, sd):
    m = bpy.data.materials.new('predio'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N['Principled BSDF']; b.inputs['Roughness'].default_value = 0.85
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; L.new(sx.outputs['X'], ad.inputs[0]); L.new(sx.outputs['Y'], ad.inputs[1])
    cx = N.new('ShaderNodeCombineXYZ'); L.new(ad.outputs[0], cx.inputs['X']); L.new(sx.outputs['Z'], cx.inputs['Y'])
    br = N.new('ShaderNodeTexBrick'); br.offset = 0.0
    br.inputs['Scale'].default_value = 3.2; br.inputs['Mortar Size'].default_value = 0.09; br.inputs['Brick Width'].default_value = 0.5; br.inputs['Row Height'].default_value = 0.6
    br.inputs['Color1'].default_value = (1.0, 0.72, 0.35, 1); br.inputs['Color2'].default_value = (0.03, 0.04, 0.06, 1); br.inputs['Bias'].default_value = -0.25 + sd * 0.4
    br.inputs['Mortar'].default_value = (*cor, 1); L.new(cx.outputs[0], br.inputs['Vector'])
    L.new(br.outputs['Color'], b.inputs['Base Color']); L.new(br.outputs['Color'], b.inputs['Emission Color'])
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; L.new(br.outputs['Fac'], inv.inputs[1])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 3.0; L.new(inv.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], b.inputs['Emission Strength'])
    return m

# ---------------- simulação de tráfego: rua, faixas, postes e carros com faróis ----------------
def transito(y=-8.0, x0=-45, x1=45, n=8, seed=5, dur=8.0, larg=7.0, postes=True):
    rnd = random.Random(seed)
    asf = mat('asfalto', (0.07, 0.07, 0.08), 0.55); fx = mat('faixa', (0.95, 0.9, 0.6), 0.5)
    cubo(((x0 + x1) / 2, y, 0.03), ((x1 - x0) / 2 + 10, larg / 2, 0.03), asf)
    for x in range(int(x0) - 10, int(x1) + 10, 4): cubo((x, y, 0.065), (0.9, 0.08, 0.01), fx)
    cubo(((x0 + x1) / 2, y - larg / 2 - 0.8, 0.1), ((x1 - x0) / 2 + 10, 0.8, 0.1), mat('calcada', (0.55, 0.53, 0.5), 0.9))
    cubo(((x0 + x1) / 2, y + larg / 2 + 0.8, 0.1), ((x1 - x0) / 2 + 10, 0.8, 0.1), mat('calcada', (0.55, 0.53, 0.5), 0.9))
    if postes:
        for x in range(int(x0), int(x1) + 1, 14): poste((x, y + larg / 2 + 1.2, 0))
    cores = [(0.8, 0.1, 0.1), (0.1, 0.25, 0.7), (0.9, 0.9, 0.92), (0.1, 0.1, 0.1), (0.85, 0.7, 0.1), (0.3, 0.55, 0.3)]
    fr = emissor('farol', (1, 0.95, 0.8), 25); lt = emissor('lanterna', (1, 0.05, 0.03), 18)
    for i in range(n):
        sent = 1 if i % 2 == 0 else -1; vel = rnd.uniform(7, 11)
        x = rnd.uniform(x0, x1) - sent * vel * dur * 0.5; yy = y - sent * larg / 4
        m = mat('carro', rnd.choice(cores), 0.25, metal=0.6); v = mat('vid', (0.08, 0.1, 0.14), 0.05, metal=0.2); p = mat('pneu', (0.03, 0.03, 0.03), 0.8)
        ob = [cubo((0, 0, 0.7), (2.0, 0.85, 0.4), m, bev=0.15), cubo((-0.2, 0, 1.3), (1.1, 0.78, 0.35), v, bev=0.12)]
        for xx in (-1.3, 1.3):
            for y2 in (-0.85, 0.85): ob.append(cil((xx, y2, 0.38), 0.38, 0.25, p, rot=(math.pi / 2, 0, 0), v=16))
        for y2 in (-0.55, 0.55): ob.append(cubo((2.02, y2, 0.75), (0.03, 0.18, 0.1), fr)); ob.append(cubo((-2.02, y2, 0.8), (0.03, 0.2, 0.08), lt))
        g = grupo('transito', ob, (x, yy, 0), 0 if sent > 0 else math.pi)
        g['mov'] = [sent * vel * dur, 0, 0]
