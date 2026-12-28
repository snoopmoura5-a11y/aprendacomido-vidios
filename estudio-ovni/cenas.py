# Planos (quadros) dos três causos. Cada função monta a cena e a câmera.
import math, random
import cena as C
R = math.radians

def varanda(boca='aberta', olhos='normal', braco=False, extra=None, lua=True):
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 0, 0))
    C.cadeira_balanco((-1.2, -4.4, 0.24), rot=R(-70))
    C.tonico((-1.2, -4.4, 0.24), rot=R(-70), sentado=True, boca=boca, olhos=olhos, braco_cima=braco)
    C.lampiao((1.3, -3.4, 2.3))
    C.luz_ponto((3, -10, 3), (0.7, 0.75, 1.0), 260, 2)
    for x in (-9, 9): C.arvore((x, 6, 0), 1.3, seed=x)
    if extra: extra()
    C.camera((2.2, -10.5, 2.4), (-0.9, -4.4, 1.85), lente=42)

# ------------------------------------------------------------------ 1) O DESENHO NO TRIGO
CIRC = [(0, 0, 0, 3.2), (0, 0, 5.2, 6.4), (9.5, 0, 0, 1.6), (-9.5, 0, 0, 1.6), (0, 9.5, 0, 1.6), (0, -9.5, 0, 1.6),
        (6.7, 6.7, 0, 1.0), (-6.7, 6.7, 0, 1.0), (6.7, -6.7, 0, 1.0), (-6.7, -6.7, 0, 1.0)]

def t_outubro():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.trigo(6, 16, 30, 18, seed=1)
    C.casa((-9, -4, 0), rot=R(25))
    C.tonico((-4.5, -9, 0), rot=R(15), olhos='arregalado', lanterna=True)
    C.vaca((1.5, -6.5, 0), rot=R(160)); C.vaca((4, -5, 0), rot=R(200), cabeca_baixa=True)
    C.cerca((-2, -3.5), (12, -3.5), eletrica=False)
    C.capim(900, 25)
    for x in range(-16, 30, 7): C.arvore((x, 32, 0), 1.3, seed=x)
    C.camera((-2, -17.5, 2.2), (-0.5, -5, 1.6), lente=32)

def t_luz():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.trigo(0, 14, 34, 18, seed=2)
    C.disco((0, 16, 7.5), esc=1.1, feixe=False)
    C.tonico((-2.5, -3, 0), rot=R(70), lanterna=True)
    C.capim(700, 18)
    for x in range(-24, 26, 8): C.arvore((x, 30, 0), 1.3, seed=x + 3)
    C.camera((-7, -9, 2.2), (0, 14, 5.5), lente=32)

def t_zumbido():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.trigo(0, 8, 30, 20, seed=3)
    C.disco((0, 9, 6.5), esc=1.2, feixe=True, feixe_alt=6.2)
    C.capim(500, 14)
    C.camera((5, -10, 1.6), (0, 8, 4.0), lente=30)

def t_desenho():
    C.ceu_dia(); C.chao(cor=(0.2, 0.42, 0.12)); C.montanhas(cor=(0.2, 0.36, 0.2))
    C.trigo(0, 0, 34, 34, dens=1.6, circulos=CIRC, seed=4)
    C.casa((-26, -16, 0), rot=R(30))
    C.camera((0, -24, 24), (0, 1, 0), lente=32)

def t_turistas():
    C.ceu_dia(); C.chao(cor=(0.2, 0.42, 0.12)); C.montanhas(cor=(0.2, 0.36, 0.2))
    C.trigo(0, 6, 40, 30, dens=1.8, circulos=CIRC, seed=5)
    rnd = random.Random(7); cores = [(0.85, 0.2, 0.2), (0.2, 0.5, 0.9), (0.95, 0.75, 0.2), (0.3, 0.7, 0.35), (0.6, 0.3, 0.7), (0.95, 0.5, 0.15), (0.9, 0.9, 0.9)]
    for i in range(16):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(3.5, 5.0)
        C.pessoa((math.cos(a) * d, 6 + math.sin(a) * d - 1, 0), rot=a + math.pi, camisa=cores[i % 7], celular=(i % 3 == 0), seed=i,
                 pele=[(0.8, 0.55, 0.4), (0.55, 0.35, 0.22), (0.95, 0.75, 0.6), (0.4, 0.25, 0.15)][i % 4])
    C.carro((-15, -9, 0), rot=R(10)); C.carro((-9, -12, 0), rot=R(-15), cor=(0.15, 0.3, 0.75)); C.carro((-21, -6, 0), rot=R(30), cor=(0.9, 0.9, 0.9))
    C.capim(900, 22, cor=(0.25, 0.5, 0.14))
    C.camera((5, -10, 4.5), (0, 4, 1.0), lente=32)

