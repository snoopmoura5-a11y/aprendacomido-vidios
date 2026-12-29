import bpy,math,random,sys,os
import numpy as np
from mathutils import noise,Vector
R=random.Random(4)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=48; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.transmission_bounces=4; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.fps=30; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','4')); s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.008,.005,1); return s
class M:
    """atalho para materiais"""
    def __init__(s,n,rough=.5,sss=0,sssc=None,spec=.5,coat=0):
        s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; i=s.b.inputs; i['Roughness'].default_value=rough; i['Specular IOR Level'].default_value=spec; i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=.12
        if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=sssc or (1,.4,.15); i['Subsurface Scale'].default_value=.06
        s.co=s.t.nodes.new('ShaderNodeTexCoord')
    def n(s,k,**a):
        x=s.t.nodes.new(k)
        for q,v in a.items():
            if q in x.inputs: x.inputs[q].default_value=v
            else: setattr(x,q,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def ruido(s,esc,det=6,rug=.6,vec=None,dist=0):
        x=s.n('ShaderNodeTexNoise',Scale=esc,Detail=det,Roughness=rug,Distortion=dist); s.l(vec or s.co.outputs['Object'],x.inputs['Vector']); return x.outputs[0]
    def rampa(s,f,pts):
        x=s.n('ShaderNodeValToRGB'); e=x.color_ramp.elements
        while len(e)<len(pts): e.new(.5)
        for q,(p,c) in zip(e,pts): q.position=p; q.color=(*c,1)
        s.l(f,x.inputs[0]); return x.outputs[0]
    def bump(s,f,forca,dist=.02,prev=None):
        x=s.n('ShaderNodeBump',Strength=forca,Distance=dist); s.l(f,x.inputs['Height']); 
        if prev: s.l(prev,x.inputs['Normal'])
        return x.outputs[0]
    def cor(s,c): s.l(c,s.b.inputs['Base Color'])
    def nor(s,c): s.l(c,s.b.inputs['Normal'])
def malha(n,v,f,m,liso=True,sub=0):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    if liso: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    return o
def revol(n,perfil,m,seg=128,fn=None,sub=0):
    """perfil [(r,z)] de baixo para cima; fn(ang,r,z)->(r,z)"""
    v=[];f=[];P=len(perfil)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in perfil:
            if fn: r,z=fn(a,r,z)
            v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(P-1): f.append((i*P+k,j*P+k,j*P+k+1,i*P+k+1))
    f.append([i*P for i in range(seg)][::-1]); f.append([i*P+P-1 for i in range(seg)])
    return malha(n,v,f,m,True,sub)
nz=lambda x,y,z,s=1:noise.noise(Vector((x*s,y*s,z*s)))
def curva(p,n):
    """suaviza perfil com Catmull-Rom"""
    p=[p[0]]+p+[p[-1]];o=[]
    for i in range(1,len(p)-2):
        for k in range(n):
            t=k/n; o.append(tuple(.5*((2*p[i][d])+(-p[i-1][d]+p[i+1][d])*t+(2*p[i-1][d]-5*p[i][d]+4*p[i+1][d]-p[i+2][d])*t*t+(-p[i-1][d]+3*p[i][d]-3*p[i+1][d]+p[i+2][d])*t**3) for d in (0,1)))
    return o+[p[-2]]
# ---------- materiais
def mats():
    D={}
    m=M('pao',.46,.12,(.9,.45,.15),.42,.10); g=m.n('ShaderNodeSeparateXYZ'); m.l(m.co.outputs['Object'],g.inputs[0]); r=m.ruido(3.2,5); 
    mr=m.n('ShaderNodeMapRange'); mr.inputs[1].default_value=-.02; mr.inputs[2].default_value=.62; m.l(g.outputs[2],mr.inputs[0]); a=m.n('ShaderNodeMath',operation='ADD'); m.l(mr.outputs[0],a.inputs[0]); q=m.n('ShaderNodeMath',operation='MULTIPLY_ADD'); m.l(r,q.inputs[0]); q.inputs[1].default_value=.5; q.inputs[2].default_value=-.25; m.l(q.outputs[0],a.inputs[1])
    m.cor(m.rampa(a.outputs[0],[(0,(.62,.36,.13)),(.16,(.58,.27,.07)),(.42,(.44,.155,.03)),(.75,(.30,.082,.014)),(1,(.20,.047,.008))])); b=m.bump(m.ruido(42,6,.7),.28,.012); m.nor(m.bump(m.ruido(6,4),.32,.05,b)); m.l(m.rampa(m.ruido(8,5),[(.3,(.36,)*3),(.7,(.60,)*3)]),m.b.inputs['Roughness']); D['pao']=m.m
    m=M('miolo',.85,.35,(1,.6,.3),.2); m.cor(m.rampa(m.ruido(14,6),[(.3,(.72,.47,.20)),(.7,(.86,.66,.36))])); m.nor(m.bump(m.ruido(40,8,.75),.8,.03)); D['miolo']=m.m
    m=M('gergelim',.42,.25,(1,.7,.4),.5); m.b.inputs['Base Color'].default_value=(.86,.68,.40,1); D['gergelim']=m.m
    m=M('carne',.42,.05,(1,.2,.1),.55,.16); r=m.ruido(9,9,.72); v=m.n('ShaderNodeTexVoronoi',Scale=17,feature='SMOOTH_F1'); m.l(m.co.outputs['Object'],v.inputs['Vector']); mx=m.n('ShaderNodeMix'); mx.data_type='FLOAT'; mx.inputs[0].default_value=.5; m.l(r,mx.inputs[2]); m.l(v.outputs[0],mx.inputs[3]); f=mx.outputs[0]
    m.cor(m.rampa(f,[(.18,(.018,.007,.004)),(.42,(.085,.026,.011)),(.60,(.17,.058,.023)),(.85,(.30,.12,.05))])); b=m.bump(f,.9,.07); m.nor(m.bump(m.ruido(60,5,.7),.45,.015,b)); rr=m.rampa(m.ruido(12,3),[(.35,(.22,)*3),(.7,(.62,)*3)]); m.l(rr,m.b.inputs['Roughness']); D['carne']=m.m
    m=M('queijo',.26,.45,(1,.45,.06),.5,.25); m.cor(m.rampa(m.ruido(4,3),[(.3,(.86,.33,.018)),(.7,(.93,.43,.035))])); m.nor(m.bump(m.ruido(7,2),.07,.04)); D['queijo']=m.m
    m=M('bacon',.32,.25,(1,.3,.15),.6,.4); w=m.n('ShaderNodeTexNoise',Scale=1.0,Detail=4); mp=m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.1,15,1); m.l(m.co.outputs['Generated'],mp.inputs[0]); mp2=m.n('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1.2,6.2,1); m.l(m.co.outputs['UV'],mp2.inputs[0]); m.l(mp2.outputs[0],w.inputs['Vector'])
    m.cor(m.rampa(w.outputs[0],[(.32,(.13,.018,.008)),(.46,(.36,.05,.02)),(.55,(.62,.22,.10)),(.64,(.80,.52,.30)),(.72,(.33,.05,.02))])); m.nor(m.bump(w.outputs[0],.45,.04,m.bump(m.ruido(30,4),.3,.02))); D['bacon']=m.m
    # tomate: usa UV polar (u=raio, v=angulo)
    m=M('tomate',.16,.5,(1,.18,.08),.6,.5); uv=m.n('ShaderNodeSeparateXYZ'); m.l(m.co.outputs['UV'],uv.inputs[0]); m.vc=m.n('ShaderNodeVertexColor',layer_name='Col'); m.cor(m.vc.outputs[0]); m.nor(m.bump(m.ruido(16,4),.18,.03)); D['tomate']=m.m
    m=M('cebola',.18,.5,(.9,.5,.8),.6,.4); m.vc=m.n('ShaderNodeVertexColor',layer_name='Col'); m.cor(m.vc.outputs[0]); m.b.inputs['Transmission Weight'].default_value=.12; D['cebola']=m.m
    m=M('alface',.34,.0,None,.5,.2); m.vc=m.n('ShaderNodeVertexColor',layer_name='Col'); r=m.ruido(9,5); mx=m.n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; m.l(m.vc.outputs[0],mx.inputs[6]); m.l(m.rampa(r,[(.3,(.45,.6,.4)),(.7,(1,1,1))]),mx.inputs[7]); m.cor(mx.outputs[2]); m.nor(m.bump(m.ruido(22,5),.4,.03))
    tr=m.n('ShaderNodeBsdfTranslucent'); m.l(mx.outputs[2],tr.inputs[0]); ms=m.n('ShaderNodeMixShader'); ms.inputs[0].default_value=.35; m.l(m.b.outputs[0],ms.inputs[1]); m.l(tr.outputs[0],ms.inputs[2]); m.l(ms.outputs[0],m.t.nodes['Material Output'].inputs[0]); D['alface']=m.m
    m=M('molho',.12,.4,(1,.35,.12),.6,.6); m.cor(m.rampa(m.ruido(6,4),[(.3,(.80,.30,.10)),(.7,(.88,.42,.17))])); D['molho']=m.m
    m=M('madeira',.42,0,None,.5,.12); mp=m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,5.5,5.5); m.l(m.co.outputs['Object'],mp.inputs[0]); r=m.ruido(2.3,10,.66,mp.outputs[0],1.4); r2=m.ruido(1.1,4); m.cor(m.rampa(r,[(.28,(.006,.003,.002)),(.46,(.026,.012,.006)),(.60,(.052,.024,.011)),(.80,(.095,.046,.021))])); m.nor(m.bump(r,.55,.03,m.bump(m.ruido(70,4),.18,.006))); m.l(m.rampa(r,[(.3,(.75,)*3),(.7,(.46,)*3)]),m.b.inputs['Roughness']); D['madeira']=m.m
    m=M('gota',.02); m.b.inputs['Transmission Weight'].default_value=1; m.b.inputs['IOR'].default_value=1.33; D['gota']=m.m
    return D
