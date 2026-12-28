import os,sys,conf
src=open('anim.py').read(); exec(src[:src.index("if __name__=='__main__'")])
CF=dict( # boca aberta, largura, sorriso, sobrancelha(esq,dir), palpebra, inclina, yaw, cor cabelo mm base
 zero=(.55,.4,1.1,(.05,.05),0,.05,-.10),social=(.0,.3,1.2,(.02,.02),6,.06,.14),degrade=(.95,-.1,.5,(.10,.10),-6,-.05,-.16),
 lowfade=(.0,.1,.55,(-.03,-.03),14,.09,-.24),disfarcado=(.12,.4,1.0,(.12,-.02),5,-.10,.18),raspado=(.7,.3,1.1,(.08,.08),-2,-.08,.16),militar=(0,.2,.5,(-.03,-.03),12,.03,-.12),mullet=(.9,.4,1.2,(.10,.02),2,.12,-.42),navalhado=(.1,.3,1.0,(.10,-.02),6,-.08,.22),tclassico=(.1,.4,1.2,(.03,.03),5,.05,-.16),tdegrade=(.85,.2,1.0,(.10,.10),-4,-.07,.18),botox=(.6,.4,1.2,(.08,.08),0,.08,-.22),selagem=(0,.4,1.1,(-.02,-.02),8,-.06,.18),reflexo=(.95,.3,1.2,(.11,.11),-6,.06,-.14),**({K:conf.A.ROSTO} if conf.A else {}))[K]
HC_,SK_=(srgb('#C3CBD8'),srgb('#B87E50')) if PAPEL else (srgb('#EEF1F6'),srgb('#C08552'))
for e in list(P_.values())+[MAN,MAQ,TES]: vis(e,False)
if K!='zero':
    for o in NEW:
        if o.name.startswith('hcap'): o.hide_render=True
    HAIR.parent=HEAD; HAIR.scale=(1.045,1.0,1.02); HAIR.location=(0,-.015,.0)
    Lm=L0.copy(); lev=0.
    for ph,fn,tl,*_ in STP:
        if fn is not None: Lm=np.minimum(Lm,fn(VV,ax))
    if conf.A and getattr(conf.A,'SITE',0):
        for fn in(passos.U(13,.80),passos.FADE(.10,.60,0,11),passos.TOP(20)): Lm=np.minimum(Lm,fn(VV,ax))
    if K=='barba': Lm=np.minimum(L0,np.minimum(passos.U(10,.80)(VV,ax),passos.FADE(.13,.45,1.5,10)(VV,ax)))
    if K=='tcamadas': kb=sm(PHI,62,100)*sm(-hz,-.55,.25)*FULL; lev=(A((0,-.02,-1.))+HN*.10)*(kb*.24)[...,None]+(A((.35,-.30,.75))*(1+.35*np.sin(az*17))[None,:,None])*(sm(VV,.62,.95)*np.clip((.25-HP[...,1])/.8,0,1)*.36)[...,None]; Lm=np.where(kb>.3,np.maximum(Lm,20),Lm)
    if K=='topete': lev=topete(1.)
    if K=='tclassico': lev=(A((.35,-.22,.75))*(1+.2*np.sin(az*17))[None,:,None])*(sm(VV,.62,.95)*np.clip((.2-HP[...,1])/.8,0,1)*.25)[...,None]
    if K=='mullet': kb=sm(PHI,105,130)*sm(-hz,-.45,.30)*IN0; lev=(A((0,-.03,-.62))+HN*.12)*kb[...,None]; Lm=np.where(PHI>112,np.maximum(Lm,24),Lm)
    if K=='moicano':
        cr=np.clip(1-ax/passos.MOI,0,1); Lm=np.where(ax<passos.MOI,20+26*cr,Lm); lev=(HN*.35+A((0,-.05,.9)))*((ax<passos.MOI+.02)*(.34*cr**.8)*IN1*np.clip((hz+.1)/.5,0,1))[...,None]
    HAIR.hide_render=False
    if not PAPEL: FIO.o.hide_render=False
    if QM and CH_ and not PAPEL:
        HAIR.location=(0,.05,.10); fr_=sm(-hy,.10,.45); m_=FL2&~((hy<-.30)&(hz<.50)); casca(LQ*(1-.45*fr_)*.80,m_,0.,np.repeat(np.repeat(HC_[None,None],NE,0),NA,1),.62); X_=FIO.o.data.attributes['Col'].data; n_c=np.ones((FIO.n,4)); n_c[:,:3]=np.clip(HC_[None]*(.90+.14*FIO.u[:,None]),0,1); X_.foreach_set('color',n_c.astype(np.float32).ravel())
    elif QM and CH_: casca(LQ,FL2,0. if K=='botox' else .10,cbase(HC_),.45)
    elif K=='nevoucasa': casca(LQ,IN1,0.,cbase(HC_)); HAIR.hide_render=False
    elif QM: casca(LQ,IN1,.45,np.where((HL&IN1)[...,None],srgb('#F6E7B8'),cbase(srgb('#5A4634')))); HAIR.hide_render=False
    else: sethair(Lm,FULL if K=='tcamadas' else IN1,lev)