def t_professor():
    C.ceu_dia(); C.chao(cor=(0.2, 0.42, 0.12)); C.montanhas(cor=(0.2, 0.36, 0.2))
    C.trigo(0, 0, 30, 30, dens=2.0, circulos=CIRC, seed=6)
    C.tonico((0.8, -0.6, 0.06), rot=R(-110), olhos='normal', boca='fechada')
    C.pessoa((3.2, 2.0, 0.06), rot=R(-160), camisa=(0.95, 0.95, 0.95), cabelo=(0.6, 0.6, 0.6), seed=1)
    C.pessoa((-2.0, 2.4, 0.06), rot=R(-40), camisa=(0.15, 0.15, 0.15), seed=2)
    C.camera((2, -10, 3.2), (0.6, 1, 1.3), lente=40)

def t_chapeuzinho():
    import bpy
    C.ceu_dia(sol=3.0); C.chao(cor=(0.2, 0.42, 0.12)); C.montanhas(cor=(0.2, 0.36, 0.2))
    C.trigo(0, 0, 22, 22, dens=2.4, circulos=CIRC, seed=7)
    pa = C.mat('palha3', (0.88, 0.74, 0.42), 0.8); fa = C.mat('faixa3', (0.45, 0.12, 0.08), 0.7)
    C.cil((0, 0, 0.1), 0.32, 0.025, pa, v=32); C.cil((0, 0, 0.19), 0.15, 0.17, pa, v=24, r2=0.13); C.cil((0, 0, 0.13), 0.155, 0.04, fa, v=24)
    pr = C.mat('furo', (0.03, 0.02, 0.01), 0.9)
    for s in (-1, 1): C.cil((0, s * 0.07, 0.27), 0.025, 0.02, pr, v=12)
    C.camera((0.9, -1.5, 1.1), (0, 0, 0.12), lente=45)

# ------------------------------------------------------------------ 2) AS LUZES DAS SETE
LUZ3 = [((1, 0.15, 0.1), (-6, 60, 30)), ((0.2, 0.4, 1), (2, 62, 34)), ((1, 1, 1), (9, 58, 29))]

def l_serra(alt=1.0):
    C.ceu_noite(); C.chao(); C.montanhas(dist=150, alt=30)
    for cor, (x, y, z) in LUZ3: C.orb((x * 0.8, y * 0.7, z * 0.55 * alt), cor, 80, 1.7, luz=0)
    C.casa((-10, 6, 0), rot=R(15))
    C.cerca((-3, -2), (14, -2))
    C.capim(900, 25)
    for x in range(-22, 30, 9): C.arvore((x, 30, 0), 1.4, seed=x)
    C.camera((0, -14, 2.0), (1, 40, 12), lente=28)

def l_danca():
    C.ceu_noite(); C.chao(); C.montanhas(dist=150, alt=30)
    pos = [(-10, 58, 36), (0, 62, 26), (10, 60, 38)]
    for (cor, _), p in zip(LUZ3, pos):
        C.orb(p, cor, 60, 0.9, luz=0)
        for k in range(1, 7):  # rastro
            C.orb((p[0] - k * 1.3, p[1], p[2] - math.sin(k * 0.7) * 2), cor, 60 / (k + 1), 0.9 - k * 0.1, luz=0)
    C.tonico((-1.5, -2, 0), rot=R(80), olhos='arregalado', boca='aberta')
    C.vaca((2.4, -0.5, 0), rot=R(90))
    C.cerca((-6, 0.8), (8, 0.8))
    C.capim(800, 22)
    C.camera((-0.2, -9.5, 1.4), (1, 30, 12), lente=26)

def l_telefone():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 0, 0))
    C.tonico((-1.0, -4.6, 0.24), rot=R(-60), telefone=True, boca='aberta', olhos='normal')
    C.lampiao((1.3, -3.4, 2.3))
    C.luz_ponto((3, -10, 3), (0.7, 0.75, 1.0), 200, 2)
    C.camera((2.2, -9.5, 2.5), (-0.9, -4.5, 2.0), lente=45)

def l_subida():
    C.ceu_noite(); C.chao(ondas=2.5); C.montanhas(dist=60, alt=24)
    C.tonico((0, 0, 0), rot=R(95), lanterna=True)
    for i in range(6): C.arvore((-6 + i * 3.4, 6 + (i % 2) * 3, 0), 1.0 + (i % 3) * 0.2, seed=i, cor=(0.05, 0.18, 0.06))
    C.moita((4, -2, 0), 0.8, seed=2); C.moita((-4, 1, 0), 0.9, seed=3)
    for cor, (x, y, z) in LUZ3: C.orb((x * 0.4, 40 + y * 0.1, 20 + z * 0.2), cor, 60, 0.7, luz=0)
    C.capim(600, 15)
    C.camera((-2.6, -3.6, 1.5), (0.3, 0.8, 1.6), lente=30)

