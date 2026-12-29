import numpy as np, cv2, json, sys, math, os
from PIL import Image, ImageDraw, ImageFont
from rosto import rosto,X0,X1,Y0,Y1,sm
cv2.setNumThreads(1)
W,H,FPS=1080,1920,24; LEAD=.75
EST='/home/user/aprendacomido-vidios/estudio/'; TJ=json.load(open(EST+'trab/antes/t.json')); PH=TJ['PH']; WD=TJ['W']; DUR=TJ['dur']+.6; N=int((DUR+LEAD)*FPS)
# ---------- boca a partir das palavras
V=dict(a=(.88,.1),á=(1,.1),à=(.8,.1),â=(.7,0),ã=(.7,0),e=(.55,.45),é=(.75,.4),ê=(.5,.4),i=(.28,.8),í=(.3,.8),y=(.28,.8),o=(.6,-.7),ó=(.8,-.5),ô=(.5,-.8),õ=(.55,-.7),u=(.25,-1),ú=(.3,-1))
CO=dict(m=(-1,0),b=(-1,0),p=(-1,0),f=(-.6,.1),v=(-.6,.1))
F=100; nT=int((DUR+2)*F); O=np.zeros(nT); Wd=np.zeros(nT)
for w,a,b in WD:
    l=[c for c in w.lower() if c.isalpha() and c!='h']
    if 'gu' in w.lower() or 'qu' in w.lower():
        l=list(''.join(l).replace('que','ke').replace('qui','ki').replace('gue','ge'))
    wt=[1.5 if c in V else .8 for c in l]; c=np.concatenate([[0],np.cumsum(wt)])/sum(wt)*(b-a)+a
    for k,ch in enumerate(l):
        i,j=int(c[k]*F),max(int(c[k]*F)+1,int(c[k+1]*F)); o,wi=V.get(ch,CO.get(ch,(.22,.15))); O[i:j]=o; Wd[i:j]=wi
g=lambda x,s:np.convolve(x,(lambda k:k/k.sum())(np.exp(-.5*(np.arange(-15,16)/s)**2)),'same')
O=g(O,2.6)*1.12; Wd=g(Wd,4.5)
pis=[1.0,3.3,6.5,9.2,14.9,20.3,21.9,24.0,26.4,28.4,31.2]
def fala(t):
    i=np.clip(int(t*F),0,nT-1); o=float(np.clip(O[i]*.88,-1,1)); 
    p=max([math.sin(math.pi*np.clip((t-b)/.19,0,1))**.7 if 0<t-b<.19 else 0 for b in pis])
    return o,float(Wd[i]),float(p)
