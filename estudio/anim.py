exec(open('scene_base.py').read())
import conf, passos
R.resolution_x,R.resolution_y=(608,1080) if PAPEL else (720,1280)
R.film_transparent=True; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; R.image_settings.compression=30; C.samples=6 if PAPEL else 4; cd.dof.use_dof=False
OP,WI=timing.visemes(); T_=[p[0] for p in timing.PH]; TE=[p[1] for p in timing.PH]; DUR=timing.DUR; last=len(T_)-2
def W(w,ph=0,k=0): return [x[1] for x in timing.WORDS if x[0].lower().startswith(w) and x[1]>=T_[ph]-.01][k]
CUT=[0]+[t-.10 for t in T_[1:]]+[99]
sm=passos.sm
# ---- cabeça de treino
MAN=empty('man'); mk('manq','#C4926B')
def hman(p):
    q=p.copy(); q[...,0]=np.abs(q[...,0]); d=ell(q,(0,.06,.27),(.76,.90,.84)); d=su(d,ell(q,(0,-.12,-.38),(.55,.64,.60)),.28); d=su(d,ell(q,(0,-.58,-.76),(.22,.17,.15)),.18)
    n=cap(q,(0,-.80,.16),(0,-.96,-.10),.05,.10); d=su(d,n,.10); d=ss(d,ell(q,(.30,-.95,.12),(.19,.13,.11)),.10)
    e=ell(q,(.80,.08,.02),(.085,.19,.25)); e=ss(e,ell(q,(.89,.03,.04),(.05,.11,.16)),.04); d=su(d,e,.05); return su(d,cap(q,(0,.16,-.6),(0,.24,-1.45),.36,.40),.14)
o=iso('mh',hman,(-1.05,-1.2,-1.5),(1.05,1.2,1.25),.035 if PAPEL else .028,M['manq'],MAN)[0]
if PAPEL: q_=o.modifiers.new('d','DECIMATE'); q_.ratio=.06; o.data.shade_flat()
else: setcol(M['manq'],srgb('#B27E59')); pele_(M['manq'])
def hfront(x,z):
    y=np.full(np.shape(x),-1.6)
    for _ in range(60): y=y+.8*hman(np.stack([x,y,z],-1))
    return y
for sg in(-1,1):
    x=sg*np.linspace(.17,.43,10); z=.10-.05*np.sin(np.linspace(0,math.pi,10)); tube('ol',np.stack([x,hfront(x,z)-.01,z],-1),.02,M['cab'],MAN)
    x=sg*np.linspace(.14,.47,10); z=.36+.05*np.sin(np.linspace(0,2.6,10)); tube('sb',np.stack([x,hfront(x,z)-.012,z],-1),.035,M['cab'],MAN) if PAPEL else None
if not PAPEL: sobr(hfront,hman,M['cab'],MAN,.36,1100); x=np.linspace(-.13,.13,10); z=-.475+1.1*x*x; tube('bo2',np.stack([x,hfront(x,z)+.012,z],-1),.034*np.sin(np.linspace(.35,math.pi-.35,10)),mk('labio2','#B06A56'),MAN)
x=np.linspace(-.16,.16,10); z=-.42+.6*x*x; tube('bo',np.stack([x,hfront(x,z)-.005,z],-1),.02 if PAPEL else .024*np.sin(np.linspace(.3,math.pi-.3,10)),mk('labio','#9A5A4C'),MAN)
# casca de cabelo em grade (azimute x elevacao)
NA,NE=112,46
def surf(d):
    o_=A((0,.08,.12)); s=np.full(d.shape[:-1],1.7)
    for _ in range(60): s=s-.8*hman2(o_+d*s[...,None])
    return o_+d*s[...,None]
def hman2(p):
    q=p.copy(); q[...,0]=np.abs(q[...,0]); d=ell(q,(0,.06,.27),(.76,.90,.84)); d=su(d,ell(q,(0,-.12,-.38),(.55,.64,.60)),.28); return su(d,cap(q,(0,.16,-.6),(0,.24,-1.45),.36,.40),.14)
az=np.arange(NA)*2*math.pi/NA; el=np.linspace(-.80,math.pi/2,NE)
D_=np.stack([np.cos(el)[:,None]*np.sin(az)[None],-np.cos(el)[:,None]*np.cos(az)[None],np.repeat(np.sin(el)[:,None],NA,1)],-1)
HP=surf(D_); HN=grad(hman2,HP); hx,hy,hz=HP[...,0],HP[...,1],HP[...,2]; ax=np.abs(hx); PHI=np.degrees(np.arctan2(ax,-hy-0*hy+.08))
back=np.clip((hy-.05)/.85,0,1); VV=np.clip((hz+.30+.30*back*0+.34*back)/1.18,0,1.1)*1.0
VV=np.where(hz>.75,np.maximum(VV,.80+(hz-.75)*.6),VV)
line=np.where(hy<-.42,np.where(ax<.56,.66-.05*(ax/.6)**2,.60-1.6*(ax-.56)),-.02); side=(hy>=-.42); line=np.where(side,.12-.42*np.clip((hy+.10)/.35,0,1)-.22*np.clip((hy-.35)/.35,0,1),line); line=np.where(side&(hy<-.20),-.22,line)
ear=(ax>.60)&(np.abs(hy-.08)<.25)&(hz<.30)
jag=.07*np.sin(az*23)*np.sin(az*7+1); IN0=(hz>line-.05-np.abs(jag)[None])&~((ax>.66)&(np.abs(hy-.08)<.20)&(hz<.22)); IN1=(hz>line)&~ear
rz=np.random.default_rng(3); NOI=rz.uniform(-1,1,HP.shape[:2]); 
L0=np.where(VV>.80,34.,24.)*(1+.18*NOI)
TS=K in('tclassico','tdegrade','tcamadas')
if TS: L0=L0*(1.75 if K=='tcamadas' else 1.45)
FULL=(hz>line-.05-np.abs(jag)[None])
hm_=mat('hcor','#FFFFFF',.75,attr='Col'); f_=[(j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i) for j in range(NE-1) for i in range(NA)]
HAIR=mesh('hsh',HP.reshape(-1,3),f_,hm_,MAN,True); CO=HAIR.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
SK_,HC_=srgb('#C4926B' if PAPEL else '#B27E59'),srgb('#2B2320')
if not PAPEL:
    HAIR.data.shade_smooth(); hf_=mat('fiocor','#FFFFFF',.36,attr='Col'); cmb=np.where((VV>.78)[...,None],A((.12,.80,.15)),A((0,.42,-.85))); cmb=np.where(((VV>.78)&(hy<-.25))[...,None],A((0,.55,.80) if K=='topete' else (.75,-.15,.25)),cmb); FIO=Fios(HP,HN,cmb,52000,hf_,HAIR)
