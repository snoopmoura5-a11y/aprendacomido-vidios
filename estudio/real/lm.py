import mediapipe as mp,numpy as np,cv2
from mediapipe.tasks.python import vision,BaseOptions
im=cv2.imread('../b2.jpg');x0,y0=503,380;c=im[y0:y0+720,x0:x0+530]
r=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='face.task'))).detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB)))
L=np.array([[p.x*530+x0,p.y*720+y0] for p in r.face_landmarks[0]]);np.save('lm.npy',L);print(L.shape)
up=[78,191,80,81,82,13,312,311,310,415,308];lo=[78,95,88,178,87,14,317,402,318,324,308]
print('up',L[up].round(0).tolist());print('lo',L[lo].round(0).tolist());print('queixo',L[152])
k=3;m=cv2.resize(im[820:1000,640:900],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
for i in up: cv2.circle(m,tuple(np.int32((L[i]-[640,820])*5)),5,(0,255,0),-1)
for i in lo: cv2.circle(m,tuple(np.int32((L[i]-[640,820])*5)),5,(0,0,255),-1)
e=cv2.resize(im[660:760,630:890],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
for i in [33,246,161,160,159,158,157,173,133,362,398,384,385,386,387,388,466,263]: cv2.circle(e,tuple(np.int32((L[i]-[630,660])*5)),4,(0,255,0),-1)
for i in [7,163,144,145,153,154,155,382,381,380,374,373,390,249]: cv2.circle(e,tuple(np.int32((L[i]-[630,660])*5)),4,(0,0,255),-1)
cv2.imwrite('lm.png',np.vstack([m,e]))
