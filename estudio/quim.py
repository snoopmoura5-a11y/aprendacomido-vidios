# ---- quimica: botox, selagem, reflexo
mk('metal','#C9D2DC',metal=.3); mk('chap','#20242C'); mk('creme','#F4EFE6'); mk('cobre','#C9793B')
def _fr(c,tx):
    def f():
        e=empty('fr'); L([(0,-.7),(.34,-.7),(.34,.30),(.16,.46),(.16,.62),(0,.62)],M[c],e,seg=10); box('f1',(0,0,.72),(.12,.12,.10),M['chap'],e,.02); box('f2',(0,-.33,-.15),(.22,.03,.28),M['creme'],e,.01); text('f3',tx,.17,M['chap'],e,(0,-.375,-.20)); return e
    return f
def _pin():
    e=empty('pi'); box('p1',(0,0,.10),(.13,.03,.12),M['creme'],e,.01); box('p2',(0,0,.27),(.14,.04,.06),M['chap'],e,.01); box('p3',(0,0,.70),(.045,.035,.40),M['verm'],e,.01); return e
def _cum():
    e=empty('cu'); L([(0,-.35),(.30,-.35),(.52,.12),(.47,.12),(.28,-.22),(0,-.22)],M['azul'],e,seg=12); L([(0,.02),(.44,.02),(.44,-.05),(0,-.05)],M['creme'],e,seg=12); return e
def _sec():
    e=empty('se'); o=L([(0,.0),(.14,.0),(.15,.35),(.24,.50),(.26,.95),(.18,1.10),(0,1.10)],M['chap'],e,seg=12); box('s1',(0,0,.02),(.17,.05,.05),M['amar'],e,.01); box('s2',(0,.42,.78),(.08,.34,.09),M['verm'],e,.02); return e
def _pra():
    e=empty('pr'); 
    for s in(-1,1):
        h=empty('ph',e); h.name='pra'+str(s); box('a',(s*.075,0,.55),(.05,.10,.60),M['chap'],h,.02); box('b',(s*.022,0,.30),(.012,.08,.30),M['metal'],h,.004); box('c',(s*.13,0,.80),(.012,.05,.30),M['amar'],h,.004); h.rotation_euler=(0,s*.05,0)
    return e
PONT=[]
def _rel():
    e=empty('re'); o=L([(0,-.05),(.52,-.05),(.52,.05),(0,.05)],M['amar'],e,seg=20); o.rotation_euler=(math.pi/2,0,0); o=L([(0,-.05),(.44,-.05),(.44,.05),(0,.05)],M['creme'],e,(0,-.03,0),20); o.rotation_euler=(math.pi/2,0,0)
    for ln,wd in((.36,.025),(.24,.035)): h=empty('po',e); h.location=(0,-.12,0); box('p',(0,0,ln/2),(wd,.02,ln/2),M['chap'],h,.005); PONT.append(h)
    return e
def _mec():
    e=empty('me')
    for i in range(5): tube('m',[( (i-2)*.07+.02*math.sin(z*7+i),.03*math.cos(i*2),z) for z in np.linspace(.55,-.55,9)],.045,M['cab'],e)
    box('mp',(0,-.06,.55),(.24,.07,.07),M['verm'],e,.02); return e
for n_,f_ in(('frb',_fr('roxo','BOTOX')),('frs',_fr('laranja','SELAGEM')),('pincel',_pin),('cumb',_cum),('sec',_sec),('pra',_pra),('rel',_rel),('mec',_mec)): reg(n_,f_)
CH_=K in('botox','selagem')
FUL=(hz>line-.05-np.abs(jag)[None]); FL2=FUL|((ax>.5)&(hz>-.15)&(hy>-.05))
rq=np.random.default_rng(12); N2=rq.uniform(-1,1,HP.shape[:2]); COLN=rq.uniform(0,1,NA)
KB=sm(PHI,60,98)*sm(-hz,-.55,.25)*FL2
DRP=A((0,-.02,-1.))+HN*.06
LISA=[None]
def touca_(P,th,mask):
    from scipy.ndimage import gaussian_filter as g
    w=g(LISA[0].astype(float),(1.3,1.3),mode=('nearest','wrap')); return np.where((w>.12)[...,None],HP+HN*(.02+.15*sm(w,.12,.75))[...,None],base_casca(P,th,mask))
