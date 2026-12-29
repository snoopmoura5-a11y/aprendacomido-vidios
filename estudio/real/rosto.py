import numpy as np, cv2, os
D=os.path.dirname(os.path.abspath(__file__)); L=np.load(D+'/lm.npy')
UP=[78,191,80,81,82,13,312,311,310,415,308];LO=[78,95,88,178,87,14,317,402,318,324,308]
X0,X1,Y0,Y1=540,960,540,1090
xs=np.arange(X0,X1,dtype=np.float32); gx,gy=np.meshgrid(xs,np.arange(Y0,Y1,dtype=np.float32))
sm=lambda a:np.clip(a,0,1)**2*(3-2*np.clip(a,0,1))
def cur(I,off=0.):
    p=L[I]; o=np.argsort(p[:,0]); c=np.interp(xs,p[o,0],p[o,1]); return cv2.GaussianBlur((c+off)[None].astype(np.float32),(0,0),2.5)[0]
lo,up=cur(LO,.5),cur(UP); xl,xr=L[78,0],L[308,0]; xc=(xl+xr)/2+1; hw=(xr-xl)/2
u=np.clip((xs-xc)/hw,-1,1); XM=np.power(np.clip(1-u*u,0,1),.62).astype(np.float32); gap=np.maximum(lo-up,0)*(np.abs(u)<1)
s=sm((gy-lo[None])/52); XJ=np.exp(-np.abs((gx-xc)/128)**4); XJ=XJ*(1-sm((gy-968)/85))
lat=np.exp(-((gx-xc)/95)**2-((gy-862)/62)**2)
OL=[([33,246,161,160,159,158,157,173,133],[33,7,163,144,145,153,154,155,133]),([362,398,384,385,386,387,388,466,263],[362,382,381,380,374,373,390,249,263])]
EY=[]
for a,b in OL:
    ua,lb=cur(a),cur(b); x0,x1=min(L[a][:,0]),max(L[a][:,0]); m=((xs>x0)&(xs<x1)).astype(np.float32); m=cv2.GaussianBlur(m[None],(0,0),1.5)[0]
    EY.append((ua,lb,np.maximum(lb-ua,0)*m,x0,x1))
def rosto(img,o,w=0.,p=0.):
    """img: foto inteira float; o: -1 (fecha) .. 1 (aberta); w: + estica, - bico; p: 0..1 piscada. Devolve o recorte [Y0:Y1,X0:X1]."""
    mx=gx-(gx-xc)*(-w)*-.16*lat if False else gx-(gx-xc)*(w*.13)*lat
    my=gy.copy()
    A=max(o,0)*25; C=max(-o,0)
    dm=(A*XM-C*(gap+1.2)*.96)[None]; dj=A*.92-C*3
    ys=gy.copy()
    for _ in range(5):
        s_=sm((ys-lo[None])/52); d=(1-s_)*dm+s_*dj*XJ*np.where(ys>860,1,sm((ys-820)/40)); ys=gy-d
    lowm=ys-lo[None]
    f=lambda mx,my:cv2.remap(img,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    topo=f(mx,my-max(o,0)*1.6*np.exp(-((gx-xc)/45)**2-((gy-848)/16)**2)*-1)
    baixo=f(mx,ys)
    # bochecha: fora da boca as duas camadas coincidem na altura dos cantos
    al=np.clip(lowm+.5,0,1)[...,None]
    bx=(np.abs(gx-xc)<hw)
    dent=((gy>lo[None]-1.2)&bx).astype(np.float32); dent=cv2.GaussianBlur(dent,(0,0),1.1)[...,None]
    q=np.clip((gy-lo[None])/np.maximum(dm,1),0,1)[...,None]
    esc=np.float32([.055,.045,.085]); ling=np.float32([.20,.17,.42]); k=sm((q-.45)/.55)*np.exp(-((gx-xc)/(hw*.62))**2)[...,None]*min(1,A/16)
    # luz vem da esquerda: escurece do lado direito
    lz=(1-.5*sm((gx-xc)/hw*.5+.5))[...,None]
    dentro=(esc*(1-k)+ling*k)*lz
    topo2=topo*(1-dent)+dentro*dent if A>.3 else topo
    # leve sombra dos labios no topo dos dentes quando abre
    r=topo2*(1-al)+baixo*al
    # piscar
    if p>.01:
        for ua,lb,h,x0,x1 in EY:
            yy=gy.copy(); alt=30.
            for _ in range(5):
                t=np.clip(1-(ua[None]-yy)/alt,0,1); dd=p*(h*1.02)[None]*sm(t); yy=gy-dd
            pal=f(gx,yy); mk=((gx>x0-4)&(gx<x1+4)).astype(np.float32); mk=cv2.GaussianBlur(mk,(0,0),1.6)*np.clip(ua[None]+1.6-yy+.5,0,1)*(gy>ua[None]-alt-4)
            r=r*(1-mk[...,None])+pal*mk[...,None]
    return r
if __name__=='__main__':
    im=cv2.imread(D+'/../b2.jpg').astype(np.float32)/255; T=[(0,0,0),(.35,0,0),(.7,0,0),(1,0,0),(-1,0,0),(.5,-1,0),(.35,1,0),(-1,-.4,0),(0,0,.5),(.6,0,1)]
    R=[rosto(im,*t)[:460] for t in T]; g=np.vstack([np.hstack(R[:5]),np.hstack(R[5:])]); cv2.imwrite(D+'/poses.png',np.clip(g*255,0,255).astype('uint8'))
