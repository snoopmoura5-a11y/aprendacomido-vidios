# Trilha: voz + música de suspense + grilos + efeitos.  Uso: python3 audio.py <causo>
import sys, os, json, subprocess, wave, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roteiros
k = sys.argv[1]; D = f'/tmp/claude-0/s/600753034898/scratchpad/hq/trab/{k}'
T = json.load(open(f'{D}/tempos.json')); falas = roteiros.CAUSOS[k]['falas']
sr = 48000; dur = T['dur']; n = int(sr * dur); rng = np.random.default_rng(7)
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/voz.wav', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
voz = np.zeros(n); voz[:min(n, len(v))] = v[:n]
Tt = lambda d: np.arange(int(d * sr)) / sr
lp = lambda x, f: sosfilt(butter(2, f, fs=sr, output='sos'), x)
hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=sr, output='sos'), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x)
def add(x, t, s, g=1.):
    i = int(t * sr)
    if i >= n or i + len(s) <= 0: return
    if i < 0: s = s[-i:]; i = 0
    m = min(len(s), n - i); x[i:i + m] += s[:m] * g
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
t = Tt(dur)
# --- pad de suspense (acordes menores, ondas serrilhadas filtradas e desafinadas)
CH = [(45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 58), (40, 47, 52, 56)]
pad = np.zeros(n); bar = 4.0
for b in range(int(dur / bar) + 1):
    seg = Tt(bar + 1.0); env = np.minimum(1, seg / 1.2) * np.minimum(1, (bar + 1.0 - seg) / 1.0)
    for m in CH[b % 4]:
        f = mid(m); s = sum(((2 * ((seg * f * (1 + d)) % 1) - 1) for d in (-0.004, 0.0, 0.005))) / 3
        add(pad, b * bar, s * env, 0.05)
pad = lp(pad, 900)
# --- teremim (seno com vibrato) fazendo uma melodia estranha
th = np.zeros(n); notas = [69, 72, 76, 75, 72, 69, 68, 64]
for i in range(int(dur / 8)):
    for j, m in enumerate(notas[(i % 2) * 4:(i % 2) * 4 + 4]):
        d = 1.9; s = Tt(d); f = mid(m + 12) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * s))
        ph = 2 * np.pi * np.cumsum(f) / sr; e = np.sin(np.pi * s / d) ** 1.5
        add(th, i * 8 + j * 2.0 + 0.3, np.sin(ph) * e, 0.05)
# --- pulso grave (batida do coração)
pul = np.zeros(n); s = Tt(0.35); kick = np.sin(2 * np.pi * (45 * s + 8 * (1 - np.exp(-s * 25)))) * np.exp(-s * 9)
for b in np.arange(0.0, dur, 1.0): add(pul, b, kick, 0.35); add(pul, b + 0.28, kick, 0.22)
# --- grilos e vento (ambiente da roça)
gr = np.zeros(n)
for c in range(3):
    f0 = 4300 + c * 650; per = 0.9 + c * 0.37
    for st in np.arange(rng.uniform(0, 1), dur, per):
        s = Tt(0.22); ch = np.sin(2 * np.pi * f0 * s) * (np.sin(2 * np.pi * 32 * s) > 0) * np.sin(np.pi * s / 0.22)
        add(gr, st, ch, 0.018)
vento = lp(rng.normal(size=n), 400) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 9)) * 0.05
# --- efeitos por quadro
fx = np.zeros(n)
def whoosh(d=0.5):
    s = Tt(d); return bp(rng.normal(size=len(s)), 300, 3000) * np.sin(np.pi * s / d) ** 2
def zumbido(d=3.0):
    s = Tt(d); f = 95 + 6 * np.sin(2 * np.pi * 3 * s); w = np.sin(2 * np.pi * np.cumsum(f) / sr) + 0.5 * np.sin(4 * np.pi * np.cumsum(f) / sr) + 0.3 * np.sign(np.sin(2 * np.pi * np.cumsum(f * 3) / sr))
    return lp(w, 1500) * np.minimum(1, s / 0.3) * np.minimum(1, (d - s) / 0.6)
def pop():
    s = Tt(0.14); return np.sin(2 * np.pi * (500 * s + 1500 * s * s)) * np.exp(-s * 28)
def mugido():
    s = Tt(1.3); f = 140 - 25 * s + 8 * np.sin(2 * np.pi * 4 * s); w = np.sign(np.sin(2 * np.pi * np.cumsum(f) / sr)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / sr)
    return lp(w, 700) * np.sin(np.pi * s / 1.3) ** 0.6
def clique():
    s = Tt(0.08); return hp(rng.normal(size=len(s)), 2500) * np.exp(-s * 70)
def stinger():
    s = Tt(2.2); return sum(np.sin(2 * np.pi * mid(m) * s) for m in (57, 60, 63, 66)) * np.exp(-s * 1.6) / 4
for i, ((a, b), (txt, _, efe)) in enumerate(zip(T['PH'], falas)):
    st = a - 0.35
    add(fx, st - 0.25, whoosh(), 0.35)
    som = efe.get('som', '')
    if 'MU' in som: add(fx, st + 0.6, mugido(), 0.25)
    if 'ZZ' in som or efe.get('flash'): add(fx, st + 0.3, zumbido(min(3.5, b - a)), 0.22)
    if 'CLICK' in som:
        for q in range(4): add(fx, st + 0.7 + q * 0.33, clique(), 0.5)
    if som: add(fx, st + 0.5, pop(), 0.35)
    if efe.get('cctv') or 'TROTE' in som: add(fx, st + 0.4, stinger(), 0.4)
add(fx, 0.15, stinger(), 0.35)
# --- mixagem com ducking
env = lp(np.abs(voz), 5); duck = 1 - 0.55 * np.clip(env / 0.05, 0, 1)
fim = np.ones(n); fim[-int(2.5 * sr):] = np.linspace(1, 0, int(2.5 * sr)); ini = np.minimum(1, t / 1.0)
mus = (pad * 1.0 + th + pul * 0.6 + gr + vento) * duck * fim * ini
mix = voz * 1.0 + mus * 0.9 + fx * 0.8
mix = mix / max(1e-6, np.abs(mix).max()) * 0.95
st = np.stack([mix, mix], 1)
with wave.open(f'{D}/mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st * 32767).astype('<i2').tobytes())
print('mix ok', dur)
