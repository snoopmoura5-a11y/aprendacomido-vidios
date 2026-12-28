# Renderiza os planos animados. Uso: python3 animar.py <causo> <indices,sep,por,virgula> [threads] [w h amostras]
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import cena as C, anima, roteiros, bpy
k = sys.argv[1]; idx = [int(i) for i in sys.argv[2].split(',')]; th = int(sys.argv[3]) if len(sys.argv) > 3 else 0
W, H, SP = (int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (540, 960, 4)
FPS = int(os.environ.get('FPS', 15)); D = f'/tmp/claude-0/s/600753034898/scratchpad/hq/trab/{k}'; T = json.load(open(f'{D}/tempos.json')); PH = T['PH']
y, sr = sf.read(f'{D}/voz.wav')
def janela(i):
    a = 0 if i == 0 else PH[i][0] - 0.35; b = PH[i + 1][0] - 0.35 if i < len(PH) - 1 else T['dur']; return a, b
falas = roteiros.CAUSOS[k]['falas']
for i in idx:
    txt, plano, efe = falas[i]; a, b = janela(i); N = int(math.ceil((b - a) * FPS)) + 1
    env = []
    for f in range(N):
        t = a + f / FPS; s0 = int(t * sr); x = y[s0:s0 + int(sr / FPS)]
        env.append(float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0)
    env = np.clip(np.array(env) / 0.12, 0, 1).tolist()
    C.limpa(); plano()
    s = bpy.context.scene; s.camera.data.lens *= efe.get('lente', 0.68)
    anima.aplica(N, FPS, efe, env, seed=i)
    r = s.render; r.use_freestyle = False; r.use_persistent_data = True; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = 100
    s.cycles.samples = SP; s.cycles.use_adaptive_sampling = False; s.cycles.max_bounces = 3; s.cycles.diffuse_bounces = 1
    s.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    if th: r.threads_mode = 'FIXED'; r.threads = th
    out = f'{D}/anim/{i:02d}/'; os.makedirs(out, exist_ok=True)
    feitos = len([f for f in os.listdir(out) if f.endswith('.png')])
    if feitos >= N and not os.environ.get('PREV'): print('JA', i, flush=True); continue
    r.image_settings.file_format = 'PNG'
    if os.environ.get('PREV'):
        out = f'{D}/animprev/'; os.makedirs(out, exist_ok=True)
        for j, f in enumerate((1, N // 2, N)):
            s.frame_set(f); r.filepath = f'{out}{i:02d}_{j}.png'; bpy.ops.render.render(write_still=True)
        print('PREV', i, flush=True); continue
    r.filepath = out; s.frame_start = max(1, feitos)
    bpy.ops.render.render(animation=True); print('OK', k, i, N, flush=True)
