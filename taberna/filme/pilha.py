import cv2,numpy as np
P={k:v.astype(np.float32)/255 for k,v in np.load('/tmp/claude-0/s/949155246429/scratchpad/cine/pecas.npz').items()}
ORD=['base','carne','queijo','bacon','tomate','cebola','alface','molho','topo']
DY=dict(base=0,carne=56,queijo=168,bacon=222,tomate=262,cebola=298,alface=394,molho=420,topo=420)
def warp(p,A,W,H): return cv2.warpAffine(p,A,(W,H),flags=cv2.INTER_AREA if A[0,0]<.7 else cv2.INTER_LINEAR,borderValue=(0,0,0,0))
def poe(im,q,som=0.):
    a=q[...,3:]
    if som>0:
        s=cv2.GaussianBlur(q[...,3],(0,0),9);s=np.roll(s,14,0);im=im*(1-som*s[...,None])
    return im*(1-a)+q[...,:3]*a