def l_cara():
    C.ceu_noite(); C.chao(); C.montanhas(dist=80)
    C.tonico((0, 0, 0), rot=R(90), lanterna=False, olhos='arregalado', boca='aberta')
    for cor, p in zip([c for c, _ in LUZ3], [(-0.9, 1.5, 2.4), (0.25, 1.9, 2.75), (1.0, 1.4, 2.0)]):
        C.orb(p, cor, 30, 0.28, luz=120)
    C.capim(400, 10)
    C.camera((1.2, 6.5, 2.3), (0, 0, 1.9), lente=38)

def l_ets():
    C.ceu_noite(); C.chao(); C.montanhas(dist=80)
    cores = [c for c, _ in LUZ3]
    for i, (x, s) in enumerate([(-1.3, 'lanterna'), (0, 'camera'), (1.3, 'lanterna')]):
        C.et((x, 0, 0), rot=R(-90 + (x * 12)), esc=1.2, segura=s)
        if s == 'lanterna':
            C.orb((x + 0.3 * (1 if x < 0 else -1) * 0, -0.4, 0.72), cores[i], 12, 0.1, luz=40)
    C.luz_ponto((0, -3, 2.5), cores[1], 120, 1); C.luz_ponto((-2, -2, 1.5), cores[0], 60, 1); C.luz_ponto((2, -2, 1.5), cores[2], 60, 1)
    C.capim(400, 10)
    C.camera((0.2, -4.8, 1.25), (0, 0, 1.0), lente=34)

def l_vista():
    C.ceu_noite(); C.chao(); C.montanhas(dist=180)
    C.casa((-3, 42, 0), rot=R(10)); C.celeiro((12, 46, 0), rot=R(-10))
    C.luz_ponto((-3, 36, 3), (1, .7, .35), 1500, 1)
    C.cil((0, 0, 0), 12, 16, C.mat('morro', (0.1, 0.22, 0.08), 1.0), v=24, r2=4)
    C.et((-1.2, -0.5, 8), rot=R(80), esc=1.2, segura='camera'); C.et((0.9, 0.2, 8), rot=R(95), esc=1.2, segura='lanterna')
    C.camera((-2.6, -5.0, 10.6), (0, 40, 0), lente=30)

def l_pisca(boca='sorriso'):
    C.ceu_noite(); C.chao(); C.montanhas(dist=150, alt=30)
    C.casa((0, 0, 0))
    C.tonico((2.2, -6.6, 0.0), rot=R(120), lanterna=True, boca=boca, olhos='normal')
    for cor, (x, y, z) in LUZ3: C.orb((x * 0.6 - 4, y * 0.5, z * 0.5), cor, 80, 1.3, luz=0)
    C.lampiao((1.3, -3.4, 2.3))
    C.luz_ponto((5, -11, 3), (0.7, 0.75, 1.0), 300, 2)
    C.capim(500, 18)
    C.camera((6.2, -11.5, 1.7), (0, 4, 4.5), lente=26)

# ------------------------------------------------------------------ 3) A NOITE QUE A CERCA APAGOU
def c_gado():
    C.ceu_noite(); C.chao(); C.montanhas()
    for i, (x, y, r) in enumerate([(-3, 6, 20), (1, 8, 140), (4, 5, 210), (-6, 9, 300), (7, 9, 60)]):
        C.vaca((x, y, 0), rot=R(r))
    C.cerca((-12, 1), (12, 1), eletrica=True)
    C.casa((-14, -8, 0), rot=R(40))
    C.tonico((-6.5, -4.5, 0), rot=R(25), lanterna=True, olhos='arregalado')
    C.capim(1200, 25)
    C.camera((-3, -14, 2.4), (-1, 4, 1.4), lente=30)

def c_fio():
    import bpy
    C.ceu_noite(); C.chao(); C.montanhas()
    C.cerca((-4, 0), (4, 0), eletrica=True)
    # trecho derretido e retorcido
    q = C.emissor('brasa', (1.0, 0.35, 0.05), 14)
    for i in range(10):
        a = i * 0.55; C.cil((0.2 + i * 0.09, -0.05 + math.sin(a) * 0.12, 0.8 + math.cos(a) * 0.12), 0.025, 0.14, q, rot=(a, R(80), 0), v=6)
    for i in range(14):
        rr = random.Random(i); C.orb((0.6 + rr.uniform(-.6, .6), -0.2 + rr.uniform(-.3, .3), 0.85 + rr.uniform(-.3, .5)), (1, .8, .3), 40, 0.025, luz=0)
    C.luz_ponto((0.6, -0.5, 0.9), (1, .5, .2), 80, 0.2)
    C.luz_spot((-0.3, -1.8, 1.0), (0.6, 0, 0.85), (1, .95, .8), 120, ang=35)
    C.capim(400, 8)
    C.camera((-1.2, -3.2, 1.25), (0.5, 0, 0.85), lente=40)

