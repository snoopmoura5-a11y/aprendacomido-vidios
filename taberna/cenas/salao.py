from extra import *
s=reset(); D=mats(); s.cycles.samples=int(os.environ.get('SPP','90')); W,H=map(int,sys.argv[2:4]); S=lambda o:o
def cx(loc,dim,m,b=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=dim; bpy.ops.object.transform_apply(scale=True); q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2; o.data.materials.append(m); return o
def cil(loc,r,h,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=40); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle() if hasattr(bpy.ops.object,'shade_smooth_by_angle') else None; return o
mad=D['madeira']
# piso: ondas de Copacabana
p=M('piso',.32); sp=p.n('ShaderNodeSeparateXYZ'); p.l(p.co.outputs['Object'],sp.inputs[0])
def mt(op,a,b=None):
    x=p.n('ShaderNodeMath',operation=op); (p.l(a,x.inputs[0]) if not isinstance(a,(int,float)) else setattr(x.inputs[0],'default_value',a))
    if b is not None: (p.l(b,x.inputs[1]) if not isinstance(b,(int,float)) else setattr(x.inputs[1],'default_value',b))
    return x.outputs[0]
on=mt('MULTIPLY',mt('SINE',mt('MULTIPLY',sp.outputs[1],1.7)),.42); f=mt('GREATER_THAN',mt('SINE',mt('MULTIPLY',mt('ADD',sp.outputs[0],on),3.1)),0); p.cor(p.rampa(f,[(.4,(.012,.010,.009)),(.6,(.26,.21,.16))])); v=p.n('ShaderNodeTexVoronoi',Scale=9,feature='DISTANCE_TO_EDGE'); p.l(p.co.outputs['Object'],v.inputs['Vector']); p.nor(p.bump(p.rampa(v.outputs[0],[(0,(0,)*3),(.07,(1,)*3)]),.35,.02))
cx((0,8,-.05),(22,26,.1),p.m)
pa=M('parede',.85); pa.cor(pa.rampa(pa.ruido(1.2,8,.65),[(.3,(.035,.017,.009)),(.7,(.12,.062,.032))])); pa.nor(pa.bump(pa.ruido(5,8),.5,.05))
tj=M('tijolo',.85); bt=tj.n('ShaderNodeTexBrick',Scale=1.4); mp=tj.n('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); tj.l(tj.co.outputs['Object'],mp.inputs[0]); tj.l(mp.outputs[0],bt.inputs['Vector']); bt.inputs['Color1'].default_value=(.13,.045,.02,1); bt.inputs['Color2'].default_value=(.07,.025,.013,1); bt.inputs['Mortar'].default_value=(.02,.012,.008,1); tj.cor(bt.outputs[0]); tj.nor(tj.bump(bt.outputs[1],-.6,.04))
cx((-6.2,8,3),(.3,26,6.4),pa.m); cx((6.2,8,3),(.3,26,6.4),tj.m)
# parede do fundo com janela em arco (noite do Rio)
for x,w in ((-4.55,3.3),(4.55,3.3),(0,1.0)): cx((x,16.5,3),(w,.4,6.4),tj.m)
cx((0,16.5,5.55),(12.4,.4,1.5),tj.m); cx((0,16.5,.55),(12.4,.5,1.3),tj.m)
no=bpy.data.materials.new('ceu'); no.use_nodes=True; t=no.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath('janela.png')); t.links.new(im.outputs[0],e.inputs[0]); e.inputs[1].default_value=.55; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],ou.inputs[0]); bpy.ops.mesh.primitive_plane_add(size=1,location=(0,17.6,3.1),rotation=(math.pi/2,0,0)); q=bpy.context.object; q.scale=(8,4.4,1); q.data.materials.append(no)
for y in (1,5,9,13): cx((0,y,5.7),(12.6,.34,.42),mad)
for x in (-4,0,4): cx((x,8,6.05),(.3,26,.3),mad)
# lampioes pendurados
am=bpy.data.materials.new('chama'); am.use_nodes=True; am.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.45,.13,1); am.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=26
fe=M('fe',.4); fe.b.inputs['Metallic'].default_value=1; fe.b.inputs['Base Color'].default_value=(.06,.045,.03,1)
for x,y,z in ((-2.3,4.5,3.9),(2.3,5.5,4.0),(-2.3,9.5,3.9),(2.3,10.5,4.0),(0,13.5,3.9)):
    cil((x,y,(z+5.7)/2+.2),.015,5.7-z-.35,fe.m); cil((x,y,z+.30),.20,.06,fe.m); cil((x,y,z-.27),.19,.05,fe.m); bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(x,y,z)); o=bpy.context.object; o.scale=(1,1,1.5); o.data.materials.append(am)
    for a in range(4): cil((x+.17*math.cos(a*1.57+.78),y+.17*math.sin(a*1.57+.78),z),.012,.58,fe.m)
    l=bpy.data.lights.new('l','POINT'); l.energy=640; l.color=(1,.52,.22); l.shadow_soft_size=.16; q=bpy.data.objects.new('l',l); q.location=(x,y,z-.05); s.collection.objects.link(q)