def corv(o,fn):
    me=o.data; a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); 
    for i,v in enumerate(me.vertices): a.data[i].color=(*fn(v.co),1)
def derrete(o,plano):
    o.shape_key_add(name='B'); k=o.shape_key_add(name='plano')
    for i,p in enumerate(plano): k.data[i].co=p
    k.value=0
# ---------- pecas: devolvem objeto com base em z=0 (local)
def pai(n,fs):
    e=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(e)
    for f in fs: f.parent=e
    return e
def pao_base(D):
    fn=lambda a,r,z:(r*(1+.022*nz(math.cos(a)*1.3,math.sin(a)*1.3,2)),z+.012*nz(math.cos(a)*r*3,math.sin(a)*r*3,5))
    p=revol('pb',curva([(0,0),(.7,0),(.92,.015),(1.04,.09),(1.075,.20),(1.05,.30)],6),D['pao'],160,fn); c=revol('pbm',curva([(0,.29),(1.05,.295),(1.02,.325),(.8,.335),(0,.33)],8),D['miolo'],160,fn); return pai('PaoBase',[p,c]),.33
def pao_topo(D):
    fn=lambda a,r,z:(r*(1+.018*nz(math.cos(a)*1.2,math.sin(a)*1.2,9)),z+.03*nz(math.cos(a)*r*1.6,math.sin(a)*r*1.6,3)*min(1,z*3))
    pf=curva([(0,.0),(.9,.0),(1.05,.03),(1.12,.13),(1.10,.27),(.98,.46),(.74,.63),(.42,.725),(.14,.755),(0,.757)],10); p=revol('pt',pf[18:],D['pao'],192,fn); c=revol('ptm',curva([(0,.012),(.8,.008),(1.02,.0),(1.075,.045)],8),D['miolo'],128,fn)
    # gergelim
    v=[];f=[]; pts=[]; t=0
    while len(pts)<210 and t<9000:
        t+=1; r=math.sqrt(R.random())*.99; a=R.random()*6.2832; x,y=r*math.cos(a),r*math.sin(a)
        if any((x-q[0])**2+(y-q[1])**2<.0042 for q in pts) or R.random()<(r/.99)**5*.6: continue
        pts.append((x,y))
    env=[q for q in pf if q[1]>.2]; env=sorted(env)
    zr=lambda r:float(np.interp(r,[e[0] for e in env],[e[1] for e in env]))
    for x,y in pts:
        r=math.hypot(x,y); a=math.atan2(y,x); z=zr(r)+.03*nz(x*1.6,y*1.6,3); dz=(zr(r+.01)-zr(max(r-.01,0)))/.02; nrm=Vector((-dz*math.cos(a),-dz*math.sin(a),1)).normalized(); q=nrm.to_track_quat('Z','Y'); g=R.random()*6.28; b=len(v); L,W,H=.052*R.uniform(.85,1.1),.030,.016
        S,T=10,6
        for i in range(T+1):
            th=math.pi*i/T
            for j in range(S):
                ph=2*math.pi*j/S; lx=L*math.sin(th)*math.cos(ph); ly=W*math.sin(th)*math.sin(ph)*(1-.38*lx/L); lz=H*math.cos(th); w=q@Vector((lx*math.cos(g)-ly*math.sin(g),lx*math.sin(g)+ly*math.cos(g),lz)); v.append((x+w.x+nrm.x*.006,y+w.y+nrm.y*.006,z+w.z+nrm.z*.006))
        for i in range(T):
            for j in range(S): f.append((b+i*S+j,b+i*S+(j+1)%S,b+(i+1)*S+(j+1)%S,b+(i+1)*S+j))
    s=malha('gg',v,f,D['gergelim']); return pai('PaoTopo',[p,c,s]),.75
