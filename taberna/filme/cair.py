import sys,os,json,math,subprocess
from pilha import *; from ef import *
m=sys.argv[1]; W,H=(720,1280) if m=='m' else (1280,720); FPS=24; N=98
tl=json.load(open('tl.json'))['tl']; G=5200. if m=='m' else 4300.
E=1.04 if m=='m' else .84; CX=W/2; CHAO=H*.765 if m=='m' else H*.90   # escala, centro, linha da mesa
pl='mesa-1.png' if m=='m' else 'mesal-1.png'
if os.path.exists(pl): bg=cv2.resize(cv2.imread(pl),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255
else: bg=np.full((H,W,3),.03,np.float32); bg[int(H*.62):]=(.03,.05,.08)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); n1=ruido(W,H,5,3,3); n2=ruido(W,H,4,8,5); gr=np.random.default_rng(1).normal(size=(6,H,W)).astype(np.float32); gr=np.stack([cv2.GaussianBlur(g,(0,0),.8) for g in gr])*1.6
la=250*E; BASEY=1090 # y do pe do pao na foto
A=Fagulhas(150,(CX-la*1.1,CX+la*1.1),(CHAO-70*E,CHAO),(-170,170),(170,720),(tl[8],tl[8]+.35),(.4,1.0),1); B=Fagulhas(70,(CX-la,CX+la),(CHAO-120*E,CHAO-60*E),(-90,90),(80,320),(tl[1],tl[1]+.9),(.3,.8),2)
r=np.random.default_rng(4); GT=[(tl[k],r.uniform(-.95,.95)*la,z,r.uniform(-260,260),r.uniform(150,520),r.uniform(1.,3.2),c) for k,n,z,c in ((1,26,150,(.45,.62,.80)),(4,34,330,(.80,.82,.88)),(5,16,350,(.85,.75,.85)),(8,40,560,(.55,.78,.95)),(0,22,40,(.45,.68,.88))) for _ in range(n)]
esm=lambda t:0 if t<0 else -math.exp(-t*9)*math.sin(t*30+.35)
def cena(t,plano):
    """pecas no instante t"""
    im=plano; 
    for i,k in enumerate(ORD):
        dt=tl[i]-t; q=.5*G*dt*dt if dt>0 else 0
        press=sum(esm(t-tl[j])*(9 if ORD[j] in('carne','topo') else 4)*(i+1)/(j+1) for j in range(i+1,9)); own=esm(t-tl[i])*.11
        sy=(1+own)*E; sx=(1-own*.35)*E
        if k=='queijo': u=min(1,max(0,(t-tl[i])/.55)); u=u*u*(3-2*u); sy*=.62+.38*u
        ang=max(0,dt)*(38 if i%2 else -44); y0=CHAO-(BASEY-DY[k])*E-q-press*E*.0-min(0,press)*-E  # topo da imagem
        if y0+1152*E<0 or CHAO-q<-H*.4: continue
        ys=np.where(P[k][...,3].max(1)>.5)[0]; piv=(ys.min()+ys.max())/2 if k!='queijo' else ys.min()+12
        M=np.float32([[sx,0,CX-320*sx+(7*E if i%2 else -6*E)*max(0,dt)*8],[0,sy,y0+piv*(E-sy)]])
        if ang: R=cv2.getRotationMatrix2D((CX,y0+piv*E),ang,1); M=(np.vstack([R,[0,0,1]])@np.vstack([M,[0,0,1]]))[:2].astype(np.float32)
        p=warp(P[k],M,W,H)
        if dt>0:
            L=int(G*dt*.55/FPS)|1; p=np.dstack([p[...,:3]*p[...,3:],p[...,3]])
            for _ in range(2 if L>2 else 0): p=cv2.blur(p,(1,max(1,int(L*.6)|1)))
            im=im*(1-p[...,3:])+p[...,:3]
        else: im=poe(im,p,.55*min(1,(t-tl[i])/.05+.3))
    return im