# balcao de chope a direita
cx((4.55,8.5,.62),(1.0,9,1.24),mad); cx((4.5,8.5,1.29),(1.35,9.3,.12),mad); la=M('latao',.2); la.b.inputs['Metallic'].default_value=1; la.b.inputs['Base Color'].default_value=(.72,.42,.13,1)
for y in (6.2,7.0): cil((4.5,y,1.75),.07,.85,la.m); cil((4.3,y,2.05),.035,.4,la.m,(0,math.pi/2,0)); cil((4.12,y,1.98),.028,.16,la.m); cx((4.3,y,2.22),(.05,.05,.26),mad)
for z in (1.9,2.75,3.6): cx((5.95,8.5,z),(.4,8,.07),mad)
rr=random.Random(6)
for z in (1.94,2.79,3.64):
    for i in range(30):
        gm=bpy.data.materials.get(f'gar{i%4}') or None
        if not gm:
            c=((.25,.10,.02),(.03,.10,.03),(.30,.16,.05),(.10,.02,.01))[i%4]; gg=M(f'gar{i%4}',.12); gg.b.inputs['Base Color'].default_value=(*c,1); gg.b.inputs['Coat Weight'].default_value=.6; gm=gg.m
        y=4.8+i*.255; h=rr.uniform(.36,.5); revol('g',[(0,0),(.075,0),(.08,h*.55),(.03,h*.75),(.028,h),(0,h)],gm,20).location=(5.95,y,z)
# mesas, bancos e pessoas ao fundo
def mesa(x,y):
    cil((x,y,1.0),.85,.09,mad); cil((x,y,.5),.10,1.0,mad); cil((x,y,.05),.45,.08,mad)
def banco(x,y): cil((x,y,.62),.26,.08,mad); [cil((x+.17*math.cos(a*2.09),y+.17*math.sin(a*2.09),.3),.028,.6,mad) for a in range(3)]
pe=M('pele',.5,.2,(1,.4,.2)); ro=[]
for c in ((.10,.018,.014),(.35,.30,.24),(.02,.035,.06),(.20,.12,.04)): q=M('r',.85); q.b.inputs['Base Color'].default_value=(*c,1); ro.append(q.m)
cb=M('cab',.7); cb.b.inputs['Base Color'].default_value=(.012,.008,.006,1)
def elo(a,b,r,m):
    a,b=Vector(a),Vector(b); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=14,location=(a+b)/2); o=bpy.context.object; o.scale=(r,r,(b-a).length/2+r); o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); o.data.materials.append(m)
def pessoa(x,y,ax,ay,k,tom,ergue=True):
    pe_=M('p',.5,.2,(1,.4,.2)); pe_.b.inputs['Base Color'].default_value=(*tom,1); d=Vector((ax-x,ay-y,0)).normalized(); l=Vector((-d.y,d.x,0)); b=Vector((x,y,0)); up=Vector((0,0,1))
    elo(b+up*.75,b+up*1.38+d*.05,.24,ro[k]); elo(b+up*1.40+l*-.22+d*.05,b+up*1.40+l*.22+d*.05,.13,ro[k]); elo(b+up*1.5+d*.06,b+up*1.62+d*.07,.075,pe_.m); elo(b+up*1.76+d*.10,b+up*1.84+d*.10,.125,pe_.m); elo(b+up*1.85+d*.05,b+up*1.90+d*.05,.135,cb.m)
    for sgn in (-1,1):
        om=b+up*1.40+l*.30*sgn+d*.05
        if ergue and sgn==1: co=om+d*.32+up*-.10; ma=co+d*.26+up*.30
        else: co=om+up*-.32+d*.12; ma=co+d*.38+up*.02
        elo(om,co,.075,ro[k]); elo(co,ma,.052,pe_.m); elo(ma,ma+d*.06,.06,pe_.m)
        if ergue and sgn==1: e_,h=copo(D,True,1.0); e_.scale=(.28,.28,.30); e_.location=ma+up*-.10+d*.10
    elo(b+up*.72+l*.12,b+up*.72+l*.12+d*.45,.11,ro[(k+2)%4]); elo(b+up*.72-l*.12,b+up*.72-l*.12+d*.45,.11,ro[(k+2)%4])
mesa(-2.5,8.2); T=((.42,.20,.10),(.16,.065,.03),(.55,.30,.17),(.27,.12,.06))
for i,a in enumerate((2.75,1.25,.1,-.95)): x,y=-2.5+1.18*math.cos(a),8.2+1.18*math.sin(a); banco(x,y); pessoa(x,y,-2.5,8.2,i,T[i],True)
mesa(1.7,11.6)
for i,a in enumerate((3.0,.2)): x,y=1.7+1.2*math.cos(a),11.6+1.2*math.sin(a); banco(x,y); pessoa(x,y,1.7,11.6,(i+1)%4,T[(i+1)%4],i==0)
mesa(2.1,4.6); [banco(2.1+1.15*math.cos(a),4.6+1.15*math.sin(a)) for a in (.6,2.6,4.4)]
for yy in (6,8.3,10.4): banco(3.4,yy)
luz('amb',(0,-3,5.2),(0,8,1),1100,(1,.66,.40),4)
luz('copos',(1.8,1.6,2.6),(0,-.3,1.3),60,(1,.62,.28),.7); luz('copos2',(-2.0,1.4,2.2),(0,-.3,1.3),45,(1,.55,.22),.7)
antes=set(bpy.data.objects); cx((0,-.2,.93),(5.2,1.9,.14),mad,.03)
if True:
    for x,y,k in ((-.62,-.35,0),(.98,-.1,0)): e_,h=copo(D,True); e_.scale=(.34,)*3; e_.location=(x,y,1.0)
frente=set(bpy.data.objects)-antes; modo=sys.argv[4]
for o in bpy.data.objects:
    if o.type!='MESH': continue
    if modo=='bg' and o in frente: o.hide_render=True
    if modo=='fg' and o not in frente: o.visible_camera=False
if modo=='fg': s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
c=camera((0,-3.6,1.95),(0,8,1.75),30 if W>H else 24,(W,H)); c.data.sensor_fit='AUTO'; c.data.dof.focus_distance=3.5; c.data.dof.aperture_fstop=.55
s.render.filepath=os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
