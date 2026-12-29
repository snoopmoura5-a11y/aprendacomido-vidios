import sys,json,os,glob,subprocess,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='../r/';N=640;A=json.load(open('todas.json'));FT=ImageFont.truetype
import functools
ttf='PJ.ttf'
F1,F2,F3=FT(ttf,25),FT(ttf,24),FT(ttf,19)
PW,PH=236,390;PX,PY=N-PW-22,104
def mask(w,h,r):
    m=Image.new('L',(w*3,h*3),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=255);return m.resize((w,h),Image.LANCZOS)
MB=mask(PW+12,PH+12,26);MC=np.asarray(mask(PW,PH,20),float)[...,None]/255
@functools.lru_cache(None)
def fs(c): return sorted(glob.glob(R+('fc/all/'+c[9:] if c.startswith('conversa-') else 'f/'+c)+'/*.jpg'))
@functools.lru_cache(700)
def clip(c,i):
    l=fs(c);im=Image.open(l[i%len(l)]).convert('RGB');w,h=im.size;k=PW/PH
    if w/h>k: q=h*k;x=(w-q)/2;im=im.crop((x,0,x+q,h))
    else: q=w/k;y=(h-q)*.45;im=im.crop((0,y,w,y+q))
    return np.asarray(im.resize((PW,PH),Image.BILINEAR),np.uint8)
@functools.lru_cache(None)
def prof(p,b,i): return np.asarray(Image.open(f'{R}f/prof_{p}/{b*48+i:03d}.jpg').convert('RGB').resize((N,N),Image.LANCZOS),np.uint8)
def rgba(w,h,fn):
    im=Image.new('RGBA',(w,h),(0,0,0,0));fn(ImageDraw.Draw(im));a=np.asarray(im,np.float32);return a[...,:3],a[...,3:]/255
def cola(f,o,x,y):
    c,a=o;h,w=c.shape[:2];z=f[y:y+h,x:x+w];z[:]=(z*(1-a)+c*a).astype(np.uint8)
def topo(t):
    w=int(F1.getlength(t));f=F1
    if w>N-80: f=FT(ttf,int(25*(N-80)/w));w=int(f.getlength(t))
    def d(D): D.rounded_rectangle((0,0,w+43,51),18,fill=(27,11,56,240));D.text((22,26),t,font=f,fill='white',anchor='lm')
    return rgba(w+44,52,d)
def pill(t):
    w=int(F3.getlength(t))
    def d(D): D.rounded_rectangle((0,0,w+29,35),12,fill=(122,44,240,255));D.text((15,18),t,font=F3,fill=(255,255,255),anchor='lm')
    return rgba(w+30,36,d)
@functools.lru_cache(400)
def leg(ws,k):
    L=[F2.getlength(w)+12 for w in ws];T=int(sum(L))
    def d(D):
        D.rounded_rectangle((0,0,T+23,49),13,fill=(17,20,23,235));x=12
        for i,w in enumerate(ws):
            if i==k: D.rounded_rectangle((x-1,6,x+L[i]-1,43),9,fill=(255,210,46,255))
            D.text((x+6,25),w,font=F2,fill=(17,17,17) if i==k else 'white',anchor='lm');x+=L[i]
    return rgba(T+24,50,d)
B=Image.new('RGB',(PW+12,PH+12));
for y in range(PH+12): ImageDraw.Draw(B).line((0,y,PW+12,y),fill=tuple(int(a+(b-a)*y/(PH+12)) for a,b in zip((208,165,255),(98,28,196))))
B=(np.asarray(B,np.float32),np.asarray(MB,np.float32)[...,None]/255)
def aula(i,out,ate=None):
    a=A[i];d=json.load(open(f'n{i}.json'));Q=int(d['dur']*24)
    if ate:Q=min(Q,ate)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{N}x{N}','-r','24','-i','-','-i',f'n{i}.wav','-c:v','libx264','-threads','1','-preset','veryfast','-tune','animation','-crf','31','-pix_fmt','yuv420p','-g','120','-c:a','aac','-b:a','56k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    tp=topo(a['t']);L=d['L']
    for l in L:
        ws=l['tx'].split();pe=[len(w)+1.5+(3 if w[-1] in '.,!?:' else 0) for w in ws];s=sum(pe);t=l['i'];g=[];c=[];wd=0;l['w']=[]
        for w,q in zip(ws,pe):
            z=F2.getlength(w)+12
            if c and (wd+z>430 or len(c)>3): g.append(tuple(c));c=[];wd=0
            l['w'].append((t,t+q/s*(l['f']-l['i']),len(g),len(c)));c.append(w);wd+=z;t+=q/s*(l['f']-l['i'])
        g.append(tuple(c));l['g']=g;l['pl']=pill(l['rot']) if l['rot'] else None
    li=0
    for n in range(Q):
        t=n/24
        while li<len(L)-1 and t>=L[li+1]['i']-.15: li+=1
        l=L[li];e=0
        if l['i']<=t<l['f']: e=l['env'][min(len(l['env'])-1,int((t-l['i'])*24))]
        f=prof(a['prof'],min(3,int(e*3.4)),n%48).copy()
        cola(f,B,PX-6,PY-6);k=max(0,int((t-l['i'])*24));cf=clip(l['clip'],k);z=f[PY:PY+PH,PX:PX+PW];z[:]=(z*(1-MC)+cf*MC).astype(np.uint8)
        cola(f,tp,(N-tp[0].shape[1])//2,20)
        if l['pl']: cola(f,l['pl'],PX+(PW-l['pl'][0].shape[1])//2,PY+12)
        w=next((w for w in l['w'] if w[0]<=t<w[1]),None) or (l['w'][-1] if t>=l['f'] else l['w'][0]);o=leg(l['g'][w[2]],w[3]);cola(f,o,(N-o[0].shape[1])//2,N-92)
        p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    for i in map(int,sys.argv[2:]): aula(i,f'v{i}.mp4',int(sys.argv[1]) or None)