def carne(D,k=0,h=.35):
    def fn(a,r,z):
        x,y=math.cos(a)*r,math.sin(a)*r; n=nz(x*2.4,y*2.4,z*2+k*7,1)*.07+nz(x*7,y*7,z*7+k*3)*.045; e=min(1,r/.9)**2; return r*(1+.045*nz(math.cos(a)*1.7,math.sin(a)*1.7,k+4))+n*e,z+(nz(x*4,y*4,k*5+1)*.035+nz(x*11,y*11,k)*.018)*(1 if .02<z else .2)
    pf=curva([(0,0),(.55,0),(.98,.01),(1.12,.07),(1.17,h*.5),(1.13,h*.86),(.97,h),(.5,h+.015),(0,h+.015)],11); return pai(f'Carne{k}',[revol(f'c{k}',pf,D['carne'],224,fn)]),h
def queijo(D,k=0):
    N=72; L=1.13; v=[];f=[]
    for i in range(N+1):
        for j in range(N+1):
            u,w=(2*i/N-1),(2*j/N-1); x,y=u*L,w*L; r=math.hypot(x,y); a=math.atan2(y,x); 
            ed=1.13; d=max(0,r-ed); dr=d*(.92+.5*nz(math.cos(a)*2,math.sin(a)*2,k)); z=-dr*.98-.02*nz(x*2,y*2,k)
            if d>0: rr=ed+.085*(1-math.exp(-d*9))+d*.14; x,y=rr*math.cos(a),rr*math.sin(a)
            v.append((x,y,z+.01))
    for i in range(N):
        for j in range(N): b=i*(N+1)+j; f.append((b,b+N+1,b+N+2,b+1))
    o=malha(f'q{k}',v,f,D['queijo']); derrete(o,[((2*i/N-1)*L,(2*j/N-1)*L,.012+.10*((2*i/N-1)**2+(2*j/N-1)**2)*.25) for i in range(N+1) for j in range(N+1)]); s=o.modifiers.new('sol','SOLIDIFY'); s.thickness=.045; s.offset=1; q=o.modifiers.new('b','BEVEL'); q.width=.018; q.segments=3; q.limit_method='ANGLE'; o.rotation_euler[2]=.42+k*.7; return pai(f'Queijo{k}',[o]),.05
