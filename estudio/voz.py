import json, numpy as np, soundfile as sf, librosa, re
import sys; import t2; import conf,os; K=os.environ['V']; P=(conf.A.FALAS if conf.A else json.load(open('falas_antigas.json'))[K])+['Quer aprender mais? Acesse nosso Instagram: Gérson Bárber sete!']; os.makedirs(f'trab/{K}',exist_ok=True)
SHOW=[p.replace('Stúdio','Studio').replace('vinte e quatro','24') for p in P]
GAP=[.26]*(len(P)-1)+[0]
sr=24000; out=[np.zeros(int(.12*sr))]; t=.12; W=[]; PH=[]
for p,g in zip(P,GAP):
    x,_=t2.kok(p,43,1.10); e=librosa.feature.rms(y=x,frame_length=480,hop_length=120)[0]; th=.03*e.max(); on=np.where(e>th)[0]
    a,b=max(0,on[0]*120-240),min(len(x),on[-1]*120+1200); x=x[a:b]*(.9/np.abs(x).max()*.9); d=len(x)/sr
    ws=p.split(); wt=[len(t2.ph(re.sub(r'[^\w]','',w)))+.4 for w in ws]; c=np.concatenate([[0],np.cumsum(wt)])/sum(wt)*(d-.05)
    # âncora nas pausas internas
    e=librosa.feature.rms(y=x,frame_length=480,hop_length=120)[0]; q=e<.06*e.max(); runs=[];s=None
    for i,v in enumerate(np.append(q,False)):
        if v and s is None: s=i
        if not v and s is not None:
            if (i-s)*120/sr>.09 and s>5 and i<len(q)-5: runs.append((s*120/sr,i*120/sr))
            s=None
    st=list(c[:-1]); en=list(c[1:]); anc=[(0,0.,0.)]
    for i,w in enumerate(ws[:-1]):
        if w[-1] in ',.?!' and runs:
            r=min(runs,key=lambda r:abs(r[0]-c[i+1]))
            if abs(r[0]-c[i+1])<.22: anc.append((i+1,r[0],r[1]))
    anc.append((len(ws),d-.05,d))
    for (i0,_,s0),(i1,e1,_) in zip(anc,anc[1:]):
        z=np.array([0]+list(np.cumsum(wt[i0:i1])))/sum(wt[i0:i1])*(e1-s0)+s0
        for j in range(i0,i1): st[j],en[j]=z[j-i0],z[j-i0+1]
    sh=p.replace('feide','fade').replace('bâz','buzz').replace('Rai fade','High fade').replace('cróp','crop').replace('Cróp','Crop').replace('Têiper','Taper').replace('têiper','taper').replace('Múlet','Mullet').replace('sáite','site').replace('três-dê','3D').replace('Stúdio','Studio').split()
    for w,a_,b_ in zip(sh,st,en): W.append([w,round(t+a_,3),round(t+b_-.02,3)])
    PH.append([round(t,3),round(t+d,3)]); print(PH[-1],[f'{w[0]}@{w[1]:.2f}' for w in W[-len(ws):]],len(anc)-2)
    out+= [x,np.zeros(int(g*sr))]; t+=d+g
y=np.concatenate(out); sf.write(f'trab/{K}/voz.wav',y,sr); dur=t+1.1
env=librosa.feature.rms(y=np.pad(y,(0,int(3*sr))),frame_length=960,hop_length=sr//24)[0]; env=(env/np.percentile(env,95)).clip(0,1)
json.dump(dict(W=W,PH=PH,dur=dur,env=env.tolist()),open(f'trab/{K}/t.json','w')); print(dur, t2.asr(y.astype(np.float32),sr))
