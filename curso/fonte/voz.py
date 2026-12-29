import json,sys,wave,re,numpy as np
from scipy.signal import lfilter
SR=44100
F={'a':(800,1250),'e':(480,1900),'i':(300,2300),'o':(480,850),'u':(320,700)}
ac=str.maketrans('áàâãéêíóôõúç','aaaaeeiooouc')
V={'frutas':[(300,1.2),(175,.95)],'chefe':[(190,1),(88,.8)],'chuva':[(115,.9),(265,1.15)],'objetos':[(340,1.3),(150,.9)],'massinha':[(270,1.15),(125,.85)],'blocos':[(165,1),(225,1.1)],'monstro':[(82,.78),(310,1.2)],'lua':[(180,1),(390,1.4)]}
rng=np.random.default_rng(3)
def res(x,f,bw):
    r=np.exp(-np.pi*bw/SR);return lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/SR),r*r],x)
n=sys.argv[1];d=json.load(open(f'fc/all/{n}/t.json'));out=np.zeros(int((d['dur']+.2)*SR))
for l in d['L']:
    f0,fs=V[n][l['q']];perg=l['tx'].endswith('?');N=len(l['ws'])
    for wi,(w,a,b) in enumerate(l['ws']):
        t=w.lower().translate(ac);sy=re.findall('[^aeiou]*[aeiou]',t) or ['a'];dur=(b-a-(.12 if re.search('[.,!?]$',w) else .02))/len(sy)
        for k,s in enumerate(sy):
            m=max(200,int(dur*SR));tt=np.arange(m)/SR;p=f0*(1.12-.22*wi/N+(.35*(wi==N-1)if perg else 0))*(1+.05*rng.uniform(-1,1))
            ph=2*np.pi*np.cumsum(p*(1+.02*np.sin(2*np.pi*5.5*tt)+.06*np.exp(-tt*25)))/SR
            src=sum(np.sin(h*ph)/h**1.1 for h in range(1,max(3,int(5000/p))))
            f1,f2=[f*fs for f in F[s[-1]]];y=res(src,f1,110)*3+res(src,f2,160)*3+res(src,2900*fs,260)*1.5+.05*src
            y*=np.minimum(1,tt/.012)*np.minimum(1,(tt[-1]-tt)/.03);y/=np.abs(y).max()+1e-9
            i=int((a+k*dur)*SR);out[i:i+m]+=y*.5
            if s[0] in 'sczxftpkqj':
                c=int(.035*SR);z=np.diff(rng.normal(size=c+1))*np.hanning(c)*.07;out[i:i+c]+=z
out=np.tanh(out*1.1)*.7
w=wave.open(f'fc/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
