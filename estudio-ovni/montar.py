# Monta o vídeo vertical em estilo gibi. Uso: python3 montar.py <causo>
import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roteiros
k = sys.argv[1]; H0 = '/tmp/claude-0/s/600753034898/scratchpad/hq'; D = f'{H0}/trab/{k}'
CA = roteiros.CAUSOS[k]; T = json.load(open(f'{D}/tempos.json')); PH = T['PH']; DUR = T['dur']
W, H, FPS = 1080, 1920, 30
F = lambda n, s: ImageFont.truetype(f'{H0}/fonts/{n}', s)
BANG = lambda s: F('Bangers-Regular.ttf', s); COMIC = lambda s: F('ComicNeue-Bold.ttf', s)
COR = tuple(CA['cor'])

# ---------- fundo fixo: azul-noite com retícula e estrelas
def fundo():
    bg = Image.new('RGB', (W, H), (14, 16, 38)); d = ImageDraw.Draw(bg); rnd = random.Random(1)
    for y in range(0, H, 18):
        for x in range((y // 18) % 2 * 9, W, 18):
            r = 2.2 + 1.6 * math.sin(x * 0.004 + y * 0.003)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(26, 30, 66))
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(H); r = rnd.choice([1, 1, 2, 3]); d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 210, 255))
    return bg
BG = fundo()

def texto_contorno(d, xy, txt, fonte, cor, borda=6, sombra=True, anchor='la'):
    x, y = xy
    if sombra: d.text((x + 6, y + 7), txt, font=fonte, fill=(0, 0, 0), anchor=anchor, stroke_width=borda, stroke_fill=(0, 0, 0))
    d.text((x, y), txt, font=fonte, fill=cor, anchor=anchor, stroke_width=borda, stroke_fill=(10, 8, 12))

def quebra(txt, fonte, larg, d):
    ls, l = [], ''
    for w in txt.split():
        t = (l + ' ' + w).strip()
        if d.textlength(t, font=fonte) <= larg: l = t
        else: ls.append(l); l = w
    ls.append(l); return ls

