#!/bin/bash
# Instala Chatterbox TTS (CPU) en un entorno aparte. Tarda ~5 min y ocupa ~3 GB.
set -e
V=/home/user/venv-chatterbox
[ -x $V/bin/python ] && $V/bin/python -c "import chatterbox" 2>/dev/null && { echo "chatterbox ya instalado"; exit 0; }
python3 -m venv $V
$V/bin/pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
$V/bin/pip install -q chatterbox-tts
echo "chatterbox listo"