def casca(Lm,mask,friz,col,amp=.50):
    th=np.where(mask,.004+.0105*np.clip(Lm,0,30)+.004*np.clip(Lm-30,0,80),-.05); fr=friz*mask; th=th*(1+.42*N2*fr+.03*np.sin(az*31)[None])+.07*fr
    n=HN+A((0,.10,.55))*np.clip((Lm-12)/20,0,1)[...,None]*(VV>.75)[...,None]; P=HP+HN*th[...,None]*.75+n*th[...,None]*.25+(DRP*(KB*amp*(1-.22*fr*(1+N2)))[...,None] if CH_ else 0)
    HAIR.data.vertices.foreach_set('co',(P if PAPEL else base_casca(P,th,mask) if LISA[0] is None else touca_(P,th,mask)).astype(np.float32).ravel()); PAPEL or FIO.poe(P,th,col+0*HP,mask if LISA[0] is None else mask&~LISA[0],1-np.clip(np.max(friz),0,1)*.6,.5); k=np.where(mask,np.clip(Lm/9,0,1)**.55,0)[...,None]; c=SK_*(1-k)+col*k
    if LISA[0] is not None:
        from scipy.ndimage import gaussian_filter as g
        w=g(LISA[0].astype(float),(1.3,1.3),mode=('nearest','wrap')); w=sm(w,.18,.34)[...,None]; c=c*(1-w)+TCOR*w
    CO.data.foreach_set('color',np.concatenate([c,np.ones_like(k)],-1).astype(np.float32).ravel()); HAIR.data.update(); return P