def sethair(Lm,mask,lev=0.,foam=None):
    Lm=Lm*mask; th=np.where(mask,.004+.0105*np.clip(Lm,0,30)+.004*np.clip(Lm-30,0,80),-.05); th=th*(1+.10*NOI*(Lm>12))
    th=np.where(foam,.055+.02*NOI,th) if foam is not None else th; n=HN+A((0,.10,.55))*np.clip((Lm-12)/20,0,1)[...,None]*(VV>.75)[...,None]; P=HP+HN*th[...,None]*.75+n*th[...,None]*.25
    if lev is not 0.: P=P+lev
    HAIR.data.vertices.foreach_set('co',(P if PAPEL else base_casca(P,th,mask,foam)).astype(np.float32).ravel()); k=np.clip(Lm/9,0,1)**.55 if PAPEL else np.clip(Lm/10,0,1)**1.1; k=np.where(mask,(.10 if PAPEL else .03)+.90*k,0); k=np.where(mask,k,np.maximum.reduce([np.roll(k,1,1),np.roll(k,-1,1),np.vstack([k[1:],k[-1:]]),np.vstack([k[:1],k[:-1]])]))[...,None]; c=SK_*(1-k)+HC_*k*(1+.12*NOI[...,None]); 
    if foam is not None: c=np.where(foam[...,None],A((.95,.96,1.)),c)
    CO.data.foreach_set('color',np.concatenate([c,np.ones_like(k)],-1).astype(np.float32).ravel()); HAIR.data.update()
    if not PAPEL: FIO.poe(P,th,np.repeat(np.repeat(HC_[None,None],NE,0),NA,1),mask if foam is None else mask&~foam,0.,.22 if HC_[0]>.5 else 1.)
    return P
def base_casca(P,th,mask,foam=None):
    Q=np.where((mask&(th>0))[...,None],HP+(P-HP)*np.where(np.linalg.norm(P-HP-HN*th[...,None],axis=-1)>.12,.55,.30)[...,None],HP-HN*.05)-HN*(.055*np.clip(1-th/.022,0,1)*(th>0))[...,None]; Q=Q+HN*(np.clip(.45*th-((Q-HP)*HN).sum(-1),0,None)*(mask&(th>.06)))[...,None]; return Q if foam is None else np.where(foam[...,None],P,Q)
# linhas-guia vermelhas
def ponto(phi,v):
    """ponto na superficie: lado x>0, azimute phi (graus), altura v"""
    j=int(np.argmin(np.abs(np.degrees(az)-phi))); col=VV[:,j]; k=int(np.argmin(np.abs(col-v)+10*(hz[:,j]<-.75))); return HP[k,j],HN[k,j]
def guia(v):
    pts=[]
    for ph_ in np.linspace(66,294,60):
        p,n=ponto(ph_,v); pts.append(p+n*.17)
    P=A(pts); from scipy.ndimage import gaussian_filter1d as g; P=g(P,2.2,axis=0,mode='nearest'); o=tube('guia',P,.020,M['verm'],MAN); return o
passos.PHI=PHI; STP=passos.S.get(K,[]) if K not in('barba','botox','selagem','reflexo','nevoucasa') else []; GUIA={}
for s in STP:
    if s[4] is not None: GUIA[s[0]]=guia(s[4])
def risco(sg):
    pts=[]
    for a in np.linspace(math.radians(48),math.radians(205),50):
        d=A((sg*.36*max(.5,1),-math.cos(a),math.sin(a))); d=d/np.linalg.norm(d); p=surf(d[None])[0]; p[0]=sg*passos.MOI; q=p[None].copy()
        for _ in range(20): q=q-grad(hman2,q)*A((0,1,1))*hman2(q)[:,None]
        n=grad(hman2,q)[0]; pts.append(q[0]+n*.47*(1 if K=='moicano' else 1))
    return tube('risco',pts,.022,M['verm'],MAN)
RIS=[risco(-1),risco(1)] if K=='moicano' else []
PRENDE=empty('pr',MAN)
if K=='moicano':
    for a in(65,100,135):
        r_=math.radians(a); d=A((0,-math.cos(r_),math.sin(r_))); p=surf(d[None])[0]+d*.44; b=box('gp',tuple(p),(.36,.06,.05),M['amar'],PRENDE,.02); b.rotation_euler=(-(r_-math.pi/2),0,0)
