# depois dos renders: monta videos e imagens finais dentro do site
cd "$(dirname "$0")"; R=/home/user/aprendacomido-vidios/taberna; mkdir -p $R/i $R/v $R/p
python3 efeitos.py queda m & python3 efeitos.py queda d & python3 efeitos.py fogo & wait
python3 - <<'P'
import cv2,json,os,glob
R='/home/user/aprendacomido-vidios/taberna/';Q=cv2.IMWRITE_WEBP_QUALITY
for f in glob.glob('c_*.png'): cv2.imwrite(R+'i/'+f[2:-4]+'.webp',cv2.imread(f),[Q,82])
cv2.imwrite(R+'i/salao.webp',cv2.imread('sbd.png'),[Q,80]); cv2.imwrite(R+'i/mesa.webp',cv2.imread('sfd.png',-1),[Q,82])
for f in glob.glob('p/*.png'): cv2.imwrite(R+f[:-4]+'.webp',cv2.imread(f,-1),[Q,76])
d=open(R+'dados.js').read().split('// altura')[0]; open(R+'dados.js','w').write(d+'// altura de cada camada no hambúrguer aberto (não mexer)\nconst ALT = '+json.dumps([round(x,3) for x in json.load(open('p.json'))])+';\n')
P
cp queda-?.mp4 fogo.mp4 brasa.mp3 $R/v/; cp final-?.webp fogo.webp $R/i/; du -sh $R/v/* $R/i $R/p; echo PRONTO
