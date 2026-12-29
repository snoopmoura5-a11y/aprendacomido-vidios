cd "$(dirname "$0")"; N=$(python3 -c "import cenas;print(cenas.N)"); : > l.txt
for i in 0 1 2 3; do echo "file p$i.mp4" >> l.txt; python3 cenas.py v $((N*i/4)) $((N*(i+1)/4)) p$i.mp4 & done; wait
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 final.mp4; ls -la final.mp4; echo N $N