def bacon(D):
    os_=[]
    for t,(oy,rz) in enumerate(((-.44,.10),(.02,-.12),(.46,.06))):
        N,W=110,9; v=[];f=[];uv=[]; L=1.32
        for i in range(N+1):
            u=i/N
            for j in range(W+1):
                w=j/W-.5; x=(u-.5)*2*L; y=w*.40*(1+.12*math.sin(u*17+t))+.03*math.sin(u*9+t*2); r=math.hypot(x,y+oy); z=.07+.055*math.sin(u*21+t*2.1+w*1.6)+.025*math.sin(u*38+w*5)-max(0,r-1.05)*.55; v.append((x,y,z)); uv.append((u,w+.5+t*.77))
        for i in range(N):
            for j in range(W): b=i*(W+1)+j; f.append((b,b+W+1,b+W+2,b+1))
        o=malha(f'b{t}',v,f,D['bacon']); l=o.data.uv_layers.new(name='UVMap')
        for q in o.data.loops: l.data[q.index].uv=uv[q.vertex_index]
        s=o.modifiers.new('sol','SOLIDIFY'); s.thickness=.035; o.location=(0,oy,0); o.rotation_euler[2]=rz; os_.append(o)
    return pai('Bacon',os_),.13
def tomate(D):
    os_=[]
    for t,(x,y,ra) in enumerate(((-.50,-.36,.60),(.52,-.34,.58),(.03,.50,.60))):
        S,P=160,26; v=[];f=[];C=[]; h=.11
        def cor(r,a):
            q=r/ra; 
            if q>.93: return (.62,.022,.010)
            k=3*2; s=abs(math.sin(a*2.5+t)); par=s<.17 or q>.80 or q<.24
            if par: return (.74,.075,.035) if q>.24 else (.80,.20,.10)
            g=nz(math.cos(a)*q*9,math.sin(a)*q*9,t); return (.70,.17,.045) if g>.22 else (.50,.030,.012)
        for lado in (1,0):
            for i in range(S):
                a=2*math.pi*i/S
                for j in range(P): 
                    r=ra*(j+.0)/(P-1); c=cor(r,a); dep=-.018 if c[1]<.05 and r<ra*.8 and r>ra*.24 else 0; bz=h if lado else 0; rd=.03*(1 if r<ra*.97 else 0); v.append((r*math.cos(a),r*math.sin(a),(bz+dep-(0 if r<ra*.97 else .015)) if lado else 0)); C.append(c)
        for i in range(S):
            for j in range(P-1): k=(i+1)%S; f.append((i*P+j,i*P+j+1,k*P+j+1,k*P+j)); o_=S*P; f.append((o_+i*P+j,o_+k*P+j,o_+k*P+j+1,o_+i*P+j+1))
            k=(i+1)%S; f.append((i*P+P-1,S*P+i*P+P-1,S*P+k*P+P-1,k*P+P-1))
        o=malha(f't{t}',v,f,D['tomate']); a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
        for i,c in enumerate(C): a.data[i].color=(*c,1)
        o.location=(x,y,.02*t); o.rotation_euler=(.03*(t-1),.035*(1-t),t); os_.append(o)
    return pai('Tomate',os_),.14
