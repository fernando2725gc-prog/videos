# Miniatura: python3 historias/cueva-tailandia/miniatura.py  -> salida/cueva-tailandia/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
cave_bg(c, 0.3, dark=0.15)
water(c, 0.5, 900, speed=20)
beam(c, 1250, 760, math.pi + 0.35, 900, 0.35, 0.35)
glow(c, 560, 560, 520, (1.0, 0.85, 0.5), 0.30)
BOYS[1].draw(c, 560, 560, 1.9, 0.5, "surprised", look=(1, -0.2), arm_l=20, arm_r=-10)
for k in range(3): BOYS[k + 3].draw(c, 120 + k * 110, 720, 0.6, k, "scared", look=(1, 0))
big_text(c, "9 DÍAS", 1420, 190, 210, (1.0, 0.92, 0.2), rot=-0.03)
big_text(c, "A OSCURAS", 1420, 390, 130, PAPER, rot=-0.03)
arrow(c, [(1500, 520), (1380, 600), (1200, 650), (1000, 640)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "cueva-tailandia"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