# alavanca + maquina + borrifador
ALA=empty('ala',MAQ); ALA.location=(.20,-.05,.20); box('al',(.05,0,-.15),(.035,.04,.17),M['verm'],ALA,.01)
def borr():
    e=empty('bo'); L([(0,-.7),(.30,-.7),(.32,.05),(.12,.25),(0,.25)],M['azul'],e,seg=10); box('b1',(-.08,0,.38),(.22,.09,.10),M['papel'],e,.02); box('b2',(-.22,0,.18),(.04,.05,.14),M['papel'],e,.01); return e
reg('borr',borr); vis(MAQ,False)
def tool(o,p,n,up,sc,bak=.55):
    zz=Vector(up-n*bak).normalized(); y=Vector(n); y=(y-zz*y.dot(zz)).normalized(); x_=y.cross(zz); Rm=Matrix((x_,y,zz)).transposed().to_4x4()
    o.parent=MAN; o.matrix_parent_inverse=Matrix.Identity(4); tip=Vector(p); o.matrix_basis=Matrix.Translation(tip-zz*(.55*sc))@Rm@Matrix.Scale(sc,4)
NS=5; SL=np.linspace(58,180,NS+1)
def prog(t,ph):
    a,b=T_[ph]+.45,TE[ph]-.15; return float(np.clip((t-a)/(b-a),0,1))
def corte(cur,fn,q,topo):
    new=np.minimum(cur,fn(VV,ax)*(1+.03*NOI))
    if q<=0: return cur,None
    if q>=1: return new,None
    if topo:
        x=q; fr=1-VV*0; pos=(hy+.95)/1.9; m=pos<x; return np.where(m,new,cur),('t',-0.95+1.9*x)
    u=q*NS; j=int(u); fz=u-j; fz=min(1,fz/.8); vm=float(np.max(np.where(new<cur-.5,VV,0))); vv=fz*(vm+.03)
    m=(PHI<SL[j])|((PHI<SL[j+1])&(VV<vv)); return np.where(m,new,cur),('l',(SL[j]+SL[j+1])/2,min(vv,vm))
