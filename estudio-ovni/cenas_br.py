# Planos dos causos brasileiros
import math, random, bpy
import cena as C
import cena_br as B
from cena_br import move
R = math.radians
TEX = B.TEX

def tarde():
    C.ceu_dia(top=(0.12, 0.35, 0.95), hor=(0.6, 0.75, 0.95), sol=3.5)

# ============================================================ VARGINHA 1996
def _terreno():
    tarde(); C.chao(cor=(0.32, 0.36, 0.14), ondas=0.4); C.capim(1200, 25, cor=(0.35, 0.4, 0.12))
    B.muro((-6, 3, 0), (6, 3, 0), alt=2.2); B.cidade(14, seed=7, raio=(16, 40), evita=lambda x, y: y < 5)

def va_meninas():
    _terreno()
    for i, (cam, cab, lg) in enumerate([((0.9, 0.3, 0.5), (0.1, 0.06, 0.04), True), ((0.2, 0.6, 0.9), (0.3, 0.18, 0.08), True), ((0.95, 0.85, 0.3), (0.05, 0.04, 0.03), True)]):
        move(B.pessoa_br((-5 + i * 1.1, -2 - i * 0.4, 0), rot=R(10), camisa=cam, cabelo=cab, longo=lg, esc=0.88, seed=i), (3.2, 0.6, 0))
    C.camera((2, -12, 2.2), (-2, 0, 1.4), lente=34)

def va_criatura():
    _terreno()
    B.criatura((0.5, 2.3, 0), rot=R(-95), esc=1.0)
    C.luz_spot((3, -3, 4), (0.5, 2.3, 0.8), (1, 0.9, 0.8), 900, ang=40)
    C.camera((2.2, -2.6, 1.3), (0.4, 2.3, 0.9), lente=40)

def va_fuga():
    _terreno()
    for i, (cam, cab) in enumerate([((0.9, 0.3, 0.5), (0.1, 0.06, 0.04)), ((0.2, 0.6, 0.9), (0.3, 0.18, 0.08)), ((0.95, 0.85, 0.3), (0.05, 0.04, 0.03))]):
        move(B.pessoa_br((1 + i * 0.9, -1 - i * 0.7, 0), rot=R(-100), camisa=cam, cabelo=cab, longo=True, esc=0.88, seed=i), (-1.2, -7, 0))
    B.criatura((-3, 2.3, 0), rot=R(-60), esc=0.9)
    C.camera((0, -14, 2.0), (0, -3, 1.2), lente=30)

def va_militares():
    tarde(); C.chao(cor=(0.3, 0.3, 0.3), ondas=0.1); B.cidade(22, seed=9, raio=(10, 45), evita=lambda x, y: abs(x) < 7 or math.hypot(x - 5.5, y + 9) < 14)
    B.caminhao((0, 4, 0), rot=R(-90)); B.caminhao((0, 16, 0), rot=R(-90))
    B.caminhao((-3.5, -6, 0), rot=R(-90), cor=(0.75, 0.08, 0.06), lona=False)
    for i in range(4): move(B.soldado((2.5 + (i % 2) * 1.1, -1 + i * 2.4, 0), rot=R(180), fuzil=True), (0, 0, 0))
    for i in range(3): B.pessoa_br((-6, -2 + i * 2.5, 0), rot=R(-10), camisa=[(0.8, .2, .2), (.2, .5, .8), (.9, .8, .3)][i], seed=i)
    C.camera((5.5, -9, 2.4), (0, 3, 1.6), lente=28)

def va_inquerito():
    C.ceu_noite(estrelas=False, lua=False)
    pa = C.mat('parede', (0.7, 0.72, 0.6), 0.9); C.cubo((0, 4, 3), (6, 0.1, 3), pa); C.cubo((0, 0, -0.05), (6, 6, 0.05), C.mat('piso', (0.45, 0.4, 0.35), 0.8))
    B.mesa((0, 1.5, 0), 3, 1.4)
    B.texto_png(TEX + 'ipm.png', ['INQUÉRITO POLICIAL MILITAR', '', 'Conclusão: as jovens viram', 'um morador da cidade,', 'o "Mudinho", agachado', 'perto do muro.'], carimbo='1997')
    B.plano_img((0.3, 1.2, 1.02), 1.0, 0.72, TEX + 'ipm.png', rot=(0, 0, R(-90)))
    B.soldado((-0.2, 2.6, 0), rot=R(-90))
    C.luz_ponto((0.5, 0.5, 3.5), (1, 0.92, 0.75), 900, 0.5); C.luz_ponto((3, -4, 3), (0.8, 0.85, 1), 400, 1)
    C.camera((2.6, -1.6, 2.6), (0, 1.6, 1.4), lente=32)