def c_mato():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.moita((0, 3, 0), 1.6, olhos=[(-0.8, 1.3), (1.0, 0.8)], seed=4); C.moita((-4, 4, 0), 1.3, seed=5); C.moita((4, 5, 0), 1.4, seed=6)
    for i in range(5): C.arvore((-8 + i * 4, 9 + (i % 2) * 2, 0), 1.3, seed=i + 10, cor=(0.04, 0.14, 0.05))
    C.tonico((-3.2, -0.5, 0), rot=R(15), lanterna=True, olhos='arregalado')
    C.luz_spot((-2.4, -0.3, 1.8), (0, 2, 1), (1, .95, .8), 200, ang=30)
    C.capim(600, 12)
    C.camera((2.8, -7.5, 1.6), (-1, 1.5, 1.4), lente=32)

def c_morro():
    C.ceu_noite(); C.chao(); C.montanhas(dist=120)
    g = C.cil((0, 50, -12), 30, 30, C.mat('morro2', (0.06, 0.15, 0.06), 1.0), v=24, r2=10)
    for i in range(7): C.arvore((-14 + i * 4.5, 56, 3), 1.5, seed=i + 20, cor=(0.04, 0.14, 0.05))
    C.disco((0, 48, 12), esc=2.0, feixe=False)
    C.orb((0, 48, 9), (0.7, 1, 0.8), 15, 4.0, luz=0)
    for i, (x, y, r) in enumerate([(-4, 6, 20), (1, 9, 140), (5, 5, 210)]): C.vaca((x, y, 0), rot=R(r))
    C.luz_ponto((0, 30, 10), (0.6, 1, 0.8), 30000, 5)
    C.capim(1200, 30)
    C.camera((0, -12, 2.5), (0, 40, 8), lente=26)

def c_flutua():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.disco((0, 4, 10), esc=1.3, feixe=True, feixe_alt=9.8)
    v = C.vaca((0, 4, 3.4), rot=R(30)); v.rotation_euler = (R(10), R(-15), R(30))
    C.capim(900, 20)
    C.camera((3, -9, 1.5), (0, 4, 5.0), lente=28)

def c_corre():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.disco((7, 6, 10), esc=1.3, feixe=True, feixe_alt=9.8)
    v = C.vaca((7, 6, 4.5), rot=R(80)); v.rotation_euler = (R(-8), R(10), R(80))
    t = C.tonico((-2.5, 0, 0), rot=R(10), chapeu_na_mao=True, boca='aberta', olhos='arregalado'); t.rotation_euler = (0, R(12), R(10))
    C.luz_ponto((-1, -4, 3), (0.7, 0.8, 1), 150, 1)
    C.capim(900, 20)
    C.camera((0.5, -11, 2.2), (2.5, 2, 3.6), lente=28)

def c_desce():
    C.ceu_noite(); C.chao(); C.montanhas()
    d = C.disco((-14, 30, 26), esc=0.9, feixe=False); d.rotation_euler = (R(12), 0, 0)
    C.vaca((0, 4, 0), rot=R(200))
    C.capim(900, 20)
    C.camera((3.5, -4, 1.3), (-2, 8, 5), lente=28)

def c_leite():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.celeiro((0, 8, 0))
    C.vaca((-2.2, 2.5, 0), rot=R(-20))
    C.balde((0.6, 0, 0.38))
    C.tonico((2.2, 0.4, 0), rot=R(160), olhos='arregalado', boca='aberta')
    C.luz_ponto((0, 3.5, 4.5), (1, .75, .4), 200, 1)
    C.capim(500, 12)
    C.camera((0.8, -5.2, 2.1), (0.2, 0.6, 0.9), lente=32)


def t_trote():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.trigo(0, 8, 30, 16, seed=8)
    c = C.carro((-4, -1.5, 0), rot=R(15), cor=(0.75, 0.75, 0.72))
    for s in (-1, 1):
        C.orb((-4 + 2.05 * math.cos(R(15)) - s * 0.55 * math.sin(R(15)), -1.5 + 2.05 * math.sin(R(15)) + s * 0.55 * math.cos(R(15)), 0.75), (1, 0.95, 0.75), 30, 0.13, luz=0)
    C.luz_spot((-1.6, -0.6, 0.9), (6, 2, 0), (1, .95, .8), 900, ang=50, raio=0.2)
    C.pessoa((2.5, 1.2, 0), rot=R(-150), camisa=(0.2, 0.3, 0.6), seed=3); C.pessoa((4.2, 0.6, 0), rot=R(170), camisa=(0.5, 0.15, 0.1), seed=4)
    C.cil((3.4, 0.9, 1.15), 0.015, 1.7, C.mat('corda', (0.85, 0.75, 0.5), 0.9), rot=(0, R(90), R(-20)), v=6)
    C.capim(700, 18)
    C.camera((-9, -9, 3.2), (1, 2, 1), lente=30)