def sombra(t):
    # sombra e reflexo do hamburguer na mesa
    f=sum(1 for x in tl if t>=x)/9; s=np.exp(-(((xx-CX)/(la*1.05))**2+((yy-CHAO+4)/(26*E))**2)**1.1)*(.86 if t>=tl[0] else .0); l=bg.max(2,keepdims=True); q=.5+.14*math.sin(t*17)+.10*math.sin(t*29+1)+.08*math.sin(t*43+2); fogo=np.clip((bg[...,2:3]-bg[...,:1]*1.7-.25)*3,0,1)
    b=bg*(.50+.42*l)*(1+fogo*(q-.35)*1.1)*(1-.75*sm(yy,CHAO+70*E,CHAO+150*E))[...,None]; s2=np.exp(-(((xx-CX)/(la*1.5))**2+((yy-CHAO-10*E)/(70*E))**2))*(.5 if t>=tl[0] else 0); return b*(1-s[...,None])*(1-s2[...,None])
def grad(im,f):
    im=np.clip(im,0,None); hal=cv2.GaussianBlur(np.clip(im-.62,0,1),(0,0),16*W/720); im=im+hal*np.float32([.18,.42,.85])
    im=im*np.float32([.97,.99,1.05]); l=im.mean(2,keepdims=True); im=im+(1-np.clip(l*3,0,1))*np.float32([.016,.009,.0]); im=1-np.exp(-im*1.28); im=im**1.04*1.17
    v=np.clip(1.1-.6*((((xx-CX)/(W*.72))**2+((yy-H*.56)/(H*.72))**2)),.25,1)[...,None]; return im*v+gr[f%6][...,None]*.016
col=np.exp(-((xx-CX)/(la*1.15))**2)*sm(yy,-H*.05,CHAO*.75)*(1-sm(yy,CHAO-60,CHAO+20))
def quadro(f):
    t=f/FPS; pl_=sombra(t); S=1
    im=sum(cena(t+(k/S-.5)*.55/FPS,pl_) for k in range(S))/S
    for t0,x0,z,vx,vz,ra,c in GT:
        d=t-t0
        if 0<d<1.1:
            z1=z*E+vz*d-620*d*d; x1=CX+x0*(1+.25*d)+vx*d
            if z1>-8: a=(int(x1*16),int((CHAO-z1)*16)); b=(int((x1-vx/60)*16),int((CHAO-z1+(vz-1240*d)/60)*16)); cv2.line(im,a,b,[q*.8 for q in c],max(1,round(ra*E)),cv2.LINE_AA,4)
    a=max(sm(t,tl[1],tl[1]+.3)*(1-sm(t,tl[1]+.9,tl[1]+1.8))*.30,sm(t,tl[8],tl[8]+.45)*.50); s=np.roll(n1,-int(t*170),0)*.6+np.roll(n2,-int(t*260),0)*.4; fu=sm(s,.46,.86)*col*a
    im=im+(1-np.clip(im,0,1))*(fu[...,None]*np.float32([.34,.42,.52])*.7); im=A.des(B.des(im,t),t)
    g=max(0,1-abs(t-tl[8]-.04)/.30); im=im*(1+.45*g)+np.exp(-((xx-CX)**2+(yy-CHAO+la*1.1)**2)/(la*1.6)**2)[...,None]*np.float32([.04,.17,.36])*g
    z=1.0+.055*t/4; tr=[max(0,1-(t-tl[k])/.22)*a if t>=tl[k] else 0 for k,a in ((1,4),(8,10))]; dx,dy=sum(tr)*math.sin(t*95),sum(tr)*math.cos(t*80)
    im=cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,CX*(1-z)+dx],[0,z,CHAO*.8*(1-z)+dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    im=grad(im,f); return im*min(1,(f+1)/5)
if len(sys.argv)>2: cv2.imwrite('v.jpg',np.hstack([cv2.resize(np.clip(quadro(int(f)),0,1)*255,None,fx=.6,fy=.6) for f in sys.argv[2].split(',')]))
else:
    from multiprocessing import Pool
    with Pool(int(os.environ.get('PR','2'))) as p:
        def g():
            for x in p.imap(quadro,range(N),4): g.u=x; yield x
        grava(g(),f'queda-{m}.mp4',W,H,FPS,23,'queda.wav'); cv2.imwrite(f'final-{m}.webp',(np.clip(g.u,0,1)*255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,86])