def va_cidade():
    tarde(); C.chao(cor=(0.32, 0.34, 0.3), ondas=0.1); B.cidade(26, seed=11, raio=(14, 50))
    B.caixa_disco((0, 6, 0))
    for i in range(6): B.pessoa_br((-4 + i * 1.6, -3 + (i % 2), 0), rot=R(90 + random.Random(i).uniform(-30, 30)), camisa=[(.9, .3, .3), (.3, .6, .9), (.95, .85, .3), (.3, .8, .4), (.8, .5, .9), (1, .6, .2)][i], seed=i, celular=i % 2 == 0)
    B.transito(y=-9.5, n=8, seed=7, dur=7.0)
    C.camera((8, -21, 3.2), (0, 2, 6.5), lente=24)

# ============================================================ NOITE DOS OVNIS 1986
def _luzes(n=6, seed=3, centro=(0, 40, 22), raio=10, forca=12):
    rnd = random.Random(seed); cores = [(1, .3, .2), (1, .85, .3), (.3, 1, .5), (.4, .6, 1), (1, .4, 1)]
    for i in range(n):
        p = (centro[0] + rnd.uniform(-raio, raio), centro[1] + rnd.uniform(-raio / 2, raio / 2), centro[2] + rnd.uniform(-raio / 3, raio / 3))
        o = C.orb(p, rnd.choice(cores), forca, r=1.0, luz=0); move(o, (rnd.uniform(-5, 5), rnd.uniform(-2, 2), rnd.uniform(-2, 2)), bob=0.4)

def no_torre():
    C.ceu_noite(); C.chao(cor=(0.1, 0.12, 0.1), ondas=0.2)
    C.cubo((0, 10, 0.02), (60, 3, 0.02), C.mat('pista', (0.15, 0.15, 0.16), 0.7))
    for x in range(-50, 50, 6): C.cubo((x, 10, 0.05), (1.2, 0.12, 0.01), C.emissor('faixa', (1, 1, 0.9), 2))
    B.torre_controle((-5, 2, 0)); B.aviao((8, 12, 0.9), rot=R(180))
    _luzes(5, centro=(6, 45, 20), raio=12)
    C.camera((6, -18, 3), (0, 20, 10), lente=24)

def no_ozires():
    C.ceu_noite(); C.chao(cor=(0.05, 0.07, 0.05), ondas=3.0)
    for i in range(40): C.orb((random.Random(i).uniform(-120, 120), random.Random(i + 9).uniform(-40, 200), 0.4), (1, 0.8, 0.5), 15, r=0.3, luz=0)
    move(B.aviao((0, 0, 60), rot=R(90), esc=1.0), (0, 6, 0))
    for i, c in enumerate([(1, .3, .2), (1, .85, .3), (.3, 1, .5)]):
        move(C.orb((6 + i * 2.5, 3 + i * 3, 61 + i * 0.8), c, 14, r=0.5, luz=0), (0, 6, 0), bob=0.5)
    C.camera((-9, -6, 62.5), (3, 4, 60.5), lente=30)

def no_radar():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, -0.05), (8, 8, 0.05), C.mat('piso', (0.15, 0.15, 0.17), 0.8)); C.cubo((0, 3, 2), (8, 0.1, 2.5), C.mat('parede', (0.2, 0.22, 0.25), 0.9))
    B.radar_png(TEX + 'radar.png', [(330, 150), (360, 170), (300, 120), (150, 330), (190, 360), (400, 300)])
    C.cubo((0, 2.0, 0.6), (1.6, 0.6, 0.6), C.mat('console', (0.3, 0.32, 0.35), 0.5))
    B.plano_img((0, 1.6, 1.85), 1.3, 1.3, TEX + 'radar.png', rot=(R(75), 0, 0), emis=2.5)
    B.soldado((-0.3, 0.2, 0), rot=R(90), cor=(0.15, 0.2, 0.4))
    C.luz_ponto((0, 1.2, 2), (0.3, 1, 0.4), 120, 0.5); C.luz_ponto((2, -3, 3), (0.7, 0.75, 1), 200, 1)
    C.camera((1.8, -2.2, 2.4), (0, 1.5, 1.7), lente=32)