# ================================================================== CASOS REAIS DO MUNDO
DESERTO = (0.62, 0.46, 0.28); SERRA_D = (0.5, 0.33, 0.22)
def arbusto(loc, esc=0.6, seed=0):
    rnd = random.Random(seed); m = C.mat('arbusto', (0.35, 0.38, 0.18), 0.9)
    for i in range(3): C.esfera((loc[0] + rnd.uniform(-.3, .3), loc[1] + rnd.uniform(-.3, .3), 0.3 * esc), (esc * rnd.uniform(.5, .8),) * 3, m, seg=10)

def deserto(dia=True):
    if dia: C.ceu_dia(top=(0.3, 0.55, 0.95), hor=(0.95, 0.85, 0.7))
    else: C.ceu_noite()
    C.chao(cor=DESERTO, ondas=0.6); C.montanhas(cor=SERRA_D, dist=140)
    rnd = random.Random(3)
    for i in range(40):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(6, 60); arbusto((math.cos(a) * d, math.sin(a) * d + 10, 0), rnd.uniform(.4, .8), seed=i)

BRAZEL = dict(camisa=(0.75, 0.7, 0.55), chapeu='cowboy', bigode=False, calca_cor=(0.25, 0.25, 0.3))
SOLD = dict(camisa=(0.38, 0.42, 0.25), chapeu='quepe', bigode=False, calca_cor=(0.38, 0.42, 0.25))

# ---------- ROSWELL 1947
def r_destrocos():
    deserto(); C.destrocos(0, 4, 7, 90)
    C.tonico((-1.5, -0.5, 0), rot=R(60), olhos='arregalado', **BRAZEL)
    C.cerca((-12, 12), (12, 12))
    C.camera((-4.5, -6.5, 2.4), (0.5, 3, 0.4), lente=30)

def r_xerife():
    deserto()
    C.carro((-2, 1.5, 0), rot=R(10), cor=(0.3, 0.35, 0.25))
    C.tonico((1.2, -0.6, 0), rot=R(170), boca='aberta', **BRAZEL)
    C.tonico((-0.6, -1.2, 0), rot=R(-10), olhos='normal', camisa=(0.75, 0.65, 0.4), chapeu='cowboy', bigode='preto', calca_cor=(0.2, 0.2, 0.22))
    cubo = C.cubo((5, 6, 2), (3, 2.5, 2), C.mat('delegacia', (0.85, 0.8, 0.7), 0.8))
    C.cubo((5, 3.45, 3.3), (1.2, 0.06, 0.35), C.mat('placa', (0.15, 0.2, 0.4), 0.6))
    C.camera((3.5, -7, 1.9), (0.2, 0, 1.5), lente=34)

def r_militares():
    deserto(); C.destrocos(0, 3, 6, 80, seed=4)
    for i, (x, y, r) in enumerate([(-2, 2, 30), (1.5, 4, 200), (3, 1, 140), (-0.5, 5.5, -60)]):
        C.tonico((x, y, 0), rot=R(r), **SOLD)
    C.carro((-7, 6, 0), rot=R(70), cor=(0.38, 0.42, 0.25))
    C.camera((-2, -9, 3.5), (0.5, 3, 0.8), lente=30)

def r_teoria():
    deserto(dia=False)
    d = C.disco((0, 8, 1.0), esc=1.1, feixe=False, luzes=True); d.rotation_euler = (R(18), R(-10), 0)
    C.destrocos(-2, 5, 4, 40, seed=6)
    C.et((3.6, 4, 0), rot=R(-120), esc=1.3)
    for i in range(6): C.orb((random.Random(i).uniform(-1, 1), 8 + random.Random(i + 9).uniform(-1, 1), 2 + i * 0.7), (0.4, 0.4, 0.42), 0.3, 0.6 + i * 0.15, luz=0)
    C.camera((5, -6, 2.4), (0.5, 7, 1.5), lente=30)

def r_mogul():
    deserto()
    C.baloes((0, 30, 8), 12)
    C.cerca((-12, 6), (12, 6))
    C.tonico((-1.5, 0, 0), rot=R(80), **BRAZEL)
    C.camera((-4, -8, 1.4), (0, 28, 14), lente=28)

