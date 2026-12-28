import sys, numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import conf, timing as T
T.WORDS=[w for w in T.WORDS if not (w[1]>T.PH[-1][0] and w[0].lower().strip('!:') in('gérson','bárber','sete'))]
CAPA=.75; NC=int(CAPA*24)
F=lambda s,w='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
W,H=1080,1920
# legendas: grupos curtos
G=[];g=[]
for w in T.WORDS:
    g.append(w); s=' '.join(x[0] for x in g)
    if w[0][-1] in '.!?:,' or len(s)>=15: G.append(g); g=[]
if g: G.append(g)
# junta palavrinhas soltas
i=1
while i<len(G):
    if len(G[i])==1 and len(' '.join(x[0] for x in G[i-1]+G[i]))<=22 and G[i-1][-1][0][-1] not in '.!?:': G[i-1]+=G[i]; del G[i]
    else: i+=1
HI={'natal':'#FF5A6E','vinte':'#FFC02E','quatro':'#FFC02E','moura':'#FFC02E','studio':'#FFC02E','agenda':'#5BE38B','amanhã':'#FFC02E','dourado':'#FFC02E','amarelo':'#FFD84A','roxo':'#B98CFF','matizador':'#B98CFF','laranja':'#FF8A3C','nevou':'#FFFFFF','branco':'#FFFFFF'}
fc=F(76); 
def cap(t):
    for k,g in enumerate(G):
        end=G[k+1][0][1] if k+1<len(G) else T.DUR
        if g[0][1]-.03<=t<min(end-.03,g[-1][2]+.5): return g
def ease(x): x=min(1,max(0,x)); return 1-(1-x)**3
def capt(im,t):
    g=cap(t)
    if not g: return
    ws=[x[0].upper() for x in g]; f=fc; sp=22; L=[f.getlength(w) for w in ws]; tot=sum(L)+sp*(len(ws)-1)
    if tot>960: f=F(int(76*960/tot)); L=[f.getlength(w) for w in ws]; sp=20; tot=sum(L)+sp*(len(ws)-1)
    d=ImageDraw.Draw(im); x=(W-tot)/2; y=(1545 if t<_p[1]-.1 or t>=_p[-2]-.1 else 1290 if SITE else 1088)+14*(1-ease((t-g[0][1]+.03)/.15))
    for (w,a,b),s,l in zip(g,ws,L):
        k=''.join(c for c in w.lower() if c.isalpha()); on=a-.03<=t
        col=HI.get(k,'#FFFFFF') if on else '#C9D3D3'
        if a-.03<=t<b+.06 and k not in HI: col='#5FF0DC'
        d.text((x,y),s,font=f,fill=col,anchor='lm',stroke_width=9,stroke_fill='#0B1517'); x+=l+sp
STEPS=[];SPL=[]
def pill(num,tx):
    f=F(46); w=int(f.getlength(tx))+190; im=Image.new('RGBA',(w+20,120)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((10,14,w+10,106),46,fill=(11,21,23,235)); d.ellipse((10,8,114,112),fill='#FFC02E')
    d.text((62,60),num,font=F(64),fill='#0B1517',anchor='mm'); d.text((136,60),tx,font=f,fill='white',anchor='lm'); return im
PL=[pill(a,b) for _,_,a,b in STEPS]
def tag(tx,bg,fg='#0B1517',s=50):
    f=F(s); w=int(f.getlength(tx))+64; h=int(s*1.75); im=Image.new('RGBA',(w,h)); ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),h//2,fill=bg); ImageDraw.Draw(im).text((w/2,h/2),tx,font=f,fill=fg,anchor='mm'); return im
# etiquetas (ini,fim,x,y,img)
TG=[]
def put(im,p,cx,cy,k=1.):
    if k<=0: return
    if abs(k-1)>.004: p=p.resize((max(1,int(p.width*k)),max(1,int(p.height*k))),Image.BICUBIC)
    im.paste(p,(int(cx-p.width/2),int(cy-p.height/2)),p)
def back(x):
    x=min(1,max(0,x)); return 1+2.7*(x-1)**3+1.7*(x-1)**2 if x>0 else 0
