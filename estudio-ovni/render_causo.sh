# bash render_causo.sh <causo> : render 3D em 2 processos, monta, copia pro repo
k=$1; H=/tmp/claude-0/s/600753034898/scratchpad/hq; D=$H/trab/$k; cd $H
n=$(python3 -c "import roteiros;print(len(roteiros.CAUSOS['$k']['falas']))")
A=$(seq -s, 0 2 $((n-1))); B=$(seq -s, 1 2 $((n-1)))
python3 animar.py $k $A 2 540 960 4 > $D/animA.log 2>&1 &
python3 animar.py $k $B 2 540 960 4 > $D/animB.log 2>&1 &
wait
grep -hE "^OK|Error|Traceback" $D/animA.log $D/animB.log | tail -12
bash $H/fazer_anim.sh $k
mkdir -p /home/user/aprendacomido-vidios/videos/ovni && cp $D/final_anim.mp4 /home/user/aprendacomido-vidios/videos/ovni/caso-$k-animado.mp4 && echo COPIADO $k
