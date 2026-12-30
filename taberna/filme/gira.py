"""recorta o hambúrguer de cada foto e testa o giro (a textura da própria foto corre em volta)"""
import cv2, numpy as np, json, sys
R = '/home/user/aprendacomido-vidios/taberna/i/'; O = '/dev/shm/t/'
# caixas na folha 360x412: x0,y0,x1,y1
CX = dict(simples=[(62,118,292,304)], tudo=[(405-360,120,676-360,336)], tudao=[(768-720,86,1032-720,352)], duplo=[(1134-1080,100,1372-1080,318)], salada=[(1472-1440,120,1760-1440,336)], bacon=[(1825-1800,122,2134-1800,336)],
 cebola=[(56,536-412,300,748-412)], especial=[(390-360,536-412,680-360,760-412)], combo=[(776-720,592-412,1024-720,782-412)], casal=[(1096-1080,634-412,1268-1080,788-412),(1268-1080,634-412,1440-1080,790-412)], bfritas=[(1548-1440,588-412,1704-1440,734-412)])
def suave(v, s): return cv2.GaussianBlur(v.reshape(-1, 1).astype(np.float32), (1, 0) if 0 else (0, 0), s).ravel()
def prepara(n):
    a = cv2.imread(R+n+'.webp'); H, W = a.shape[:2]; out = []
    for x0, y0, x1, y1 in CX[n]:
        x0, x1 = int(x0*W/360), min(W-1, int(x1*W/360)); y0, y1 = int(y0*H/412), int(y1*H/412)
        m = np.zeros((H, W), 'uint8'); cv2.grabCut(a, m, (x0, y0, x1-x0, y1-y0), np.zeros((1, 65)), np.zeros((1, 65)), 7, cv2.GC_INIT_WITH_RECT)
        f = ((m == 1) | (m == 3)).astype('uint8'); f = cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((15, 15), 'uint8')); f = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((5, 5), 'uint8'))
        k, lb, st, _ = cv2.connectedComponentsWithStats(f); f = (lb == 1+st[1:, 4].argmax()).astype('uint8')
        cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f[:] = 0; cv2.drawContours(f, cs, -1, 1, -1)
        ys = np.where(f.any(1))[0]; ya, yb = ys[0], ys[-1]; L = np.zeros(yb-ya+1); D = L.copy()
        for i, y in enumerate(range(ya, yb+1)): q = np.where(f[y])[0]; L[i], D[i] = q[0], q[-1]
        out.append(dict(ya=int(ya), yb=int(yb), L=L, D=D, m=f))
    return a, out
def quadro(a, bs, rot, A=np.radians(62), e=.10):
    H, W = a.shape[:2]; fa = a.astype(np.float32); res = fa.copy()
    for b in bs:
        ya, yb = b['ya'], b['yb']; n = yb-ya+1; m = b['m'].astype(np.float32)
        s = W*.05; lum = fa.mean(2); lb = cv2.GaussianBlur(lum*m, (0, 0), s)/(cv2.GaussianBlur(m, (0, 0), s)+1e-3)
        Y, X = np.mgrid[ya:yb+1, 0:W].astype(np.float32); c = ((b['L']+b['D'])/2)[:, None]; r = ((b['D']-b['L'])/2+.5)[:, None]
        th = np.arcsin(np.clip((X-c)/r, -1, 1)); p = th+rot; t = np.abs((p+A) % (4*A)-2*A)-A; t = -t
        rm = np.median(r); ys = np.clip(Y+e*rm*(np.cos(t)-np.cos(th)), ya, yb); i = np.clip(ys-ya, 0, n-1)
        ci = np.interp(i.ravel(), np.arange(n), c[:, 0]).reshape(i.shape); ri = np.interp(i.ravel(), np.arange(n), r[:, 0]).reshape(i.shape)
        xs = (ci+ri*.97*np.sin(t)).astype(np.float32); ys = ys.astype(np.float32)
        g = cv2.remap(fa, xs, ys, cv2.INTER_CUBIC); ls = cv2.remap(lb.astype(np.float32), xs, ys, cv2.INTER_LINEAR)
        g = g*np.clip(lb[ya:yb+1]/(ls+4), .35, 2.2)[..., None]
        k = cv2.GaussianBlur(cv2.erode(b['m'], np.ones((3, 3), 'uint8')).astype(np.float32), (0, 0), 1.2)[ya:yb+1, :, None]*min(1, abs(rot)/.15)
        res[ya:yb+1] = res[ya:yb+1]*(1-k)+g*k
    return np.clip(res, 0, 255).astype('uint8')
if __name__ == '__main__':
    L = []
    for n in sys.argv[1:]:
        a, b = prepara(n); mm = a.copy()
        for q in b: mm[q['m'] == 0] = mm[q['m'] == 0]//1 if len(b) > 1 else mm[q['m'] == 0]//5
        L.append(np.hstack([cv2.resize(x, (320, 366)) for x in [mm]+[quadro(a, b, np.radians(g)) for g in (0, 25, 60, 100, 170)]]))
    cv2.imwrite(O+'g.jpg', np.vstack(L), [1, 90])
