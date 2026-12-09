# Miniatura: python3 historias/central-nuclear/miniatura.py  -> salida/central-nuclear/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
landscape(c, 0.3, sky=(0.50, 0.75, 0.95), ground=300)
glow(c, 1350, 500, 560, (1.0, 0.95, 0.8), 0.35)
cooling_tower(c, 1350, 1000, 1.25, 2.0, steam=1.0)
cooling_tower(c, 1760, 1000, 0.95, 4.0, steam=1.0)
GUIA.draw(c, 400, 600, 1.9, 0.5, mood="surprised", look=(1, -0.3), arm_r=110, arm_l=30)
big_text(c, "NO ES HUMO", 1100, 150, 170, (1.0, 0.95, 0.25), rot=-0.03)
big_text(c, "¿ENTONCES QUÉ?", 1150, 960, 120, PAPER, rot=-0.02)
arrow(c, [(720, 470), (860, 420), (1000, 380), (1120, 360)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "central-nuclear"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