def title(im,t):
    for a,b,y,p in TT:
        if a<=t<b: put(im,p,540,y,back((t-a)/.3+(.7 if a==0 else 0)))
def big(l1,c1,bg=(11,21,23,235),s=62):
    f=F(s); w=int(f.getlength(l1))+90; im=Image.new('RGBA',(w,124)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,123),40,fill=bg); d.text((w/2,62),l1,font=f,fill=c1,anchor='mm'); return im

SITE=bool(conf.A and getattr(conf.A,'SITE',0))
K=os.environ['V']; _p=[p[0] for p in T.PH]+[99]; NG=(11,21,23,235); VM=(214,48,58,245); AZ=(30,96,200,245); VD=(22,140,70,250)
PAL=dict(zero=('#4C6EF5','#22337F'),social=('#2F9FB0','#155A70'),degrade=('#7A68E0','#33297F'),lowfade=('#E8703A','#8F3518'),disfarcado=('#2FA36B','#14553A'),moicano=('#D6457A','#6E1C48'),raspado=('#5C7390','#26344A'),militar=('#7F9440','#38451A'),mullet=('#C055C4','#55205F'),navalhado=('#CC4650','#5E1A26'),barba=('#C08A3E','#5A3612'),tclassico=('#565C6E','#1D2029'),tdegrade=('#3BA0E6','#12456F'),tcamadas=('#EE6E5C','#742820'),botox=('#9A6BE0','#3D2270'),selagem=('#D98A3A','#6B3A12'),reflexo=('#2FA9A0','#0F4B4A'),**({K:conf.A.COR} if conf.A else {}))[K]
import passos
NM=dict(zero='CORTAR DO ZERO',social='CORTE SOCIAL',degrade='DEGRADÊ',lowfade='LOW FADE',disfarcado='DISFARÇADO',moicano='MOICANO',raspado='RASPADO',militar='MILITAR',mullet='MULLET',navalhado='NAVALHADO',barba='BARBA',tclassico='CLÁSSICO',tdegrade='DEGRADÊ',tcamadas='CAMADAS',botox='BOTOX CAPILAR',selagem='SELAGEM',reflexo='REFLEXO',**({K:conf.A.NOME} if conf.A else {}))[K]
if K=='zero': LB=['CORTAR DO ZERO','O QUE VOCÊ PRECISA','PENTE 1  =  3 mm','PENTE 2  =  6 mm','PENTE 3  =  10 mm','PENTE 4  =  13 mm','MENOR = MAIS CURTO','A ALAVANCA','COMECE PELO PENTE MAIOR','FICOU COM DÚVIDA?','@gersonbarber7_']
else:
    LB=[NM]+['']*(len(_p)-2)
    for n_,s_ in enumerate(passos.S[K]): _z=getattr(conf.A,'SEMNUM',0); LB[s_[0]]=(f'{n_+1-_z}   ' if n_>=_z else '')+s_[3]
    LB[-2]=conf.A.FINAL if conf.A and hasattr(conf.A,'FINAL') else NM+('' if conf.A and getattr(conf.A,'PRONTO',None)=='' else ' '+conf.A.PRONTO+'!' if conf.A and hasattr(conf.A,'PRONTO') else ' PRONTAS!' if K=='tcamadas' else ' PRONTA!' if K in('barba','selagem') else ' PRONTO!'); LB[-1]='@gersonbarber7_'
    for q in range(len(LB)): LB[q]=LB[q] or 'NÃO CHEGA NA PELE' if K=='disfarcado' else LB[q] or getattr(conf.A,'EXTRA','DEGRADÊ BAIXO')