# ---------- material
Q=np.load('q.npy');M=np.load('m.npy');LJ=np.load('loja_placa.npy',mmap_mode='r');SL=np.load('sombra_loja.npy',mmap_mode='r');OC=np.load('oc.npy',mmap_mode='r')
er=cv2.erode((M>.98).astype('uint8'),np.ones((5,5)));fil=cv2.GaussianBlur(Q*er[...,None],(0,0),5)/np.maximum(cv2.GaussianBlur(er.astype(np.float32),(0,0),5),1e-3)[...,None]
cab=np.zeros_like(M);cab[:700]=1;cab=cv2.GaussianBlur(cab,(0,0),15); BD=((1-er)*(1-cab*.6))[...,None]; Q=(Q*(1-BD)+fil*BD).astype(np.float32); del fil
MA=cv2.imread('maos.jpg').astype(np.float32)/255
# tira o nome falso da maquina
MA[1300:1345,955:1065]=cv2.GaussianBlur(MA[1300:1345,955:1065],(0,0),5)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
ez=lambda a:float(np.clip(a,0,1)**2*(3-2*np.clip(a,0,1)))
def tremor(t,k,a): return a*(math.sin(t*1.13+k)+.6*math.sin(t*2.07+k*2.1)+.3*math.sin(t*3.7+k*.7))/1.9
def pessoa(t,s,cx,cy,fx=765.,fy=720.):
    """desenha o barbeiro: ponto (fx,fy) da foto cai em (cx,cy), escala s"""
    o,w,p=fala(t); q=Q.copy(); q[Y0:Y1,X0:X1]=rosto(Q,o,w,p)
    sx=(xx-cx)/s+fx; sy=(yy-cy)/s+fy
    # corpo: respira e balanca
    bw=np.clip((sy-300)/1800,0,1); sx=sx-tremor(t,.4,7)*(1-bw*.6); sy=sy-(2.6*math.sin(t*1.7))*(1-bw)
    # cabeca: gira no pescoco, acompanhando a fala
    en=float(np.mean(TJ['env'][max(0,int(t*24)-4):int(t*24)+5] or [0])); a=math.radians(tremor(t*1.25,1.7,2.0)+.8*en*math.sin(t*3.1)); dy=tremor(t*1.6,2.9,4.5)+5*en*math.sin(t*4.3+.6); dx=tremor(t*.9,4.2,6)
    hw=1-sm((sy-915)/190); px,py=765,1010; X=sx-px;Y=sy-py; sx=sx+hw*(X*(math.cos(a)-1)+Y*math.sin(a)-dx); sy=sy+hw*(-X*math.sin(a)+Y*(math.cos(a)-1)-dy)
    it=cv2.INTER_CUBIC if s>.8 else cv2.INTER_AREA
    src,ms=(q,M)
    if s<.8:
        src=cv2.GaussianBlur(q,(0,0),.45/s*.8);ms=cv2.GaussianBlur(M,(0,0),.45/s*.8)
    c=cv2.remap(src,sx,sy,cv2.INTER_CUBIC if s>.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=cv2.remap(ms,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if s>1.2: b=cv2.GaussianBlur(c,(0,0),2.2); c=c+(c-b)*.55
    return c,np.clip(m,0,1)[...,None]
def fundo(src,s,ox,oy,bl=0): # ox,oy = canto no canvas da loja
    a=np.float32([[s,0,-ox*s],[0,s,-oy*s]]); im=cv2.warpAffine(src,a,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if bl:
        h=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA); l=np.power(h,2.6); r=int(bl/2); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(np.float32); l=cv2.filter2D(l,-1,k/k.sum()); im=cv2.resize(np.power(np.clip(l,0,1),1/2.6),(W,H),interpolation=cv2.INTER_CUBIC)
    return im
LJa=np.array(LJ)
def medio(t,u,s0=.98,s1=1.06,cx=430,cy=640,bl=15):
    s=s0+(s1-s0)*u; k=.62*(1+.03*u); ox=(1750-(cx+30-12*u)/k); oy=1500-(cy-80)/k
    ox+=tremor(t,3,5); b=fundo(LJa,k,ox,oy,bl); c,m=pessoa(t,s,cx+tremor(t,0,4),cy+tremor(t,1,3))
    sh=cv2.GaussianBlur(cv2.resize(m[...,0],(W//4,H//4)),(0,0),14); b=b*(1-.22*cv2.resize(sh,(W,H)))[...,None]
    return b*(1-m)+c*m
def close(t,u): return medio(t,u,1.52,1.62,490,850,24)
def loja(t,u,z0,z1,c0,c1):
    z=z0+(z1-z0)*u; cx=c0[0]+(c1[0]-c0[0])*u; cy=c0[1]+(c1[1]-c0[1])*u; ox=cx-W/2/z; oy=cy-H/2/z
    b=fundo(SLa,z,ox,oy); e=.504
    c,m=pessoa(t,e*z,(1740-ox)*z,(1484-oy)*z,765,440)
    m=m*(1-fundo(OCa,z,ox,oy)[...,None]); return b*(1-m)+c*m
SLa=np.array(SL);OCa=np.array(OC)
def maos(t,u,r0,r1,mexe):
    """r=(cx,cy,larg) no arquivo; mexe=[(x,y,raio,dx,dy,vel)]"""
    cx,cy,l=[a+(b-a)*u for a,b in zip(r0,r1)]; k=l/W; sx=(xx-W/2)*k+cx+tremor(t,.3,3); sy=(yy-H/2)*k+cy+tremor(t,1.2,3)
    for (x,y,r,dx,dy,v) in mexe:
        g=np.exp(-(((sx-x)**2+(sy-y)**2)/r**2)**1.5); a=math.sin(t*v); sx=sx-g*dx*a; sy=sy-g*dy*a
    im=cv2.remap(MA,sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g_=im.mean(2,keepdims=True); im=g_+(im-g_)*.74; im=np.power(np.clip(im,0,1),.86)
    if k<.6: b=cv2.GaussianBlur(im,(0,0),2); im=im+(im-b)*.5
    return im
P=[p[0] for p in PH]
CENAS=[ # inicio (tempo da voz), funcao
 (-9,lambda t,u:loja(t,u,.60,.70,(1960,2120),(1995,1980))),
 (1.86,lambda t,u:medio(t,u)),
 (P[1]-.1,close and (lambda t,u:close(t,u))),
 (7.98,lambda t,u:medio(t,u,1.10,1.02)),
 (10.62,lambda t,u:maos(t,u,(860,1130,820),(960,1090,700),[(420,1290,330,5,-3,2.0)])),
 (11.90,lambda t,u:maos(t,u,(700,1350,760),(660,1250,640),[(420,1290,330,5,-3,2.0),(1150,1500,300,4,2,2.6)])),
 (P[3]-.1,lambda t,u:maos(t,u,(650,1440,780),(630,1400,690),[(400,1290,380,16,-10,2.1)])),
 (P[4]-.1,lambda t,u:maos(t,u,(900,1370,640),(930,1330,520),[(1130,1420,420,3,8,2.4)])),
 (20.12,lambda t,u:close(t,u)),
 (P[5]-.1,lambda t,u:loja(t,u,.75,.70,(2030,1930),(2010,1960))),
 (P[6]-.1,lambda t,u:medio(t,u,1.0,1.10)),
 (P[7]-.1,lambda t,u:medio(t,u,1.14,1.06)),
]
# ---------- letras
FT=EST+'../'; 
def fonte(z,w=800): return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%{700:'Bold',800:'ExtraBold',900:'Black'}[w],z)
PASSO=[None,('1','PERGUNTE E PEÇA FOTO'),('2','OLHE A CABEÇA INTEIRA'),('3','PENTEIE O CABELO SECO'),('4','COMECE NO PENTE MAIOR'),None,None,None]
BL=[];c=[]
for i,(w,a,b) in enumerate(WD):
    ph=max(k for k,p in enumerate(PH) if a>=p[0]-.02)
    if c and (c[0][3]!=ph or len(c)>=4 or len(' '.join(x[0] for x in c+[(w,)]))>22 or c[-1][0][-1] in '.!?:'): BL.append(c);c=[]
    c.append((w,a,b,ph))
BL.append(c)
def letras(t,im):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); D=ImageDraw.Draw(L); ph=max([k for k,p in enumerate(PH) if t>=p[0]-.05] or [0])
    if ph<7:
        for i,b in enumerate(BL):
            fim=BL[i+1][0][1] if i+1<len(BL) else b[-1][2]+.4
            if b[0][1]-.04<=t<min(fim-.04,b[-1][2]+.5):
                f=fonte(66); ws=[x[0].replace('dia,','dia,').upper().strip(':') for x in b]; sp=D.textlength(' ',f); tw=sum(D.textlength(w,f) for w in ws)+sp*(len(ws)-1)
                if tw>940: f=fonte(int(66*940/tw)); sp=D.textlength(' ',f); tw=sum(D.textlength(w,f) for w in ws)+sp*(len(ws)-1)
                x=(W-tw)/2; y=1395
                for w,(o,a,e,_) in zip(ws,b):
                    cor=(255,205,92,255) if a-.03<=t else (255,255,255,255); D.text((x+3,y+4),w,font=f,fill=(0,0,0,150)); D.text((x,y),w,font=f,fill=cor,stroke_width=4,stroke_fill=(12,10,8,255)); x+=D.textlength(w,f)+sp
    if PASSO[ph]:
        n,s=PASSO[ph]; a=ez((t-PH[ph][0]-.05)/.35)*ez((PH[ph][1]+.22-t)/.2); f=fonte(48);g=fonte(120,900); y=196
        if a>.01:
            tw=D.textlength(s,f); x=70-40*(1-a); A=int(255*a); D.text((x,y),n,font=g,fill=(255,205,92,A)); nx=x+D.textlength(n,g)+26; D.rectangle([nx,y+30,nx+5,y+122],fill=(255,205,92,A)); D.text((nx+28,y+18),'PASSO',font=fonte(32,700),fill=(255,255,255,int(A*.85)),stroke_width=2,stroke_fill=(0,0,0,int(A*.6))); D.text((nx+28,y+62),s,font=f,fill=(255,255,255,A),stroke_width=2,stroke_fill=(0,0,0,int(A*.7)))
    if ph==0 and t>2.0:
        a=ez((t-2.0)/.4)*ez((5.2-t)/.2); A=int(255*a); f=fonte(64,900); D.text((70,190),'ANTES DE LIGAR',font=f,fill=(255,255,255,A),stroke_width=3,stroke_fill=(0,0,0,int(A*.7))); D.text((70,264),'A MÁQUINA',font=f,fill=(255,205,92,A),stroke_width=3,stroke_fill=(0,0,0,int(A*.7)))
    if ph==7:
        a=ez((t-PH[7][0]-.1)/.4); A=int(255*a); f=fonte(58,700); s='Quer aprender mais?'; D.text(((W-D.textlength(s,f))/2,1352),s,font=f,fill=(255,255,255,A),stroke_width=4,stroke_fill=(10,8,8,A))
        b=ez((t-30.4)/.4); B=int(255*b); f=fonte(72); s='@gersonbarber7_'; tw=D.textlength(s,f); D.rounded_rectangle([(W-tw)/2-44,1446,(W+tw)/2+44,1570],36,fill=(16,14,14,int(B*.86)),outline=(255,205,92,B),width=4); D.text(((W-tw)/2,1462),s,font=f,fill=(255,205,92,B))
    a=np.asarray(L).astype(np.float32)/255; al=a[...,3:]; return im*(1-al)+a[...,2::-1]*al
r2=((xx-W/2)/(W*.75))**2+((yy-H*.45)/(H*.62))**2; VG=(1-.42*np.clip(r2-.25,0,1.2)/1.2)[...,None]
def grade(im,n,t,u,foco):
    if foco>.3: im=cv2.GaussianBlur(im,(0,0),foco)
    im=np.clip(im,0,1); l=im.mean(2,keepdims=True)
    hl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(im-.72,0,1),(W//4,H//4)),(0,0),16),(W,H)); im=im+hl*.55*np.float32([.8,.95,1.1])
    im=im+(1-l)**2*np.float32([.030,.010,-.012])+l**2*np.float32([-.035,.004,.030]) # sombra fria, luz quente
    x=np.clip(im,0,1); im=x*.55+(x*x*(3-2*x))*.45; im=im*VG
    rng=np.random.default_rng(n); g=rng.normal(0,.020,(H//2,W//2)).astype(np.float32); im=im+cv2.resize(g,(W,H))[...,None]
    return im
TOPO=(1-.62*np.exp(-(np.maximum(yy-190,0)/125)**2))[...,None]
CP=cv2.imread('capa.jpg').astype(np.float32)/255 if os.path.exists('capa.jpg') else None
def quadro(n):
    if CP is not None and n<18: return (CP*255).astype('uint8')
    t=n/FPS-LEAD; k=max(i for i,c in enumerate(CENAS) if t>=c[0]); a=CENAS[k][0] if k else -LEAD; b=CENAS[k+1][0] if k+1<len(CENAS) else DUR
    u=(t-a)/(b-a); im=CENAS[k][1](t,u*.75+.25*ez(u)); foco=7*(1-ez((t-a)/.32)) if k in(4,6,7) else 0
    im=grade(im,n,t,u,foco)
    if t<5.2 and t>2 or P[1]-.05<=t<P[5]: im=im*TOPO
    BR=104; im[:BR]=0; im[H-BR:]=0; im=letras(t,im)
    fd=ez((DUR-.05-t)/.45); return (np.clip(im*fd,0,1)*255+.5).astype('uint8')
def capa():
    t=5.62; im=medio(t,.4,1.42,1.42,540,1010,20); im=grade(im,1,t,0,0)*(1-.72*np.exp(-(np.maximum(yy-330,0)/230)**2))[...,None]; im=im*(1-.75*sm((yy-1500)/420))[...,None]
    L=Image.fromarray((np.clip(im,0,1)*255).astype('uint8')[...,::-1]); D=ImageDraw.Draw(L)
    f=fonte(46,900); w=D.textlength('AULA 31',f); D.rounded_rectangle([(W-w)/2-34,150,(W+w)/2+34,232],41,fill=(255,205,92)); D.text(((W-w)/2,163),'AULA 31',font=f,fill=(20,14,8))
    for x,z,y,c in (('ANTES DE LIGAR',104,256,(255,255,255)),('A MÁQUINA',150,362,(255,205,92))):
        f=fonte(z,900); D.text(((W-D.textlength(x,f))/2,y),x,font=f,fill=c,stroke_width=6,stroke_fill=(14,10,8))
    f=fonte(58,800); x='4 passos que ninguém te conta'; D.text(((W-D.textlength(x,f))/2,1600),x,font=f,fill=(255,255,255),stroke_width=4,stroke_fill=(14,10,8)); L.save('capa.jpg',quality=95)
if __name__=='__main__':
    if sys.argv[1]=='capa': capa(); sys.exit()
    if sys.argv[1]=='t':
        R=[cv2.resize(quadro(int((float(x)+LEAD)*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]; cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[i:i+6]) for i in range(0,len(R),6)]))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','medium','-crf','16','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for n in range(a,min(b,N)): p.stdin.write(quadro(n).tobytes())
        p.stdin.close();p.wait()
