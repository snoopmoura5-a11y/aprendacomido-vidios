import cv2, numpy as np, sys
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
from gira import prepara, O
V = np.radians(45); S = np.radians(9)          # meia fatia e emenda suave
def ajusta(n):
    a, bs = prepara(n)
    for b in bs:
        ya, yb = b['ya'], b['yb']; m = b['m']; h = yb-ya+1; c = np.median((b['L']+b['D'])/2)
        c = np.median(((b['L']+b['D'])/2)[int(h*.75):int(h*.95)])
        if n == 'casal': c = a.shape[1]*((99, 275)[b is bs[1]])/360
        if n == 'bfritas':                      # lado esquerdo = espelho do direito (o balde de batata confundia o recorte)
            c = a.shape[1]*186/360
            for y in range(ya, yb+1):
                q = np.where(m[y])[0]; w = max(0, q[-1]-c) if len(q) else 0; m[y] = 0; m[y, int(c-w):int(c+w)+1] = 1
        for y in range(ya, ya+int(h*.34)):      # pão de cima: simétrico, tira brilho do fundo
            q = np.where(m[y])[0]
            if len(q): w = min(c-q[0], q[-1]-c)*1.02+1; m[y, :max(0, int(c-w))] = 0; m[y, int(c+w)+1:] = 0
        ys = np.where(m.any(1))[0]; ya, yb = int(ys[0]), int(ys[-1]); h = yb-ya+1
        L = np.array([np.where(m[y])[0][0] for y in range(ya, yb+1)], float); D = np.array([np.where(m[y])[0][-1] for y in range(ya, yb+1)], float)
        r = np.maximum(c-L, D-c)+1; dentro = np.minimum(c-L, D-c)
        k = max(3, int(h*.05)); e = gaussian_filter1d(maximum_filter1d(r, 2*k+1), k*.6)
        t = int(h*.2); e[:t] = np.where(np.arange(t) < t, np.maximum(gaussian_filter1d(r, 1)[:t], 1), e[:t]); e = np.maximum(e, r)
        b.update(ya=ya, yb=yb, L=L, D=D, c=float(c), r=e, d=np.maximum(np.minimum(gaussian_filter1d(dentro, 1.5), dentro+1)*.96, e*.6))
    return a, bs
def quadro(a, bs, rot, e=.09):
    H, W = a.shape[:2]; fa = a.astype(np.float32); res = fa.copy()
    for b in bs:
        ya, yb = b['ya'], b['yb']; n = yb-ya+1; m = b['m'].astype(np.float32); s = W*.045; lum = fa.mean(2)
        lb = (cv2.GaussianBlur(lum*m, (0, 0), s)/(cv2.GaussianBlur(m, (0, 0), s)+1e-3)).astype(np.float32)
        Y, X = np.mgrid[ya:yb+1, 0:W].astype(np.float32); c = b['c']; r = b['r'][:, None]; rm = float(np.median(b['r']))
        th = np.arcsin(np.clip((X-c)/r, -1, 1)); p = th+rot; t = (p+V) % (2*V)-V
        def am(t):
            ys = np.clip(Y+e*rm*(np.cos(t)-np.cos(th))*np.clip((Y-ya)/(n*.25), 0, 1), ya, yb); i = (ys-ya).ravel(); g = np.arange(n)
            ri = np.interp(i, g, b['r']).reshape(ys.shape); di = np.interp(i, g, b['d']).reshape(ys.shape)
            q = ri*np.sin(t); q = np.where(np.abs(q) > di*.86, np.sign(q)*(di*.86+(di*.14)*np.tanh((np.abs(q)-di*.86)/(di*.14+1e-3))), q)
            xs = (c+q).astype(np.float32); ys = ys.astype(np.float32)
            g = cv2.remap(fa, xs, ys, cv2.INTER_CUBIC); l = cv2.remap(lb, xs, ys, cv2.INTER_LINEAR)
            return g*np.clip(lb[ya:yb+1]/(l+4), .4, 2.)[..., None]
        g = am(t); k = np.clip((np.abs(t)-(V-S))/(2*S), 0, .5)[..., None]; g = g*(1-k)+am(t-np.sign(t)*2*V)*k
        k = cv2.GaussianBlur(cv2.erode(b['m'], np.ones((3, 3), 'uint8')).astype(np.float32), (0, 0), 1.2)[ya:yb+1, :, None]*min(1, abs(rot)/.15)
        res[ya:yb+1] = res[ya:yb+1]*(1-k)+g*k
    return np.clip(res, 0, 255).astype('uint8')
if __name__ == '__main__':
    L = []
    for n in sys.argv[2:]:
        a, b = ajusta(n); mm = a//5
        for q in b: mm[q['m'] == 1] = a[q['m'] == 1]
        L.append(np.hstack([cv2.resize(x, (320, 366)) for x in [mm]+[quadro(a, b, np.radians(g)) for g in (0, 20, 45, 65, 80)]]))
    cv2.imwrite(O+sys.argv[1]+'.jpg', np.vstack(L), [1, 90])
