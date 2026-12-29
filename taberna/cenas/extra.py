from burger import *
def batata(D):
    """porcao de fritas em caneca de metal"""
    m=M('frita',.5,.25,(1,.6,.2),.4); m.cor(m.rampa(m.ruido(6,5),[(.3,(.70,.36,.07)),(.62,(.86,.55,.14)),(.8,(.50,.20,.03))])); m.nor(m.bump(m.ruido(40,4),.3,.01))
    k=M('lata',.28); k.b.inputs['Metallic'].default_value=1; k.b.inputs['Base Color'].default_value=(.10,.085,.075,1); k.nor(k.bump(k.ruido(9,3),.05,.02))
    v=[(.44,0),(.47,.03),(.56,.95),(.585,1.0),(.56,1.0),(.53,.95),(.44,.05),(0,.05)]; o=[revol('cn',[(0,0)]+v,k.m,96)]; r=random.Random(5)
    for i in range(46):
        a=r.uniform(0,6.28); q=.42*math.sqrt(r.random()); L=r.uniform(.75,1.15); bpy.ops.mesh.primitive_cube_add(size=1); c=bpy.context.object; c.scale=(.095,.095,L); b=c.modifiers.new('b','BEVEL'); b.width=.12; b.segments=2; c.location=(q*math.cos(a),q*math.sin(a),.62+L*.5*r.uniform(.75,1.05)); c.rotation_euler=(-math.sin(a)*q*r.uniform(.4,1.3),math.cos(a)*q*r.uniform(.4,1.3),r.uniform(0,3)); bpy.ops.object.transform_apply(scale=True); c.data.materials.append(m.m); o.append(c)
    return pai('Fritas',o),1.6
def copo(D,chope=False,h=1.75):
    g=M('vidro',.02); g.b.inputs['Transmission Weight'].default_value=1; g.b.inputs['IOR'].default_value=1.45
    l=M('liq',.10,.0,None,.5,1.0); c0,c1=((.80,.36,.03),(.95,.56,.12)) if chope else ((.020,.006,.003),(.11,.030,.010)); x=l.n('ShaderNodeSeparateXYZ'); l.l(l.co.outputs['Generated'],x.inputs[0]); rp=l.rampa(x.outputs[2],[(0,c0),(1,c1)]); l.cor(rp); l.l(rp,l.b.inputs['Emission Color']); l.b.inputs['Emission Strength'].default_value=.30 if chope else .10; l.b.inputs['Coat Roughness'].default_value=.03
    R0,R1=.40,.50; T=h*.80; rt=R0+.02+(R1-R0-.02)*T/h
    o=[revol('fd',[(0,0),(R0,0),(R0+.018,.04),(R0+.02,.10),(0,.10)],g.m,96), revol('lq',[(0,.10),(R0+.012,.10),(rt-.004,T),(0,T)],l.m,96), revol('bo',[(rt-.03,T),(rt,T),(R1,h),(R1-.015,h+.012),(R1-.03,h),(rt-.03,T)],g.m,96)]
    if chope:
        e=M('espuma',.7,.6,(1,.9,.7),.2); e.b.inputs['Base Color'].default_value=(.95,.88,.74,1); e.nor(e.bump(e.ruido(30,6,.7),.5,.02)); o.append(revol('es',curva([(0,h*.80),(R1-.06,h*.80),(R1-.05,h*.97),(R1-.04,h+.05),(R1-.2,h+.13),(0,h+.15)],6),e.m,96,lambda a,r,z:(r,z+.02*nz(math.cos(a)*r*5,math.sin(a)*r*5,2)*(z>h))))
    else:
        i_=M('gelo',.08); i_.b.inputs['Transmission Weight'].default_value=1; i_.b.inputs['IOR'].default_value=1.31; r=random.Random(3)
        for i in range(7):
            bpy.ops.mesh.primitive_cube_add(size=.24); c=bpy.context.object; b=c.modifiers.new('b','BEVEL'); b.width=.04; b.segments=3; a=i*1.9; c.location=(.2*math.cos(a),.2*math.sin(a),h*.62+.09*i*.6); c.rotation_euler=(r.random()*3,r.random()*3,0); c.data.materials.append(i_.m); o.append(c)
    r=random.Random(9)
    for i in range(70): # suor do copo
        a=r.uniform(-2.9,-.2); z=r.uniform(.1,h*.9); q=R0+.02+(R1-R0-.02)*(z/h)+.004; bpy.ops.mesh.primitive_uv_sphere_add(radius=r.uniform(.008,.024),segments=8,ring_count=6,location=(q*math.cos(a),q*math.sin(a),z)); c=bpy.context.object; c.data.materials.append(D['gota']); o.append(c)
    return pai('Copo',o),h
