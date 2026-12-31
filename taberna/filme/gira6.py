"""hambúrguer da capa: foto final sem fagulhas + recorte exato pelas camadas + volta para o giro"""
import sys, json, cv2, numpy as np, math
m = sys.argv[1]; src = open('cair.py').read().split("if len(sys.argv)>2")[0]
sys.argv = ['cair.py', m, '97']; exec(src)
GT.clear(); A.des = B.des = lambda im, t: im; gr[:] = 0
f = 97; t = f/FPS; im = np.clip(quadro(f), 0, 1)*255
z0 = np.zeros((H, W, 3), np.float32); al = 1-(cena(t, z0+1)-cena(t, z0)).mean(2)
z = 1.0+.055*t/4; al = cv2.warpAffine(al.astype(np.float32), np.float32([[z, 0, CX*(1-z)], [0, z, CHAO*.8*(1-z)]]), (W, H))
a = im.astype('uint8'); mk = (al > .5).astype('uint8'); mk = cv2.morphologyEx(mk, cv2.MORPH_CLOSE, np.ones((9, 9), 'uint8')); cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); mk[:] = 0; cv2.drawContours(mk, [max(cs, key=cv2.contourArea)], -1, 1, -1)
R_ = '/home/user/aprendacomido-vidios/taberna/'; cv2.imwrite(f'{R_}i/capa-{m}.webp', a, [cv2.IMWRITE_WEBP_QUALITY, 90])
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
import gira3, gira2
def aj(n):
    ys = np.where(mk.any(1))[0]; ya, yb = int(ys[0]), int(ys[-1]); h = yb-ya+1; c = CX
    L = np.array([np.where(mk[y])[0][0] for y in range(ya, yb+1)], float); D = np.array([np.where(mk[y])[0][-1] for y in range(ya, yb+1)], float)
    base = slice(int(h*.86), int(h*.97)); c = float(np.median((L+D)[base]/2))
    r = np.maximum(c-L, D-c)+1; de = np.maximum(np.minimum(c-L, D-c), 4); k = max(3, int(h*.022)); e = gaussian_filter1d(maximum_filter1d(r, 2*k+1), k*.6); tt = int(h*.17); e[:tt] = np.maximum(gaussian_filter1d(r, 1)[:tt], 1); e = np.maximum(e, r)
    return a, [dict(ya=ya, yb=yb, L=L, D=D, m=mk, c=c, r=e, d=np.maximum(np.minimum(gaussian_filter1d(de, 1.5), de+1)*.96, e*.6))]
gira3.ajusta = aj; n, out = gira3.assa(f'capa-{m}'); json.dump(out, open(f'/dev/shm/t/capa-{m}.json', 'w'))
x, b = aj(''); w = [cv2.resize(q, None, fx=.5, fy=.5) for q in [np.where(mk[..., None] > 0, x, x//4)]+[gira2.quadro(x, b, np.radians(g)) for g in (0, 20, 45, 70)]]
if m == 'd': w = [q[:, 170:470] for q in w]
cv2.imwrite(f'/dev/shm/t/capa-{m}.jpg', np.hstack(w), [1, 90]); print(m, out[0]['c'], out[0]['ya'], out[0]['n'])