def no_cacas():
    C.ceu_noite(); C.chao(cor=(0.05, 0.07, 0.05), ondas=3.0)
    for i in range(3): move(B.jato((-10 + i * 5, -10 - i * 4, 41 + i * 1.2), rot=R(28), esc=1.3), (40, 22, 3))
    for i, c in enumerate([(1, .3, .2), (.3, 1, .5), (.4, .6, 1), (1, .85, .3)]):
        move(C.orb((14 + i * 5, 6 + i * 4, 44 + i), c, 14, r=0.8, luz=0), (35 + i * 8, 22, 6 - i * 3))
    C.camera((-6, -30, 40), (8, 0, 42), lente=24)

def no_coletiva():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, -0.05), (10, 10, 0.05), C.mat('piso', (0.3, 0.25, 0.2), 0.8)); C.cubo((0, 3, 2.5), (10, 0.1, 3), C.mat('cortina', (0.1, 0.18, 0.4), 0.9))
    B.mesa((0, 1.6, 0), 4, 1.2, cor=(0.3, 0.18, 0.1))
    B.soldado((0, 2.3, 0), rot=R(-90), cor=(0.15, 0.22, 0.45))
    for x in (-0.5, -0.2, 0.2, 0.5): C.cil((x, 1.3, 1.25), 0.04, 0.5, C.mat('mic', (0.1, 0.1, 0.1), 0.4), rot=(R(-20), 0, 0), v=8)
    for i, x in enumerate((-3.2, -2.2, 2.2, 3.2)): B.pessoa_br((x, -1.5 - (i % 2), 0), rot=R(90 + (10 if x < 0 else -10)), camisa=[(.6, .6, .6), (.3, .3, .4), (.8, .7, .5), (.7, .3, .3)][i], seed=i, celular=i % 2 == 0)
    C.luz_spot((0, -5, 5), (0, 2, 1.6), (1, 0.95, 0.85), 2500, ang=45); C.luz_ponto((0, 0, 4.5), (1, 1, 1), 300, 1)
    C.camera((0.6, -6.5, 2.5), (0, 2, 2.0), lente=32)

def no_documento():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, 0.9), (2, 1.2, 0.05), C.mat('mesa', (0.3, 0.18, 0.1), 0.5))
    B.texto_png(TEX + 'relat.png', ['MINISTÉRIO DA AERONÁUTICA', 'RELATÓRIO - MAIO DE 1986', '', '"...os fenômenos são sólidos', 'e refletem, de certa forma,', 'inteligência..."'], fonte='ComicNeue-Bold.ttf', carimbo='2009')
    B.plano_img((0, 0, 0.96), 1.0, 0.72, TEX + 'relat.png', rot=(0, 0, 0))
    C.cil((1.2, 0.5, 1.3), 0.25, 0.3, C.mat('abaj', (0.1, 0.3, 0.15), 0.5), v=16, r2=0.12); C.luz_ponto((1.1, 0.4, 1.25), (1, 0.85, 0.6), 120, 0.2)
    C.camera((0.0, -1.1, 2.1), (0, 0.05, 0.95), lente=38)

# ============================================================ COLARES / OPERAÇÃO PRATO 1977
def _vila(noite=True):
    (C.ceu_noite() if noite else tarde())
    B.agua(cor=(0.03, 0.1, 0.16), z=0.0); C.chao(cor=(0.6, 0.52, 0.35), ondas=0.05, tam=80)
    import bpy; ch = bpy.context.object; ch.location = (0, -40, 0.03)
    for (x, y, r) in ((-16, -14, -70), (-17, -26, -80), (16, -15, 70), (17, -27, 80)): C.casa((x, y, 0), rot=R(r), janelas_acesas=noite)
    for x in (-24, 24, -28, 28): C.arvore((x, -8, 0), 1.6, seed=int(x))

def co_vila():
    _vila(); _luzes(4, seed=5, centro=(0, 30, 14), raio=14)
    C.camera((0, -26, 3), (0, 10, 7), lente=24)

def co_feixe():
    _vila(); B.canoa((0, 6, 0.1), rot=R(10))
    C.tonico((0.3, 6.1, 0.25), rot=R(-100), olhos='arregalado', boca='aberta', camisa=(0.9, 0.9, 0.85), bigode='preto', pele_cor=(0.6, 0.4, 0.28))
    C.orb((0, 6, 16), (1, 0.95, 0.7), 20, r=0.9, luz=0)
    C.luz_spot((0, 6, 15), (0, 6, 0), (1, 0.95, 0.75), 9000, ang=12)
    f = C.cil((0, 6, 8), 0.3, 15, C.emissor('feixe', (1, 0.95, 0.7), 0.7, alpha=0.22), v=24, r2=1.4); f['semlinha'] = 1; f.visible_shadow = False
    C.camera((3.5, -2.5, 2.2), (0, 6, 3.2), lente=26)

