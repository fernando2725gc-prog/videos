#!/bin/bash
# Instala lo necesario para producir videos (idempotente)
set -e
cd "$(dirname "$0")"
pip install -q pycairo numpy scipy pillow edge-tts cairosvg 2>&1 | grep -v -i warning || true
mkdir -p ~/.fonts && cp -n assets/fonts/*.ttf ~/.fonts/ 2>/dev/null || true
fc-cache -f >/dev/null 2>&1 || true
python3 -c "import cairo, numpy, scipy, edge_tts; print('listo: dependencias instaladas')"
