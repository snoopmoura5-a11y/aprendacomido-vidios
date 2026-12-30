import cv2,numpy as np,subprocess,sys
e,s,w,h,ini,x,fps,crf=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:9])
c=cv2.VideoCapture(e);F=[]
while 1:
    o,f=c.read()
    if not o: break
    F.append(f)
F=F[ini:];n=len(F)-x; G=[]
for i in range(n):
    f=F[i].astype(np.float32)
    if i<x: a=(i+1)/(x+1);a=a*a*(3-2*a);f=f*a+F[n+i].astype(np.float32)*(1-a)
    f=cv2.resize(f,(w,h),interpolation=cv2.INTER_LANCZOS4);f=f+(f-cv2.GaussianBlur(f,(0,0),1.4))*.45; G.append(np.clip(f,0,255).astype('uint8'))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r {fps} -i - -c:v libx264 -preset slow -crf {crf} -maxrate 3000k -bufsize 4500k -pix_fmt yuv420p -movflags +faststart {s}.mp4',shell=True,stdin=subprocess.PIPE);p.stdin.write(b''.join(g.tobytes() for g in G));p.stdin.close();p.wait()
cv2.imwrite(s+'.webp',G[0],[cv2.IMWRITE_WEBP_QUALITY,78]);print(n,n/fps)
