import cv2,numpy as np
R='/home/user/aprendacomido-vidios/taberna/i/';Q=cv2.IMWRITE_WEBP_QUALITY
def luz(a,g=1.35): a=a.astype(np.float32)/255; a=1-np.exp(-a*g*1.15); a=np.clip((a**.97)*1.13,0,1); return (a*255).astype('uint8')
# recorte (x0,y0,x1,y1 em fracao) por foto 640x800
C=dict(simples=(.10,.22,.94,.98),tudo=(.10,.16,.94,.93),tudao=(.04,.10,.98,.95),duplo=(.10,.20,.94,.97),combo=(0,.10,1,1),bfritas=(.10,.24,1,1),casal=(0,.10,1,1),salada=(.10,.16,.94,.93),bacon=(.10,.16,.94,.93),cebola=(.10,.16,.94,.93),especial=(.10,.16,.94,.93),copo=(.0,.06,1,1))
for k,(a,b,c,d) in C.items():
    m=cv2.imread(k+'-1.png');h,w=m.shape[:2]
    if k in('copo','casal'): # bebida gelada nao solta vapor
        f=cv2.GaussianBlur(cv2.medianBlur(m,75),(0,0),12).astype(np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        cx,cy,rx,ry=(.55,.185,.17,.125) if k=='copo' else (.76,.235,.10,.085)
        a_=np.clip(1.5-1.5*(((xx/w-cx)/rx)**2+((yy/h-cy)/ry)**2)**1.0,0,1)[...,None];a_*=(yy<(.293 if k=='copo' else .312)*h)[...,None];a_=cv2.GaussianBlur(a_,(0,0),3)[...,None];m=(m*(1-a_)+f*a_).astype('uint8')
    x=m[int(b*h):int(d*h),int(a*w):int(c*w)];tw=540;x=cv2.resize(x,(tw,int(x.shape[0]*tw/x.shape[1])),interpolation=cv2.INTER_CUBIC);cv2.imwrite(R+k+'.webp',luz(x),[Q,80])
cv2.imwrite(R+'fundo.webp',luz(cv2.resize(cv2.imread('mesa-1.png'),(480,864))),[Q,70]);cv2.imwrite(R+'critica.webp',cv2.imread('hero-1.png'),[Q,78])