NAV=.50 if K=='navalhado' else getattr(conf.A,'NAV',None) if conf.A else None
def topete(k): return A((0,-.10,1.))*(sm(VV,.76,.98)*np.clip((.45-hy)/1.1,0,1)*(1+.10*np.sin(az*17))[None]*.29*k)[...,None]
QM=K in('botox','selagem','reflexo','nevoucasa')
if QM: exec(open('quim.py').read())
if K=='topete': _q=open('quim.py').read().split('\ndef _pra')[0]; exec(_q); reg('sec',_sec)
YA=[(0,-52)]
BL=[.95+1.9*i+.4*math.sin(i*2.3) for i in range(60)]
def ang(d): return A((0,math.sin(d),math.cos(d)))
def state(t):
    si=max(i for i,x in enumerate(CUT) if x<=t); a,b=CUT[si],min(CUT[si+1],DUR); u=(t-a)/(b-a); aula=not(si==0 and t<T_[0]+1.1) 
    i=min(int(round(t*24)),timing.N-1); op,wi=OP[i],WI[i]; talk=smooth(op,.05,.5)
    cz,h=(-.36,3.95) if si==0 else (.55,6.6) if si==last+1 else (1.9,7.8); D=h/2/math.tan(cd.angle/2); CAM.location=(D*.03*math.sin(t*.45),-D,cz+.1); CAM.rotation_euler=(Vector((0,0,cz))-CAM.location).to_track_quat('-Z','Y').to_euler()
    smile=.6+.2*math.sin(t*1.3); mouth(op,wi,smile); nod=sum(math.exp(-((t-w0-.12)/.14)**2) for wd,w0,w1 in timing.WORDS if wd[-1] in '.!:?,')
    yaw=.13*math.sin(t*.9+.4)+.05*math.sin(t*2.1+1); roll=.05*math.sin(t*1.15+.6)
    HEAD.rotation_mode='XYZ'; HEAD.rotation_euler=(.03*math.sin(t*1.7)+.07*nod-.02,roll,yaw); HEAD.location=(.02*math.sin(t*1.1),0,.015*math.sin(t*2.2)-.02*nod-.16); ROOT.location=(0,0,.012*math.sin(t*1.6))
    bk=max(max(0,1-abs(t-x)/.10) for x in BL); lk=max(smooth(t,a+.35,a+.5)*(1-smooth(t,a+1.4,a+1.55)),.0) if si else 0
    for ey,up,lo in EYES:
        ey.rotation_euler=(-.38*lk-.02-HEAD.rotation_euler[0]*.6,0,-yaw*.8); ey.children[1].scale=(max(.001,1-2*bk),)*3; up.rotation_euler=(math.radians(-37-6*lk+60*bk),0,0); lo.rotation_euler=(math.radians(37-7*bk),0,0)
    for bo in BROWS: bo.location=(0,-.004,.015+.035*smooth(op,.4,1)+.02*lk)
    g1,g2=math.sin(t*2.3),math.sin(t*2.9+1)
    if si not in(0,last): ARM_R.pose((1.36+.03*g1,-.75,-.72+.07*g2+.05*nod),(-.22+.06*g1,-.05,1),'point')
    else: ARM_R.pose((.98,-1.,-1.45),(.32*math.sin(t*8),-.15,1),'open',-.2)
    ARM_L.pose((-1.22+.07*g2,-.95,-1.95+.16*g1+.12*talk),(-.22,-.3,1),'open',.25)
    for e in list(P_.values())+[MAN]: vis(e,False)
    if si==0: return
    if si==last+1:
        ARM_R.pose((1.36+.03*g1,-.75,-.72+.07*g2+.05*nod),(-.22+.06*g1,-.05,1),'point'); e=P_['fone']; vis(e,True); e.parent=None; e.location=(0,-.4,2.50+.05*math.sin(t*2.2)); e.scale=(max(.001,pop(t,a+.08,.38)),)*3; e.rotation_euler=(0,.05*math.sin(t*2),.25*math.sin(t*1.7)); return
    if K=='zero': return zero(t,si,a,b)
    if QM:
        if K=='reflexo': vis(AGU,False)
        return quim(t,si,a,b)
    if K=='barba': return barba(t,si,a,b)
    foam=None; nav=None
    # estado do cabelo
    Lm=L0.copy(); info=None; ativo=None; yaw0=-54; mask=IN0; lev=0.
    for ph,fn,tl,lab,lin,ex in STP:
        q=prog(t,ph)
        if ph==si: ativo=(tl,lin,ex,q)
        if fn is not None and q>0:
            Lm,r=corte(Lm,fn,q,tl in('tes','textura')); info=r if ph==si else info
        if tl in('cont','contes') and q>0: mask=np.where(PHI<58+125*q,IN1,IN0)
        if ex=='levanta' and q>0: mask=np.where(PHI<58+125*min(1,q*2),IN1,IN0)
        if ex=='ponta' and ph==STP[-1][0] and q>0: mask=np.where(PHI<58+125*q,IN1,IN0)
        cr=np.clip(1-ax/passos.MOI,0,1)
        if ex=='crista' and q>0: m=(hy+.95)/1.9<q; Lm=np.where((ax<passos.MOI)&m,20+26*cr,Lm)
        if ex=='levanta' and q>0: k=smooth(q,.45,.95); lev=(HN*.35+A((0,-.05,.9)))*((ax<passos.MOI+.02)*(.34*cr**.8)*k*IN1*np.clip((hz+.1)/.5,0,1))[...,None]
    if K=='topete': lev=topete(smooth(prog(t,5),.1,.95))
    if K=='tcamadas':
        mask=FULL; q2=prog(t,2); done=PHI<58+130*q2; kb=sm(PHI,62,100)*sm(-hz,-.55,.25)*FULL; amp=np.where(done,.36,.66)-.14*smooth(prog(t,3),0,1)
        lev=(A((0,-.02,-1.))+HN*.10)*(kb*amp)[...,None]; Lm=np.where(kb>.3,np.maximum(Lm,20),Lm)
        k6=smooth(prog(t,6),.35,.95); lev=lev+(A((.35,-.30,.75))*(1+.35*np.sin(az*17))[None,:,None])*(sm(VV,.62,.95)*np.clip((.25-HP[...,1])/.8,0,1)*.36*k6)[...,None]
    if K=='tclassico': k6=smooth(prog(t,5),.3,1); lev=(A((.35,-.22,.75))*(1+.2*np.sin(az*17))[None,:,None])*(sm(VV,.62,.95)*np.clip((.2-HP[...,1])/.8,0,1)*.25*k6)[...,None]
    if K=='mullet':
        q5=prog(t,5); kb=sm(PHI,110,130)*sm(-hz,-.45,.30)*IN0; lev=(A((0,-.03,-.62))+HN*.04)*(kb*(1-.16*sm(q5,.1,.9)))[...,None]+0.
        Lm=np.where(PHI>120,np.maximum(Lm,24),Lm); k6=smooth(prog(t,6),.5,.95); lev=lev+(HN*.2+A((0,-.02,.5)))*(sm(VV,.80,1.05)*np.clip(-HP[...,1]/.7,0,1)*.24*k6)[...,None]
    if NAV and ativo and ativo[0]=='navalha' and ativo[3]>0:
        q=ativo[3]; reg_=(VV<NAV)&IN1&(PHI>50)
        if q<.18: foam=reg_&(PHI<50+140*q/.18)
        else:
            u=(q-.18)/.82*NS; j=min(int(u),NS-1); fz=min(1,(u-j)/.8); vv=NAV*(1-fz); foam=reg_&~((PHI<SL[j])|((PHI<SL[j+1])&(VV>vv))); nav=((SL[j]+SL[j+1])/2,max(.04,vv))
    P=sethair(Lm,mask,lev,foam); vis(MAN,True); 
    for g in GUIA.values(): vis(g,False)
    for g in RIS: vis(g,False)
    vis(PRENDE,False); vis(TES,False); vis(MAQ,False)
    for n_ in('pente','pomada','navalha'): vis(P_[n_],False)
    y0=-54
    if ativo:
        tl,lin,ex,q=ativo
        if lin is not None: vis(GUIA[si],True); 
        if ex=='riscos':
            for g in RIS: vis(g,True)
            y0=-54+30*smooth(q,0,.4)*(tl=='riscos') 
        if ex=='prende': vis(PRENDE,q>.25)
        elif K=='moicano' and si in(3,4): vis(PRENDE,True)
        fim=info is None
        def at(phi,v): p,n=ponto(phi,v); return p,n
        if tl=='maq' and info and info[0]=='l':
            p,n=at(info[1],max(.02,info[2])); up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); jt=.012*math.sin(t*90); vis(MAQ,True); tool(MAQ,p+n*(.10+.0)+A((0,0,jt)),n,up_,.80,.55 if ex!='ponta' else -.0)
            y0=-54-70*smooth(info[1],80,165)
        elif tl in('cont',) and 0<q<1:
            ph_=60+118*q; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); k=int(np.argmax(IN1[:,j])); p,n=HP[k,j],HN[k,j]; vis(MAQ,True); up_=A((0,0,1.)); up_=up_-n*(up_@n); tool(MAQ,p+n*.05,n,up_,.55,.5); y0=-54-70*smooth(ph_,80,165)
        elif tl=='tes' and 0<q<1:
            y_=-.75+1.45*q; j=np.argmin((hy-y_)**2+(hx-.05)**2+4*(hz<.5)); p,n=HP.reshape(-1,3)[j],HN.reshape(-1,3)[j]; vis(TES,True); TES.parent=MAN; TES.location=tuple(p+n*(.36)+A((.62,-.0,.14))); TES.rotation_euler=(0,-1.45,0); TES.scale=(.85,)*3; o_=.10+.25*abs(math.sin(t*8)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0); y0=-40
        elif tl=='textura' and 0<q<1:
            y_=-.70+1.35*q; j=np.argmin((hy-y_)**2+(hx-.12)**2+4*(hz<.5)); p,n=HP.reshape(-1,3)[j],HN.reshape(-1,3)[j]; vis(TES,True); TES.parent=MAN; TES.location=tuple(p+n*.26+A((.44,-.05,.30))+A((-.05,0,-.04))*math.sin(t*12)); TES.rotation_euler=(0,-2.22,0); TES.scale=(.72,)*3; o_=.06+.16*abs(math.sin(t*9)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0); y0=-40
        elif tl=='contes' and 0<q<1:
            ph_=60+118*q; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); k=int(np.argmax(IN1[:,j])); p,n=HP[k,j],HN[k,j]; up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); tg=np.cross(up_,n); vis(TES,True); TES.parent=MAN
            TES.matrix_basis=Matrix.Translation(Vector(p+n*.16-up_*.42))@Matrix((Vector(tg),Vector(n),Vector(up_))).transposed().to_4x4()@Matrix.Rotation(-.25,4,'Y')@Matrix.Scale(.62,4)
            if np.linalg.det(np.array([tg,n,up_]))<0: TES.matrix_basis=Matrix.Translation(Vector(p+n*.16-up_*.42))@Matrix((Vector(-tg),Vector(n),Vector(up_))).transposed().to_4x4()@Matrix.Scale(.62,4)
            o_=.05+.15*abs(math.sin(t*9)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0); y0=-54-70*smooth(ph_,80,165)
        elif tl=='pontas2' and 0<q<1:
            ph_=62+116*q; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); k=int(np.argmin(np.abs(hz[:,j]+.10))); p,n=HP[k,j],HN[k,j]; vis(TES,True); TES.parent=MAN; tg=np.cross(A((0,0,1.)),n); tg/=np.linalg.norm(tg); nn=np.cross(tg,A((0,0,1.)))
            TES.matrix_basis=Matrix.Translation(Vector(p+n*.38+A((0,0,-.40))+tg*.55))@Matrix((Vector((0,0,1)),Vector(nn),Vector(-tg))).transposed().to_4x4()@Matrix.Scale(.85,4); o_=.10+.25*abs(math.sin(t*8)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0); y0=-54-70*smooth(ph_,80,165)
        elif tl=='finaliza':
            e=P_['pomada']; vis(e,q>0); e.parent=None; e.location=(1.35,-.6,2.55); e.scale=(.9*pop(t,T_[si]+.5,.35)+.001,)*3; e.rotation_euler=(.1,0,.3*math.sin(t*2)); y0=-54+30*math.sin((t-a)*1.4)
        elif tl=='mostra':
            vis(MAQ,q>0); MAQ.parent=None; MAQ.matrix_basis=Matrix.Translation((1.48,-.6,2.95+.05*math.sin(t*2)))@Matrix.Rotation(-.25+.12*math.sin(t*1.8),4,'Y')@Matrix.Scale(.95*pop(t,T_[si]+.5,.35)+.001,4); y0=-40
        elif tl=='olha': y0=-54-50*math.sin((t-a)*1.5)
        elif tl=='secador' and q>0:
            e=P_['sec']; vis(e,True); e.parent=None; zz_=Vector((.86,-.25,-.10+.18*math.sin(t*2.6))).normalized(); yy=Vector((0,0,-1)); yy=(yy-zz_*yy.dot(zz_)).normalized(); e.matrix_basis=Matrix.Translation((1.0+.10*math.sin(t*3.1),-1.30,3.95+.08*math.sin(t*2.2)))@Matrix((yy.cross(zz_),yy,zz_)).transposed().to_4x4()@Matrix.Scale(.80*pop(t,T_[si]+.45,.35)+.001,4); y0=-40
        elif tl=='tespente' and info and info[0]=='l':
            p,n=at(info[1],max(.05,info[2])); vis(TES,True); TES.parent=MAN; up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); tg=np.cross(up_,n); xx,yy,zz_=Vector(up_),Vector(n),Vector(-tg)
            TES.matrix_basis=Matrix.Translation(Vector(p+n*.34+tg*.55))@Matrix((xx,yy,zz_)).transposed().to_4x4()@Matrix.Scale(.85,4); o_=.10+.25*abs(math.sin(t*8)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0)
            e=P_['pente']; vis(e,True); e.parent=MAN; e.matrix_basis=Matrix.Translation(Vector(p+n*.20))@Matrix((Vector(tg),Vector(n),Vector(up_))).transposed().to_4x4()@Matrix.Scale(.70,4); y0=-54-70*smooth(info[1],80,165)
        elif tl=='pente' and q>0:
            e=P_['pente']; vis(e,True); e.parent=MAN; s_=(q*3)%1; r_=math.radians(48+75*s_); d=A((.12,-math.cos(r_),math.sin(r_))); d/=np.linalg.norm(d); p=surf(d[None])[0]; zz_=Vector(d); xx=Vector((1,0,0)); xx=(xx-zz_*xx.dot(zz_)).normalized(); yy=zz_.cross(xx); e.matrix_basis=Matrix.Translation(Vector(p+d*.52))@Matrix((xx,yy,zz_)).transposed().to_4x4()@Matrix.Scale(.72,4); y0=-40
        elif tl=='navalha' and nav:
            p,n=ponto(*nav); e=P_['navalha']; vis(e,True); e.parent=MAN; up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); tg=np.cross(n,up_); e.matrix_basis=Matrix.Translation(Vector(p+n*.10-up_*.10+tg*.12))@Matrix((Vector(tg),Vector(-n),Vector(up_))).transposed().to_4x4()@Matrix.Scale(.62,4); y0=-54-70*smooth(nav[0],80,165)
        elif tl=='pontas' and 0<q<1:
            ph_=128+44*q; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); p=HP[int(np.argmin(np.abs(hz[:,j]+.28))),j]+A((0,.22,-.66)); vis(TES,True); TES.parent=MAN; TES.matrix_basis=Matrix.Translation(Vector(p+A((.55,.25,0))))@Matrix.Rotation(-1.45,4,'Y')@Matrix.Scale(.85,4); o_=.10+.25*abs(math.sin(t*8)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0); y0=-105
        elif tl=='pomada':
            if q<.45:
                ph_=60+118*q/.45; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); k=int(np.argmax(IN1[:,j])); p,n=HP[k,j],HN[k,j]; vis(MAQ,q>0); up_=A((0,0,1.)); up_=up_-n*(up_@n); tool(MAQ,p+n*.05,n,up_,.55,.5)
            else: e=P_['pomada']; vis(e,True); e.location=(1.35,-.6,2.55+.05*math.sin(t*3)); e.scale=(pop(t,T_[si]+.45+.45*(TE[si]-T_[si]-.6),.35)*.95+.001,)*3; e.rotation_euler=(.1,0,.3*math.sin(t*2))
        if ex=='gotas' and q<.45:
            e=P_['borr']; vis(e,True); e.parent=None; e.location=(1.40,-.8,3.75); e.scale=(.62*pop(t,a+.1)+.001,)*3; e.rotation_euler=(0,.25+.1*math.sin(t*16),0)
            e=P_['gotas']; vis(e,True); e.location=(.35,-1.2,4.35); e.scale=(.8,)*3
            for g in e.children: f=(g['f']+t*1.3)%1; g.location=(.75-1.3*f,0,.25*g['x']-.45*f*f+.1); g.scale=(.55,)*3
    if si==last or (K in('lowfade','disfarcado') and si==1): y0=-54+ (75*math.sin((t-a)*1.5) if si==last else 35*math.sin((t-a)*1.0)-20)
    if K in('lowfade','disfarcado') and si==1:
        # mostra o resultado final antes de ensinar
        Lm=L0.copy()
        for ph,fn,*_ in STP:
            if fn is not None: Lm=np.minimum(Lm,fn(VV,ax))
        sethair(Lm,IN1)
    k_=MAN.get('yy'); tgt=y0; 
    MAN.rotation_euler=(0,0,math.radians(YSM(t,tgt))); MAN.location=(0,0,3.20+.03*math.sin(t*1.4)); MAN.scale=(1.32*max(.001,pop(t,CUT[1],.4)),)*3
