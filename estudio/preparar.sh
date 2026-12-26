#!/bin/bash
# Prepara uma maquina nova (uma vez). Baixa vozes e bibliotecas publicas.
cd "$(dirname "$0")"; mkdir -p modelos
python3 -c "import bpy,sherpa_onnx,piper,librosa,skimage" 2>/dev/null || pip install -q bpy==5.3.1 sherpa-onnx piper-tts librosa soundfile scikit-image scipy pillow onnxruntime
fc-list | grep -q "Inter-ExtraBold" || (apt-get update -qq; apt-get install -y -qq fonts-inter ffmpeg libegl1 libgles2)
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for m in tts-models/kokoro-multi-lang-v1_0 tts-models/vits-piper-pt_BR-faber-medium asr-models/sherpa-onnx-whisper-small; do
  [ -d modelos/$(basename $m) ] || curl -sSL --retry 4 $B/$m.tar.bz2 | tar xj -C modelos &
done; wait; ls modelos
