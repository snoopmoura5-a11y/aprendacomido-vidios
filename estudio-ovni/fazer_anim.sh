#!/bin/bash
# bash fazer_anim.sh <causo>  — depois que os quadros 3D existem: monta 4 pedaços, junta e põe o áudio.
k=$1; H=/tmp/claude-0/s/600753034898/scratchpad/hq; D=${DIRK:-$H/trab/$k}; cd $H
dur=$(python3 -c "import json;print(json.load(open('$D/tempos.json'))['dur'])")
rm -f $D/va_*.mp4
for c in 0 1 2 3; do
  a=$(python3 -c "print(round($dur*$c/4,3))"); b=$(python3 -c "print(round($dur*($c+1)/4,3))")
  python3 montar_anim.py $k $a $b > $D/ma$c.log 2>&1 &
done; wait
ls $D/va_*.mp4 | sort | sed "s/^/file '/;s/$/'/" > $D/la.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/la.txt -i $D/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $D/final_anim.mp4
echo PRONTO_ANIM $k
