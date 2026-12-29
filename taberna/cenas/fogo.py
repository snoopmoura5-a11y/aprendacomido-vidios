from extra import *
g=float(sys.argv[1]); s=reset(); D=mats(); s.cycles.samples=int(os.environ.get('SPP','48'))
fe=M('ferro',.45); fe.b.inputs['Metallic'].default_value=.9; fe.b.inputs['Base Color'].default_value=(.05,.045,.04,1); fe.nor(fe.bump(fe.ruido(30,6),.5,.02))
for i in range(23):
    bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=9,location=(-3.6+i*.33,1,-.06),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(fe.m)
for y in (-1.9,3.6):
    bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=9,location=(0,y,-.13),rotation=(0,math.pi/2,0)); bpy.context.object.data.materials.append(fe.m)
# brasas
br=M('brasa',.9); r=br.ruido(2.6,8,.7); br.cor(br.rampa(r,[(.3,(.01,)*3),(.8,(.05,.04,.035))])); br.l(br.rampa(r,[(.42,(0,0,0)),(.55,(.5,.03,.0)),(.78,(1,.27,.03))]),br.b.inputs['Emission Color']); br.b.inputs['Emission Strength'].default_value=2.6*g
rr=random.Random(2)
for i in range(90):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=rr.uniform(.22,.42),location=(rr.uniform(-4,4),rr.uniform(-1.5,5),-1.15+rr.uniform(-.1,.12))); c=bpy.context.object; c.scale=(1,rr.uniform(.6,1),rr.uniform(.6,.9)); c.data.materials.append(br.m)
    k=rr.random()*9
    for v in c.data.vertices: v.co*=1+.45*nz(v.co.x*4+k,v.co.y*4,v.co.z*4)
for i,(x,y) in enumerate(((0,0),(2.75,1.5),(-2.75,1.7))):
    e,h=carne(D,i,.36); e.location=(x,y,0); e.rotation_euler=(0,0,i*2)
luz('t1',(-3.2,-2.2,3.2),(0,0,.3),360,(1,.88,.76),1.6); luz('t2',(2.6,3.4,2.2),(0,0,.3),620,(1,.52,.22),1.4)
for x in (-1.9,0,1.9):
    l=bpy.data.lights.new('b','POINT'); l.energy=60*g; l.color=(1,.33,.07); l.shadow_soft_size=.5; q=bpy.data.objects.new('b',l); q.location=(x,-.9,-.75); s.collection.objects.link(q)
lampioes(); c=camera((0,-6.4,1.75),(0,0,.52),50,(720,900)); c.data.dof.aperture_fstop=.25
s.render.filepath=os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
