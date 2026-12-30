import cv2,numpy as np
I=cv2.imread('expl-1.png');h,w=I.shape[:2];H=cv2.cvtColor(I,cv2.COLOR_BGR2HSV)
def poly(p): m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],255);return m>0
# regiao de cada peca (de tras para frente nao importa: disputa por grabCut com sementes)
R=dict(
 topo=[(100,215),(110,130),(180,75),(330,62),(480,80),(560,170),(560,235),(520,255),(450,215),(330,200),(200,205),(130,250)],
 molho=[(128,280),(130,225),(200,196),(330,192),(460,205),(526,245),(524,290),(490,285),(455,245),(400,268),(300,270),(240,240),(180,262)],
 alface=[(50,330),(50,240),(130,262),(245,232),(300,250),(340,222),(395,220),(415,262),(450,240),(500,285),(570,245),(612,290),(600,350),(520,395),(440,362),(370,325),(290,345),(235,370),(130,395)],
 cebola=[(150,440),(160,350),(240,350),(300,318),(420,330),(480,365),(535,420),(520,475),(430,472),(330,470),(180,465)],
 tomate=[(125,520),(130,475),(230,464),(400,455),(552,480),(545,545),(430,548),(330,568),(190,566),(120,545)],
 bacon=[(68,570),(160,556),(200,563),(300,562),(350,556),(480,565),(590,580),(588,640),(500,680),(400,640),(230,640),(80,640)],
 queijo=[(105,728),(200,655),(330,650),(480,670),(556,715),(552,748),(440,726),(385,765),(327,804),(260,735)],
 carne=[(112,850),(125,800),(260,770),(400,768),(530,800),(548,880),(520,925),(440,945),(230,948),(130,915)],
 base=[(100,960),(190,928),(320,948),(470,928),(556,965),(556,1040),(500,1085),(330,1096),(150,1080),(100,1020)])
lum=I.max(2);sat=H[...,1]
def gc(m,extra=None,it=6):
    # sementes: interior da regiao clara = frente; fora = fundo
    g=np.full((h,w),cv2.GC_BGD,np.uint8);g[m]=cv2.GC_PR_FGD;er=cv2.erode(m.astype(np.uint8),np.ones((15,15)))>0
    g[m&(lum<26)]=cv2.GC_PR_BGD;g[er&(lum>70)]=cv2.GC_FGD
    if extra is not None: g[m&extra]=cv2.GC_BGD
    ys,xs=np.where(m);y0,y1=max(0,ys.min()-25),min(h,ys.max()+25);x0,x1=max(0,xs.min()-25),min(w,xs.max()+25)
    a=np.zeros((1,65));b=np.zeros((1,65));q=g[y0:y1,x0:x1].copy();cv2.grabCut(I[y0:y1,x0:x1],q,None,a,b,it,cv2.GC_INIT_WITH_MASK);o=np.zeros((h,w),bool);o[y0:y1,x0:x1]=(q==1)|(q==3);return o
hue=H[...,0].astype(int);verde=(hue>28)&(hue<85)&(sat>70);roxo=((hue>135)&(hue<176))
M={}
for k,p in R.items():
    m=poly(p);ex=None
    if k=='molho': ex=verde|(lum<60)
    if k=='topo': ex=verde
    if k=='alface': ex=(((hue<14)|(hue>170))&(sat>70)&(lum>90))
    M[k]=gc(m,ex)
M['topo']&=~M['molho'];M['alface']&=~M['molho'];M['alface']|=poly([(330,268),(330,240),(350,226),(390,226),(400,268)])&verde;M['cebola']&=~M['alface'];M['tomate']&=~M['cebola'];M['carne']&=~M['queijo'];M['base']&=~M['carne']
def limpa(m,fecha=9):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));m=np.isin(l,[i for i in range(1,n) if s[i,4]>max(120,.02*m.sum())]);return m

Z=dict(np.load('masc.npz')) if 0 else {k:limpa(m) for k,m in M.items()}
S={}
for k,m in Z.items():
    m8=m.astype(np.uint8);a=cv2.GaussianBlur(cv2.erode(m8,np.ones((3,3))).astype(np.float32),(0,0),1.0)
    # cor da borda puxada de dentro (sem franja escura)
    dentro=cv2.erode(m8,np.ones((5,5)));c=cv2.inpaint(I,((1-dentro)&cv2.dilate(m8,np.ones((9,9)))).astype(np.uint8),3,cv2.INPAINT_TELEA) if k!='carne' else I.copy()
    c=np.where((dentro>0)[...,None],I,c);S[k]=np.dstack([c.astype(np.float32),a*255]).clip(0,255).astype(np.uint8)
np.savez_compressed('pecas.npz',**S)
