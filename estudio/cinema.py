# Estilo CINEMA: personagem liso, cabelo fio a fio (executado por scene_base.py)
def noise_(m,scale,strength,dist=.01,kind='n'):
    nt=m.node_tree; b=nt.nodes[m['b']]; tc=nt.nodes.new('ShaderNodeTexCoord'); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength; bp.inputs['Distance'].default_value=dist
    t=nt.nodes.new('ShaderNodeTexNoise' if kind=='n' else 'ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value=scale
    nt.links.new(tc.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
def pele_(m):
    pr(m,Roughness=.42,Subsurface_Weight=.22,Subsurface_Scale=.10,Specular_IOR_Level=.45); m.node_tree.nodes[m['b']].inputs['Subsurface Radius'].default_value=(1,.35,.2)
rng=np.random.default_rng(4); HM=bpy.data.objects['headm']
v=np.empty(len(HM.data.vertices)*3,np.float32); HM.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); x,y,z=v.T; ax=np.abs(x)
def lineof(x,y):
    ax=np.abs(x); l=np.where(ax<.58,.655-.03*(ax/.6)**2,.20); return np.where(y>-.36,-.06-.34*np.clip((y+.2)/.7,0,1),np.where(ax<.58,l,.06))
base_=srgb('#C08552'); cor_=np.repeat(base_[None],len(v),0)
def mix_(w,h):
    global cor_; w=np.clip(w,0,1)[:,None]; cor_=cor_*(1-w)+srgb(h)[None]*w
mix_(.35*np.exp(-(((ax-.42)/.22)**2+((z+.12)/.2)**2))*(y<0),'#B0603F'); mix_(.32*np.exp(-((ax/.16)**2+((z+.06)/.14)**2))*(y<-.7),'#AE6040'); mix_(.45*np.exp(-((ax-.8)/.12)**2)*(z<.35),'#A85C3E')
mix_(.22*np.exp(-(((ax-.30)/.24)**2+((z-.10)/.2)**2))*(y<-.3),'#7E4A2C')
ear_=(ax>.72)&(np.abs(y-.08)<.27)&(z<.32); mix_(.75*sstep(z-lineof(x,y),0,.30)*(~ear_),'#D9D2CB')
a=HM.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([cor_,np.ones((len(v),1))],1).astype(np.float32).ravel())
pele_(M['skin']); setcol(M['skin'],base_); M['skinh']=mat('skinh','#C08552',.42,attr='Col'); pele_(M['skinh']); noise_(M['skinh'],30,.06,.012); HM.data.materials[0]=M['skinh']
p,nn=on_head(420000); x,y,z=p.T; h=z-lineof(x,y); ear_=(np.abs(x)>.72)&(np.abs(y-.08)<.27)&(z<.32); k=(h>0)&~ear_
p,nn,h,x,y,z=p[k],nn[k],h[k],x[k],y[k],z[k]; fd=np.clip((z-.14)/.58,0,1); fd=np.clip(np.maximum(fd,np.clip(h/.25,0,1)*(y<-.36)*(np.abs(x)<.60)*.9),0,1); k=rng.random(len(p))<.05+.10*np.clip(h/.15,0,1)+fd*1.5; p,nn,h,fd=[q[k][:80000] for q in(p,nn,h,fd)]; n=len(p)
Lh=(.012+.23*fd**1.6)*np.clip(.45+h/.10,0,1)*rng.uniform(.78,1.12,n)
cl=np.sin(p[:,0]*17+3*np.sin(p[:,1]*7))[:,None]*A((.16,.05,0))+np.sin(p[:,1]*15+2*np.sin(p[:,0]*11))[:,None]*A((0,.12,.06))
dr=nn*.95+A((0,.55,.42))+cl*.9+rng.normal(0,.10,(n,3)); dr/=np.linalg.norm(dr,axis=1,keepdims=True)
CAB=hairs('hcab',np.stack([p-nn*.012+dr*(Lh*s)[:,None]+A((0,.55,-.10))*(Lh*s*s*.55)[:,None] for s in np.linspace(0,1,5)],1),.0062,M['hair'],HEAD); CAB.name='hcap'; NEW=[CAB]
setcol(M['hair'],srgb('#EEF1F6'),.03); pr(M['hair'],Roughness=.38)
p,nn=on_head(90000); x,y,z=p.T; ax=np.abs(x); k=(ax<.27)&(z<-.76)&(z>-.96)&(y<-.3)&(rng.random(len(z))<.55*np.clip(1.15-ax/.27,0,1)+.12); p,nn=p[k],nn[k]; n=len(p); d=nn*.45+A((0,-.1,-.8))+rng.normal(0,.2,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True)
hairs('cav',np.stack([p+d*.055*s for s in(0,.5,1)],1),.0045,M['beard'],HEAD)
def sobr(fr_,gr_,m,par,z0=.42,n=1500):
    out=[]
    for sg in(-1,1):
        u=rng.random(n); w=rng.normal(0,.8,n).clip(-1.5,1.5); x=.12+.43*u; z=z0+.07*np.sin(u*2.5)-.05*u+w*.030*(1-.72*u); y=fr_(x,z); p0=np.stack([x,y,z],-1); q=grad(gr_,p0); d=np.stack([np.ones(n),0*u,.55-1.25*u],-1)+q*.22; d/=np.linalg.norm(d,axis=-1,keepdims=True)
        P=np.stack([p0+d*.085*s+q*(.010*math.sin(s*3)) for s in(0,.5,1)],1); P[...,0]*=sg; o=hairs('sob',P,.0055,m,par); o['sg']=sg; out.append(o)
    return out
