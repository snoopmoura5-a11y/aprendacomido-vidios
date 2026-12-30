"""assa, para cada foto, a volta do hambúrguer (90 graus que se repetem) + luz + recorte"""
import cv2, numpy as np, json, os, sys
from multiprocessing import Pool
from gira import CX
from gira2 import ajusta, V, S
T = 512; E = .09
R = '/home/user/aprendacomido-vidios/taberna/gira/'
def assa(n):
    cv2.setNumThreads(1)
    a, bs = ajusta(n); H, W = a.shape[:2]; fa = a.astype(np.float32); out = []; LZ = np.zeros((H, W, 3), np.float32); PZ = np.zeros((H, W, 1), np.float32); AL = np.zeros((H, W), np.float32)
    for j, b in enumerate(bs):
        ya, yb = b['ya'], b['yb']; n_ = yb-ya+1; m = b['m'].astype(np.float32); s = W*.045; c = b['c']; rm = float(np.median(b['r'])); er = E*rm
        lb = cv2.GaussianBlur(fa*m[..., None], (0, 0), s)/(cv2.GaussianBlur(m, (0, 0), s)+1e-3)[..., None]
        lum = lb.mean(2, keepdims=True); lb = .55*lb+.45*lum                      # equaliza a luz e um pouco da cor
        v = (np.arange(T)+.5)/T; h = (ya-er)+v*(n_+er)
        def am(t):
            tt, hh = np.meshgrid(t, h); w = np.clip((hh-ya)/(n_*.25), 0, 1); ys = np.clip(hh+er*np.cos(tt)*w, ya, yb); i = (ys-ya).ravel(); g = np.arange(n_)
            ri = np.interp(i, g, b['r']).reshape(ys.shape); di = np.interp(i, g, b['d']).reshape(ys.shape); q = ri*np.sin(tt)
            q = np.where(np.abs(q) > di*.86, np.sign(q)*(di*.86+(di*.14)*np.tanh((np.abs(q)-di*.86)/(di*.14+1e-3))), q)
            xs = (c+q).astype(np.float32); ys = ys.astype(np.float32)
            return cv2.remap(fa, xs, ys, cv2.INTER_CUBIC)/(cv2.remap(lb.astype(np.float32), xs, ys, cv2.INTER_LINEAR)+4)
        t = ((np.arange(T)+.5)/T*2-1)*V
        k = np.clip((np.abs(t)-(V-S))/(2*S), 0, .5)[None, :, None]; U = am(t)*(1-k)+am(t-np.sign(t)*2*V)*k
        U = U+(U-cv2.GaussianBlur(U, (0, 0), 1.6))*.5
        cv2.imwrite(f'{R}{n}{j or ""}.webp', np.clip(U*110, 0, 255).astype('uint8'), [cv2.IMWRITE_WEBP_QUALITY, 80])
        k = cv2.GaussianBlur(cv2.erode(b['m'], np.ones((3, 3), 'uint8')).astype(np.float32), (0, 0), 1.1)
        AL = np.maximum(AL, k); w = cv2.GaussianBlur(m, (0, 0), s*.7)[..., None]; LZ += lb*w; PZ += w
        out.append(dict(c=round(c/W, 5), ya=round(ya/H, 5), n=round(n_/H, 5), er=round(er/H, 5), r=[round(float(x)/W, 4) for x in np.interp(np.linspace(0, n_-1, 64), np.arange(n_), b['r'])]))
    lz = cv2.resize(LZ/(PZ+1e-3), (W//4, H//4), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{R}{n}-luz.webp', np.clip(lz, 0, 255).astype('uint8'), [cv2.IMWRITE_WEBP_QUALITY, 88])
    cv2.imwrite(f'{R}{n}-mas.webp', np.clip(AL*255, 0, 255).astype('uint8'), [cv2.IMWRITE_WEBP_QUALITY, 80])
    return n, out
if __name__ == '__main__':
    os.makedirs(R, exist_ok=True)
    with Pool(2) as p: G = dict(p.imap_unordered(assa, list(CX)))
    s = '// giro do hambúrguer: gerado por filme/gira3.py (não mexer)\nconst GIRO = '+json.dumps(G, separators=(',', ':'))+';\n'
    open(R+'giro.js', 'w').write(s); print(len(s), sum(os.path.getsize(R+f) for f in os.listdir(R)))
