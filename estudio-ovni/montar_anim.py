# Monta o vídeo animado em tela cheia (estilo TikTok): animação 3D + legenda palavra a palavra + título + CTA.
# Uso: python3 montar_anim.py <causo> <t0> <t1> [teste_t]
import sys, os, json, math, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0)
import roteiros
k = sys.argv[1]; C = roteiros.CAUSOS[k]; D = os.environ.get('DIRK') or f'{H0}/trab/{k}'
T = json.load(open(f'{D}/tempos.json')); PH = T['PH']; CTA = T['CTA']; DUR = T['dur']
FPSR = int(os.environ.get('FPS', 15)); FPS = 30; W, H = 1080, 1920
F = f'{H0}/fonts/'
def ANTON(s): return ImageFont.truetype(F + 'Anton-Regular.ttf', s)
def MONT(s, w='ExtraBold'):
    f = ImageFont.truetype(F + 'Montserrat.ttf', s); f.set_variation_by_name(w); return f
falas = C['falas']; COR = tuple(C.get('cor', (255, 200, 40)))

def janela(i):
    a = 0 if i == 0 else PH[i][0] - 0.35; b = PH[i + 1][0] - 0.35 if i < len(PH) - 1 else DUR; return a, b
JAN = [janela(i) for i in range(len(PH))]
NFR = [len(glob.glob(f'{D}/anim/{i:02d}/*.png')) for i in range(len(PH))]

# ---------- palavras com tempo (proporcional ao tamanho) ----------
PAL = []
def distribui(txt, s, e):
    ws = txt.split(); pes = [len(w) + 2.5 for w in ws]; tot = sum(pes); t = s; out = []
    for w, p in zip(ws, pes):
        d = (e - s) * p / tot; out.append((w, t, t + d)); t += d
    return out
for i, (txt, _, _) in enumerate(falas): PAL.append(distribui(txt, PH[i][0], PH[i][1]))
PAL.append(distribui('Siga nós pra saber mais! Siga nós pra ver mais tipos de conteúdo!', CTA[0], CTA[1]))
# agrupa em blocos de até 3 palavras / 16 letras
BLOCOS = []
for lin in PAL:
    cur = []
    for w in lin:
        if cur and (len(cur) >= 3 or sum(len(x[0]) for x in cur) + len(w[0]) > 16): BLOCOS.append(cur); cur = []
        cur.append(w)
        if w[0][-1] in '.,!?:' : BLOCOS.append(cur); cur = []
    if cur: BLOCOS.append(cur)

# ---------- color grading cinematográfico + bloom das luzes emissivas ----------
def grade(im):
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # bloom: só o que brilha forte espalha luz
    sm = im.resize((W // 4, H // 4), Image.BILINEAR)
    sa = np.asarray(sm).astype(np.float32) / 255.0; sl = sa @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    br = sa * np.clip((sl - 0.62) / 0.38, 0, 1)[..., None]
    bi = Image.fromarray((br * 255).astype(np.uint8))
    b1 = np.asarray(bi.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    b2 = np.asarray(bi.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    a = 1 - (1 - a) * (1 - np.clip(b1 * 0.55 + b2 * 0.6, 0, 1))
    # split toning: sombras azul-petróleo, luzes quentes
    sh = (1 - lum)[..., None] ** 2; hi = lum[..., None] ** 2
    a = a + sh * np.array([-0.03, 0.035, 0.07], np.float32) * 0.9 + hi * np.array([0.06, 0.025, -0.04], np.float32)
    # curva S + saturação
    a = np.clip(a, 0, 1); a = a + 0.5 * (a - a * a) * (2 * a - 1)
    a = np.clip((a - 0.04) / 0.94, 0, 1); a = 0.5 + (a - 0.5) * 1.16
    g = (a @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]; a = g + (a - g) * 1.3
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

_GR = None
def grao(im, t):
    global _GR
    if _GR is None: _GR = [np.random.RandomState(s).normal(0, 3.2, (H // 2, W // 2, 1)).astype(np.float32) for s in range(4)]
    g = np.repeat(np.repeat(_GR[int(t * 30) % 4], 2, 0), 2, 1)
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))

_cache = {}
def quadro(i, j):
    j = max(1, min(NFR[i], j)); key = (i, j)
    if key in _cache: return _cache[key]
    f = f'{D}/anim/{i:02d}/{j:04d}.png'
    im = Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS)
    im = grade(im) if not os.environ.get('LEVE') else ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.04)).enhance(1.04)
    if len(_cache) > 6: _cache.clear()
    _cache[key] = im; return im

VIN = None
def vinheta():
    global VIN
    if VIN is None:
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.62)) ** 2)
        a = np.clip((r - 0.55) * 0.9, 0, 0.55)
        # escurece topo e base para o texto ler bem
        a = np.maximum(a, np.clip((330 - y) / 330, 0, 1) * 0.5); a = np.maximum(a, np.clip((y - 1450) / 470, 0, 1) * 0.55)
        VIN = Image.fromarray((a * 255).astype(np.uint8))
    return VIN

