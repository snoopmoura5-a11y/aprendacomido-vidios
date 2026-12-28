# Uso: python3 voz.py <causo>  -> trab/<causo>/voz.wav + tempos.json
import sys, os, json, numpy as np, soundfile as sf, librosa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tts, roteiros
k = sys.argv[1]; D = f'/tmp/claude-0/s/600753034898/scratchpad/hq/trab/{k}'; os.makedirs(D, exist_ok=True)
sr = 24000; INI = 2.2  # abertura com o título
out = [np.zeros(int(INI * sr), np.float32)]; t = INI; PH = []
falas = roteiros.CAUSOS[k]['falas']
for i, (txt, _, fx) in enumerate(falas):
    x, _ = tts.kok(txt, 44, 1.02)
    e = librosa.feature.rms(y=x, frame_length=480, hop_length=120)[0]; on = np.where(e > .03 * e.max())[0]
    x = x[max(0, on[0] * 120 - 240):min(len(x), on[-1] * 120 + 1500)]; x = x * (.85 / np.abs(x).max())
    d = len(x) / sr; gap = 0.55
    PH.append([round(t, 3), round(t + d, 3)]); out += [x, np.zeros(int(gap * sr), np.float32)]; t += d + gap
    print(i, round(d, 2), txt[:50], flush=True)
# chamada final pedida pelo dono
x, _ = tts.kok('Siga nós pra saber mais! Siga nós pra ver mais tipos de conteúdo!', 44, 1.0)
e = librosa.feature.rms(y=x, frame_length=480, hop_length=120)[0]; on = np.where(e > .03 * e.max())[0]
x = x[max(0, on[0] * 120 - 240):min(len(x), on[-1] * 120 + 1500)]; x = x * (.85 / np.abs(x).max())
out += [np.zeros(int(0.5 * sr), np.float32), x]; CTA = [round(t + 0.5, 3), round(t + 0.5 + len(x) / sr, 3)]
FIM = 1.8
y = np.concatenate(out + [np.zeros(int(FIM * sr), np.float32)]); sf.write(f'{D}/voz.wav', y, sr)
json.dump(dict(PH=PH, CTA=CTA, dur=round(len(y) / sr, 3)), open(f'{D}/tempos.json', 'w'))
print('dur', len(y) / sr)