def cebola(D):
    os_=[]
    for t,(x,y,ra) in enumerate(((-.42,-.40,.52),(.50,-.42,.50),(.12,.44,.55),(-.40,-.38,.36),(.50,-.40,.33),(.12,.42,.38))):
        h=.085; e=.045; pf=[(ra-e,0.01),(ra-e*.5,0),(ra-.004,.008),(ra,h*.5),(ra-.004,h-.008),(ra-e*.5,h),(ra-e,h-.01),(ra-e-.004,h*.5),(ra-e,.01)]
        S=96;v=[];f=[];P=len(pf)
        for i in range(S):
            a=2*math.pi*i/S; k=1+.05*math.sin(2*a+t)
            for r,z in pf: v.append((r*k*math.cos(a),r*k*math.sin(a)*.96,z+.02*math.sin(3*a+t)))
        for i in range(S):
            j=(i+1)%S
            for q in range(P-1): f.append((i*P+q,j*P+q,j*P+q+1,i*P+q+1))
        o=malha(f'o{t}',v,f,D['cebola'],True,1); corv(o,lambda c,ra=ra:(lambda q:(.36,.035,.17) if q>ra*.985 else (.80,.62,.70))(math.hypot(c.x,c.y/.96))); o.location=(x,y,.02+.025*(t%3)); o.rotation_euler=(.06*math.sin(t*2),.07*math.cos(t*3),t); os_.append(o)
    return pai('Cebola',os_),.11
def alface(D):
    os_=[]
    for k in range(3):
        S,P=260,30; v=[];f=[];C=[]; ra=1.26-.03*k; g=k*2.1
        for i in range(S):
            a=2*math.pi*i/S
            for j in range(P):
                q=j/(P-1); r=ra*q*(1+.07*nz(math.cos(a)*2,math.sin(a)*2,g)); on=max(0,(q-.62)/.38); amp=.115*on**1.5; z=.03*k+amp*(math.sin(a*13+g+5*nz(math.cos(a)*2.3,math.sin(a)*2.3,g+4))*(.75+.6*nz(math.cos(a)*3,math.sin(a)*3,g+9))+.32*math.sin(a*31+g*2+4*nz(math.cos(a)*4,math.sin(a)*4,g)))+.03*nz(q*4*math.cos(a),q*4*math.sin(a),g)-on**2*.13; r-=amp*.3*math.cos(a*13+g); v.append((r*math.cos(a),r*math.sin(a),z)); 
                vei=abs(math.sin(a*8.5+g)); t=on; c0=np.array((.42,.56,.16)); c1=np.array((.12,.34,.028)); c=c0*(1-t)+c1*t; c=c*(1.0+.35*(vei<.12)); C.append(tuple(c))
        for i in range(S):
            j=(i+1)%S
            for q in range(P-1): f.append((i*P+q,j*P+q,j*P+q+1,i*P+q+1))
        o=malha(f'al{k}',v,f,D['alface']); a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
        for i,c in enumerate(C): a.data[i].color=(*c,1)
        o.rotation_euler[2]=k*1.3; os_.append(o)
    return pai('Alface',os_),.12
