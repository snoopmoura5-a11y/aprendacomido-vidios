from falar import *
V={'frutas':[('jeff',1.32),('faber',1.0)],'chefe':[('cadu',1.12),('faber',.8)],'chuva':[('faber',.95),('jeff',1.38)],'objetos':[('cadu',1.4),('faber',.9)],'massinha':[('jeff',1.35),('faber',.86)],'blocos':[('faber',1.1),('cadu',1.3)],'monstro':[('faber',.76),('jeff',1.42)],'lua':[('faber',1.05),('cadu',1.5)],'quintal':[('faber',1.15),('cadu',.95)],'abelha':[('cadu',1.25),('jeff',1.45)]}
F={}
for n,vs in V.items():
    L=json.load(open(f'fc/one/{n}/t.json'))['L'];t=.3;out=[];F[n]=[]
    for l in L:
        x=fala(l['tx'],*vs[l['q']]);d=len(x)/44100;F[n].append({'d':d,'env':[round(float(a),2) for a in env(x)]});out.append((t,x));t+=d+.38
    y=np.zeros(int((t+.6)*44100))
    for a,x in out: i=int(a*44100);y[i:i+len(x)]+=x
    w=wave.open(f'fc/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(44100);w.writeframes((y*32000).astype('<i2').tobytes());print(n,round(t,1))
json.dump(F,open('fala.json','w'))
