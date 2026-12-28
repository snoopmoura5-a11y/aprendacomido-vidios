# Animação automática dos planos: câmera, Seu Tonico (fala, cabeça, braços, pernas), vacas, disco, ETs, pessoas, carros.
import bpy, math, random
from mathutils import Vector

def k(o, path, f, v):
    setattr(o, path, v) if not isinstance(v, (tuple, list)) else None
    if isinstance(v, (tuple, list)):
        getattr(o, path)[:] = v
    o.keyframe_insert(path, frame=f)

def tipo(o):
    n = o.name.split('.')[0]; return n

def aplica(N, fps, efe, env=None, seed=0):
    """N = número de quadros do plano. env = abertura da boca por quadro (fala do narrador)."""
    rnd = random.Random(seed); s = bpy.context.scene
    s.frame_start = 1; s.frame_end = N; s.render.fps = fps
    T = lambda f: (f - 1) / fps
    cam = s.camera
    # ---- câmera: aproxima devagar e desliza de lado
    alvo = efe.get('alvo')
    p0 = cam.location.copy(); fw = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1)); lado = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0))
    mov = efe.get('cam', 'aproxima'); A = efe.get('cam_amt', 1.0)
    alv = Vector(cam.get('alvo', (p0 + fw * 10)[:])); Dd = min((alv - p0).length, 12) * A
    q0 = cam.rotation_euler.copy()
    for f in range(1, N + 1, 2):
        u = (f - 1) / max(1, N - 1); e = u * u * (3 - 2 * u)
        if mov == 'aproxima': cam.location = p0 + fw * (e * 0.14 * Dd) + lado * (e * 0.05 * Dd)
        elif mov == 'afasta': cam.location = p0 + fw * ((1 - e) * 0.14 * Dd) + lado * (e * 0.04 * Dd)
        elif mov == 'lado': cam.location = p0 + lado * ((e - 0.5) * 0.22 * Dd)
        elif mov == 'sobe': cam.location = p0 + Vector((0, 0, e * 0.15 * Dd)) + fw * (e * 0.05 * Dd)
        elif mov == 'orbita':
            ang = (e - 0.5) * 0.35; v = p0 - alv
            v = Vector((v.x * math.cos(ang) - v.y * math.sin(ang), v.x * math.sin(ang) + v.y * math.cos(ang), v.z)); cam.location = alv + v
        else: cam.location = p0
        if mov in ('lado', 'orbita', 'sobe'):
            d = alv - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); cam.keyframe_insert('rotation_euler', frame=f)
        if efe.get('tremor') and T(f) < 1.0:
            a = (1.0 - T(f)) * 0.08; cam.location += Vector((math.sin(f * 2.1) * a, 0, math.cos(f * 1.7) * a))
        cam.keyframe_insert('location', frame=f)
    for o in list(bpy.data.objects):
        n = tipo(o)
        if n == 'tonico': anima_tonico(o, N, fps, efe, env, rnd)
        elif n == 'vaca': anima_vaca(o, N, fps, efe, rnd)
        elif n == 'disco': anima_disco(o, N, fps, efe, rnd)
        elif n == 'et': anima_et(o, N, fps, rnd)
        elif n == 'pessoa': anima_pessoa(o, N, fps, rnd)
        elif n == 'carro': anima_carro(o, N, fps, efe)
        elif n == 'duende': anima_et(o, N, fps, rnd)
        elif n == 'ser': anima_pessoa(o, N, fps, rnd)
        elif n == 'ovo': anima_disco(o, N, fps, efe, rnd, gira=False)
        elif n == 'chumbo': anima_disco(o, N, fps, efe, rnd, gira=False)
    anima_generico(N, fps)
    arr = efe.get('arrasta')
    if arr:
        vel = Vector((arr[0], arr[1], 0))
        for o in list(bpy.data.objects):
            if o.parent is None and (o.name.split('.')[0] in ('trator', 'carro') or o.type == 'LIGHT' and o.data.type == 'SPOT'):
                p0 = o.location.copy()
                for f in range(1, N + 1, 3):
                    u = (f - 1) / max(1, N - 1); o.location = p0 + vel * u + Vector((0, 0, 0.02 * math.sin(f * 1.3)))
                    o.keyframe_insert('location', frame=f)
    for o in bpy.data.objects:
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, 'fcurves') else []:
                for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'