def molho(D):
    def fn(a,r,z):
        g=.13*nz(math.cos(a)*1.6,math.sin(a)*1.6,3)+.09*math.sin(a*5+1)*(1 if r>.6 else 0); e=max(0,r-.6)/.4; esc=max(0,nz(math.cos(a)*2.7,math.sin(a)*2.7,8)-.02)*1.5; return r*(1+g*e),z-(e**3)*esc*.55
    pf=curva([(0,0),(.7,0),(.98,-.01),(1.05,.02),(1.0,.055),(.7,.07),(0,.075)],8); o=revol('mo',pf,D['molho'],200,fn); derrete(o,[(v.co.x*.8,v.co.y*.8,max(-.01,v.co.z)*1.3) for v in o.data.vertices]); return pai('Molho',[o]),.05
PEC=dict(base=pao_base,carne=carne,queijo=queijo,bacon=bacon,tomate=tomate,cebola=cebola,alface=alface,molho=molho,topo=pao_topo)
def monta(D,lista,z0=0):
    """lista de nomes; devolve [(nome,obj,z)]"""
    o=[];z=z0;c={}
    aj=dict(queijo=-.015,bacon=-.02,tomate=-.01,cebola=-.03,alface=.0,molho=-.01,topo=-.01,carne=-.02)
    for n in lista:
        k=c.get(n,0); c[n]=k+1; e,h=(PEC[n](D,k) if n in('carne','queijo') else PEC[n](D)); zz=z+aj.get(n,0); 
        if n=='alface': zz+=.05
        e.location=(0,0,zz); o.append((n,e,zz)); z=zz+h
    return o,z
def tabua(D):
    os_=[]
    for i in range(11):
        y=-5.99+i*.86; bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(7.5,.84,.22); bpy.ops.object.transform_apply(scale=True); o.location=(R.uniform(-.8,.8),y,-.115+R.uniform(-.006,.006)); b=o.modifiers.new('b','BEVEL'); b.width=.022; b.segments=3; o.data.materials.append(D['madeira']); os_.append(o)
    return os_
def luz(n,loc,alvo,e,cor,tam):
    l=bpy.data.lights.new(n,'AREA'); l.energy=e; l.color=cor; l.size=tam; o=bpy.data.objects.new(n,l); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=(n in('chave','frente')); return o
def luzes():
    luz('chave',(-3.4,-2.6,3.6),(0,0,.9),330,(1,.80,.58),1.5); luz('contraE',(-2.6,3.4,2.4),(0,0,1.0),330,(1,.50,.18),1.2); luz('contraD',(3.2,2.6,2.6),(0,0,1.0),420,(1,.42,.13),1.2); luz('frente',(1.8,-4.6,1.4),(0,0,.9),75,(1,.86,.70),2.6)
def lampioes():
    r=random.Random(11); m=bpy.data.materials.new('lamp'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.42,.12,1); e.inputs[1].default_value=9; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0])
    for i in range(22):
        y=r.uniform(9,17); bpy.ops.mesh.primitive_uv_sphere_add(radius=r.uniform(.05,.12),segments=12,ring_count=8,location=(r.uniform(-.42,.42)*(y+8),y,r.uniform(1.4,5.2))); q=bpy.context.object; q.data.materials.append(m); q.visible_diffuse=q.visible_glossy=False
def camera(loc,alvo,f,res):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.sensor_fit='HORIZONTAL'; s=bpy.context.scene; s.camera=o; s.render.resolution_x,s.render.resolution_y=res; c.dof.use_dof=True; c.dof.focus_distance=(Vector(loc)-Vector((0,-1.0,alvo[2]))).length; c.dof.aperture_fstop=.21; return o
CHEIO=['base','carne','queijo','bacon','tomate','cebola','alface','molho','topo']