op,wi,smile,bw,pal,rol,yw=CF; mouth(op,wi,smile)
HEAD.rotation_mode='XYZ'; HEAD.rotation_euler=(-.02,rol,yw); HEAD.location=(0,0,-.14)
for ey,up,lo in EYES: ey.rotation_euler=(0,0,-yw*.9); up.rotation_euler=(math.radians(-37+pal),0,0); lo.rotation_euler=(math.radians(33),0,0)
for bo,b_ in zip(sorted(BROWS,key=lambda o:o.data.splines[0].points[0].co[0] if PAPEL else o['sg']),bw): bo.location=(0,-.004,.02+b_)
ARM_L.pose((-1.25,-1.0,-1.45),(-.25,-.3,1),'open',.25); ARM_R.pose((1.22,-1.0,-1.35),(.12,-.1,1),'point' if K in('tdegrade',) else 'open',-.2)
def poe(n,loc,sc,rot): e=P_[n]; vis(e,True); e.parent=None; e.location=loc; e.scale=(sc,)*3; e.rotation_euler=rot
TA.rotation_euler=(0,.25,0); TB.rotation_euler=(0,-.25,0)
dict(zero=lambda:(poe('maq',(-1.42,-1.0,.05),.95,(0,-.25,.4)),poe('tes',(1.42,-1.0,.35),.75,(0,.35,.2))),
 social=lambda:poe('tes',(1.42,-1.0,.30),.85,(0,.3,.2)), degrade=lambda:poe('maq',(-1.40,-1.0,.10),1.05,(0,-.2,.4)),
 lowfade=lambda:poe('maq',(1.40,-1.0,.20),1.05,(0,.25,-.3)), disfarcado=lambda:(poe('pente',(-1.32,-1.0,.10),.80,(0,-.35,.2)),poe('tes',(1.42,-1.0,.40),.70,(0,.35,.2))),
 botox=lambda:(poe('frb',(-1.36,-1.,.15),.80,(0,-.15,.2)),poe('pra',(1.38,-1.,-.25),.75,(0,.25,.3))),selagem=lambda:(poe('frs',(1.40,-1.,.15),.80,(0,.15,-.2)),poe('sec',(-1.42,-1.,-.10),.70,(0,-.3,.6))),reflexo=lambda:(poe('pincel',(1.36,-1.,-.05),.80,(0,.3,.2)),poe('cumb',(-1.32,-1.,.05),.80,(.35,-.1,0))),
 tclassico=lambda:(poe('tes',(1.42,-1.,.30),.90,(0,.3,.2)),poe('pente',(-1.32,-1.,.1),.8,(0,-.35,.2))),tdegrade=lambda:poe('tes',(-1.40,-1.,.25),.95,(0,-.3,.2)),tcamadas=lambda:poe('tes',(1.42,-1.,.35),.95,(0,.25,.2)),
 raspado=lambda:poe('maq',(-1.40,-1.0,.10),1.05,(0,-.2,.4)),militar=lambda:(poe('maq',(1.40,-1.0,.2),1.,(0,.25,-.3)),poe('pente',(-1.32,-1.,.1),.8,(0,-.35,.2))),mullet=lambda:poe('tes',(1.42,-1.,.30),.85,(0,.3,.2)),navalhado=lambda:poe('navalha',(-1.35,-1.,.15),.95,(0,-.3,.2)),barba=lambda:(poe('navalha',(1.35,-1.,.25),.85,(0,.3,.2)),poe('pente',(-1.32,-1.,.1),.8,(0,-.35,.2))),
 moicano=lambda:poe('pomada',(-1.36,-1.0,.0),.95,(.15,-.1,.3)),**({K:lambda:[poe(*z) for z in conf.A.OBJETOS]} if conf.A else {}))[K]()
cz,h=.30,6.5; D=h/2/math.tan(cd.angle/2); CAM.location=(0,-D,cz+.1); CAM.rotation_euler=(Vector((0,0,cz))-CAM.location).to_track_quat('-Z','Y').to_euler()
R.resolution_x,R.resolution_y=1080,1920; C.samples=int(os.environ.get('CS','24'))
os.makedirs(f'trab/{K}',exist_ok=True); R.filepath=os.path.abspath(f'trab/{K}/capa3d.png'); bpy.ops.render.render(write_still=True); print('OK',K)
