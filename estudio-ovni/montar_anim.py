# Monta o vídeo animado em tela cheia (estilo TikTok): animação 3D + legenda palavra a palavra + título + CTA.
# Uso: python3 montar_anim.py <causo> <t0> <t1> [teste_t]
import sys, os, json, math, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0)
import roteiros
k = sys.argv[1]; C = roteiros.CAUSOS[k]; D = f'{H0}/trab/{k}'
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

_cache = {}
def quadro(i, j):
    j = max(1, min(NFR[i], j)); key = (i, j)
    if key in _cache: return _cache[key]
    f = f'{D}/anim/{i:02d}/{j:04d}.png'
    im = Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.07)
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
    d.rounded_rectangle((W / 2 - 150, 150, W / 2 + 150, 206), 28, fill=(220, 30, 30))
    d.text((W / 2, 178), 'CASO REAL', font=MONT(36, 'Black'), fill=(255, 255, 255), anchor='mm')
    texto_c(d, (W / 2, 262), C['titulo'].upper(), ANTON(78), (255, 255, 255), 8)
    d.text((W / 2, 322), f"{C['onde']}  ·  {C['ano']}", font=MONT(32, 'Bold'), fill=(255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))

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

def frame(t):
    i = max(j for j in range(len(JAN)) if JAN[j][0] <= t + 1e-6)
    a, b = JAN[i]; tl = t - a; efe = falas[i][2]
    im = quadro(i, int(tl * FPSR) + 1).copy()
    # transição: corte com leve fusão
    if i > 0 and tl < 0.2:
        pa, pb = JAN[i - 1]; prev = quadro(i - 1, int((t - pa) * FPSR) + 1)
        im = Image.blend(prev, im, tl / 0.2)
    if efe.get('cctv'): im = cctv(im, tl)
    if efe.get('flash') and tl < 0.5: im = Image.blend(im, Image.new('RGB', (W, H), (255, 255, 240)), 0.8 * (1 - tl / 0.5))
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
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n0 = round(t0 * FPS); n1 = round(t1 * FPS)
    for n in range(n0, n1): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait(); print('OK', out)
