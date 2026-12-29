"""efeitos.py queda m|d  -> video da abertura ;  efeitos.py fogo -> video da chapa"""
import numpy as np,cv2,sys,subprocess,json,math
cv2.setNumThreads(1)
def ruido(w,h,oct=5,s=0,base=4):
    r=np.random.default_rng(s);o=np.zeros((h,w),np.float32);a=1
    for k in range(oct):
        g=base*2**k;gy=max(2,int(g*h/w));m=r.random((gy,g)).astype(np.float32);m=np.pad(m,2,'wrap');b=cv2.resize(m,None,fx=w/g,fy=h/gy,interpolation=cv2.INTER_CUBIC);px,py=round(2*w/g),round(2*h/gy);o+=a*b[py:py+h,px:px+w];a*=.5
    return (o-o.min())/(o.max()-o.min())
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def grava(q,saida,w,h,fps,crf,audio=None):
    c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-']+(['-i',audio] if audio else [])+['-c:v','libx264','-preset','slow','-profile:v','main','-crf',str(crf),'-maxrate','3500k','-bufsize','5000k','-pix_fmt','yuv420p','-g','24']+(['-c:a','aac','-b:a','112k','-shortest'] if audio else [])+['-movflags','+faststart',saida];p=subprocess.Popen(c,stdin=subprocess.PIPE)
    for x in q: p.stdin.write((np.clip(x,0,1)*255+.5).astype('uint8').tobytes())
    p.stdin.close();p.wait()
class Fagulhas:
    def __init__(s,n,x,y,vx,vy,t0,vida,sd):
        r=np.random.default_rng(sd);s.n=n;s.x=r.uniform(*x,n);s.y=r.uniform(*y,n);s.vx=r.uniform(*vx,n);s.vy=r.uniform(*vy,n);s.t0=r.uniform(*t0,n);s.v=r.uniform(*vida,n);s.f=r.uniform(0,6.3,n);s.r=r.uniform(.8,2.6,n)
    def des(s,im,t,laco=None):
        L=np.zeros_like(im);h,w=im.shape[:2]
        for i in range(s.n):
            d=t-s.t0[i]
            if laco: d%=laco
            if d<0 or d>s.v[i]: continue
            u=d/s.v[i];px=lambda d:(s.x[i]+s.vx[i]*d*(1-.25*u)+math.sin(d*7+s.f[i])*7,s.y[i]-s.vy[i]*d+60*d*d*.3);a=px(d);b=px(max(0,d-.03));k=(1-u)**.8*min(1,d*14)
            cv2.line(L,tuple(int(q*16) for q in a),tuple(int(q*16) for q in b),(.18*k,.55*k,1.0*k),max(1,int(round(s.r[i]))),cv2.LINE_AA,4)
        return im+L*1.25+cv2.GaussianBlur(L,(0,0),5)*2.2
if sys.argv[1]=='queda':
    m=sys.argv[2];tl=json.load(open(f'queda_{m}.json'))['tl'];w,h=(720,1280) if m=='m' else (1280,720);cxx=w/2;base=h*(.66 if m=='m' else .80);la=w*.36 if m=='m' else h*.42
    A=Fagulhas(130,(cxx-la*1.1,cxx+la*1.1),(base-20,base+10),(-150,150),(150,620),(tl[8],tl[8]+.35),(.4,1.1),1);B=Fagulhas(60,(cxx-la,cxx+la),(base-10,base+10),(-90,90),(80,300),(tl[1],tl[1]+.9),(.3,.8),2)
    n1=ruido(w,h,5,3,3);n2=ruido(w,h,4,8,5);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);col=np.exp(-((xx-cxx)/(la*1.15))**2)*sm(yy,-h*.05,base*.75)*(1-sm(yy,base-60,base+30));vin=np.clip(1.12-.55*(((xx-cxx)/(w*.62))**2)**1.2,.35,1)[...,None]
    def gera():
        for f in range(1,97):
            im=cv2.imread(f'q_{m}/{f:04d}.png').astype(np.float32)/255;t=(f-1)/24;a=max(sm(t,tl[1],tl[1]+.4)*(1-sm(t,tl[1]+.9,tl[1]+1.8))*.35,sm(t,tl[8],tl[8]+.5)*.62);s=np.roll(n1,-int(t*170),0)*.6+np.roll(n2,-int(t*260),0)*.4;fu=sm(s,.44,.82)*col*a
            im=im+(1-im)*(fu[...,None]*np.float32([.26,.36,.47])*.6);im=B.des(A.des(im,t),t)
            g=max(0,1-abs(t-tl[8]-.04)/.28);im=im*(1+.30*g)+np.exp(-((xx-cxx)**2+(yy-base+la*.7)**2)/(la*1.3)**2)[...,None]*np.float32([.05,.18,.34])*g
            im=im*vin
            if f<5: im=im*(f/5)
            yield im
    U=[]
    def guarda(q):
        for x in q: U[:]=[x]; yield x
    grava(guarda(gera()),f'queda-{m}.mp4',w,h,24,24,'queda.wav');cv2.imwrite(f'final-{m}.webp',(np.clip(U[0],0,1)*255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,84])
