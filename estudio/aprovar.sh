#!/bin/bash
# Uso: bash aprovar.sh nome   (so depois de conferir a folha e a capa) copia para ../videos, move na FILA.md, commit e push
cd "$(dirname "$0")"; k=$1; set -e
cp trab/$k/final.mp4 ../videos/aula-$k.mp4; cp trab/$k/capa.jpg ../ref/capa-aula-$k.jpg
python3 - $k <<'P'
import sys
L=open('FILA.md').read().split('\n'); b=[x for x in L if f'aula-{sys.argv[1]}.mp4 —' in x]; assert len(b)==1
L.remove(b[0]); i=[n for n,x in enumerate(L) if x.startswith('## Em produ')][0]
while not L[i-1].strip(): i-=1
L.insert(i,b[0]); open('FILA.md','w').write('\n'.join(L))
P
cd ..; git add estudio videos/aula-$k.mp4 ref/capa-aula-$k.jpg
git commit -qm "Aula pronta no estilo cinema: $k

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01YKGmZkCpFFZxdgzYXmgwoG"
git push -u origin claude/elegant-lamport-6vq6yt 2>&1 | tail -1; git status -sb | head -3
