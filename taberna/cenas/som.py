import numpy as np,json,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
sr=48000;r=np.random.default_rng(5);tl=json.load(open('queda_m.json'))['tl'];D=4.1;n=int(D*sr)
f=lambda x,c,t='low':sosfilt(butter(2,c,t,fs=sr,output='sos'),x)
T=lambda d:np.arange(int(d*sr))/sr
def add(x,t,s,g):
    i=int(max(t,0)*sr);k=min(len(s),len(x)-i)
    if k>0:x[i:i+k]+=s[:k]*g
def baque(f0,d,b):
    t=T(.7);return np.sin(2*np.pi*(f0*t+f0*.25*(1-np.exp(-t*26))))*np.exp(-t*d)+b*f(r.normal(size=len(t)),900)*np.exp(-t*32)*2
def chiado(d):
    t=T(d);x=f(f(r.normal(size=len(t)),9000),2600,'high');m=f(np.abs(r.normal(size=len(t))),14);return x*(m/m.mean())*np.minimum(1,t/.03)*np.exp(-t*.9)
def brasa(d,k=16):
    t=T(d);x=f(f(r.normal(size=len(t)),700),60,'high')*.10
    for _ in range(int(d*k)):
        c=T(r.uniform(.003,.02));add(x,r.uniform(0,d-.05),f(r.normal(size=len(c)),1800,'high')*np.exp(-c*r.uniform(200,600)),r.uniform(.1,.9)**2)
    return x
x=np.zeros(n);G=dict(zip(range(9),((62,9,.5,.5),(48,7,.6,.8),(110,14,.7,.30),(150,16,1.0,.26),(85,12,.8,.40),(170,18,1.0,.24),(190,20,1.2,.20),(95,13,.9,.30),(40,4.2,.7,1.05))))
for i,t0 in enumerate(tl):
    w=T(.24);s=f(f(r.normal(size=len(w)),2600+i*250),500,'high')*(w/.24)**2.2;add(x,t0-.24,s,.34);a,b,c,g=G[i];add(x,t0,baque(a,b,c),g)
    if i in(4,5,6): add(x,t0,f(r.normal(size=int(.09*sr)),3000,'high')*np.exp(-T(.09)*60),.22) # crocante
add(x,tl[1],chiado(2.7),.13);add(x,0,brasa(D),.30)
t=T(1.4);add(x,tl[8],sum(np.sin(2*np.pi*q*t)*np.exp(-t*(2.2+k)) for k,q in enumerate((196,294,392,587)))*np.minimum(1,t*60),.10)
fo=np.ones(n);fo[-int(.5*sr):]=np.linspace(1,.0,int(.5*sr));x=np.tanh(x*1.1)*fo;x*=.9/np.abs(x).max();sf.write('queda.wav',np.stack([x,x],1),sr)
y=np.zeros(int(7*sr));add(y,.02,baque(40,4,.7),.9);add(y,.05,chiado(3),.10);add(y,0,brasa(7),.5);y*=np.minimum(1,np.linspace(0,140,len(y)))*np.minimum(1,np.linspace(3.5,0,len(y)));y=np.tanh(y);y*=.7/np.abs(y).max();sf.write('brasa.wav',y,sr);subprocess.run('ffmpeg -v error -y -i brasa.wav -b:a 80k brasa.mp3',shell=True);print(tl)