else:
    a=cv2.imread('fg1.png').astype(np.float32)/255;b=cv2.imread('fg2.png').astype(np.float32)/255;h,w=a.shape[:2];N=84;L=3.5;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);H2=h
    nA=ruido(w,H2,5,1,5);nB=ruido(w,H2,5,2,9);nC=ruido(w,H2,4,3,3)
    carne=np.exp(-(((xx-w*.5)/(w*.265))**2+((yy-h*.565)/(h*.083))**2)**4)
    F=Fagulhas(95,(0,w),(h*.55,h*.95),(-40,40),(110,330),(0,L),(.9,2.1),4)
    def gera():
        for f in range(N):
            t=f/N;k=.5+.22*math.sin(2*np.pi*t*3)+.16*math.sin(2*np.pi*t*7+1)+.1*math.sin(2*np.pi*t*11+2);im=b*(1-k)+a*k
            r=lambda n,v:np.roll(n,-int(round(t*v*H2)),0)
            ds=(r(nC,1)-.5)*90;nx=cv2.remap(r(nA,2),(xx+ds)%w,yy,cv2.INTER_LINEAR);q=nx*.62+r(nB,3)*.38
            alt=np.clip((yy-h*.10)/(h*.62),0,1);perfil=.42+.30*np.sin(xx/w*9+2*np.pi*t+1)*np.sin(xx/w*23-2*np.pi*t*2)+.55*np.exp(-((xx-w*.17)/(w*.16))**2)+.55*np.exp(-((xx-w*.83)/(w*.16))**2)
            c=q*1.05+alt*.50*(.55+perfil*.6)-.80;rg=1-np.abs(2*((nx*1.7+r(nB,3)*.9)%1)-1);c=sm(c,0,.46)*(.30+.70*rg**1.6)*(1-sm(yy,h*.74,h*.96))*(1-.90*carne)
            c=cv2.GaussianBlur(c,(0,0),1.1);cor=np.stack([np.clip(c-.80,0,1)*1.3,np.clip(c*1.15-.16,0,1)**1.35*.72,np.clip(c*1.55,0,1)**1.1],-1);im=1-(1-np.clip(im,0,1))*(1-cor*.85);im=im+cv2.GaussianBlur(cor,(0,0),30)*.22
            fu=sm(r(nC,1)*.6+r(nA,1)*.4,.42,.9)*(1-sm(yy,h*.1,h*.62))*.42;im=im+(1-im)*fu[...,None]*np.float32([.20,.27,.36]);im=F.des(im,t*L,L);yield im
    G=gera()
    if len(sys.argv)>2:
        for i,x in enumerate(G):
            if i==20: cv2.imwrite('fogo_t.jpg',np.clip(x,0,1)*255);break
    else:
        P=[]
        def cap(q):
            for i,x in enumerate(q):
                if i==20:P.append(x.copy())
                yield x
        grava(cap(G),'fogo.mp4',w,h,24,27);cv2.imwrite('fogo.webp',(np.clip(P[0],0,1)*255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,78])