def desl(o, u, t):
    m = o.get('mov')
    if not m: return Vector((0, 0, 0))
    b = o.get('bob', 0.0)
    return Vector(tuple(m)) * u + Vector((0, 0, b * math.sin(t * 2.0 + len(o.name))))

TRATADOS = ('tonico', 'vaca', 'disco', 'et', 'pessoa', 'carro', 'duende', 'ser', 'ovo', 'chumbo')

def anima_generico(N, fps):
    for o in list(bpy.data.objects):
        if o.get('mov') is None or o.name.split('.')[0] in TRATADOS: continue
        p0 = o.location.copy()
        for f in range(1, N + 1, 2):
            t = (f - 1) / fps; u = (f - 1) / max(1, N - 1)
            o.location = p0 + desl(o, u, t); o.keyframe_insert('location', frame=f)

def filho(g, nome):
    for c in g.children:
        if c.name.split('.')[0] == nome: return c
    return None

def anima_tonico(g, N, fps, efe, env, rnd):
    narr = g.get('sentado', 0) == 1 and 'cadeira' in bpy.data.objects
    cab = filho(g, 'cabeca'); be = filho(g, 'braco_e'); bd = filho(g, 'braco_d'); pe = filho(g, 'perna_e'); pd = filho(g, 'perna_d')
    boca = None
    if cab:
        for c in cab.children:
            if c.name.startswith('boca'): boca = c
    anda = efe.get('anda') if not narr else None
    bs = boca.scale.copy() if boca is not None else None
    p0 = g.location.copy(); r0 = g.rotation_euler.z; ph = rnd.random() * 6
    for f in range(1, N + 1):
        t = (f - 1) / fps; u = (f - 1) / max(1, N - 1)
        fala = narr and env is not None
        if cab:
            if fala:
                a = env[min(len(env) - 1, f - 1)]
                cab.rotation_euler = (0.04 * math.sin(t * 2.3 + ph), 0.06 * math.sin(t * 3.1) * a + 0.03, 0.12 * math.sin(t * 0.9 + ph))
            else:
                cab.rotation_euler = (0, 0.03 * math.sin(t * 1.3), 0.25 * math.sin(t * 0.7 + ph))
            cab.keyframe_insert('rotation_euler', frame=f)
        if boca is not None:
            a = env[min(len(env) - 1, f - 1)] if (fala and env is not None) else (0.25 if efe.get('grita') else 0.0)
            if efe.get('grita') and not narr: a = 0.6 + 0.4 * abs(math.sin(t * 9))
            boca.scale = (bs.x, bs.y * (0.9 + 0.2 * a), bs.z * (0.3 + 1.6 * a)); boca.keyframe_insert('scale', frame=f)
        if anda:
            dx, dy = anda; e = u
            g.location = p0 + Vector((dx * e, dy * e, 0.06 * abs(math.sin(t * 7)))) + desl(g, u, t)
            sw = 0.5 * math.sin(t * 7)
            if pe: pe.rotation_euler = (0, sw, 0); pe.keyframe_insert('rotation_euler', frame=f)
            if pd: pd.rotation_euler = (0, -sw, 0); pd.keyframe_insert('rotation_euler', frame=f)
            if be and not efe.get('lanterna_fixa'): be.rotation_euler = (0, -sw * 0.7, 0); be.keyframe_insert('rotation_euler', frame=f)
            if bd: bd.rotation_euler = (0, sw * 0.7, 0); bd.keyframe_insert('rotation_euler', frame=f)
        else:
            arr = efe.get('arrasta') if not narr or 'cadeira' not in bpy.data.objects else None
            off = Vector((arr[0], arr[1], 0)) * u if efe.get('arrasta') else Vector((0, 0, 0))
            g.location = p0 + off + desl(g, u, t) + Vector((0, 0, 0.015 * math.sin(t * 2.2 + ph))); 
            if bd and (narr or efe.get('acena')):
                bd.rotation_euler = (0.35 * math.sin(t * 3.0) if (narr and fala) else 0.25 * math.sin(t * 4), 0, 0); bd.keyframe_insert('rotation_euler', frame=f)
            if be and efe.get('varre'):
                g.rotation_euler.z = r0 + 0.25 * math.sin(t * 1.2); g.keyframe_insert('rotation_euler', frame=f)
        g.keyframe_insert('location', frame=f)