def cbase(c0): return A(c0)*(1+.10*NOI[...,None]+.16*np.sin(az*31)[None,:,None])
LQ=np.where(VV>.80,30.,25.) if CH_ else np.minimum(np.where(VV>.80,30.,24.),np.minimum(passos.U(10,.80)(VV,ax),passos.FADE(.10,.45,2,10)(VV,ax)))
# reflexo: touca + mechas puxadas
TOUC=IN1&(VV>.46); HL=((N2>.05)&(VV>.62))|((COLN[None]>.62)&(VV>.60)); TF=None
if K=='reflexo':
    pts=[]; rt=np.random.default_rng(4)
    for j in range(9,NE-2,3):
        rad=np.cos(el[j]); st=max(4,int(5/max(.18,rad)))
        for i in range((j%2)*2,NA,st):
            if TOUC[j,i] and VV[j,i]>.56: pts.append((j,i))
    TB_=A([HP[p]+HN[p]*.25 for p in pts]); TN=A([HN[p]*.8+A((0,.05,.35))+rt.uniform(-.25,.25,3) for p in pts]); TN/=np.linalg.norm(TN,axis=1)[:,None]; TPH=A([PHI[p] for p in pts]); ns=5
    u1=np.cross(TN,A((.3,.9,.1))); u1/=np.linalg.norm(u1,axis=1)[:,None]; u2=np.cross(TN,u1); fc=[]
    for q in range(len(pts)):
        b_=q*11
        for s in range(5): fc+= [(b_+s,b_+(s+1)%5,b_+5+(s+1)%5,b_+5+s),(b_+5+s,b_+5+(s+1)%5,b_+10)]
    TF=mesh('tuf',np.zeros((len(pts)*11,3)),fc,mat('tcor','#FFFFFF',.7,attr='Col'),MAN,True); CT=TF.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); vis(TF,False)
    if not PAPEL:
        NM_=30; np_=len(pts); rm=np.random.default_rng(5); mj=rm.normal(0,1,(np_,NM_,2)); mf=rm.uniform(.75,1.12,(np_,NM_)); mt=rm.uniform(.8,1.12,(np_*NM_,1)); ss_=np.linspace(0,1,6)
        TFH=hairs('mechas',np.repeat(np.repeat(TB_,NM_,0)[:,None],6,1),.0075,mat('mcor','#FFFFFF',.36,attr='Col'),MAN); TFH.data.attributes.new('Col','FLOAT_COLOR','CURVE'); vis(TFH,False)
        def mechas(ln,col,gordo):
            q=ss_[None,None,:,None]; l=(.40*ln)[:,None,None,None]*mf[...,None,None]; sp=(mj[...,0,None]*u1[:,None]+mj[...,1,None]*u2[:,None])[:,:,None]
            X=TB_[:,None,None]+TN[:,None,None]*l*q+sp*(.012+.040*gordo*np.sin(q*2.2)*np.minimum(1,ln)[:,None,None,None])+A((0,.02,-.16))*l*q*q; o=TFH.data; on=np.repeat(ln>.03,NM_)
            o.attributes['position'].data.foreach_set('vector',X.reshape(-1,3).astype(np.float32).ravel()); o.attributes['radius'].data.foreach_set('value',np.where(on[:,None],.0075*np.linspace(1,.5,6)[None],0).astype(np.float32).ravel())
            c=np.clip(np.repeat(col,NM_,0)*mt,0,1); o.attributes['Col'].data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel()); o.update_tag()
    def tufos(ln,col,gordo=1.):
        l=(.30*ln)[:,None]; V_=[]
        for s in range(5): w=2*math.pi*s/5; V_.append(TB_+(u1*math.cos(w)+u2*math.sin(w))*.035*(ln[:,None]>.02))
        for s in range(5): w=2*math.pi*s/5; V_.append(TB_+TN*l*.6+(u1*math.cos(w)+u2*math.sin(w))*.062*gordo*(ln[:,None]>.02))
        V_.append(TB_+TN*l+A((0,.0,-.05))*ln[:,None]); X=np.stack(V_,1); TF.data.vertices.foreach_set('co',X.astype(np.float32).ravel()); C_=np.repeat(col[:,None],11,1); CT.data.foreach_set('color',np.concatenate([C_,np.ones((*C_.shape[:2],1))],-1).astype(np.float32).ravel()); TF.data.update()