BROWS=sobr(front,head,M['brow'],HEAD)
for (e,up,lo),sx in zip(EYES,(-1,1)):
    for o in(e,up,lo): o.scale=(.86,)*3; o.location=(sx*.30,-.625,.10)
    e.children[1].scale=(1.1,)*3
pr(M['white'],Roughness=.28,Coat_Weight=0); setcol(M['lip'],srgb('#A8604F')); pr(M['lip'],Roughness=.32,Subsurface_Weight=.2,Subsurface_Scale=.08)
for o in(mCav,mTeeU,mTon,mLU,mLL): o.location.y=0
for k in('tee','polo'): pr(M[k],Roughness=.9,Sheen_Weight=.10); noise_(M[k],95,.55,.012,'v')
setcol(M['tee'],srgb('#1B1C20')); setcol(M['polo'],srgb('#222429')); pr(M['logo'],Roughness=.6)
_sph=sphere
def sphere(name,r,m,parent=None,loc=(0,0,0),seg=32,ring=16,scale=(1,1,1)): return _sph(name,r,m,parent,loc,max(seg,32),max(ring,16),scale)
class Fios:
    """fios que seguem uma casca em grade (P = pontas, col = cor, th = altura)"""
    def __init__(s,HP,HN,comb,n,m,parent,cic=True,k=5,rad=.0062,seed=6):
        r=np.random.default_rng(seed); nj,ni=HP.shape[:2]; s.sh=(nj,ni); mx=ni if cic else ni-1
        ar=np.linalg.norm(np.cross(np.roll(HP,-1,1)-HP,np.roll(HP,-1,0)-HP),axis=-1); ar[-1]=0
        if not cic: ar[:,-1]=0
        q=r.choice(nj*ni,n,p=(ar/ar.sum()).ravel()); s.j0=q//ni; s.i0=q%ni; s.j1=np.minimum(s.j0+1,nj-1); s.i1=(s.i0+1)%ni; a,b=r.random(n),r.random(n); s.w=[((1-a)*(1-b)),((1-a)*b),(a*(1-b)),(a*b)]; s.nj=np.where(a>.5,s.j1,s.j0); s.ni=np.where(b>.5,s.i1,s.i0)
        s.R=s.it(HP); s.N=s.it(HN); s.N/=np.linalg.norm(s.N,axis=1,keepdims=True); c=s.it(comb); c=c-s.N*(c*s.N).sum(1,keepdims=True); s.c=c; s.f=r.uniform(.80,1.12,n); s.J=r.normal(0,1,(n,3)); s.J-=s.N*(s.J*s.N).sum(1,keepdims=True); s.S=np.linspace(0,1,k); s.k=k; s.n=n; s.rad=rad*np.linspace(1,.4,k); s.tom=r.uniform(.72,1.30,n); s.u=r.random(n)
        s.o=hairs('fios',np.repeat(s.R[:,None],k,1),rad,m,parent); s.o.data.attributes.new('Col','FLOAT_COLOR','CURVE')
    def it(s,X):
        w=s.w; e=(lambda q:q[:,None]) if X.ndim==3 else (lambda q:q); return X[s.j0,s.i0]*e(w[0])+X[s.j0,s.i1]*e(w[1])+X[s.j1,s.i0]*e(w[2])+X[s.j1,s.i1]*e(w[3])
    def poe(s,P,th,col,mask,liso=.0,var=1.):
        mm=(th[s.nj,s.ni]-.004)/.0105; on=(s.it(mask.astype(float))>.55)&(mm>.8)&(s.u<.10*np.clip(mm/1.5,0,1)+.90*np.clip(mm/11,0,1)**1.3); T=s.it(np.where((th>-.01)[...,None],P,P)); L=np.clip(s.it(th),.0,.6)[:,None]; d=(T-s.R)*s.f[:,None]+s.c*L*.75+s.J*L*(.17*(1-liso)); q=s.S[None,:,None]
        X=s.R[:,None]+d[:,None]*q+(s.N*L*.30)[:,None]*(4*q*(1-q)); X[~on]=s.R[~on][:,None]; o=s.o.data
        o.attributes['position'].data.foreach_set('vector',X.astype(np.float32).ravel()); o.attributes['radius'].data.foreach_set('value',np.where(on[:,None],s.rad[None]*(.50+.50*np.clip(mm/9,0,1))[:,None],0).astype(np.float32).ravel())
        c=col[s.nj,s.ni] if col.ndim==3 else np.repeat(col[None],s.n,0); c=c*(1+(s.tom[:,None]-1)*var); o.attributes['Col'].data.foreach_set('color',np.concatenate([np.clip(c,0,1),np.ones((s.n,1))],1).astype(np.float32).ravel()); o.update_tag()
def lisa_tudo():
    for o in list(COL.objects):
        if o.type=='MESH' and len(o.data.polygons) and not o.name.startswith(('lg','l1','l2','lp','lb')):
            o.data.shade_smooth()
            if o.data.materials and o.data.materials[0] not in(M['skin'],M['skinh'],M['white']): o.data.set_sharp_from_angle(angle=math.radians(38))