def cctv(im, t):
    g = im.convert('L'); g = ImageEnhance.Contrast(g).enhance(1.3)
    im = Image.merge('RGB', (g.point(lambda v: v * 0.75), g, g.point(lambda v: v * 0.8)))
    d = ImageDraw.Draw(im)
    for y in range(0, H, 6): d.line((0, y, W, y), fill=(0, 0, 0), width=2)
    if int(t * 2) % 2 == 0: d.ellipse((60, 360, 100, 400), fill=(230, 20, 20))
    d.text((115, 352), 'REC', font=MONT(48), fill=(255, 255, 255))
    d.text((60, 1420), 'CAM 03  BR  27/09/2016  02:14', font=MONT(40, 'Bold'), fill=(255, 255, 255))
    return im

def texto_c(d, xy, s, f, fill, sw=10, sc=(0, 0, 0)):
    d.text(xy, s, font=f, fill=fill, anchor='mm', stroke_width=sw, stroke_fill=sc)

def legenda(d, t):
    for b in BLOCOS:
        if b[0][1] - 0.05 <= t < b[-1][2] + 0.12:
            pal = [w[0].upper() for w in b]; f = ANTON(104)
            larg = [d.textlength(p, font=f) for p in pal]; esp = 26; tot = sum(larg) + esp * (len(pal) - 1)
            if tot > 960: f = ANTON(int(104 * 960 / tot)); larg = [d.textlength(p, font=f) for p in pal]; tot = sum(larg) + esp * (len(pal) - 1)
            x = W / 2 - tot / 2; y = 1260
            u = min(1, (t - b[0][1] + 0.05) / 0.12); pop = 0.86 + 0.14 * u
            for (w, s, e), p, L in zip(b, pal, larg):
                ativo = s <= t < e + 0.05
                cor = (255, 225, 30) if ativo else (255, 255, 255)
                d.text((x + L / 2, y), p, font=f if pop > 0.99 else ANTON(int(f.size * pop)), fill=cor, anchor='mm', stroke_width=11, stroke_fill=(0, 0, 0))
                x += L + esp
            return

def cabecalho(im, d, t):
    # selo "CASO REAL" + título do caso
    d.rounded_rectangle((W / 2 - 150, 260, W / 2 + 150, 316), 28, fill=(220, 30, 30))
    d.text((W / 2, 288), 'CASO REAL', font=MONT(36, 'Black'), fill=(255, 255, 255), anchor='mm')
    texto_c(d, (W / 2, 372), C['titulo'].upper(), ANTON(78), (255, 255, 255), 8)
    d.text((W / 2, 432), f"{C['onde']}  ·  {C['ano']}", font=MONT(32, 'Bold'), fill=(255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))

def abertura(im, d, t):
    # gancho nos primeiros 2,2 s
    if t > 2.4: return
    a = 1 if t < 2.0 else (2.4 - t) / 0.4
    ov = Image.new('RGBA', (W, H), (0, 0, 0, int(140 * a))); im.paste(ov, (0, 0), ov)
    s = 1 + 0.25 * max(0, 0.25 - t) / 0.25
    texto_c(d, (W / 2, 820), 'ISSO ACONTECEU', ANTON(int(96 * s)), (255, 255, 255), 10)
    texto_c(d, (W / 2, 930), 'DE VERDADE', ANTON(int(120 * s)), (255, 225, 30), 12)
    texto_c(d, (W / 2, 1050), C['onde'], MONT(40, 'Black'), (255, 255, 255), 6)