# ---------- KELLY-HOPKINSVILLE 1955
def k_poco():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((-8, 2, 0), rot=R(15))
    C.cil((-1, -1, 0.45), 0.7, 0.9, C.mat('poco', (0.55, 0.5, 0.45), 0.9), v=20)
    C.tonico((-0.8, -2.2, 0), rot=R(70), olhos='arregalado', boca='aberta', camisa=(0.85, 0.85, 0.82), chapeu=None, bigode=False)
    for x in range(4, 26, 5): C.arvore((x, 14, 0), 1.4, seed=x)
    C.orb((12, 30, 14), (0.7, 0.9, 1), 80, 0.8, luz=0)
    for k in range(1, 8): C.orb((12 + k * 1.4, 30, 14 + k * 1.1), (0.7, 0.9, 1), 50 / (k + 1), 0.7 - k * 0.07, luz=0)
    C.capim(800, 20)
    C.camera((-4, -9, 1.8), (4, 12, 5), lente=28)

def k_janela():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 0, 0))
    C.duende((-2.5, -3.5, 1.15), rot=R(90), esc=0.9); C.duende((2.5, -3.6, 1.15), rot=R(100), esc=0.85)
    C.duende((0.6, -5.6, 0.24), rot=R(-90), esc=1.0)
    C.capim(500, 14)
    C.camera((-1, -12.5, 1.6), (0.3, -3, 1.7), lente=32)

def k_bang():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 0, 0), rot=R(10))
    for i, (x, y) in enumerate([(-6, -9), (4, -10), (7, -6), (-8, -5)]): C.duende((x, y, 0), rot=R(90 + i * 30), esc=0.9)
    for i in range(5): C.orb((random.Random(i).uniform(-3, 3), -5.5, random.Random(i + 3).uniform(1, 2.5)), (1, .8, .3), 60, 0.12, luz=200)
    C.capim(800, 18)
    C.camera((2, -20, 3.5), (0, -3, 1.6), lente=30)

def k_delegacia():
    C.ceu_noite(); C.chao(cor=(0.2, 0.2, 0.22), ondas=0)
    C.cubo((0, 6, 2.5), (6, 2.5, 2.5), C.mat('predio', (0.75, 0.7, 0.6), 0.8))
    C.cubo((0, 3.45, 3.8), (2.4, 0.06, 0.45), C.mat('placa2', (0.1, 0.15, 0.4), 0.6))
    C.cubo((0, 3.46, 1.2), (0.8, 0.05, 1.2), C.emissor('portaluz', (1, .85, .5), 4))
    C.carro((-4, -1, 0), rot=R(20), cor=(0.15, 0.35, 0.6)); C.carro((3.5, -1.5, 0), rot=R(-15), cor=(0.6, 0.15, 0.12))
    cores = [(0.9, 0.3, 0.3), (0.3, 0.5, 0.9), (0.95, 0.8, 0.3), (0.4, 0.75, 0.4), (0.9, 0.9, 0.9)]
    for i in range(12):
        x = -3 + (i % 6) * 1.2; y = 1.5 + (i // 6) * 1.0; e = 1.0 if i < 5 else 0.62
        C.pessoa((x, y, 0), rot=R(90), camisa=cores[i % 5], esc=e, seed=i)
    C.luz_ponto((0, 1, 4.5), (1, .85, .6), 600, 1)
    C.camera((1, -9, 2.4), (0, 2, 1.6), lente=30)

def k_policia():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 4, 0))
    pol = dict(camisa=(0.18, 0.22, 0.38), chapeu='quepe', bigode=False, calca_cor=(0.12, 0.14, 0.25))
    for i, (x, y, r) in enumerate([(-3, -3, 80), (2, -2.5, 120), (4.5, -4, 160), (-5, -5, 40)]):
        C.tonico((x, y, 0), rot=R(r), lanterna=True, **pol)
    for x, c in ((-8, (0.1, 0.1, 0.12)), (8, (0.9, 0.9, 0.9))):
        C.carro((x, -6, 0), rot=R(90), cor=c); C.orb((x, -6, 1.7), (1, .1, .1) if x < 0 else (.2, .3, 1), 50, 0.15, luz=300)
    C.capim(600, 18)
    C.camera((0, -15, 3.2), (0, 0, 1.5), lente=32)

