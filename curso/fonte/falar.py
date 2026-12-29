import re,json,subprocess,sys,wave,numpy as np,os
sys.path.insert(0,'.')
from piper_tts import PiperVoice
P='/tmp/claude-0/s/532616155603/scratchpad/voz/';_v={}
TR=[(r'9:16','nove por dezesseis'),(r'1080 por 1920','mil e oitenta por mil novecentos e vinte'),(r'1080p','mil e oitenta pê'),(r'0,8','zero vírgula oito'),(r'Shift \+ A','chífiti mais á'),(r'Ctrl \+ F12','contrôl mais éfe doze'),(r'Ctrl \+ J','contrôl mais jóta'),(r'blender\.org','blênder ponto órgui'),(r'ElevenLabs','Iléven Lábis'),(r'Dreamina','Drimína'),(r'Kling','Clingui'),(r'Hailuo','Railúo'),(r'Reels','Ríus'),(r'Shorts','Chórtis'),(r'hashtags','réshtégs'),(r'pet shop','péti chópi'),(r'R\$','reais'),(r'[“”]',''),(r' = ',' igual a '),(r'\b3D\b','três dê'),(r'TikTok','Tic Tóc'),(r'\bIA\b','i á'),(r'CapCut','Cápi Câti'),(r'Google Flow','Gúgol Flôu'),(r'\bFlow\b','Flôu'),(r'Gemini','Gêminai'),(r'Blender','Blênder'),(r'\bPix\b','píquis'),(r'link','línqui'),(r'online','onláine'),(r'\bApp\b|\bapp\b','épi'),(r'Shop','Chópi')]
def fala(tx,v,pit,vel=1.0):
    if v not in _v:_v[v]=PiperVoice.load(P+v+'.onnx')
    for a,b in TR: tx=re.sub(a,b,tx)
    n=f'/tmp/claude-0/s/532616155603/scratchpad/voz/_{os.getpid()}.wav'
    with wave.open(n,'wb') as w:_v[v].synthesize_wav(tx,w)
    o=subprocess.run(['ffmpeg','-v','error','-i',n,'-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,asetrate={int(22050*pit)},aresample=44100,atempo={vel/pit:.4f}','-ac','1','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(o,'<i2').astype(float)/32768
    return x/(np.abs(x).max()+1e-9)*.8
def env(x,fps=24):
    k=44100//fps;m=len(x)//k+1;e=np.array([np.sqrt((x[i*k:(i+1)*k]**2).mean()) if len(x[i*k:(i+1)*k]) else 0 for i in range(m)]);e=e/(np.percentile(e,92)+1e-9);return np.clip(e,0,1)
