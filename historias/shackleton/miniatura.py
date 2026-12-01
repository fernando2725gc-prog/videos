# Miniatura: python3 historias/shackleton/miniatura.py  -> salida/shackleton/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
polar_bg(c, 2.0, night=True, aurora=True)
glow(c, 1350, 560, 600, (0.6, 0.95, 0.8), 0.25)
ship(1).blit(c, 1350, 620, rot=-0.28, scale=1.25)
cracks(c, 1250, 700, 1.0, 3); cracks(c, 1450, 660, 0.9, 7)
for side in (-1, 1):
    for k in range(2): floe(520, 190, k * 7 + (side > 0)).blit(c, 1350 + side * (470 + k * 150), 800 + k * 80, rot=side * 0.2)
SHACK_B.draw(c, 1720, 860, 1.1, 0.5, "scared", look=(-1, -0.3))
snow(c, 1.0, 90, 0.7)
big_text(c, "28 HOMBRES", 520, 250, 170, (1.0, 0.85, 0.15), rot=-0.04)
big_text(c, "ATRAPADOS", 500, 450, 170, PAPER, rot=-0.04)
sticker(c, "y volvieron TODOS", 520, 680, 9, 0, style="orange", size=96, rot=0.03)
arrow(c, [(1010, 330), (1090, 360), (1120, 440), (1130, 540)], color=(0.95, 0.30, 0.22))
vignette(c, 0.45); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "shackleton"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