def anima_vaca(g, N, fps, efe, rnd):
    p0 = g.location.copy(); r0 = g.rotation_euler.copy(); ph = rnd.random() * 6; sobe = p0.z > 1.0 or efe.get('vaca_sobe')
    for f in range(1, N + 1):
        t = (f - 1) / fps; u = (f - 1) / max(1, N - 1)
        if sobe:
            g.location = p0 + Vector((0, 0, (efe.get('vaca_sobe', 1.2)) * u + 0.15 * math.sin(t * 2)))
            g.rotation_euler = (r0.x + 0.15 * math.sin(t * 1.3), r0.y + 0.12 * math.sin(t * 1.1), r0.z + 0.6 * u)
        elif efe.get('vaca_desce'):
            g.location = p0 + Vector((0, 0, max(0, 2.5 * (1 - u * 1.4))))
            g.rotation_euler = (r0.x, r0.y, r0.z + 0.3 * (1 - u))
        else:
            g.location = p0 + Vector((0, 0, 0.03 * abs(math.sin(t * 2 + ph))))
            g.rotation_euler = (r0.x, r0.y, r0.z + 0.08 * math.sin(t * 0.8 + ph))
        g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_euler', frame=f)

def anima_disco(g, N, fps, efe, rnd, gira=True):
    p0 = g.location.copy(); r0 = g.rotation_euler.copy()
    for f in range(1, N + 1):
        t = (f - 1) / fps; u = (f - 1) / max(1, N - 1)
        dz = 0.35 * math.sin(t * 1.8)
        if efe.get('disco_vai'): p = p0 + Vector((u * u * 18, u * u * 10, u * u * 14))
        elif efe.get('disco_chega'): p = p0 + Vector(((1 - u) ** 2 * -14, (1 - u) ** 2 * 12, (1 - u) ** 2 * 10))
        else: p = p0 + Vector((0.4 * math.sin(t * 0.7), 0, dz))
        g.location = p + desl(g, u, t); g.keyframe_insert('location', frame=f)
        if gira: g.rotation_euler = (r0.x + 0.05 * math.sin(t * 1.4), r0.y, r0.z + t * 1.5); g.keyframe_insert('rotation_euler', frame=f)

def anima_et(g, N, fps, rnd):
    p0 = g.location.copy(); ph = rnd.random() * 6; r0 = g.rotation_euler.z
    for f in range(1, N + 1):
        t = (f - 1) / fps
        u = (f - 1) / max(1, N - 1)
        g.location = p0 + desl(g, u, t) + Vector((0, 0, 0.12 * abs(math.sin(t * 3 + ph)))); g.rotation_euler.z = r0 + 0.25 * math.sin(t * 1.5 + ph)
        g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_euler', frame=f)

def anima_pessoa(g, N, fps, rnd):
    p0 = g.location.copy(); ph = rnd.random() * 6; r0 = g.rotation_euler.z
    for f in range(1, N + 1, 2):
        t = (f - 1) / fps
        u = (f - 1) / max(1, N - 1)
        if g.get('mov'):
            g.location = p0 + desl(g, u, t) + Vector((0, 0, 0.07 * abs(math.sin(t * 9 + ph)))); g.rotation_euler.z = r0
        else:
            g.location = p0 + Vector((0, 0, 0.02 * math.sin(t * 2.5 + ph))); g.rotation_euler.z = r0 + 0.35 * math.sin(t * 0.6 + ph)
        g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_euler', frame=f)

def anima_carro(g, N, fps, efe):
    p0 = g.location.copy(); rz = g.rotation_euler.z; d = efe.get('carro_anda', 0)
    for f in (1, N):
        u = (f - 1) / max(1, N - 1)
        g.location = p0 + Vector((math.cos(rz) * d * u, math.sin(rz) * d * u, 0)) + desl(g, u, 0); g.keyframe_insert('location', frame=f)
