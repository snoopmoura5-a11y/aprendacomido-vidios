#!/bin/bash
# Uso: bash fazer.sh <nome do roteiro>   ->  trab/<nome>/final.mp4, capa.jpg, folha.jpg
cd "$(dirname "$0")"; export V=$1; D=trab/$V; mkdir -p $D/q
[ -f $D/t.json ] || python3 voz.py > $D/voz.log 2>&1 || { echo ERRO voz; tail -5 $D/voz.log; exit 1; }
tail -1 $D/voz.log
python3 audio.py && { [ -n "$CAPA_OK" ] || { python3 capa3d.py > $D/capa.log 2>&1 && python3 capa.py; }; } || { echo ERRO capa/audio; tail -5 $D/capa.log; exit 1; }
python3 - <<'P'
import json,os,shutil,math
K=os.environ['V']; b=json.load(open(f'trab/{K}/t.json')); j=math.ceil((b['PH'][-1][0]-.10)*24); c=sorted(os.listdir('cta')) if os.path.isdir('cta') else []
if c:
    for n in range(int(b['dur']*24)+40-j): shutil.copy('cta/'+c[min(n,len(c)-1)],f'trab/{K}/q/{j+n:05d}.webp')
P
for i in 0 1 2 3; do TH=1 python3 anim.py $i 4 > $D/r$i.log 2>&1 & done; wait
N=$(python3 -c "import timing as t;print(t.N+18)"); H=$((N/2))
python3 comp.py v 0 $H $D/a.mp4 & python3 comp.py v $H $N $D/b.mp4 & wait
printf "file a.mp4\nfile b.mp4\n" > $D/l.txt
ffmpeg -v error -y -f concat -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v copy -af adelay=750:all=1,loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $D/final.mp4
ffmpeg -v error -y -i $D/final.mp4 -vf "fps=1/2.4,scale=150:-1,tile=17x1" -frames:v 1 $D/folha.jpg
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $D/final.mp4; ls -la $D/final.mp4; echo PRONTO $V