# ---------- cabeçalho (nome do caso)
def cabecalho(t):
    im = Image.new('RGBA', (W, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = min(1, t / 0.5); esc = 0.6 + 0.4 * (1 - (1 - s) ** 3) + (0.06 * math.sin(min(1, t / 0.5) * math.pi))
    # selo da série
    d.rounded_rectangle((300, 26, 780, 82), 14, fill=(225, 40, 40), outline=(10, 8, 12), width=5)
    d.text((540, 55), 'CAUSOS DE OVNI', font=BANG(46), fill=(255, 255, 255), anchor='mm')
    nome = CA['caso']; fs = 112
    while d.textlength(nome, font=BANG(fs)) > 1000: fs -= 4
    titulo = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); dt = ImageDraw.Draw(titulo)
    texto_contorno(dt, (540, 90), nome, BANG(fs), COR, borda=7, anchor='mm')
    tw = int(W * esc); th = int(170 * esc); titulo = titulo.resize((tw, th), Image.LANCZOS)
    im.alpha_composite(titulo, ((W - tw) // 2, 92 + (170 - th) // 2))
    sub = f"{CA['onde']} · {CA['ano']}"; fs2 = 40
    while d.textlength(sub, font=COMIC(fs2)) > 1000: fs2 -= 2
    d.text((540, 300), sub, font=COMIC(fs2), fill=(235, 235, 245), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

# ---------- quadros
PX, PY, PW, PHh = 40, 370, 1000, 1150
def carrega(i):
    f = f'{D}/q/{i:02d}.png'
    if os.path.exists(f): return Image.open(f).convert('RGB')
    alt = f'{H0}/trab/trigo/prev/{i:02d}.png'
    if not os.path.exists(alt): alt = f'{H0}/trab/trigo/prev/00.png'
    return Image.open(alt).convert('RGB').resize((1150, 1330))
quadros = [carrega(i) for i in range(len(PH))]
def estiliza(im):
    im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.08)
    a = np.asarray(im).astype(np.float32) / 255; lum = a.max(2)
    br = np.clip((lum - 0.72) / 0.28, 0, 1)[..., None] * a
    g = Image.fromarray((br * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))
    out = np.clip(a + np.asarray(g).astype(np.float32) / 255 * 0.9, 0, 1)
    return Image.fromarray((out * 255).astype(np.uint8))
quadros = [estiliza(q) for q in quadros]

def cctv(im, t):
    g = im.convert('L'); g = ImageEnhance.Contrast(g).enhance(1.3)
    im = Image.merge('RGB', (g.point(lambda v: v * 0.75), g, g.point(lambda v: v * 0.8)))
    d = ImageDraw.Draw(im)
    for y in range(0, im.height, 6): d.line((0, y, im.width, y), fill=(0, 0, 0), width=2)
    if int(t * 2) % 2 == 0: d.ellipse((40, 40, 80, 80), fill=(230, 20, 20))
    d.text((95, 38), 'REC', font=BANG(54), fill=(255, 255, 255))
    d.text((40, im.height - 80), 'CAM 03  BR  27/09/2016  02:14', font=COMIC(44), fill=(255, 255, 255))
    return im

def painel(i, tl, efe):
    src = quadros[i]; sw, sh = src.size
    z = 1.0 + 0.07 * min(1, tl / 9)  # zoom lento
    cw, ch = sw / z * (PW / sw) * (sw / PW), sh / z
    cw = sw / z; ch = sh / z
    ox = (sw - cw) * (0.5 + 0.25 * math.sin(i * 1.7)); oy = (sh - ch) * (0.5 + 0.25 * math.cos(i * 1.3))
    if efe.get('tremor') and tl < 0.8:
        a = (0.8 - tl) * 22; ox += math.sin(tl * 90) * a; oy += math.cos(tl * 77) * a
    ox = max(0, min(sw - cw, ox)); oy = max(0, min(sh - ch, oy))
    p = src.crop((int(ox), int(oy), int(ox + cw), int(oy + ch))).resize((PW, PHh), Image.BILINEAR)
    if efe.get('cctv'): p = cctv(p, tl)
    if efe.get('flash') and tl < 0.5:
        p = Image.blend(p, Image.new('RGB', p.size, (255, 255, 240)), 0.85 * (1 - tl / 0.5))
    p = p.convert('RGBA'); d = ImageDraw.Draw(p)
    # onomatopeia
    som = efe.get('som')
    if som and tl > 0.35:
        s = min(1, (tl - 0.35) / 0.25); esc = 0.3 + 0.7 * s + 0.15 * math.sin(s * math.pi)
        fs = 150 if len(som) < 8 else 110
        lay = Image.new('RGBA', (900, 260), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        texto_contorno(dl, (450, 130), som, BANG(fs), (255, 232, 60), borda=9, anchor='mm')
        lay = lay.rotate(8 if i % 2 else -8, expand=True, resample=Image.BICUBIC)
        lw, lh = int(lay.width * esc), int(lay.height * esc); lay = lay.resize((lw, lh), Image.LANCZOS)
        cx, cy = (PW * (0.62 if i % 2 else 0.38), 190)
        p.alpha_composite(lay, (int(cx - lw / 2), int(cy - lh / 2)))
    # balões de fala
    bal = efe.get('balao')
    if bal and tl > 0.6:
        partes = bal.split('|')
        for j, b in enumerate(partes):
            if tl < 0.6 + j * 1.4: continue
            fb = COMIC(58); ls = quebra(b, fb, 430, d); bw = max(d.textlength(l, font=fb) for l in ls) + 70; bh = 72 * len(ls) + 50
            bx = 60 if j == 0 else PW - bw - 60; by = 330 + j * 40
            if len(partes) == 1: bx = (PW - bw) / 2 + 60
            tx = bx + bw * (0.3 if j == 0 else 0.7)
            d.polygon([(tx - 30, by + bh - 10), (tx + 30, by + bh - 10), (tx + (40 if j == 0 else -40), by + bh + 80)], fill=(255, 255, 255), outline=(0, 0, 0), width=6)
            d.ellipse((bx, by, bx + bw, by + bh), fill=(255, 255, 255), outline=(0, 0, 0), width=6)
            d.polygon([(tx - 24, by + bh - 14), (tx + 24, by + bh - 14), (tx + (36 if j == 0 else -36), by + bh + 70)], fill=(255, 255, 255))
            for q, l in enumerate(ls): d.text((bx + bw / 2, by + 50 + q * 72), l, font=fb, fill=(10, 10, 10), anchor='mm')
    # moldura do quadrinho
    fr = Image.new('RGBA', (PW + 36, PHh + 36), (0, 0, 0, 255)); dd = ImageDraw.Draw(fr)
    dd.rectangle((8, 8, PW + 27, PHh + 27), fill=(250, 248, 240)); fr.alpha_composite(p, (18, 18))
    ImageDraw.Draw(fr).rectangle((18, 18, PW + 17, PHh + 17), outline=(0, 0, 0), width=6)
    return fr

# ---------- legenda (caixa amarela de narração, texto aparecendo junto com a voz)
def legenda(i, t):
    a, b = PH[i]; txt = roteiros.CAUSOS[k]['falas'][i][0]
    im = Image.new('RGBA', (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fs = 54; fo = COMIC(fs); ls = quebra(txt, fo, 900, d)
    while len(ls) > 4: fs -= 4; fo = COMIC(fs); ls = quebra(txt, fo, 900, d)
    lh = fs * 1.22; bh = lh * len(ls) + 56
    d.rectangle((48, 20, 1040, 20 + bh), fill=(0, 0, 0)); d.rectangle((36, 8, 1028, 8 + bh), fill=(255, 236, 140), outline=(0, 0, 0), width=6)
    total = len(txt); vis = int(total * min(1, max(0, (t - a) / max(0.5, (b - a) * 0.92))))
    cont = 0
    for q, l in enumerate(ls):
        n = len(l) + 1; mostra = l[:max(0, vis - cont)]; cont += n
        d.text((62, 36 + q * lh), l, font=fo, fill=(205, 190, 120))
        d.text((62, 36 + q * lh), mostra, font=fo, fill=(15, 12, 10))
    return im

def quadro_em(t):
    i = 0
    for j, (a, b) in enumerate(PH):
        if t >= a - 0.35: i = j
    return i

def frame(fn):
    t = fn / FPS; im = BG.copy().convert('RGBA')
    if t < PH[0][0] - 0.35:
        # abertura: título grande
        im.alpha_composite(cabecalho(t), (0, 0))
        s = min(1, t / 0.6); d = ImageDraw.Draw(im)
        texto_contorno(d, (540, 900), 'UM CASO REAL', BANG(int(80 * s) + 1), (255, 255, 255), borda=6, anchor='mm')
        texto_contorno(d, (540, 1010), 'contado em quadrinhos 3D', COMIC(int(56 * s) + 1), (255, 236, 140), borda=4, sombra=False, anchor='mm')
        return im.convert('RGB')
    if t > PH[-1][1] + 0.6:
        tf = t - PH[-1][1] - 0.6; im.alpha_composite(cabecalho(9), (0, 0)); d = ImageDraw.Draw(im); s = min(1, tf / 0.4)
        texto_contorno(d, (540, 700), 'SIGA NÓS!', BANG(int(150 * s) + 1), (255, 255, 255), borda=8, anchor='mm')
        texto_contorno(d, (540, 830), 'PRA VER MAIS TIPOS', BANG(int(86 * s) + 1), COR, borda=7, anchor='mm')
        texto_contorno(d, (540, 920), 'DE CONTEÚDO!', BANG(int(86 * s) + 1), COR, borda=7, anchor='mm')
        d.rounded_rectangle((170, 990, 910, 1090), 24, fill=(255, 255, 255), outline=(0, 0, 0), width=6)
        d.text((540, 1040), '@fatosreais0', font=COMIC(int(70 * s) + 1), fill=(225, 40, 40), anchor='mm')
        d.text((540, 1170), 'Fatos tirados de reportagens.', font=COMIC(44), fill=(230, 230, 240), anchor='mm')
        d.text((540, 1230), 'Animação e voz feitas com IA.', font=COMIC(44), fill=(230, 230, 240), anchor='mm')
        return im.convert('RGB')
    im.alpha_composite(cabecalho(9), (0, 0))
    i = quadro_em(t); a, b = PH[i]; tl = t - (a - 0.35); efe = roteiros.CAUSOS[k]['falas'][i][2]
    # quadro anterior por baixo durante a transição
    tr = min(1, tl / 0.4); e = 1 - (1 - tr) ** 3
    if i > 0 and tr < 1:
        prev = painel(i - 1, PH[i - 1][1] - PH[i - 1][0] + 0.9, roteiros.CAUSOS[k]['falas'][i - 1][2]).rotate(1.2 if (i - 1) % 2 else -1.2, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(prev, (PX - 18 - (prev.width - PW - 36) // 2 - int(e * 140), PY - 18 - (prev.height - PHh - 36) // 2))
    fr = painel(i, tl, efe).rotate(1.2 if i % 2 else -1.2, expand=True, resample=Image.BICUBIC)
    x = PX - 18 - (fr.width - PW - 36) // 2 + int((1 - e) * 1100); y = PY - 18 - (fr.height - PHh - 36) // 2
    im.alpha_composite(fr, (x, y))
    im.alpha_composite(legenda(i, t), (0, 1530))
    # número do quadro
    d = ImageDraw.Draw(im); d.text((1030, 1890), f'{i + 1}/{len(PH)}', font=BANG(36), fill=(150, 160, 210), anchor='rm')
    return im.convert('RGB')

if __name__ == '__main__':
    N = int(DUR * FPS); a0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0; a1 = int(sys.argv[3]) if len(sys.argv) > 3 else N
    if len(sys.argv) > 4:  # só um quadro de teste
        frame(int(float(sys.argv[4]) * FPS)).save(f'{D}/teste.jpg', quality=90); sys.exit()
    out = f'{D}/v_{a0:05d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for fn in range(a0, min(a1, N)): p.stdin.write(frame(fn).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
