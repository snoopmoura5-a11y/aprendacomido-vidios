# Quadros desenhados em 2D (jornal antigo etc.)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
H0 = '/tmp/claude-0/s/600753034898/scratchpad/hq'
F = lambda n, s: ImageFont.truetype(f'{H0}/fonts/{n}', s)
def jornal(w, h, nome, data, manchete, sub):
    im = Image.new('RGB', (w, h), (232, 222, 196)); d = ImageDraw.Draw(im); rnd = random.Random(3)
    serif = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
    S = lambda s: ImageFont.truetype(serif, s)
    d.text((w / 2, 110), nome, font=S(78), fill=(25, 22, 20), anchor='mm')
    d.line((60, 170, w - 60, 170), fill=(25, 22, 20), width=5); d.text((w / 2, 200), data, font=S(30), fill=(40, 35, 30), anchor='mm'); d.line((60, 228, w - 60, 228), fill=(25, 22, 20), width=3)
    y = 300
    for l in manchete:
        fs = 120
        while d.textlength(l, font=F('Bangers-Regular.ttf', fs)) > w - 120: fs -= 4
        d.text((w / 2, y), l, font=F('Bangers-Regular.ttf', fs), fill=(15, 12, 10), anchor='mm'); y += fs * 1.05
    d.text((w / 2, y + 30), sub, font=S(36), fill=(50, 40, 35), anchor='mm')
    # foto de disco voador no jornal
    fx0, fy0 = 120, y + 100; d.rectangle((fx0, fy0, w - 120, fy0 + 380), fill=(120, 115, 105), outline=(30, 28, 25), width=4)
    d.ellipse((w / 2 - 220, fy0 + 150, w / 2 + 220, fy0 + 230), fill=(45, 42, 40)); d.ellipse((w / 2 - 90, fy0 + 95, w / 2 + 90, fy0 + 190), fill=(60, 58, 55))
    for c in range(3):
        x0 = 80 + c * (w - 160) / 3; yy = fy0 + 420
        while yy < h - 60:
            d.line((x0, yy, x0 + (w - 160) / 3 - 30 - rnd.randint(0, 60), yy), fill=(110, 100, 90), width=6); yy += 26
    for _ in range(9000):
        x, yy = rnd.randrange(w), rnd.randrange(h); d.point((x, yy), fill=(200, 190, 165))
    return im.rotate(-2, resample=Image.BICUBIC, fillcolor=(30, 30, 40))
