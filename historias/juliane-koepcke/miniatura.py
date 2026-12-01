# Miniatura: python3 historias/juliane-koepcke/miniatura.py  -> salida/juliane-koepcke/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, 0.95, 0.42, 0.12); g.add_color_stop_rgb(0.55, 0.55, 0.12, 0.10); g.add_color_stop_rgb(1, 0.08, 0.18, 0.12)
c.set_source(g); c.paint()
glow(c, 1350, 300, 520, (1, 0.9, 0.5), 0.55)
for hx, rot in ((1130, 0.35), (1640, -0.4)):
    c.save(); c.rectangle(0 if hx < 1400 else 1400, 0, 1400 if hx < 1400 else 520, 1080); c.clip()
    plane_paper().blit(c, hx, 230 + (60 if hx > 1400 else 0), rot=rot, scale=1.0); c.restore()
bolt_paper().blit(c, 1400, 120, rot=0.25, scale=1.3)
for i in range(12): tree_paper(i % 2, (0.10, 0.30, 0.18)).blit(c, i * 175 - 40, 1150, scale=1.5)
seated(c, JULIANE, 1450, 800, 2.75, 0.5, expr="scared", look=(-0.5, 0.6), rot=-0.18)
big_text(c, "CAYÓ", 430, 250, 210, (1.0, 0.85, 0.15), rot=-0.05)
big_text(c, "3.000 m", 450, 490, 205, PAPER, rot=-0.05)
sticker(c, "Y SOBREVIVIÓ", 450, 740, 9, 0, style="orange", size=110, rot=0.03)
arrow(c, [(820, 380), (960, 300), (1080, 330), (1160, 400)])
vignette(c, 0.45); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "juliane-koepcke"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