def co_medo():
    _vila()
    for i in range(5):
        B.pessoa_br((-5 + i * 2.4, -12 + (i % 2), 0), rot=R(90), camisa=[(.9, .9, .85), (.8, .3, .2), (.3, .5, .8), (.9, .8, .4), (.5, .7, .4)][i], pele=(0.6, 0.4, 0.28), seed=i, longo=i % 2 == 1)
    _luzes(3, seed=8, centro=(0, 25, 16), raio=10)
    C.camera((3, -22, 2.2), (0, -6, 4), lente=26)

def co_militares():
    _vila()
    for i in range(3):
        B.soldado((-3 + i * 2.5, -8, 0), rot=R(90), cor=(0.45, 0.45, 0.32), telefone=True)
    _luzes(3, seed=2, centro=(2, 22, 12), raio=8)
    C.camera((5, -16, 2.0), (0, 5, 5), lente=26)

def co_arquivo():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, 0.9), (2, 1.2, 0.05), C.mat('mesa', (0.3, 0.18, 0.1), 0.5))
    B.texto_png(TEX + 'prato.png', ['OPERAÇÃO PRATO', 'FORÇA AÉREA - 1977', '', 'Relatórios, fotos e desenhos', 'das luzes no céu', 'de Colares (PA)'], carimbo='SECRETO')
    B.plano_img((0, 0, 0.96), 1.0, 0.72, TEX + 'prato.png', rot=(0, 0, 0))
    for k, (x, y) in enumerate(((-1.1, 0.4), (1.1, -0.3))): C.cubo((x, y, 0.97), (0.35, 0.25, 0.01), C.mat('foto', (0.15, 0.15, 0.18), 0.3), rot=(0, 0, 0.3 * (k - 0.5)))
    C.cil((1.3, 0.7, 1.3), 0.25, 0.3, C.mat('abaj', (0.1, 0.3, 0.15), 0.5), v=16, r2=0.12); C.luz_ponto((1.2, 0.6, 1.25), (1, 0.85, 0.6), 120, 0.2)
    C.camera((0.0, -1.2, 2.2), (0, 0.05, 0.95), lente=34)

def co_turismo():
    _vila(noite=False)
    for i in range(6): move(B.pessoa_br((-4 + i * 1.3, -20 + (i % 2), 0), rot=R(90), camisa=[(.9, .3, .3), (.3, .6, .9), (.95, .85, .3), (.3, .8, .4), (.8, .5, .9), (1, .6, .2)][i], seed=i, celular=i % 3 == 0), (0, 5, 0))
    C.camera((2, -27, 2.2), (0, -12, 1.8), lente=28)

# ============================================================ MORENÃO 1982
def _estadio(dia=False):
    (tarde() if dia else C.ceu_noite(forca=1.2)); C.chao(cor=(0.2, 0.22, 0.2), ondas=0.0)
    B.campo_futebol()
    B.arquibancada(0, 40, 110, 0, seed=1); B.arquibancada(0, -40, 110, R(180), seed=2); B.arquibancada(60, 0, 70, R(-90), seed=3); B.arquibancada(-60, 0, 70, R(90), seed=4)
    if not dia:
        for x, y in ((-55, 36), (55, 36), (-55, -36), (55, -36)): B.refletor((x, y, 0))

def _jogadores(n=10):
    rnd = random.Random(3)
    for i in range(n):
        cor = (0.9, 0.9, 0.9) if i % 2 else (0.05, 0.05, 0.05)
        move(B.pessoa_br((rnd.uniform(-25, 25), rnd.uniform(-18, 18), 0), rot=rnd.uniform(0, 6), camisa=cor, seed=i), (rnd.uniform(-4, 4), rnd.uniform(-3, 3), 0))

def mo_estadio():
    _estadio(); _jogadores(14)
    C.camera((-70, -60, 30), (0, 0, 0), lente=24)

def mo_gol():
    _estadio(); _jogadores(6)
    B.cubo((51, 0, 1.2), (0.1, 3.7, 1.2), B.mat('trave', (1, 1, 1), 0.4)) if hasattr(B, 'cubo') else None
    b = B.bola((40, 2, 0.22)); b['mov'] = [10, -2, 0.8]
    move(B.pessoa_br((38, 3, 0), rot=R(-10), camisa=(0.05, 0.05, 0.05), seed=1), (6, -1, 0)); move(B.pessoa_br((44, -2, 0), rot=R(170), camisa=(0.95, 0.95, 0.95), seed=2), (3, 1, 0))
    C.camera((34, -9, 2.4), (46, 1, 1.3), lente=28)