_m={}
# ---- barba
NB,NZ=96,40
def surfb(d):
    o_=A((0,.02,-.10)); s=np.full(d.shape[:-1],1.7)
    for _ in range(70): s=s-.75*hman(o_+d*s[...,None])
    return o_+d*s[...,None]
if K=='barba':
    azb=np.linspace(-math.radians(112),math.radians(112),NB); elb=np.linspace(-1.12,.32,NZ); DB=np.stack([np.cos(elb)[:,None]*np.sin(azb)[None],-np.cos(elb)[:,None]*np.cos(azb)[None],np.repeat(np.sin(elb)[:,None],NB,1)],-1); BP=surfb(DB); BN=grad(hman,BP); bx,by_,bz=np.abs(BP[...,0]),BP[...,1],BP[...,2]
    bphi=np.degrees(np.abs(azb))[None]+0*bz; nb=np.random.default_rng(8).uniform(-1,1,bz.shape)
    zc=np.interp(bphi,[0,22,30,60,80,95,112],[-.24,-.24,-.27,-.27,-.10,.20,.25]); boca=(bx<.24)&(bz>-.54)&(bz<-.345); nariz=(bx<.05)&(bz>-.29)
    zl=np.interp(bphi,[0,40,70,95,112],[-.99,-.93,-.72,-.46,-.40]); lim=(by_<.02)
    B0=(bz<zc+.10+.05*nb)&(bz>zl-.30)&~boca&~nariz&lim&~((bx<.30)&(bz>-.22)); B1p=bz>zl; B1c=bz<zc
    hb_=mat('bcor','#FFFFFF',.75,attr='Col'); BRD=mesh('brd',BP.reshape(-1,3),[(j*NB+i,j*NB+i+1,(j+1)*NB+i+1,(j+1)*NB+i) for j in range(NZ-1) for i in range(NB-1)],hb_,MAN,True); CB=BRD.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
    LC=np.minimum(L0,np.minimum(passos.U(10,.80)(VV,ax),passos.FADE(.13,.45,1.5,10)(VV,ax)))
    if not PAPEL: BRD.data.shade_smooth(); FIB=Fios(BP,BN,np.repeat(np.repeat(A((0,-.05,-1.))[None,None],NZ,0),NB,1),26000,hf_,BRD,False,rad=.006)
    def setb(L,mask):
        th=np.where(mask,.006+.0095*L*(1+.16*nb),-.06); P=BP+BN*th[...,None]+A((0,-.05,-.40))*(np.clip(L-8,0,30)*.010*mask)[...,None]; BRD.data.vertices.foreach_set('co',(P if PAPEL else np.where((mask&(th>0))[...,None],BP+(P-BP)*.35,BP-BN*.06)).astype(np.float32).ravel()); PAPEL or FIB.poe(P,th,HC_,mask)
        k=np.where(mask,.15+.85*np.clip(L/8,0,1)**.6,.55)[...,None]; c=SK_*(1-k)+HC_*k*(1+.12*nb[...,None]); CB.data.foreach_set('color',np.concatenate([c,np.ones_like(k)],-1).astype(np.float32).ravel()); BRD.data.update()
    def linhab(fz,lo,hi):
        pts=[]
        for f in np.linspace(lo,hi,50):
            i=int(np.argmin(np.abs(np.degrees(azb)-f))); k=int(np.argmin(np.abs(BP[:,i,2]-fz[0,i]))); pts.append(BP[k,i]+BN[k,i]*.13)
        from scipy.ndimage import gaussian_filter1d as g; return tube('lb',g(A(pts),1.6,axis=0,mode='nearest'),.018,M['verm'],MAN)
    LP=linhab(zl,-100,100); LB_=[linhab(zc,30,100),linhab(zc,-100,-30)]
    def pb(f,z): i=int(np.argmin(np.abs(np.degrees(azb)-f))); k=int(np.argmin(np.abs(BP[:,i,2]-z))); return BP[k,i],BN[k,i]
