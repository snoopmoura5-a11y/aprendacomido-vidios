import numpy as np, onnxruntime as ort, unicodedata, warnings
warnings.filterwarnings('ignore')
from piper import PiperVoice
M='/tmp/claude-0/s/600753034898/scratchpad/hq/modelos/'
pv=PiperVoice.load(M+'vits-piper-pt_BR-faber-medium/pt_BR-faber-medium.onnx')
def ph(t): return ''.join(''.join(s) for s in pv.phonemize(t))
k=M+'kokoro-multi-lang-v1_0/'; S=ort.InferenceSession(k+'model.onnx')
tok={}
for l in open(k+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); a,b=l.rsplit(' ',1); tok[a if a else ' ']=int(b)
VO=np.fromfile(k+'voices.bin',np.float32).reshape(-1,510,1,256)
def kok(t,sid=44,sp=1.0):
    s=unicodedata.normalize('NFD',ph(t)).replace('dʒ','ʤ').replace('tʃ','ʧ'); ids=[tok[c] for c in s if c in tok]
    r=S.run(None,{S.get_inputs()[0].name:np.array([[0]+ids+[0]],np.int64),S.get_inputs()[1].name:VO[sid,min(len(ids),509)],S.get_inputs()[2].name:np.array([sp],np.float32)})[0].ravel()
    return r.astype(np.float32),24000
