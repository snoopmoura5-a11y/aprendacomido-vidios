#!/bin/bash
# Uso: bash fazer.sh <causo> [pular_render]  -> trab/<causo>/final.mp4
cd "$(dirname "$0")"; K=$1; D=trab/$K; mkdir -p $D
[ -n "$2" ] || python3 quadros.py $K 1150 1330 26 > $D/render.log 2>&1 || { echo ERRO render; tail $D/render.log; exit 1; }
python3 voz.py $K > $D/voz.log 2>&1 || { echo ERRO voz; tail $D/voz.log; exit 1; }
python3 audio.py $K > $D/audio.log 2>&1 || { echo ERRO audio; tail $D/audio.log; exit 1; }
N=$(python3 -c "import json;print(int(json.load(open('$D/tempos.json'))['dur']*30))"); Q=$((N/4))
for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : (i+1)*Q )); python3 montar.py $K $a $b > $D/m$i.log 2>&1 & done; wait
ls $D/v_*.mp4 | sort | sed 's/^/file /;s#trab/[^/]*/##' > $D/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $D/final.mp4
ffmpeg -v error -y -i $D/final.mp4 -vf "fps=1/4,scale=180:-1,tile=9x2" -frames:v 1 $D/folha.jpg
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of csv=p=0 $D/final.mp4; ls -la $D/final.mp4; echo PRONTO $K