def k_corujas():
    C.ceu_noite(); C.chao(); C.montanhas()
    m = C.mat('galho', (0.25, 0.16, 0.08), 0.9)
    C.cil((0, 0, 3), 0.35, 6, m, v=12); C.cil((0, 0, 4.2), 0.12, 4, m, rot=(0, R(90), 0), v=8)
    for x, s in ((-1.2, 1.0), (1.3, 0.9)): C.coruja((x, 0, 4.25), rot=R(-90), esc=s)
    for i in range(3): C.esfera((random.Random(i).uniform(-2, 2), 0.5, 6.5 + i * 0.4), (1.6,) * 3, C.mat('copa', (0.05, 0.14, 0.06), 0.9), seg=12)
    C.luz_ponto((0, -4, 4.5), (0.7, 0.8, 1), 120, 1)
    C.camera((0, -6.5, 4.3), (0, 0, 4.6), lente=40)

# ---------- VILLAS BOAS 1957
AVB = dict(camisa=(0.85, 0.82, 0.7), chapeu='palha', bigode=False, pele_cor=(0.78, 0.52, 0.36))
def v_trator():
    C.ceu_noite(); C.chao(cor=(0.35, 0.22, 0.12)); C.montanhas()
    C.trator((0, 0, 0), rot=R(20))
    C.tonico((-0.85, -0.05, 1.05), rot=R(20), sentado=True, **AVB)
    C.luz_spot((1.6, 0.6, 1.25), (12, 5, 0), (1, .95, .8), 1500, ang=50)
    C.camera((3.5, -7.5, 2.0), (0, 0, 1.3), lente=32)

def v_estrela():
    C.ceu_noite(); C.chao(cor=(0.35, 0.22, 0.12)); C.montanhas()
    C.trator((0, 0, 0), rot=R(70), farol=True)
    C.tonico((-0.45, -0.6, 1.05), rot=R(70), sentado=True, olhos='arregalado', **AVB)
    C.orb((-6, 50, 22), (1, 0.12, 0.08), 120, 1.0, luz=0)
    C.camera((1.5, -5.5, 1.4), (-2, 40, 15), lente=28)

def v_pouso():
    C.ceu_noite(); C.chao(cor=(0.35, 0.22, 0.12)); C.montanhas()
    C.nave_ovo((0, 14, 0.3), esc=1.1)
    C.trator((-5, 0, 0), rot=R(60))
    C.camera((-9, -7, 2.0), (0, 12, 2.5), lente=28)

def v_apagou():
    C.ceu_noite(); C.chao(cor=(0.35, 0.22, 0.12)); C.montanhas()
    C.trator((0, 0, 0), rot=R(20), farol=False)
    C.tonico((-0.85, -0.05, 1.05), rot=R(20), sentado=True, olhos='arregalado', boca='aberta', **AVB)
    C.nave_ovo((6, 16, 0.3), esc=1.0)
    C.camera((3.5, -6.5, 1.7), (1.5, 4, 1.8), lente=28)

def v_seres():
    C.ceu_noite(); C.chao(cor=(0.35, 0.22, 0.12)); C.montanhas()
    C.nave_ovo((0, 9, 0.3), esc=1.0)
    for i, (x, y, r) in enumerate([(-2.5, 1, 30), (2.4, 1.5, 150), (-1, 4, -30), (1.5, 4.5, -120)]): C.ser_capacete((x, y, 0), rot=R(r - 90 + 90 * 0), esc=1.0)
    C.tonico((0, 2, 0), rot=R(-90), olhos='arregalado', boca='aberta', bracos_abertos=True, **AVB)
    C.camera((0.8, -6.5, 1.8), (0, 3, 1.4), lente=30)

def v_dentro():
    C.ceu_noite(estrelas=False)
    me = C.mat('paredenave', (0.75, 0.78, 0.82), 0.3, metal=0.4)
    C.cil((0, 0, 2), 6, 4.2, me, v=48)
    import bpy
    o = bpy.context.object; o.scale = (1, 1, 1)
    for f in o.data.polygons: f.use_smooth = True
    md = o.modifiers.new('f', 'SOLIDIFY'); md.thickness = 0.2
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.flip_normals(); bpy.ops.object.mode_set(mode='OBJECT')
    C.cubo((0, 5.6, 1.6), (1.0, 0.2, 1.6), C.mat('porta2', (0.4, 0.42, 0.45), 0.3, metal=0.6))
    for i in range(5): C.cubo((-1.0 + i * 0.5, 5.4, 3.5), (0.15, 0.03, 0.15), C.emissor('simbolo', (1, 0.1, 0.05), 20), rot=(0, R(30 * i), 0))
    C.luz_ponto((0, 0, 3.8), (0.85, 0.9, 1), 900, 1)
    C.ser_capacete((1.6, 2.5, 0), rot=R(-120)); C.ser_capacete((-1.8, 2.8, 0), rot=R(-60))
    C.tonico((0, 0, 0), rot=R(90), olhos='arregalado', **AVB)
    C.camera((0.5, -4.5, 1.9), (0, 3, 1.8), lente=26)