if SITE: LB=conf.A.LABELS
TT=[(0 if q==0 else _p[q]+.02,_p[q+1]-.1,170 if q==0 else 735 if q==len(LB)-1 else 96 if SITE else 128,big(l,'#FFFFFF',(193,53,132,250) if q==len(LB)-1 else VD if q==len(LB)-2 else NG,72 if q in(0,len(LB)-1) else 54)) for q,l in enumerate(LB)]
HI.clear()
HI.update({k:'#FFD84A' for k in ('um','quatro','cinco','seis','sete','passo','social','low','fade','disfarçado','moicano','alavanca','tesoura','navalha','pomada','linha','contorno','três','erros','quinze','dias','mês','semana','degradê','foto','baixo','médio','alto','nevou','boné','quente','salva','comenta','barba','raspado','militar','mullet','navalhado','óleo','espuma','botox','selagem','reflexo','rótulo','proibido','anvisa','luva','touca','prancha')})
from scipy.spatial import Delaunay
import colorsys
rg=np.random.default_rng(5); P0=np.array([(x+rg.uniform(-55,55)+(90 if (y//190)%2 else 0),y+rg.uniform(-55,55)) for x in range(-190,1300,185) for y in range(-190,2150,190)],float); TR=Delaunay(P0).simplices; ZZ=rg.uniform(0,6.28,len(P0))
h2=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float); C1,C2=h2(PAL[0]),h2(PAL[1])
def bg(t):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); z=70*np.sin(ZZ+t*.9); 
    for q in TR:
        a,b,c=[np.array([*P0[k],z[k]]) for k in q]; n=np.cross(b-a,c-a); n=n/np.linalg.norm(n); n=n*np.sign(n[2]); l=1+.55*(n@np.array([-.5,-.6,.62])-.62); y=min(1,max(0,(a[1]+b[1]+c[1])/3/H)); d.polygon([tuple(P0[k]) for k in q],fill=tuple(int(v) for v in np.clip((C1*(1-y)+C2*y)*l,0,255)))
    return im
PAPEL=bool(os.environ.get('PAPEL'))
if not PAPEL:
    _L=np.asarray(Image.open('fundo_luz.png').convert('L'),float)[...,None]/255; _O=np.asarray(Image.open('fundo_objetos.png'),float)/255; _y=np.linspace(0,1,_L.shape[0])[:,None,None]
    _w=(C1*(1-_y)+C2*_y)/255; _w=_w*(.16+1.05*_L**1.5); _x=np.linspace(-1,1,_L.shape[1])[None,:,None]; _v=1-.30*np.clip(_x**2*.7+(_y*2-1)**2*.6,0,1)
    _B=Image.fromarray(((_w*(1-_O[...,3:])+_O[...,:3])*_v*255).clip(0,255).astype('uint8')).resize((W,H),Image.LANCZOS); _P=_B.resize((W*3//2,H*3//2),Image.BICUBIC).filter(ImageFilter.GaussianBlur(9))
    def bg(t):
        perto=t<_p[1]-.1; q=_P if perto else _B; z=(1.0 if perto else 1.05)+.008*np.sin(t*.35); cw,ch=(W,H) if perto else (W/z,H/z); x=(q.width-cw)/2+(16 if perto else 10)*np.sin(t*.45); y=(q.height-ch)*(.42 if perto else .5)
        return q.transform((W,H),Image.AFFINE,(cw/W,0,x,0,ch/H,y),Image.BILINEAR)
# video do site: a tela gravada (trab/<nome>/tela) num celular, e o apresentador na frente, embaixo
PW,PHH,PY=660,1173,172; OY=470
_mk=Image.new('L',(PW*2,PHH*2)); ImageDraw.Draw(_mk).rounded_rectangle((0,0,PW*2-1,PHH*2-1),84,fill=255); _mk=_mk.resize((PW,PHH),Image.LANCZOS)
def celular(im,n,dx=0,dy=0,s=1.):
    f=f'trab/{K}/tela/{n:05d}.jpg'
    if not os.path.exists(f): return
    q=Image.open(f).convert('RGB').resize((PW,PHH),Image.LANCZOS); b=Image.new('RGBA',(PW+36,PHH+36)); ImageDraw.Draw(b).rounded_rectangle((0,0,PW+35,PHH+35),58,fill=(12,14,17,255),outline=(96,104,112,255),width=3); b.paste(q,(18,18),_mk)
    sh=Image.new('L',(W//4,H//4)); x0,y0=(W-PW)//2-18+dx,PY-18+dy; ImageDraw.Draw(sh).rounded_rectangle((x0/4,y0/4+8,(x0+b.width)/4,(y0+b.height)/4+8),14,fill=150); im.paste((6,10,12),(0,0),sh.filter(ImageFilter.GaussianBlur(9)).resize((W,H))); im.paste(b,(x0,y0),b)
def capa_telas():  # duas telas do site, uma de cada lado da cabeca
    R=[]
    for g,x,rot in((conf.A.CAPA_TELAS[0],-40,9),(conf.A.CAPA_TELAS[1],590,-9)):
        w,h=500,889; q=Image.open(g).convert('RGB').resize((w,h),Image.LANCZOS); b=Image.new('RGBA',(w+28,h+28)); ImageDraw.Draw(b).rounded_rectangle((0,0,w+27,h+27),44,fill=(12,14,17,255),outline=(96,104,112,255),width=3); b.paste(q,(14,14),_mk.resize((w,h))); R.append((b.rotate(rot,expand=True,resample=Image.BICUBIC),(x,520)))
    return R
CAB=getattr(conf.A,'CABECA',1) if conf.A else 1
CUTS=[0]+[x-.10 for x in _p[1:-1]]
CP=Image.open(f'trab/{K}/capa.jpg').convert('RGB') if os.path.exists(f'trab/{K}/capa.jpg') else None
def frame(i,src=None):
    if i<NC:
        z=1+.05*i/NC; q=CP.resize((int(W*z),int(H*z)),Image.BICUBIC); x=(q.width-W)//2; y=(q.height-H)//2; q=q.crop((x,y,x+W,y+H)); return Image.blend(q,Image.new('RGB',(W,H),'white'),max(0,(i-NC+4)/4*.7))
    i-=NC; t=i/T.FPS; j=i//2*2 if PAPEL else i; im=bg(j/T.FPS); c=Image.open(src or next(p for p in(f'trab/{K}/q/{j:05d}.png',f'trab/{K}/q/{j:05d}.webp') if os.path.exists(p))).resize((W,H),Image.LANCZOS)
    if SITE and _p[1]-.1<=t<_p[-2]-.1:
        celular(im,i,dy=int(90*(1-ease((t-_p[1]+.1)/.4)))); k=.80; z=c.resize((int(W*k),int(H*k)),Image.LANCZOS); c=Image.new('RGBA',(W,H)); c.paste(z,((W-z.width)//2,OY))
    if CAB<1 and _p[1]-.1<=t<_p[-1]-.1:  # encolhe so a cabeca do cliente (cabelo alto nao fica atras da placa)
        r=(np.asarray(c.getchannel('A'))[1110:1155]>20).sum(1); y=1110+int(np.argmin(r)); q=c.crop((0,0,W,y)).resize((int(W*CAB),int(y*CAB)),Image.LANCZOS); z=Image.new('RGBA',(W,H)); z.paste(q,((W-q.width)//2,1132-int(1132*CAB))); z.alpha_composite(c.crop((0,y,W,H)),(0,y)); c=z
    al=c.getchannel('A'); s=al.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(7 if PAPEL else 14)).resize((W,H)).point(lambda v:int(v*.38)); im.paste((20,12,14),(22,34) if PAPEL else (0,26),s); im.paste(c,(0,0),c)
    im=im.filter(ImageFilter.UnsharpMask(1.6,50 if PAPEL else 35,2))
    for x in CUTS[1:]:
        if 0<=t-x<.12: im=Image.blend(im,Image.new('RGB',(W,H),'white'),.45*(1-(t-x)/.12))
    title(im,t); capt(im,t); return im
if __name__=='__main__':
    if sys.argv[1]=='t':
        for x in [q for q in sys.argv[2:] if not q.endswith('png')]:
            i=round(float(x)*T.FPS); frame(i,sys.argv[-1] if sys.argv[-1].endswith('png') else None).save(f'trab/{K}/c_{float(x):05.2f}.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-threads','1','-crf','20','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); sys.exit(p.wait())