def mo_luzes():
    _estadio(); _jogadores(10)
    for i, c in enumerate([(1, .3, .2), (.3, 1, .5), (.4, .6, 1), (1, .85, .3), (1, .4, 1)]):
        move(C.orb((-10 + i * 5, (i % 2) * 4, 18 + (i % 3)), c, 14, r=2.2, luz=6000), (0, 0, 0), bob=0.6)
    C.camera((0, -46, 9), (0, 0, 14), lente=22)

def mo_jogador():
    _estadio()
    g = C.tonico((0, 0, 0), rot=R(-90), olhos='arregalado', boca='aberta', camisa=(0.05, 0.05, 0.05), chapeu=None, bigode='preto', pele_cor=(0.55, 0.36, 0.24), calca_cor=(0.95, 0.95, 0.95))
    for i, c in enumerate([(1, .3, .2), (.3, 1, .5), (.4, .6, 1)]): move(C.orb((-4 + i * 4, 16, 9), c, 14, r=1.2, luz=3000), (0, 0, 0), bob=0.6)
    C.camera((0.8, -5.5, 1.5), (0, 2, 3.4), lente=26)

def mo_fora():
    C.ceu_noite(); C.chao(cor=(0.25, 0.25, 0.25), ondas=0.1); B.cidade(36, seed=3, raio=(8, 40), evita=lambda x, y: abs(x) < 8 or abs(y - 6) < 6 or math.hypot(x - 3, y + 12) < 12)
    B.transito(y=6, n=8, seed=3, dur=8.0, postes=True)
    for i in range(4): B.pessoa_br((-2 + i * 1.3, -2 + (i % 2), 0), rot=R(90), camisa=[(.9, .3, .3), (.3, .6, .9), (.95, .85, .3), (.3, .8, .4)][i], seed=i)
    o = C.orb((0, 70, 30), (1, 1, 0.9), 200, r=4, luz=0)
    C.camera((3, -12, 1.8), (0, 30, 10), lente=26)

def mo_dia():
    _estadio(dia=True)
    C.camera((-70, -60, 30), (0, 0, 0), lente=24)

# ============================================================ CAMPO LARGO 2026
MAYK = dict(chapeu=None, bigode=False, camisa=(0.2, 0.25, 0.3), pele_cor=(0.78, 0.55, 0.4), calca_cor=(0.25, 0.25, 0.3))

def _chacara(noite=False):
    (C.ceu_noite() if noite else tarde())
    C.chao(cor=(0.16, 0.34, 0.1), ondas=0.8); C.capim(1400, 30)
    C.casa((0, 6, 0), rot=R(180))
    for i in range(14): C.arvore((-30 + i * 4.5 + random.Random(i).uniform(-1, 1), 24 + random.Random(i + 4).uniform(-3, 3), 0), 1.6, seed=i)
    C.montanhas()

def cl_bichos():
    _chacara()
    for i in range(4): move(C.vaca((-8 + i * 4, -4 + (i % 2) * 3, 0), rot=R(30 + i * 40)), (random.Random(i).uniform(-3, 3), random.Random(i + 1).uniform(-2, 2), 0))
    C.cerca((-14, -9, 0), (14, -9, 0))
    C.tonico((4, 1, 0), rot=R(-120), olhos='arregalado', **MAYK)
    C.camera((10, -18, 3.5), (0, 0, 1.5), lente=28)

def cl_arco():
    _chacara()
    g = C.tonico((0, 0, 0), rot=R(90), **MAYK); B.arco(g)
    C.camera((5, -5, 2.2), (0, 6, 1.8), lente=30)

def cl_cerca():
    _chacara()
    C.cerca((-10, 18, 0), (-1, 18, 0), eletrica=True)
    me = C.mat('mourao', (0.4, 0.27, 0.15), 0.8)
    for x in (1, 4, 7): C.cil((x, 18.5, 0.4), 0.08, 1.6, me, rot=(R(75), 0, R(20)), v=8)
    C.tonico((2, 13, 0), rot=R(80), olhos='arregalado', boca='aberta', **MAYK)
    C.camera((8, 9, 2.0), (2, 16, 1.3), lente=28)

def cl_luzes():
    _chacara(noite=True)
    C.tonico((0.5, -0.5, 0.0), rot=R(-90), telefone=True, **MAYK)
    for i, c in enumerate([(1, .9, .6), (1, .5, .3), (.6, .8, 1)]): move(C.orb((-6 + i * 5, -30 - i * 3, 10 + i * 2), c, 14, r=0.7, luz=0), (2, 0, 1), bob=0.5)
    C.camera((2.2, 2.0, 2.6), (-0.5, -10, 4.5), lente=26)

