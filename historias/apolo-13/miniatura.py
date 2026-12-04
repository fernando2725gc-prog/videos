# Miniatura: python3 historias/apolo-13/miniatura.py  -> salida/apolo-13/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
space_bg(c, 0.3)
earth(c, 1700, 980, 300, 0.3)
glow(c, 1300, 420, 500, (1.0, 0.35, 0.15), 0.30)
spacecraft(c, 1320, 430, 1.5, 0.3, rot=-0.15, damaged=True)
gas_cloud(c, 1430, 380, 0.6, amt=1.0, n=20)
LOVELL.draw(c, 430, 640, 1.55, 0.5, "scared", look=(1, -0.2), arm_l=40, arm_r=-30)
big_text(c, "SIN OXÍGENO", 1150, 150, 150, (1.0, 0.85, 0.15), rot=-0.03)
big_text(c, "APOLO 13", 1080, 930, 170, PAPER, rot=-0.03)
arrow(c, [(1180, 640), (1270, 600), (1350, 520), (1400, 440)], color=(0.95, 0.25, 0.20))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "apolo-13"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
