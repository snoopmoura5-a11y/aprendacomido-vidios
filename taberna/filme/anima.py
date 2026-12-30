import cv2
from PIL import Image
c = cv2.VideoCapture('fogo.mp4'); F = []
while 1:
    o, f = c.read()
    if not o: break
    F.append(Image.fromarray(cv2.cvtColor(cv2.resize(f, (400, 500), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)))
F = F[::2]
F[0].save('fogo-anima.webp', save_all=True, append_images=F[1:], duration=83, loop=0, quality=62, method=6)
print(len(F))