def cl_fab():
    tarde(); C.chao(cor=(0.3, 0.42, 0.2), ondas=0.4)
    me = C.mat('metal', (0.85, 0.86, 0.88), 0.3, metal=0.4)
    C.cil((0, 0, 4), 0.6, 8, me, v=12)
    o = C.esfera((0, 0, 8.6), (3, 0.4, 1.6), me); move(o, (0, 0, 0))
    o.rotation_euler = (0, 0, 0); o.keyframe_insert('rotation_euler', frame=1)
    B.texto_png(TEX + 'fab.png', ['FORÇA AÉREA BRASILEIRA', 'NOTA', '', 'Não houve registro de', 'objeto desconhecido', 'na região.'], carimbo='FAB')
    B.plano_img((1.5, -7, 2.0), 3.0, 2.2, TEX + 'fab.png', rot=(R(90), 0, R(8)))
    C.camera((2.5, -14, 3.2), (1, -4, 3.5), lente=28)

# ============================================================ BICHARA 1962
SOLD = dict(cor=(0.3, 0.33, 0.2))

def _quartel(luz=True):
    C.ceu_noite(); C.chao(cor=(0.16, 0.2, 0.12), ondas=0.3)
    B.paiol((0, 4, 0), rot=R(-90)); B.muro((-15, 14, 0), (15, 14, 0), alt=3, cor=(0.8, 0.8, 0.75))
    for p in ((-6, -2), (6, -2)): B.poste((p[0], p[1], 0), aceso=luz)

def bi_guarda():
    _quartel(); B.soldado((1.5, -1, 0), rot=R(-90), fuzil=True, **SOLD)
    C.camera((5, -9, 2.4), (1, 1, 1.8), lente=30)

def bi_apagao():
    _quartel(luz=False)
    B.soldado((1.5, -1, 0), rot=R(-60), fuzil=True, olhos='arregalado', **SOLD)
    C.orb((1.5, -1, 14), (0.4, 0.7, 1), 80, r=1.2, luz=0)
    f = C.cil((1.5, -1, 7), 0.4, 13, C.emissor('feixeazul', (0.4, 0.7, 1), 0.7, alpha=0.2), v=24, r2=1.5); f['semlinha'] = 1; f.visible_shadow = False
    C.luz_spot((1.5, -1, 14), (1.5, -1, 0), (0.4, 0.7, 1), 8000, ang=30)
    C.camera((7, -10, 2.0), (1.5, -1, 4), lente=26)

def bi_paralisado():
    _quartel(luz=False)
    B.soldado((0, 0, 0), rot=R(-90), fuzil=True, olhos='arregalado', boca='aberta', **SOLD)
    C.luz_spot((0, 0, 12), (0, 0, 0), (0.4, 0.7, 1), 6000, ang=30)
    C.camera((0.3, -4.2, 2.2), (0, 0, 2.2), lente=32)

def bi_escada():
    _quartel(luz=False)
    C.disco((10, 9, 9), esc=1.2, cor_luz=(0.4, 0.7, 1))
    B.escada((10, 5, 0), (10, 8.5, 8))
    B.ser_cor((9, 4, 0), rot=R(-90), cor=(0.95, 0.5, 0.1)); B.ser_cor((11, 4, 0), rot=R(-90), cor=(0.95, 0.5, 0.1))
    B.soldado((10, 2.6, 0), rot=R(90), olhos='fechado', **SOLD)
    C.camera((17, -7, 3.2), (10, 4, 4), lente=24)

def bi_dentro():
    C.ceu_noite(estrelas=False)
    me = C.mat('paredenave', (0.75, 0.78, 0.82), 0.3, metal=0.4)
    o = C.cil((0, 0, 2), 6, 4.2, me, v=48)
    import bpy
    md = o.modifiers.new('f', 'SOLIDIFY'); md.thickness = 0.2
    bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.flip_normals(); bpy.ops.object.mode_set(mode='OBJECT')
    C.luz_ponto((0, 0, 3.8), (0.9, 0.95, 1), 900, 1)
    for i, a in enumerate((-40, 0, 40)): B.ser_cor((math.sin(R(a)) * 2.5, 2.5 + math.cos(R(a)) * 0.3, 0), rot=R(-90 + a * 0.5), cor=(0.95, 0.5, 0.1), capacete=(i != 1))
    C.cubo((0, 0.6, 0.9), (0.6, 1.3, 0.12), C.mat('maca', (0.85, 0.85, 0.9), 0.3))
    g = B.soldado((0, 0, 0), rot=0, olhos='fechado', **SOLD); g.rotation_euler = (0, R(-90), R(90)); g.location = (0, -0.5, 1.4)
    C.camera((0.5, -4.5, 2.8), (0, 1.5, 1.2), lente=28)