def v_medico():
    C.ceu_noite(); C.chao(); C.montanhas()
    C.casa((0, 0, 0))
    C.tonico((-1.2, -4.6, 0.24), rot=R(-30), **AVB)
    C.pessoa((1.0, -4.8, 0.24), rot=R(160), camisa=(0.97, 0.97, 0.97), cabelo=(0.15, 0.1, 0.08), seed=5)
    C.lampiao((1.3, -3.4, 2.3)); C.luz_ponto((0, -9, 3), (0.8, 0.8, 1), 250, 2)
    C.camera((0.5, -10.5, 2.1), (0, -4.6, 1.5), lente=42)

# ---------- TRANS-EN-PROVENCE 1981
PROV = dict(camisa=(0.45, 0.5, 0.6), chapeu='palha', bigode='preto', calca_cor=(0.3, 0.25, 0.2))
def p_campo(nave=None, marca=False, tonico=True, cam=None):
    C.ceu_dia(top=(0.35, 0.5, 0.8), hor=(0.95, 0.75, 0.55), sol=3.0)
    C.chao(cor=(0.32, 0.42, 0.16)); C.montanhas(cor=(0.3, 0.38, 0.25))
    for i in range(10): C.arvore((-16 + i * 3.6, 22 + (i % 3) * 2, 0), 1.0, seed=i + 40, cor=(0.18, 0.3, 0.12))
    m = C.mat('terraco', (0.6, 0.5, 0.38), 0.9)
    C.cubo((0, 6, 0.3), (14, 0.3, 0.3), m)
    if marca:
        q = C.mat('queimado', (0.2, 0.17, 0.13), 1.0)
        for r in (1.1, 1.25):
            C.cil((0.2 * (r - 1.1) * 10, 12, 0.05), r, 0.04, q, v=48)
        C.cil((0.1, 12, 0.07), 0.95, 0.04, C.mat('miolo', (0.45, 0.4, 0.3), 1.0), v=48)
    if nave: nave()
    if tonico: C.tonico((-3, -1, 0), rot=R(70), olhos='arregalado', **PROV)
    C.capim(700, 16, cor=(0.3, 0.45, 0.14))
    if cam: C.camera(*cam)

def disco_chumbo(loc, esc=1.0):
    me = C.mat('chumbo', (0.38, 0.4, 0.42), 0.35, metal=0.8)
    a = C.esfera((0, 0, 0.35), (1.25, 1.25, 0.38), me); b = C.esfera((0, 0, 0.9), (1.2, 1.2, 0.36), me)
    c = C.cil((0, 0, 0.62), 1.3, 0.08, me, v=48)
    p = [C.cil((x, 0, 0.1), 0.15, 0.25, me, v=12) for x in (-0.5, 0.5)]
    g = C.grupo('chumbo', [a, b, c] + p, loc, 0, esc); return g

def p_assobio(): p_campo(cam=((-6, -6, 1.8), (-2, 4, 1.6), 30))
def p_pousa(): p_campo(nave=lambda: disco_chumbo((0, 12, 0.05)), cam=((-6, -6, 2.0), (0, 10, 1.0), 30))
def p_decola():
    def n():
        disco_chumbo((4, 18, 6.5)); 
        for k in range(1, 6): C.orb((4 - k * 0.8, 18 - k * 1.2, 6.5 - k * 1.2), (0.7, 0.7, 0.75), 2, 0.7 - k * 0.1, luz=0)
    p_campo(nave=n, cam=((-6, -6, 1.6), (2, 14, 5), 28))
def p_marca(): p_campo(marca=True, tonico=False, cam=((1.5, 8.0, 3.2), (0.2, 12, 0), 34))
def p_policia():
    def n():
        gd = dict(camisa=(0.12, 0.15, 0.3), chapeu='quepe', bigode='preto', calca_cor=(0.1, 0.1, 0.18))
        C.tonico((-1.8, 11, 0), rot=R(-10), **gd); C.tonico((1.8, 13.2, 0), rot=R(200), **gd)
        C.cubo((-1.2, 11.4, 1.2), (0.12, 0.04, 0.09), C.mat('camfoto', (.08, .08, .08), .3))
    p_campo(marca=True, tonico=False, nave=n, cam=((2.5, 4.5, 2.3), (0, 12, 0.8), 32))
def p_pneu():
    def n():
        C.carro((-3, 9.5, 0), rot=R(0), cor=(0.85, 0.75, 0.3))
        C.cubo((-8, 9.5, 0.02), (12, 1.2, 0.01), C.mat('estrada', (0.5, 0.42, 0.32), 1.0))
    p_campo(marca=True, tonico=False, nave=n, cam=((5, 4, 2.8), (-1, 11, 0.5), 30))
