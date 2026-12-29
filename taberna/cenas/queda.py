from burger import *
import json
modo=sys.argv[1]; FPS=24
s=reset(); D=mats(); o,z=monta(D,CHEIO); tabua(D); luzes(); lampioes(); s.cycles.samples=int(os.environ.get('SPP','26')); s.render.use_motion_blur=True; s.render.motion_blur_shutter=.42
if modo=='m': camera((0,-9.2,1.9),(0,0,1.22),106,(720,1280)); TOPO=5.2
else: camera((0,-9.2,1.75),(0,0,1.15),62,(1280,720)); TOPO=3.6
T0=.30; PASSO=.325; G=62.
tl=[T0+i*PASSO for i in range(9)]; tl[8]+=.12
def esmaga(t): return 0 if t<0 else -math.exp(-t*9)*math.sin(t*30+.35)
for f in range(1,100):
    t=(f-1)/FPS
    for i,(n,e,zz) in enumerate(o):
        dt=tl[i]-t; q=.5*G*dt*dt if dt>0 else 0
        # peso das que caem em cima
        press=sum(esmaga(t-tl[j])*(.055 if o[j][0] in('carne','topo') else .022)*(i+1)/(j+1) for j in range(i+1,9)); own=esmaga(t-tl[i])*(.10 if n!='base' else .05)
        e.location=(0,0,zz+q+min(press,.01)*1.0); e.keyframe_insert('location',frame=f)
        sz=1+own*.9; e.scale=(1-own*.18,1-own*.18,sz); e.keyframe_insert('scale',frame=f)
        gir=(max(dt,0))**1.3*(1.6 if i%2 else -1.4); e.rotation_euler=(max(dt,0)*(.5 if i%3 else -.4),max(dt,0)*(.35 if i%2 else -.45),gir); e.keyframe_insert('rotation_euler',frame=f)
        e.hide_render=False
        for c in e.children:
            k=c.data.shape_keys
            if k:
                x=min(1,max(0,(t-tl[i])/(.75 if n=='queijo' else 1.1))); k.key_blocks['plano'].value=1-x*x*(3-2*x); k.key_blocks['plano'].keyframe_insert('value',frame=f)
# gotas e migalhas
rr=random.Random(7)
def part(n,mat,tam,cor,quando,zq,vel):
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=tam*rr.uniform(.5,1.25),segments=10,ring_count=7); p=bpy.context.object; p.data.materials.append(mat); a=rr.uniform(0,6.28); r0=rr.uniform(.85,1.1); v=rr.uniform(.4,1)*vel; vz=rr.uniform(1.2,3.6)*(vel/2.2); p.scale=(1,rr.uniform(.6,1),rr.uniform(.6,1))
        for f in range(1,100):
            t=(f-1)/FPS-quando
            if t<0: p.location=(0,0,-3)
            else:
                z=zq+vz*t-6*t*t; r=r0+v*t
                if z<.02: 
                    tq=(vz+math.sqrt(vz*vz+24*max(zq-.02,0)))/12; z=.02; r=r0+v*tq
                p.location=(r*math.cos(a),r*math.sin(a),z)
            p.keyframe_insert('location',frame=f)
part(16,D['miolo'],.022,0,tl[0],.1,2.0); part(16,D['gota'],.022,0,tl[1],.4,2.2); part(20,D['gota'],.024,0,tl[4],.85,2.6); part(14,D['gergelim'],.026,0,tl[8],1.7,2.4)
for a in bpy.data.actions:
    pass
json.dump(dict(tl=tl,z=[q[2] for q in o]),open(f'queda_{modo}.json','w'))
os.makedirs(f'q_{modo}',exist_ok=True)
for f in map(int,sys.argv[2].split(',')) if ',' in sys.argv[2] or len(sys.argv)<5 else range(int(sys.argv[2]),int(sys.argv[3])+1,int(sys.argv[4])):
    p=os.path.abspath(f'q_{modo}/{f:04d}.png')
    if os.path.exists(p): continue
    s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True)