def bi_barbearia():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, -0.05), (6, 6, 0.05), C.mat('piso', (0.85, 0.85, 0.8), 0.6)); C.cubo((0, 3, 2.5), (6, 0.1, 3), C.mat('parede', (0.5, 0.65, 0.7), 0.9))
    C.cubo((0, 2.85, 1.8), (1.4, 0.05, 0.8), C.mat('espelho', (0.8, 0.85, 0.9), 0.05, metal=1.0))
    C.cil((0, 1.2, 0.5), 0.45, 1.0, C.mat('cadeirab', (0.6, 0.1, 0.1), 0.4), v=16)
    C.tonico((0.6, -0.2, 0), rot=R(-30), camisa=(0.95, 0.95, 0.95), chapeu=None, bigode='preto')
    B.pessoa_br((-0.2, 1.2, 0.1), rot=R(-90), camisa=(0.5, 0.5, 0.55), seed=3, esc=0.95)
    C.luz_ponto((0, 0, 4), (1, 0.95, 0.85), 600, 1)
    C.camera((2.4, -3.8, 2.3), (0, 0.6, 1.7), lente=30)

# ============================================================ MÁSCARAS DE CHUMBO 1966
def _morro():
    tarde()
    C.chao(cor=(0.22, 0.35, 0.12), ondas=4.0); C.capim(1600, 25, cor=(0.3, 0.42, 0.12))
    for i in range(6): C.arvore((random.Random(i).uniform(-25, 25), random.Random(i + 3).uniform(12, 30), 0), 1.3, seed=i)

def ma_pipa():
    _morro()
    move(B.pessoa_br((0, 0, 0), rot=R(90), camisa=(0.9, 0.6, 0.2), esc=0.65, seed=1), (0, 0, 0))
    B.pipa((2.5, 7, 7), (0.3, 0.2, 1.3))
    C.camera((3, -4.5, 1.3), (1, 3, 3.2), lente=24)

def ma_corpos():
    _morro()
    B.deitado((0, 0, 0.05), rot=R(0)); B.deitado((0, 1.0, 0.05), rot=R(0))
    for x in (-1, 0.5, 1.5): C.capim(60, 1.5, centro=(x, 0.5))
    C.camera((1.2, -3.4, 2.8), (-0.6, 0.5, 0.3), lente=30)

def ma_bilhete():
    tarde(); C.chao(cor=(0.22, 0.35, 0.12), ondas=0.0)
    B.texto_png(TEX + 'bilhete.png', ['16:30 - estar no local', 'determinado.', '18:30 - ingerir cápsulas,', 'após efeito proteger metais,', 'aguardar sinal... máscara'], w=800, h=600, cor=(25, 30, 110), tam=48)
    B.plano_img((0, 0, 0.05), 1.2, 0.9, TEX + 'bilhete.png', rot=(0, 0, 0))
    C.camera((0, -1.0, 1.7), (0, 0.05, 0.05), lente=34)

def ma_bar():
    C.ceu_noite(estrelas=False, lua=False)
    C.cubo((0, 0, -0.05), (7, 7, 0.05), C.mat('piso', (0.6, 0.3, 0.2), 0.7)); C.cubo((0, 3, 2.5), (7, 0.1, 3), C.mat('parede', (0.9, 0.85, 0.6), 0.9))
    C.cubo((0, 1.6, 0.55), (3, 0.5, 0.55), C.mat('balcao', (0.4, 0.22, 0.1), 0.5))
    B.pessoa_br((0.5, 2.4, 0), rot=R(-90), camisa=(0.9, 0.9, 0.9), longo=True, seed=2)
    C.tonico((-0.6, 0.6, 0), rot=R(70), chapeu=None, bigode=False, camisa=(0.15, 0.15, 0.18), calca_cor=(0.15, 0.15, 0.18), telefone=True, olhos='arregalado')
    C.tonico((-1.8, 0.4, 0), rot=R(80), chapeu=None, bigode='preto', camisa=(0.2, 0.2, 0.25), calca_cor=(0.2, 0.2, 0.25))
    C.cil((0.0, 1.4, 1.25), 0.07, 0.3, C.mat('garrafa', (0.3, 0.6, 0.3), 0.1), v=12)
    C.luz_ponto((0, 0, 4), (1, 0.85, 0.6), 700, 1)
    C.camera((2.2, -4.2, 2.2), (-0.6, 1, 1.6), lente=30)

