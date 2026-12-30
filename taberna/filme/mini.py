import cv2, numpy as np, os
D = '/home/user/aprendacomido-vidios/taberna/b/'; os.makedirs(D, exist_ok=True); L = []
for n in ('coca', 'cocaz', 'r1l', 'r2l', 'r2z', 'batata', 'burger'):
    f = n+'-1.png'
    if n == 'burger':
        a = cv2.imread('/home/user/aprendacomido-vidios/taberna/i/simples.webp'); a = a[130:510, 78:458]
    elif os.path.exists(f): a = cv2.imread(f)
    else: a = cv2.imread('rlata-1.png')
    if n in ('coca', 'cocaz', 'batata'): a = a[66:476, 51:461]
    L.append(cv2.resize(a, (300, 300), interpolation=cv2.INTER_AREA))
    b = cv2.resize(a, (176, 176), interpolation=cv2.INTER_AREA); b = np.clip(b+(b.astype(float)-cv2.GaussianBlur(b, (0, 0), 1))*.5, 0, 255).astype('uint8')
    cv2.imwrite(D+n+'.webp', b, [cv2.IMWRITE_WEBP_QUALITY, 82])
cv2.imwrite('/dev/shm/t/m.jpg', np.hstack(L))
