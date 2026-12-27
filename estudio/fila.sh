#!/bin/bash
# Uso: bash fila.sh nome1 nome2 ...  Gera em sequencia e continua de onde parou (pula o que ja tem final.mp4).
cd "$(dirname "$0")"
for k in "$@"; do
  [ -f trab/$k/final.mp4 ] && { echo "JA $k"; continue; }
  # quadro cortado no meio de uma queda: apaga os ilegiveis
  python3 - "$k" <<'P'
import sys,glob,os
from PIL import Image
F=sorted(glob.glob(f'trab/{sys.argv[1]}/q/*.png'),key=os.path.getmtime)[-12:]
for f in F:
    try: Image.open(f).load()
    except Exception: os.remove(f); print('refaz',f)
P
  [ -f trab/$k/capa.jpg ] && export CAPA_OK=1 || unset CAPA_OK
  bash fazer.sh $k
done; echo FILA-FIM