def ma_policia():
    _morro()
    for i in range(3): move(B.soldado((-6 + i * 1.6, -6 - i, 0), rot=R(50), cor=(0.15, 0.18, 0.3)), (4, 4, 0.8))
    C.camera((-8, -11, 2.2), (-3, -4, 2), lente=26)

def ma_teoria():
    C.ceu_noite(); C.chao(cor=(0.08, 0.15, 0.06), ondas=4.0)
    for x in (-0.6, 0.6):
        g = C.tonico((x, 0, 0), rot=R(90), chapeu=None, bigode=False, camisa=(0.12, 0.12, 0.15), calca_cor=(0.12, 0.12, 0.15))
        cab = [c for c in g.children if c.name.startswith('cabeca')][0]
        mk = C.cubo((0.34, 0, 0.38), (0.04, 0.3, 0.09), C.mat('chumbo', (0.38, 0.38, 0.4), 0.35, metal=0.9), bev=0.02); mk.parent = cab
        cab.rotation_euler = (0, R(-25), 0)
    C.orb((0, 30, 20), (1, 1, 0.95), 120, r=2.5, luz=0)
    C.camera((3.5, -5, 1.6), (0, 4, 3), lente=28)

# ============================================================ TRENZINHO DE LUZES 2025
def _trem(n=27, y=60, z=35, x0=-60, dx=60):
    for i in range(n):
        move(C.orb((x0 + i * 2.2, y, z + i * 0.15), (1, 1, 0.92), 60, r=0.28, luz=0), (dx, 0, 2))

def tr_festa():
    C.ceu_noite(); C.chao(cor=(0.12, 0.2, 0.1), ondas=0.4); B.cidade(12, seed=5, raio=(20, 45))
    for i in range(6): B.pessoa_br((-4 + i * 1.5, -1 + (i % 2), 0), rot=R(90), camisa=[(.9, .3, .3), (.3, .6, .9), (.95, .85, .3), (.3, .8, .4), (.8, .5, .9), (1, .6, .2)][i], seed=i, celular=i % 2 == 0, longo=i % 3 == 0)
    for x in range(-6, 7, 2): C.orb((x, 3, 3.2), (1, 0.8, 0.4), 30, r=0.12, luz=60)
    _trem(z=28, y=50)
    C.camera((2, -12, 1.4), (0, 20, 12), lente=24)

def tr_fila():
    C.ceu_noite(); C.chao(cor=(0.05, 0.08, 0.05), ondas=1.0); C.montanhas()
    _trem(z=40, y=70, x0=-50)
    C.camera((0, -10, 2), (0, 60, 36), lente=26)

def tr_explica():
    C.ceu_noite(); C.chao(cor=(0.12, 0.2, 0.1), ondas=0.4)
    B.telescopio((1.2, 0, 0), rot=R(90))
    C.tonico((0, -0.5, 0), rot=R(-40), chapeu=None, bigode=False, camisa=(0.3, 0.3, 0.5), braco_cima=True)
    _trem(z=30, y=60, x0=-40, dx=40)
    C.camera((2.5, -5.5, 2.0), (0.5, 0, 2.2), lente=30)

def tr_orbita():
    C.ceu_noite(top=(0, 0, 0.01), hor=(0, 0, 0.02), lua=False)
    B.terra((0, 0, -20), r=20)
    import bpy; bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); s = bpy.context.object; s.data.energy = 4; s.rotation_euler = (R(50), 0, R(40))
    for i in range(10): move(B.satelite((-5 + i * 1.1, 0, 1.6 + i * 0.02), esc=0.3, brilho=6), (2.5, 0, 0))
    C.camera((0, -7.5, 3.2), (0, 0, 1.2), lente=30)

def tr_sobem():
    C.ceu_noite(top=(0, 0, 0.01), hor=(0, 0, 0.02), lua=False)
    B.terra((0, 0, -20), r=20)
    import bpy; bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); s = bpy.context.object; s.data.energy = 4; s.rotation_euler = (R(50), 0, R(40))
    rnd = random.Random(2)
    for i in range(10): move(B.satelite((-5 + i * 1.1, 0, 1.6), esc=0.3, brilho=6), (rnd.uniform(-3, 3), rnd.uniform(-2, 2), 1.5 + rnd.uniform(0, 1.5)))
    C.camera((0, -9, 3.5), (0, 0, 2.0), lente=28)
