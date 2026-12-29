import numpy as np, cv2
from scipy.interpolate import PchipInterpolator as P
K=2
bg=cv2.imread('loja.png'); bg=cv2.resize(bg,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255
H,W=bg.shape[:2]
L1=cv2.imread('logo1.png',0);L2=cv2.imread('logo2.png',0)
def limpa(L):
    n,lab,st,_=cv2.connectedComponentsWithStats((L>127).astype('uint8'))
    M=np.zeros_like(L)
    for i in range(1,n):
        if st[i,4]>9000: M[lab==i]=255
    M=cv2.GaussianBlur(M,(0,0),13).astype(np.float32)
    return np.clip((M/255-.46)*9+.5,0,1)
L1,L2=limpa(L1),limpa(L2)
def warp(L,quad,size):
    h,w=L.shape;M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    s=max(1,w/abs(quad[1][0]-quad[0][0])); return cv2.warpPerspective(cv2.GaussianBlur(L,(0,0),s*.45),M,size)
# --- letreiro na parede (perspectiva da parede do fundo)
hz=988
def yp(x,y0,xr=1160): # reta que segue a perspectiva
    s=-.144*(hz-y0)/(hz-534); return y0+s*(x-xr)
def quad(x0,x1,yt,yb): return [[K*x0,K*yp(x0,yt)],[K*x1,K*yp(x1,yt)],[K*x1,K*yp(x1,yb)],[K*x0,K*yp(x0,yb)]]
A=np.maximum(warp(L2,quad(1018,1123,712,829),(W,H)),warp(L1,quad(1140,1352,712,836),(W,H)))
def desl(m,dx,dy): return cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(W,H))
halo=cv2.GaussianBlur(A,(0,0),34); bg=1-(1-bg)*(1-np.clip(halo*.55,0,.5)[...,None]*np.float32([.93,.98,1]))
sh=cv2.GaussianBlur(desl(A,5,11),(0,0),6); bg*=(1-.45*sh)[...,None]
lado=np.maximum.reduce([desl(A,i*.6,i) for i in range(5)]); bg=bg*(1-lado[...,None])+lado[...,None]*np.float32([.30,.29,.28])
gr=np.linspace(.15,.07,H,dtype=np.float32)[:,None,None]; bg=bg*(1-A[...,None])+A[...,None]*gr*np.float32([1.04,1,.98])
# --- barbeiro
p=cv2.imread('b2.jpg').astype(np.float32)/255; m=cv2.imread('m2.png',0).astype(np.float32)/255
m=np.clip((m-.22)/.7,0,1)
Y=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY); base=cv2.GaussianBlur(Y,(0,0),45)/np.maximum(cv2.GaussianBlur(np.ones_like(Y),(0,0),45),1e-3)
hsv=cv2.cvtColor(p,cv2.COLOR_BGR2HSV); 
# levanta sombras (luz branca da loja) e segura as luzes
g=.62+.38*np.clip(Y/.55,0,1); q=np.power(np.clip(p,0,1),g[...,None])
q=.035+q*.93; mean=q.mean(2,keepdims=True); q=mean+(q-mean)*.90; q*=np.float32([1.015,1.0,.985])
pele=((hsv[...,1]>.25)&(Y>.10)).astype(np.float32); pele=cv2.GaussianBlur(pele,(0,0),6)
q=q*(1-.06*pele[...,None])
esc=(1-np.clip((Y-.16)/.12,0,1))*(1-pele); esc=cv2.GaussianBlur(esc,(0,0),3)[...,None]
gy=q.mean(2,keepdims=True); q=q*(1-esc)+esc*(gy*.74)*np.float32([1.03,1,.98])
# logo na camisa
S=(1536,2752)
B=np.maximum(warp(L1,[[948,1236],[1136,1230],[1136,1344],[948,1350]],S),warp(L2,[[540,1216],[648,1222],[648,1343],[540,1337]],S))
tec=.86+.14*np.random.default_rng(1).random(B.shape).astype(np.float32); tec=cv2.GaussianBlur(tec,(0,0),.8)
q=q*(1-B[...,None])+B[...,None]*np.clip(.84*tec,0,1)[...,None]
# pernas mais longas
c=2440;L=1500
def est(a): return np.vstack([a[:c],cv2.resize(a[c:],(a.shape[1],L-(2752-c)-440),interpolation=cv2.INTER_LINEAR)])
q=est(q);m=est(m)
# tira a borda clara do fundo antigo
er=cv2.erode((m>.98).astype('uint8'),np.ones((5,5)));fil=cv2.GaussianBlur(q*er[...,None],(0,0),5)/np.maximum(cv2.GaussianBlur(er.astype(np.float32),(0,0),5),1e-3)[...,None]
cab=np.zeros_like(m);cab[:700]=1;cab=cv2.GaussianBlur(cab,(0,0),15)
bd=(1-er)*(1-cab*.6); q=q*(1-bd[...,None])+fil*bd[...,None]
e=.50*K/2*1.008; cx,top=870*K,742*K
M=np.float32([[e,0,cx-765*e],[0,e,top-440*e]])
fz=lambda a:cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.7),M,(W,H),flags=cv2.INTER_LINEAR)
q=fz(q);m=np.clip(fz(m),0,1)
# braco da cadeira da frente cobre as pernas
C=np.float32([(118,1165),(120,760),(135,705),(190,650),(270,607),(355,573),(440,545),(560,517),(720,487),(880,472),(1030,468),(1180,474),(1330,490),(1478,512),(1500,1165)])/3+[680,1230]
oc=np.zeros((H,W),np.uint8);cv2.fillPoly(oc,[np.int32(C*K)],255);oc[int(1615*K):]=255
oc=cv2.GaussianBlur(oc,(0,0),1.6).astype(np.float32)/255; m=m*(1-oc)
# sombra suave atras dele e no braco da cadeira
s1=cv2.GaussianBlur(desl(m,14,30),(0,0),42);s2=cv2.GaussianBlur(desl(m,4,8),(0,0),9)
bg*=(1-.20*s1)[...,None]*(1-.16*s2)[...,None]
rng=np.random.default_rng(3);q=q+cv2.GaussianBlur(rng.normal(0,.02,(H,W)).astype(np.float32),(0,0),1.1)[...,None]
o=bg*(1-m[...,None])+q*m[...,None]
o=np.clip(o,0,1); cv2.imwrite('barbeiro-na-moura-studio.png',(o*255).astype('uint8'))
v=cv2.imread('barbeiro-na-moura-studio.png');cv2.imwrite('j1.jpg',cv2.resize(v,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA));cv2.imwrite('j2.jpg',v[1040:2960,1250:2800])

c=v[900:3300,1010:2360+0]; cv2.imwrite('barbeiro-moura-studio-perto.png',cv2.resize(c,(2160,3840),interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite('j3.jpg',cv2.resize(c,(900,1600),interpolation=cv2.INTER_AREA))
cv2.imwrite('barbeiro-na-moura-studio.jpg',v,[1,95]);cv2.imwrite('barbeiro-moura-studio-perto.jpg',cv2.imread('barbeiro-moura-studio-perto.png'),[1,95])
