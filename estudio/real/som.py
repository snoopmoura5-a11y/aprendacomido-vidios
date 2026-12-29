import numpy as np,soundfile as sf,librosa,json
from scipy.signal import butter,sosfilt,fftconvolve
E='/home/user/aprendacomido-vidios/estudio/trab/antes/'; J=json.load(open(E+'t.json')); sr=48000; LEAD=.75; D=J['dur']+.6+LEAD; n=int(D*sr); r=np.random.default_rng(2)
v,s0=sf.read(E+'voz.wav'); v=librosa.resample(v,orig_sr=s0,target_sr=sr); voz=np.zeros(n); i=int(LEAD*sr); voz[i:i+len(v)]=v[:n-i]
f=lambda x,c,t='low':sosfilt(butter(2,c,t,fs=sr,output='sos'),x)
voz=f(voz,75,'high')+.18*f(voz,170); m=np.zeros(n); fx=np.zeros(n)
def add(x,t,s,g):
    i=int(max(t,0)*sr); k=min(len(s),n-i); 
    if k>0: x[i:i+k]+=s[:k]*g
T=lambda d:np.arange(int(d*sr))/sr; hz=lambda q:440*2**((q-69)/12)
C=[(45,57,60,64,71),(41,57,60,65,72),(48,55,60,64,67),(43,55,59,62,69)]; b=60/76; bar=4*b
for k in range(int(D/bar)+1):
    c=C[k%4]; t=T(bar*1.35); e=np.minimum(1,t/.7)*np.minimum(1,(t[-1]-t)/.9)
    for q in c[1:]:
        for d in (-.05,.06): add(m,k*bar,sum(np.sin(2*np.pi*hz(q+d)*h*t+h)/h**1.7 for h in range(1,7))*e,.030)
    add(m,k*bar,np.sin(2*np.pi*hz(c[0]-12)*t)*e,.16)
    for j,q in enumerate((c[1]+12,c[2]+12,c[4]+12,c[3]+12,c[2]+12,c[4]+12,c[3]+12,c[1]+12)):
        t2=T(1.6); add(m,k*bar+j*b/2,(np.sin(2*np.pi*hz(q)*t2)+.3*np.sin(4*np.pi*hz(q)*t2)*np.exp(-t2*6))*np.exp(-t2*3.2)*np.minimum(1,t2*300),.055)
    if k: 
        t3=T(.5); add(m,k*bar,np.sin(2*np.pi*(44*t3+6*(1-np.exp(-t3*25))))*np.exp(-t3*8),.42); add(m,k*bar+2.5*b,np.sin(2*np.pi*(44*t3+6*(1-np.exp(-t3*25))))*np.exp(-t3*9),.26)
    for j in (1,3): t4=T(.12); add(m,k*bar+j*b,f(r.normal(size=len(t4)),2500,'high')*np.exp(-t4*38),.05)
t=T(1.8); ir=r.normal(size=len(t))*np.exp(-t*3.4); ir=f(ir,4200); ir/=np.sqrt((ir**2).sum()); m=m*.8+fftconvolve(m,ir)[:n]*.35
def wh(d=.7): t=T(d); return f(f(r.normal(size=len(t)),2200),250,'high')*np.sin(np.pi*t/d)**3
def boom(): t=T(1.8); return np.sin(2*np.pi*(38*t+14*(1-np.exp(-t*9))))*np.exp(-t*2.6)
P=[p[0] for p in J['PH']]
add(fx,0,boom(),.5)
for x in (1.86,P[5]-.1,P[7]-.1): add(fx,LEAD+x-.35,wh(),.30)
for x in P[1:5]: add(fx,LEAD+x-.4,wh(),.34); add(fx,LEAD+x-.02,boom(),.32)
# zumbido da maquina no close
def buzz(a,b): t=T(b-a); x=sum(np.sin(2*np.pi*120*h*t+h)*(1/h**.8) for h in range(1,16)); x=f(f(x+.6*r.normal(size=len(t)),3800),200,'high'); return x*np.minimum(1,t/.25)*np.minimum(1,(t[-1]-t)/.25)*(1+.12*np.sin(2*np.pi*1.7*t))
add(fx,LEAD+P[4]-.1,buzz(P[4]-.1,20.15),.028)
en=f(np.abs(voz),5); duck=1-.55*np.clip(en/.05,0,1); m*=duck; fo=np.ones(n); fo[-int(1.3*sr):]=np.linspace(1,0,int(1.3*sr))**1.5; m*=fo
y=voz+m*.42+fx*.6; y=np.tanh(y*.9); sf.write('mix.wav',np.stack([y,y],1)*.95,sr); print(D,np.sqrt((voz**2).mean()),np.sqrt((m**2).mean())*.42)
