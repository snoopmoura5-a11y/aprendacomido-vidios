import numpy as np, unicodedata
import json,os
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'trab/'+os.environ['V']+'/t.json')))
WORDS=[tuple(w) for w in J['W']]
PH=J['PH']
FPS=24; DUR=round(J['dur']*2)/2; N=int(FPS*DUR)
V={'a':(1,.25),'e':(.6,.6),'i':(.3,.9),'o':(.65,-.7),'u':(.32,-1)}
def visemes():
    sub=8; n=N*sub; o=np.zeros(n); w=np.zeros(n); tt=np.arange(n)/(FPS*sub)
    for word,a,b in WORDS:
        s=''.join(c for c in unicodedata.normalize('NFD',word.lower()) if c.isalpha())
        L=[]
        for c in s:
            if c in V: L.append((*V[c],1.7))
            elif c in 'mbp': L.append((0,0,1.))
            elif c in 'fv': L.append((.08,.2,1.))
            elif c=='h': continue
            else: L.append((.22,.2,.8))
        if b-a<.14: b=a+.14
        T=sum(l[2] for l in L); x=a
        for op,wi,d in L:
            y=x+(b-a)*d/T; m=(tt>=x)&(tt<y); o[m]=op; w[m]=wi; x=y
    from scipy.ndimage import gaussian_filter1d as g
    k=.032*FPS*sub
    env=np.interp(np.arange(N),np.arange(len(J['env'])),J['env'])
    return g(o,k)[::sub]*1.2*np.clip(env*1.5,0,1), g(w,k*1.5)[::sub]
