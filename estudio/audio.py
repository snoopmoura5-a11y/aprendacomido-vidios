import conf, numpy as np, subprocess, wave, os, timing as TM
K=os.environ['V']; Q=dict(zero=(92,0),social=(96,2),degrade=(100,-2),lowfade=(94,-3),disfarcado=(98,1),moicano=(106,3),raspado=(98,-1),militar=(104,-4),mullet=(108,2),navalhado=(94,0),barba=(90,-2),tclassico=(92,-1),tdegrade=(100,1),tcamadas=(96,4),botox=(94,3),selagem=(98,-3),reflexo=(104,0),**({K:conf.A.MUSICA} if conf.A else {}))[K]
from scipy.signal import butter, sosfilt
sr=48000; D=TM.DUR; n=int(sr*D); rng=np.random.default_rng(1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'trab/{K}/voz.wav','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
voz=np.zeros(n); voz[:len(v)]=v[:n]
bpm=Q[0]; b=60/bpm; mus=np.zeros(n); fx=np.zeros(n)
def add(x,t,s,g=1.):
    i=int(t*sr); 
    if i>=n: return
    m=min(len(s),n-i); x[i:i+m]+=s[:m]*g
T=lambda d:np.arange(int(d*sr))/sr
def lp(x,f): return sosfilt(butter(2,f,fs=sr,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
t=T(.35); kick=np.sin(2*np.pi*(48*t+ 9*(1-np.exp(-t*28))))*np.exp(-t*11)
t=T(.2); snare=hp(rng.normal(size=len(t)),1200)*np.exp(-t*24)*.35
t=T(.05); hat=hp(rng.normal(size=len(t)),7000)*np.exp(-t*90)*.25
mid=lambda m:440*2**((m-69+Q[1])/12)
CH=[(48,55,60,64),(57,60,64,69),(53,57,60,65),(55,59,62,67)]
def keys(m,d):
    t=T(d); f=mid(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*5))*np.exp(-t*1.4)*np.minimum(1,t*150)
bars=int(D/(4*b))+1
for k in range(bars):
    o=k*4*b; c=CH[k%4]
    for m in c: add(mus,o,keys(m,3*b),.10); add(mus,o+2.5*b,keys(m,1.4*b),.07)
    t=T(1.6*b); 
    for q in (0,2.5): add(mus,o+q*b,np.sin(2*np.pi*mid(c[0]-24)*t)*np.exp(-t*1.8)*np.minimum(1,t*200),.34)
    for q in (0,1.75,2.5): add(mus,o+q*b,kick,.55)
    for q in (1,3): add(mus,o+q*b,snare,.5)
    for q in range(8): add(mus,o+(q*.5+(.06 if q%2 else 0))*b,hat,.5)
mus=lp(mus,6500); f=np.ones(n); f[-int(1.2*sr):]=np.linspace(1,0,int(1.2*sr)); mus*=f
def whoosh(d=.45):
    t=T(d); x=hp(lp(rng.normal(size=len(t)),3500),500); return x*np.sin(np.pi*t/d)**2
def popp(f0=420):
    t=T(.12); return np.sin(2*np.pi*(f0*t+f0*3*t*t))*np.exp(-t*30)
def ding(f0=1320):
    t=T(1.2); return (np.sin(2*np.pi*f0*t)+.5*np.sin(2*np.pi*f0*1.5*t)+.25*np.sin(2*np.pi*f0*2.01*t))*np.exp(-t*4)
P=[p[0] for p in TM.PH]
for x in P[1:]: add(fx,x-.28,whoosh(),.20); add(fx,x+.02,popp(),.26); add(fx,x+.9,popp(520),.14)
for i,m in enumerate((1047,1319,1568,2093)): add(fx,P[-1]+i*.07,ding(m),.05); add(fx,.02+i*.06,ding(m),.05)
mus*=f
env=lp(np.abs(voz),6); duck=1-.45*np.clip(env/.06,0,1)
st=np.stack([voz*1.0+mus*.16*duck+fx*.8]*2,1)
st=np.clip(st,-1,1)
with wave.open(f'trab/{K}/mix.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767*.95).astype('<i2').tobytes())