ESC=srgb('#2B2320'); PLAT=srgb('#F1EBDC'); AMA=srgb('#F2CF5E'); LAR=srgb('#C9762E'); PASTA=srgb('#BFD9F7'); ROX=srgb('#8E63D6'); ESP=srgb('#F7FAFF'); PROD=srgb('#E9DCF7') if K=='botox' else srgb('#F6BFD2') if K=='nevoucasa' else srgb('#F3D2A0'); TCOR=srgb('#F6D3DE')
def quim(t,si,a,b):
    q=[prog(t,i) if 0<i<7 else 0. for i in range(8)]; vis(MAN,True); [vis(o_,False) for o_ in P_.values()]; vis(PRENDE,False); vis(TES,False); vis(MAQ,False); y0=-54; ST={}
    for g in RIS: vis(g,False)
    SW=PHI/185.
    def pr(n,loc,sc=1.,rot=(0,0,0),at=None):
        e=P_[n]; vis(e,True); e.parent=None; e.location=(loc[0],loc[1]-(0 if PAPEL else .7),loc[2]+.03*math.sin(t*2.3)); e.scale=(sc*pop(t,at if at is not None else a+.12,.35)+.001,)*3; e.rotation_euler=rot; return e
    def tl(n,P,qq,sc,dz,dn,z0=.75,z1=-.45,f=3.):
        ph_=62+116*qq; j=int(np.argmin(np.abs(np.degrees(az)-ph_))); zt=z0+(z1-z0)*((qq*f*1.7)%1); k=int(np.argmin(np.abs(P[:,j,2]-zt)+3*(P[:,j]@A((1,0,0))<0))); n0=HN[k,j]*A((1,1,.3)); n0/=np.linalg.norm(n0); up=A((0,0,1.)); up=up-n0*(up@n0); up/=np.linalg.norm(up); tg=np.cross(up,n0)
        z_=tg*dz[0]+n0*dz[1]+up*dz[2]; z_/=np.linalg.norm(z_); y_=n0-z_*(n0@z_); y_/=max(1e-6,np.linalg.norm(y_)); 
        if abs(n0@z_)>.95: y_=-up-z_*(-up@z_); y_/=np.linalg.norm(y_)
        x_=np.cross(y_,z_); e=P_[n]; vis(e,True); e.parent=MAN; e.matrix_basis=Matrix.Translation(Vector(P[k,j]+n0*dn))@Matrix((Vector(x_),Vector(y_),Vector(z_))).transposed().to_4x4()@Matrix.Scale(sc,4); return -54-70*smooth(ph_,80,165)
    def lava(P,qq):
        e=pr('gotas',(.35,-1.2,4.35),.8)
        for g in e.children: f=(g['f']+t*1.3)%1; g.location=(.75-1.3*f,0,.25*g['x']-.45*f*f+.1); g.scale=(.55,)*3
        pr('borr',(1.40,-.8,3.75),.62,(0,.25+.1*math.sin(t*16),0))
    def relog(at=None):
        pr('rel',(1.25,-.9,3.9),.95,(0,0,.15*math.sin(t*1.5)),at)
        PONT[0].rotation_euler=(0,(t-a)*3.2,0); PONT[1].rotation_euler=(0,(t-a)*.4,0)
    if K=='nevoucasa':
        am=PLAT*.50+AMA*.50; bc=np.clip(PLAT*A((1.03,1.05,1.11)),0,1); col=np.repeat(np.repeat(am[None,None],VV.shape[0],0),NA,1); fr=np.full(VV.shape,.10); kk=lambda c:A(c)[None,None]*(1+.04*NOI[...,None])
        if si==2: m=SW<q[2]*1.25; col=np.where(m[...,None],kk(ROX*.85+ESP*.15),col)
        if si==3: col=kk(ROX*.85+ESP*.15)+0.
        if si==4: m=SW<q[4]*2.4; col=np.where(m[...,None],kk(bc),kk(ROX*.85+ESP*.15)); cr_=(SW<(q[4]-.45)/.40)&(q[4]>.45)&(q[4]<.93); col=np.where(cr_[...,None],kk(PROD),col)
        if si>=5: col=kk(bc)+0.
        if si==5: g_=.40*np.sin(math.pi*np.clip(q[5]*1.9,0,1)); col=col*(1-g_)+am*g_
        if si==6: g_=(1-sm(VV,.40,.62))*.85*np.clip(q[6]*5,0,1)*(SW>(q[6]-.55)/.40); col=col*(1-g_[...,None])+ESC*g_[...,None]
        P=casca(LQ,IN1,fr,col)
        if si==1 and q[1]>0: lava(P,q[1])
        if si==1 and t>W('quente',1)-.1: P_['borr'].scale=(.001,)*3; pr('quente',(1.35,-1.0,3.9),.9,at=W('quente',1)-.1); pr('xis',(1.32,-1.4,3.85),.9,at=W('quente',1)+.35)
        if si==2: pr('frm',(1.25,-.8,3.6),.90,(0,0,.3*math.sin(t*2)))
        if si==3: relog(); y0=-54+30*math.sin((t-a)*1.0)
        if si==4 and 0<q[4]<.45: lava(P,q[4])
        if si==4 and .45<q[4]<.90: y0=tl('pincel',P,(q[4]-.45)/.45,.90,(.55,.75,-.35),.02)
        if si==5: pr('bone',(1.22,-1.0,3.75),.85,(.1,0,.35*math.sin(t*1.8)),at=W('bon',5)-.1)
        if si==6: pr('ok',(1.32,-1.1,3.6),.9,at=W('volta',6)-.05)
    elif CH_:
        B=K=='botox'; iw,ip,ir,id_,ih=(2,3,4,5,6) if B else (3,4,5,6,6)
        qs=q[id_] if B else min(1,q[6]*2.6); qh=q[ih] if B else max(0,(q[6]-.38)/.62); dl=q[3] if not B else 0
        fr=np.full(VV.shape,1.); fr=np.where(q[iw]>.0,fr*(1-.35*q[iw]),fr); fr=np.where(SW<qs,.28,fr) if qs>0 else fr; fr=np.where(SW<qh,0,fr) if qh>0 else fr
        col=cbase(ESC)+0.
        if qh>0: col=np.where((SW<qh)[...,None],cbase(srgb('#33241C')),col)
        if si==iw and q[iw]>0:
            w=q[iw]; on=(SW<w/.4) if w<.4 else ~(SW<(w-.4)/.3) if w<.7 else np.zeros_like(FUL); col=np.where((on&FL2)[...,None],ESP*(1-.10*np.abs(N2[...,None])),col)
        if si>=ip: 
            on=(SW<q[ip])&(VV<.97); lim=1-(max(0,(q[ir]-.55)/.45) if not B else min(1,q[id_]*3)); on=on&(SW>1-lim) if lim<1 else on; col=np.where((on&FL2)[...,None],PROD*(1-.10*np.abs(N2[...,None])),col); fr=np.where(on,.25,fr)
        P=casca(LQ,FL2,fr,col)
        if si==1:
            pr('frb' if B else 'frs',(1.20,-.8,3.75),.95,(0,0,.3*math.sin(t*2)))
            if B: pr('ok',(1.32,-1.1,2.75),.75,at=a+1.3)
            else: pr('xis',(1.25,-1.25,3.7),.9,at=W('proibido',1)-.1)
        if si==2 and not B: st_=smooth(t,W('fio',2)-.2,W('chiclete',2)+.3); e=pr('mec',(1.22,-.9,3.9),.95,(0,0,.25*math.sin(t*2))); e.scale=(e.scale[0]*(1-.35*st_),e.scale[1],e.scale[2]*(1+.45*st_)); (pr('xis',(1.25,-1.3,2.85),.6,at=W('não',2)) if t>W('não',2)-.05 else 0)
        if si==iw and 0<q[iw]<.75: lava(P,q[iw])
        if si==iw and not B and .72<q[iw]<1: y0=tl('sec',P,(q[iw]-.72)/.28,.80,(.35,1,.15),.42,f=1.5)
        if si==ip and 0<q[ip]<1: y0=tl('pincel',P,q[ip],.95,(.55,.75,-.35),.02); pr('cumb',(-1.35,-.9,2.60),.62,(.25,0,0))
        if si==ir: relog(); y0=-54+30*math.sin((t-a)*1.0)
        if si==id_ and 0<qs<1: y0=tl('sec',P,qs,.85,(.35,1,.15),.42,f=2.)
        if si==ih and 0<qh<1: y0=tl('pra',P,qh,.90,(.9,.45,.05),-.06,.55,-.75,3.4)
    else:
        n_=len(TPH); u=TPH/185.; ln=np.zeros(n_); tc=np.repeat(ESC[None],n_,0); gd=1.; tou=False; col=cbase(ESC)+0.; Lm=LQ.copy(); fr=np.full(VV.shape,.10)
        off=si>last-0 or (si==6 and q[6]>.60) or si==last
        if si>=2 and q[2]>.12 and not off:
            tou=True; ln=np.clip((q[2]-.30)/.70*1.12-u,0,.1)*10; Lm=np.where(TOUC,22,Lm); col=np.where(TOUC[...,None],TCOR*(1+.04*NOI[...,None]),col); fr=np.where(TOUC,0,fr)
            if si>=4: m=u<q[4]*1.6; cl=np.clip((q[4]-.45)/.55,0,1); base=PASTA*(1-.3*cl)+AMA*.3*cl; tc=np.where(m[:,None],base,tc); gd=1.35
            if si>=5: m=u<q[5]*1.3; tc=np.where(m[:,None],AMA*.55+PLAT*.45,tc); gd=1.1
            if si>=6: m=u<q[6]*3.4; f2=np.clip((q[6]-.38)/.18,0,1); tc=np.where(m[:,None],ROX*(1-f2)+PLAT*f2,tc)
        if off: col=np.where((HL&IN1)[...,None],PLAT*(1+.05*NOI[...,None]),col); fr=np.full(VV.shape,.30)
        LISA[0]=TOUC if tou and not PAPEL else None; P=casca(Lm,IN1,fr,col); vis(TF,tou and PAPEL); PAPEL or vis(TFH,tou)
        if tou: tufos(ln,tc,gd) if PAPEL else mechas(ln,tc,gd)
        if si==1: pr('mec',(1.22,-.9,3.9),.95,(0,0,.25*math.sin(t*2))); pr('rel',(1.25,-.9,2.80),.55); PONT[0].rotation_euler=(0,(t-a)*3.2,0); (pr('xis',(1.22,-1.3,3.85),.9,at=W('não',1)) if t>W('não',1)-.05 else 0)
        if si==2 and .30<q[2]<1: 
            k=int(np.argmin(np.abs(u-(q[2]-.30)/.70*1.05)+2*(TB_[:,0]<.1)+.4*np.abs(TB_[:,2]-.75))); e=P_['pincel']; tip=TB_[k]+TN[k]*(.22+.12*abs(math.sin(t*9))); vis(AGU,True); AGU.parent=MAN; z_=Vector(TN[k]*.7+A((.6,-.1,.35))).normalized(); AGU.matrix_basis=Matrix.Translation(Vector(tip))@z_.to_track_quat('Z','Y').to_matrix().to_4x4(); y0=-50-45*smooth(q[2],.5,1)
        else: vis(AGU,False)
        if si==3: pr('cumb',(1.15,-1.0,3.15),1.05,(.45,0,0)); e=pr('pincel',(1.15+.16*math.cos(t*5),-1.35,3.25+.05*math.sin(t*5)),.95,(.25,.35+.12*math.cos(t*5),0)); pr('frr',(1.25,-.6,4.35),.55,at=W('ox',3)-.1)
        if si==4 and 0<q[4]<.64:
            k=int(np.argmin(np.abs(u-q[4]*1.6)+2*(TB_[:,0]<.1)+.35*np.abs(TB_[:,2]-(.75+.35*math.sin(t*4))))); e=P_['pincel']; vis(e,True); e.parent=MAN; z_=Vector(TN[k]*.6+A((.7,-.2,.25))).normalized(); e.matrix_basis=Matrix.Translation(Vector(TB_[k]+TN[k]*.16))@z_.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(.9,4); y0=-50-60*smooth(q[4]*1.6,.45,1)
        if si==4: pr('rel',(1.28,-1.,2.55),.55,at=W('olha',4)-.1); PONT[0].rotation_euler=(0,(t-a)*3.2,0)
        if si==5 and q[5]>0: lava(P,q[5])
        if si==6: pr('frm',(1.25,-.8,3.6),.85,(0,0,.3*math.sin(t*2)))
    if si==last: y0=-54+75*math.sin((t-a)*1.5)
    MAN.rotation_euler=(0,0,math.radians(YSM(t,y0))); MAN.location=(0,0,3.20+.03*math.sin(t*1.4)); MAN.scale=(1.32*max(.001,pop(t,CUT[1],.4)),)*3
if K=='nevoucasa': reg('frm',_fr('roxo','MATIZ'))
if K=='reflexo':
    reg('frr',_fr('azul','OX 20')); reg('frm',_fr('roxo','MATIZ')); AGU=empty('ag'); tube('a1',[(0,0,0),(0,0,.42)],.014,M['metal'],AGU); tube('a2',[(0,0,0),(.05,0,-.03),(.07,0,.03)],.014,M['metal'],AGU); tube('a3',[(0,0,.42),(0,0,.95)],.05,M['verm'],AGU); vis(AGU,False)
