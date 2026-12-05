# Miniatura: python3 historias/avion/miniatura.py  -> salida/avion/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
sky(c, 0, (0.20, 0.45, 0.85), (0.70, 0.86, 0.98))
cloud(c, 300, 820, 1.6, 0.8); cloud(c, 1700, 900, 1.4, 0.8)
glow(c, 1250, 520, 650, (1.0, 0.95, 0.7), 0.35)
plane(c, 1250, 540, 1.45, 0.3, rot=-0.12, gear=False)
force(c, 1230, 470, 0, -200, ORANGE, None, 1.0, w=40)
GUIA.draw(c, 330, 640, 1.8, 0.5, mood="surprised", look=(1, -0.3), arm_r=115, arm_l=30)
big_text(c, "400 TONELADAS", 1150, 150, 150, (1.0, 0.92, 0.2), rot=-0.03)
big_text(c, "¿CÓMO VUELA?", 1180, 960, 160, PAPER, rot=-0.03)
arrow(c, [(600, 600), (690, 560), (780, 545), (860, 550)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "avion"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
