#!/bin/bash
# Prepara o motor num ambiente novo. Uso: bash motor/preparar.sh
set -e
cd "$(dirname "$0")"
mkdir -p ~/.fonts && cp fontes/*.otf ~/.fonts/ && fc-cache -f
python3 -c "import numpy,scipy,cv2,cairocffi" 2>/dev/null || pip install --break-system-packages -q numpy scipy opencv-python-headless cairocffi
gcc -O3 -march=native -ffast-math -shared -fPIC v2/fx.c -o v2/fx.so -lm
gcc -O3 -march=native -shared -fPIC v2/bn.c -o v2/bn.so -lm
mkdir -p v2/seg buraco/seg neutrino/seg
echo pronto
