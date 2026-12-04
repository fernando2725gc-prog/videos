# Miniatura: python3 historias/aire-acondicionado/miniatura.py  -> salida/aire-acondicionado/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
bg_warm(c, (0.99, 0.62, 0.30), floor=None)
glow(c, 1380, 600, 600, (1.0, 0.35, 0.15), 0.35)
sun(c, 1780, 120, 80, 0.3)
outdoor(c, 1350, 640, 1.45, 0.4, hot=0.0)
for k in range(4):
    c.save(); c.translate(1130 + k * 150, 400); c.scale(2.2, 2.2)
    heat_waves(c, 0, 0, 0.25 + k * 0.23, n=2, h=110, alpha=1.0); c.restore()
GUIA.draw(c, 470, 640, 1.9, 0.5, mood="surprised", look=(1, -0.2), arm_r=100, arm_l=30, sweat=True)
big_text(c, "AIRE CALIENTE", 1180, 150, 150, (1.0, 0.92, 0.2), rot=-0.03)
big_text(c, "¿POR QUÉ?", 1050, 960, 170, PAPER, rot=-0.03)
arrow(c, [(860, 520), (930, 560), (980, 610), (1010, 660)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "aire-acondicionado"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