def final(im, d, t):
    if t < CTA[0] - 0.2: return
    u = min(1, (t - CTA[0] + 0.2) / 0.35); y = 860 + (1 - u) * 80
    b = 1 + 0.05 * math.sin(t * 9)
    wbox = 640 * b; hbox = 130 * b
    d.rounded_rectangle((W / 2 - wbox / 2, y - hbox / 2, W / 2 + wbox / 2, y + hbox / 2), int(hbox / 2), fill=(255, 255, 255), outline=(0, 0, 0), width=6)
    d.text((W / 2, y), '@fatosreais0', font=MONT(int(64 * b), 'Black'), fill=(220, 30, 30), anchor='mm')
    d.rounded_rectangle((W / 2 - 170, y + 95, W / 2 + 170, y + 175), 40, fill=(220, 30, 30))
    d.text((W / 2, y + 135), '+ SEGUIR', font=MONT(46, 'Black'), fill=(255, 255, 255), anchor='mm')
    d.text((W / 2, 1560), 'Fatos de reportagens. Animação e voz feitas com IA.', font=MONT(28, 'SemiBold'), fill=(235, 235, 235), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))

# capa (1º quadro = capa do TikTok): cena do caso + faixa colorida low-poly + chamada pequena + título grande amarelo
CAPA = {  # caso: (cena, posição, zoom, cor de fundo, chamada, título)
 'agroglifos': (2, 0.5, 1.15, (40, 150, 60), 'MISTÉRIO NO SUL', 'AGROGLIFOS'),
 'villasboas': (5, 0.4, 1.0, (200, 40, 50), 'LEVADO PARA UM', 'DISCO VOADOR'),
 'varginha': (2, 0.6, 1.2, (120, 50, 170), 'CASO REAL', 'ET DE VARGINHA'),
 'noiteovnis': (4, 0.5, 1.1, (30, 90, 200), 'A FAB PERSEGUIU', 'OVNIS NO CÉU'),
 'colares': (2, 0.5, 1.15, (220, 110, 20), 'O ATAQUE DAS LUZES', 'CHUPA-CHUPA'),
 'morenao': (3, 0.5, 1.1, (20, 140, 120), 'MILHARES VIRAM', 'OVNI NO ESTÁDIO'),
 'campolargo': (4, 0.6, 1.15, (60, 70, 100), 'ELE FILMOU TUDO', 'LUZES NO PARANÁ'),
 'bichara': (4, 0.5, 1.2, (170, 30, 90), 'SUMIU DO QUARTEL', 'O SOLDADO'),
 'mascaras': (2, 0.5, 1.15, (90, 90, 90), 'MISTÉRIO EM NITERÓI', 'MÁSCARAS DE CHUMBO'),
 'trenzinho': (2, 0.5, 1.1, (230, 70, 140), 'OVNI OU SATÉLITE?', 'TREM DE LUZES'),
}
CAPA_T = 0.1
def _lowpoly(cor, w, h, seed):
    import random; r = random.Random(seed); im = Image.new('RGB', (w, h), cor); d = ImageDraw.Draw(im)
    pts = {}
    for gy in range(0, 9):
        for gx in range(0, 7): pts[gx, gy] = (gx * w / 6 + r.uniform(-50, 50) * (0 < gx < 6), gy * h / 8 + r.uniform(-40, 40) * (0 < gy < 8))
    for gy in range(8):
        for gx in range(6):
            a, b, c, e = pts[gx, gy], pts[gx + 1, gy], pts[gx, gy + 1], pts[gx + 1, gy + 1]
            for tri in ((a, b, e), (a, e, c)):
                f = r.uniform(0.78, 1.22); d.polygon(tri, fill=tuple(min(255, int(v * f)) for v in cor))
    return im