def barba(t,si,a,b):
    sethair(LC,IN1); Lb=np.full(bz.shape,30.)*np.clip(1-.35*sm(bphi,70,105),0,1); Lb=np.where((bphi<42)&(bz>-.60),np.minimum(Lb,7),Lb); mask=B0.copy(); q=[prog(t,i) if 0<i<7 else 0 for i in range(8)]
    w1=100-105*q[2]; Lb=np.where(bphi>w1,np.minimum(Lb,10),Lb) if q[2]>0 else Lb
    if q[3]>0: mask&=B1p|(bphi<100-105*q[3])
    if q[4]>0: mask&=B1c|(bphi<100-75*q[4]) 
    if q[5]>0: Lb=np.where(bz>.25-.62*q[5],np.minimum(Lb,2+8*np.clip((.22-bz)/.55,0,1)),Lb)
    setb(Lb,mask); vis(MAN,True); vis(PRENDE,False); vis(LP,si==3); [vis(x,si==4) for x in LB_]; vis(MAQ,False); vis(TES,False)
    for n_ in('pente','pomada','navalha'): vis(P_[n_],False)
    y0=-42
    def maq(f,z,sc=.62):
        p,n=pb(f,z); up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); vis(MAQ,True); tool(MAQ,p+n*.12+A((0,0,.012*math.sin(t*90))),n,up_,sc,.5)
    if si==1 and q[1]>0:
        s_=(q[1]*3)%1; p,n=pb(45,-.25-.55*s_); e=P_['pente']; vis(e,True); e.parent=MAN; tg=Vector((n[1]*-1,n[0],0)).normalized(); e.matrix_basis=Matrix.Translation(Vector(p+n*.34))@Matrix((tg,Vector(n).normalized(),tg.cross(Vector(n).normalized()))).transposed().to_4x4()@Matrix.Scale(.6,4)
    if si==2 and 0<q[2]<1: f=max(2,w1); maq(f,-.45-.30*abs(math.sin(t*3)) if f>25 else -.75); y0=-60+45*q[2]
    if si==3 and 0<q[3]<1: f=max(2,100-105*q[3]); maq(f,float(np.interp(f,[0,40,70,95],[-.99,-.93,-.72,-.46]))); y0=-60+40*q[3]
    if si==4 and 0<q[4]<1: f=100-75*q[4]; maq(f,float(np.interp(f,[22,30,60,80,95],[-.24,-.27,-.27,-.10,.20])),.5); y0=-60+20*q[4]
    if si==5 and 0<q[5]<1: maq(86,.20-.55*((q[5]*2)%1),.6); y0=-62
    if si==6:
        if 0<q[6]<.55:
            f=100-70*q[6]/.55; p,n=pb(f,float(np.interp(f,[22,30,60,80,95],[-.24,-.27,-.27,-.10,.20]))); e=P_['navalha']; vis(e,True); e.parent=MAN; up_=A((0,0,1.)); up_=up_-n*(up_@n); up_/=np.linalg.norm(up_); tg=np.cross(n,up_); e.matrix_basis=Matrix.Translation(Vector(p+n*.12+up_*.05))@Matrix((Vector(tg),Vector(-n),Vector(up_))).transposed().to_4x4()@Matrix.Scale(.55,4)
        elif q[6]>=.55: e=P_['pomada']; vis(e,True); e.parent=None; e.location=(1.35,-.6,2.55); e.scale=(.9*pop(t,T_[6]+.45+.55*(TE[6]-T_[6]-.6),.35)+.001,)*3; e.rotation_euler=(.1,0,.3*math.sin(t*2))
    if si==last: y0=-42+55*math.sin((t-a)*1.5)
    MAN.rotation_euler=(0,0,math.radians(YSM(t,y0))); MAN.location=(0,0,3.20+.03*math.sin(t*1.4)); MAN.scale=(1.32*max(.001,pop(t,CUT[1],.4)),)*3
