# sequencia do Protagonista: gira e abre em camadas (fundo transparente)
from burger import *
import json
from bpy_extras.object_utils import world_to_camera_view as wc
s=reset(); D=mats(); o,z=monta(D,CHEIO); luzes(); s.cycles.samples=22; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
cam=camera((0,-13,3.3),(0,0,2.05),114,(600,960)); cam.data.dof.use_dof=False
N=36; a,b,st=map(int,sys.argv[1:4]); GAP=.36; L={}
os.makedirs('p',exist_ok=True)
for f in range(a,b,st):
    u=f/(N-1); e=u*u*(3-2*u)
    for i,(n,ob,zz) in enumerate(o): ob.location=(0,0,zz+e*(i*GAP)+(1-e)*1.05-.25*e); ob.rotation_euler=(0,0,.35+u*2.6)
    bpy.context.view_layer.update()
    if f==N-1: json.dump([1-wc(s,cam,Vector((0,-1.1,ob.location[2]+(.1 if n!='topo' else .35)))).y for n,ob,_ in o],open('p.json','w'))
    p=os.path.abspath(f'p/{f:02d}.png')
    if not os.path.exists(p): s.render.filepath=p; bpy.ops.render.render(write_still=True)
