import sherpa_onnx as so, soundfile as sf, numpy as np, onnxruntime as ort, sys, unicodedata, re
from piper import PiperVoice, SynthesisConfig
M='modelos/'
pv=PiperVoice.load(M+'vits-piper-pt_BR-faber-medium/pt_BR-faber-medium.onnx')
def ph(t): return ''.join(''.join(s) for s in pv.phonemize(t))
k=M+'kokoro-multi-lang-v1_0/'; S=ort.InferenceSession(k+'model.onnx'); print([ (i.name,i.shape,i.type) for i in S.get_inputs()])
tok={}
for l in open(k+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); a,b=l.rsplit(' ',1); tok[a if a else ' ']=int(b)
VO=np.fromfile(k+'voices.bin',np.float32).reshape(-1,510,1,256); print(VO.shape)
def kok(t,sid,sp):
    s=unicodedata.normalize('NFD',ph(t)).replace('dʒ','ʤ').replace('tʃ','ʧ'); ids=[tok[c] for c in s if c in tok]; miss={c for c in s if c not in tok}
    if miss: print('miss',miss)
    r=S.run(None,{S.get_inputs()[0].name:np.array([[0]+ids+[0]],np.int64),S.get_inputs()[1].name:VO[sid,len(ids)],S.get_inputs()[2].name:np.array([sp],np.float32)})[0].ravel(); return r,24000
def pip(t):
    a=[c.audio_float_array for c in pv.synthesize(t,SynthesisConfig(length_scale=.95,noise_scale=.75,noise_w_scale=.8))]; return np.concatenate(a),22050
w=M+'sherpa-onnx-whisper-small/small-'
R=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='pt',num_threads=4)
import librosa
def asr(x,sr):
    s=R.create_stream(); s.accept_waveform(16000,librosa.resample(x,orig_sr=sr,target_sr=16000)); R.decode_stream(s); return s.result.text