def YSM(t,v):
    if 'y' not in _m or t<_m['t'] or t-_m['t']>.5: _m['y']=v
    else: _m['y']+=(v-_m['y'])*(1-math.exp(-(t-_m['t'])/.30))
    _m['t']=t; return _m['y']
def zero(t,si,a,b):
    def pr_(n,ta,loc,sc,rot=(0,0,0)):
        if t<=ta: return
        e=P_[n]; vis(e,True); e.location=(loc[0],loc[1],loc[2]+.05*math.sin(t*2.2+loc[0])); e.scale=(max(.001,pop(t,ta,.38)*sc),)*3; e.rotation_euler=rot
    w=.22*math.sin(t*1.7)
    if si==1:
        ALA.rotation_euler=(0,0,0); pr_('maq',W('máquina',1),(-1.0,-.4,4.55),1.35,(0,-.15,w)); pr_('tes',W('tesoura',1),(.95,-.4,4.35),1.0,(0,.3,w)); o_=.10+.22*abs(math.sin(t*7)); TA.rotation_euler=(0,o_,0); TB.rotation_euler=(0,-o_,0)
        pr_('pente',W('pente',1),(-.95,-.4,2.6),1.15,(0,0,w)); pr_('borr',W('borrifador',1),(1.0,-.4,2.75),1.05,(0,0,w))
    elif si in(2,3,4,5,6):
        mm=[3,6,10,13]; k=si-2
        if si==6: q=(t-a)/(b-a); mv=13-10*smooth(q,.25,.85)
        else: mv=(mm[k-1] if k else 24)+(mm[k]-(mm[k-1] if k else 24))*smooth(t,T_[si]+(1.7 if k==0 else .15),T_[si]+(2.3 if k==0 else .7))
        Lm=np.where(VV>.80,np.maximum(24,mv),mv+0*VV); Lm=np.full(VV.shape,mv); sethair(Lm*(1+.04*NOI),IN1); vis(MAN,True); vis(PRENDE,False); MAN.rotation_euler=(0,0,math.radians(-48+14*math.sin(t*1.1))); MAN.location=(0,0,3.2); MAN.scale=(1.32*pop(t,CUT[2],.4)+.001,)*3
    elif si==7:
        pr_('maq',a+.05,(0,-.4,3.4),2.3,(0,-.08,.35+.10*math.sin(t*1.3))); f,ab=W('fechada',7),W('aberta',7); k=1-smooth(t,f-.1,f+.25)+smooth(t,ab-.1,ab+.25) ; k=.5*math.sin(t*4)+.5 if t<f-.1 else k; ALA.rotation_euler=(0,-1.0*k,0)
    elif si==8:
        pr_('xis',W('dá',8),(1.15,-.9,4.4),1.0); mv=13-10*smooth(t,W('tirar',8)-.6,W('tirar',8)); Lm=np.full(VV.shape,mv); sethair(Lm*(1+.04*NOI),IN1); vis(MAN,True); vis(PRENDE,False); MAN.rotation_euler=(0,0,math.radians(-50+14*math.sin(t*1.1))); MAN.location=(0,0,3.2); MAN.scale=(1.32*pop(t,CUT[8],.4)+.001,)*3; vis(P_['xis'],t>W('mas',8))
    else: pr_('marca',a+.05,(0,-.4,3.4),1.7,(0,0,w))