def _ajusta(txt, fonte, tam, larg):
    while tam > 40 and ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=fonte(tam)) > larg: tam -= 4
    return tam
def capa():
    i, f, z, cor, cham, tit = CAPA.get(k, (1, 0.5, 1.1, (200, 40, 50), 'CASO REAL', C.get('titulo', '').upper()))
    i = min(i, len(PH) - 1)
    if os.environ.get('LEVE'): z = 1.0
    cena = quadro(i, max(1, int(NFR[i] * f))).copy()
    if not os.environ.get('LEVE'): cena = ImageEnhance.Contrast(ImageEnhance.Color(cena).enhance(1.2)).enhance(1.1)
    else: cena = ImageEnhance.Brightness(cena).enhance(1.35)
    if z > 1:
        cw, ch = int(W / z), int(H / z); x0 = (W - cw) // 2; y0 = int((H - ch) * 0.65)
        cena = cena.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
    desc = Image.new('RGB', (W, H)); desc.paste(cena, (0, 320)); cena = desc  # cena desce pra ficar abaixo do título
    fundo = _lowpoly(cor, W, H, hash(k) % 1000)
    y = np.mgrid[0:H, 0:W][0]
    m = np.clip((y - 720) / 300, 0, 1)  # topo colorido, cena aparece de 430 px pra baixo
    im = Image.composite(cena, fundo, Image.fromarray((m * 255).astype(np.uint8)))
    v = vinheta().point(lambda x: int(x * 0.5)); im.paste((0, 0, 0), (0, 0), v)
    d = ImageDraw.Draw(im)
    ts = _ajusta(cham, lambda s: MONT(s, 'Black'), 74, 900)
    d.text((W / 2, 400), cham, font=MONT(ts, 'Black'), fill=(255, 255, 255), anchor='mm', stroke_width=9, stroke_fill=(20, 15, 10))
    linhas = [tit]
    if len(tit) > 12 and ' ' in tit:
        ws = tit.split(); md = len(ws) // 2 if len(ws) > 2 else 1; linhas = [' '.join(ws[:md]), ' '.join(ws[md:])]
    tt = min(_ajusta(l, ANTON, 230, 1000) for l in linhas)
    for n, l in enumerate(linhas):
        yy = 560 + n * tt * 1.02
        d.text((W / 2 + 8, yy + 10), l, font=ANTON(tt), fill=(20, 15, 10), anchor='mm', stroke_width=16, stroke_fill=(20, 15, 10))
        d.text((W / 2, yy), l, font=ANTON(tt), fill=(255, 214, 20), anchor='mm', stroke_width=14, stroke_fill=(25, 18, 12))
    return im

def frame(t):
    if t < CAPA_T: return capa()
    i = max(j for j in range(len(JAN)) if JAN[j][0] <= t + 1e-6)
    a, b = JAN[i]; tl = t - a; efe = falas[i][2]
    im = quadro(i, int(tl * FPSR) + 1).copy()
    # transição: corte com leve fusão
    if i > 0 and tl < 0.2:
        pa, pb = JAN[i - 1]; prev = quadro(i - 1, int((t - pa) * FPSR) + 1)
        im = Image.blend(prev, im, tl / 0.2)
    if efe.get('cctv'): im = cctv(im, tl)
    if efe.get('flash') and tl < 0.5: im = Image.blend(im, Image.new('RGB', (W, H), (255, 255, 240)), 0.8 * (1 - tl / 0.5))
    im = grao(im, t)
    im.paste((0, 0, 0), (0, 0), vinheta())
    d = ImageDraw.Draw(im)
    abertura(im, d, t)
    if t > 2.2: cabecalho(im, d, t)
    legenda(d, t); final(im, d, t)
    return im

if __name__ == '__main__':
    if len(sys.argv) > 4:
        frame(float(sys.argv[4])).save(f'{D}/teste_anim.jpg', quality=88); sys.exit()
    t0, t1 = float(sys.argv[2]), float(sys.argv[3]); out = f'{D}/va_{int(t0 * 100):06d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n0 = round(t0 * FPS); n1 = round(t1 * FPS)
    for n in range(n0, n1): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait(); print('OK', out)
