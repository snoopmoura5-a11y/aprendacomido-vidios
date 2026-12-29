# Transforma as imagens de cada cena em quadros animados (zoom/pan lento de cinema) no formato que o montar_anim.py lê.
# Uso: python3 kenburns.py <dir_trab> img0 img1 ... (uma imagem por fala, na ordem)
import sys, os, json, math
from PIL import Image, ImageFilter
D = sys.argv[1]; imgs = sys.argv[2:]; FPS = 15; W, H = 810, 1440
T = json.load(open(f'{D}/tempos.json')); PH = T['PH']
def janela(i):
    a = 0 if i == 0 else PH[i][0] - 0.35; b = PH[i + 1][0] - 0.35 if i < len(PH) - 1 else T['dur']; return a, b
MOV = [('in', 0.5, 0.45), ('pan', 0.0, 1.0), ('in', 0.5, 0.55), ('out', 0.5, 0.5), ('pan', 1.0, 0.0), ('in', 0.5, 0.4), ('out', 0.5, 0.5), ('in', 0.5, 0.45)]
for i, p in enumerate(imgs):
    src = Image.open(p).convert('RGB').resize((W * 2 // 1, H * 2 // 1), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    a, b = janela(i); N = int(math.ceil((b - a) * FPS)) + 1
    out = f'{D}/anim/{i:02d}'; os.makedirs(out, exist_ok=True)
    tipo, fx, fy = MOV[i % len(MOV)]
    for f in range(N):
        u = f / max(1, N - 1); u = u * u * (3 - 2 * u)  # suaviza
        if tipo == 'in': z = 1.0 + 0.14 * u; cx, cy = 0.5 + (fx - 0.5) * u * 0.3, 0.5 + (fy - 0.5) * u * 0.3
        elif tipo == 'out': z = 1.14 - 0.14 * u; cx, cy = 0.5, 0.5
        elif tipo == 'pan': z = 1.12; cx, cy = fx + (fy - fx) * u, 0.5; cx = 0.5 + (cx - 0.5) * 0.1 / 0.5 * 0.5
        else: z = 1.12; cx, cy = 0.5, 0.56 - 0.12 * u
        sw, sh = src.width / z, src.height / z
        x0 = max(0.0, min(cx * src.width - sw / 2, src.width - sw)); y0 = max(0.0, min(cy * src.height - sh / 2, src.height - sh))
        fr = src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + sw, y0 + sh))
        fr.save(f'{out}/{f + 1:04d}.png', compress_level=1)
    print('OK', i, N, flush=True)
