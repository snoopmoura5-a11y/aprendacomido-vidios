# Foto de perfil da @fatosreais0: o narrador (tonico) olhando pra cima, disco voador com feixe, céu de noite.
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, cena as C
R = math.radians
C.limpa()
C.ceu_noite(top=(0.03, 0.02, 0.12), hor=(0.12, 0.08, 0.3), forca=2.2)
C.chao(cor=(0.1, 0.22, 0.08), ondas=0.6)
C.capim(n=700, raio=18, seed=4)
C.montanhas(dist=90, n=9, seed=3, alt=18)
C.arvore((-7, 9, 0), 1.3, seed=2); C.arvore((8, 12, 0), 1.6, seed=5)
C.casa((9, 22, 0), rot=R(-20))
C.tonico((0, 0, 0), rot=R(-75), boca='aberta', olhos='arregalado', lanterna=True, braco_cima=True)
C.disco((-1.2, 3.5, 7.2), esc=0.9, rot=(R(8), R(-6), 0), feixe=True, feixe_alt=7.2)
C.luz_ponto((2.5, -4, 3), (1, 0.75, 0.5), 220, raio=1.0)
C.camera((1.6, -6.8, 1.9), (-0.4, 2, 3.4), lente=30)
s = bpy.context.scene; s.cycles.max_bounces = 4
r = s.render; r.use_freestyle = False; r.resolution_x = r.resolution_y = 1080; r.resolution_percentage = 100
s.cycles.samples = 48; s.cycles.use_denoising = True; r.filepath = sys.argv[1]; r.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
