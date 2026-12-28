# Uso: python3 quadros.py <causo> <largura> <altura> <amostras> [indices]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cena as C, roteiros
k, w, h, sp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
idx = [int(i) for i in sys.argv[5].split(',')] if len(sys.argv) > 5 else None
out = f'/tmp/claude-0/s/600753034898/scratchpad/hq/trab/{k}/{"prev" if w < 600 else "q"}'; os.makedirs(out, exist_ok=True)
for i, (txt, plano, fx) in enumerate(roteiros.CAUSOS[k]['falas']):
    if idx and i not in idx: continue
    if isinstance(plano, tuple):
        import paineis2d; getattr(paineis2d, plano[0])(w, h, *plano[1:]).save(f'{out}/{i:02d}.png'); print('OK2D', k, i, flush=True); continue
    C.limpa(); plano(); C.render(f'{out}/{i:02d}.png', w, h, sp); print('OK', k, i, flush=True)
