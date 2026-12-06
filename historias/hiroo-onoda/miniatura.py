# Miniatura: python3 historias/hiroo-onoda/miniatura.py  -> salida/hiroo-onoda/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
jungle_bg(c, 0.4, rays=True, dark=0.25)
glow(c, 520, 560, 520, (1.0, 0.85, 0.5), 0.30)
rifle(c, 560, 560, 2.2, -1.1)
ONODA.draw(c, 520, 600, 1.9, 0.5, "determined", look=(1, 0), arm_l=15, arm_r=20, flip=True)
calendar("AGOSTO", 15, 1945, RED).blit(c, 1480, 640, rot=0.06, scale=0.95)
stamp(c, "FIN", 1480, 930, 5, 0, size=110, rot=-0.12)
big_text(c, "29 AÑOS", 1300, 170, 190, (1.0, 0.92, 0.2), rot=-0.03)
big_text(c, "EN GUERRA", 1300, 360, 140, PAPER, rot=-0.03)
arrow(c, [(950, 820), (1080, 780), (1200, 720), (1290, 680)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "hiroo-onoda"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
