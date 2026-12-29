# Desenha o "trenzinho" de satélites (fila de pontos de luz com brilho) no céu de uma imagem.
import sys
from PIL import Image, ImageDraw, ImageFilter
src, out, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7]); n = int(sys.argv[7]) if len(sys.argv) > 7 else 24
im = Image.open(src).convert('RGB'); W, H = im.size
glow = Image.new('L', (W, H), 0); core = Image.new('L', (W, H), 0); dg, dc = ImageDraw.Draw(glow), ImageDraw.Draw(core)
for i in range(n):
    t = i / (n - 1); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t; r = 2.2 if i % 5 else 2.8
    dg.ellipse((x - 7, y - 7, x + 7, y + 7), fill=150); dc.ellipse((x - r, y - r, x + r, y + r), fill=255)
glow = glow.filter(ImageFilter.GaussianBlur(6)); core = core.filter(ImageFilter.GaussianBlur(0.8))
br = Image.new('RGB', (W, H), (235, 240, 255))
im = Image.composite(br, im, glow.point(lambda v: int(v * 0.55))); im = Image.composite(br, im, core)
im.save(out); print('OK', out)