if conf.A and getattr(conf.A,'SITE',0):  # video do site: so o apresentador, sem a cabeca de treino
    _st=state
    def state(t):
        _st(t); vis(MAN,False); vis(MAQ,False); vis(TES,False)
        for e in P_.values(): vis(e,False)
if not PAPEL: lisa_tudo()
if os.environ.get('RES'): R.resolution_x,R.resolution_y=map(int,os.environ['RES'].split('x'))
if os.environ.get('AM'): C.samples=int(os.environ['AM'])
if os.environ.get('TH'): R.threads_mode='FIXED'; R.threads=int(os.environ['TH'])
if __name__=='__main__':
    ps=1 if not PAPEL else 2; out=f'trab/{K}/q'; os.makedirs(out,exist_ok=True)
    if sys.argv[1]=='s': J=[(f'trab/{K}/st/{K}_{float(x):05.2f}.png',float(x)) for x in sys.argv[2:]]; os.makedirs(f'trab/{K}/st',exist_ok=True)
    else: k,n=int(sys.argv[1]),int(sys.argv[2]); J=[(f'{out}/{i:05d}.png',i/24) for i in range(0,timing.N,ps)][k::n]
    for fn,t in J:
        if sys.argv[1]!='s' and os.path.exists(fn[:-3]+'webp'): continue
        if sys.argv[1]!='s' and os.path.exists(fn) and os.path.getsize(fn)>5000: continue
        t0=time.time(); state(t); R.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True); print('T',fn,round(time.time()-t0,1),flush=True)
