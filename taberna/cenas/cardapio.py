from extra import *
V=dict(simples=['base','carne','queijo','topo'],salada=['base','carne','queijo','tomate','alface','topo'],bacon=['base','carne','queijo','bacon','molho','topo'],cebola=['base','molho','carne','queijo','cebola','topo'],tudo=CHEIO,duplo=['base','carne','queijo','carne','queijo','topo'],tudao=['base','carne','queijo','bacon','carne','queijo','tomate','alface','topo'],especial=['base','alface','carne','queijo','cebola','bacon','molho','topo'])
for k in sys.argv[1:]:
    if os.path.exists(f'c_{k}.png'): continue
    s=reset(); D=mats(); s.cycles.samples=40; ang=random.Random(k).uniform(-.5,.5)
    if k in V: o,z=monta(D,V[k]); [setattr(e,'rotation_euler',(0,0,ang)) for _,e,_ in o]; al=z*.5+.12; cam=((0,-7.6,al+.95),(0,0,al),52)
    else:
        def mon(l,x,y):
            o,z=monta(D,l); e=pai('g',[q[1] for q in o]); e.location=(x,y,0)
        def por(f,x,y): e,h=f; e.location=(x,y,0)
        if k=='combo': mon(V['salada'],-.55,-.2); por(batata(D),1.15,.35); por(copo(D),-1.25,1.55) 
        if k=='casal': mon(V['salada'],-1.0,-.1); mon(V['bacon'],1.35,.1); por(batata(D),.2,1.5); por(copo(D),-1.7,1.9); por(copo(D),1.9,2.0)
        if k=='fritas': por(batata(D),0,0)
        if k=='copo': por(copo(D),0,0)
        cam={'combo':((0,-9,2.0),(0,0,1.0),52),'casal':((0,-11,2.3),(0,0,1.0),50),'fritas':((0,-7.6,1.9),(0,0,.95),58),'copo':((0,-7.6,1.6),(0,0,.95),62)}[k]
    tabua(D); luzes(); lampioes(); c=camera(*cam,(540,680)); c.data.dof.aperture_fstop=.3
    s.render.filepath=os.path.abspath(f'c_{k}.png'); bpy.ops.render.render(write_still=True)
