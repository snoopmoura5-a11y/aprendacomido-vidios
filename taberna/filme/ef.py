"""efeitos.py queda m|d  -> video da abertura ;  efeitos.py fogo -> video da chapa"""
import numpy as np,cv2,sys,subprocess,json,math
cv2.setNumThreads(1)
def ruido(w,h,oct=5,s=0,base=4):
    r=np.random.default_rng(s);o=np.zeros((h,w),np.float32);a=1
    for k in range(oct):
        g=base*2**k;gy=max(2,int(g*h/w));m=r.random((gy,g)).astype(np.float32);m=np.pad(m,2,'wrap');b=cv2.resize(m,None,fx=w/g,fy=h/gy,interpolation=cv2.INTER_CUBIC);px,py=round(2*w/g),round(2*h/gy);o+=a*b[py:py+h,px:px+w];a*=.5
    return (o-o.min())/(o.max()-o.min())
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def grava(q,saida,w,h,fps,crf,audio=None):
    c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-']+(['-i',audio] if audio else [])+['-c:v','libx264','-preset','slow','-profile:v','main','-crf',str(crf),'-maxrate','3500k','-bufsize','5000k','-pix_fmt','yuv420p','-g','24']+(['-c:a','aac','-b:a','112k','-shortest'] if audio else [])+['-movflags','+faststart',saida];p=subprocess.Popen(c,stdin=subprocess.PIPE)
    for x in q: p.stdin.write((np.clip(x,0,1)*255+.5).astype('uint8').tobytes())
    p.stdin.close();p.wait()
class Fagulhas:
    def __init__(s,n,x,y,vx,vy,t0,vida,sd):
        r=np.random.default_rng(sd);s.n=n;s.x=r.uniform(*x,n);s.y=r.uniform(*y,n);s.vx=r.uniform(*vx,n);s.vy=r.uniform(*vy,n);s.t0=r.uniform(*t0,n);s.v=r.uniform(*vida,n);s.f=r.uniform(0,6.3,n);s.r=r.uniform(.8,2.6,n)
    def des(s,im,t,laco=None):
        L=np.zeros_like(im);h,w=im.shape[:2]
        for i in range(s.n):
            d=t-s.t0[i]
            if laco: d%=laco
            if d<0 or d>s.v[i]: continue
            u=d/s.v[i];px=lambda d:(s.x[i]+s.vx[i]*d*(1-.25*u)+math.sin(d*7+s.f[i])*7,s.y[i]-s.vy[i]*d+60*d*d*.3);a=px(d);b=px(max(0,d-.03));k=(1-u)**.8*min(1,d*14)
            cv2.line(L,tuple(int(q*16) for q in a),tuple(int(q*16) for q in b),(.18*k,.55*k,1.0*k),max(1,int(round(s.r[i]))),cv2.LINE_AA,4)
        return im+L*1.25+cv2.GaussianBlur(L,(0,0),5)*2.2
