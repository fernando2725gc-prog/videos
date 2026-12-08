# Miniatura: python3 historias/mineros-atacama/miniatura.py  -> salida/mineros-atacama/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
tunnel_bg(c, 0.3, dim=0.2)
glow(c, 520, 600, 520, (1.0, 0.85, 0.5), 0.30)
helmet_light(c, 600, 380, 1.6, 0.25, a=0.25, length=900)
MINERS[3].draw(c, 520, 560, 1.9, 0.5, "surprised", look=(1, -0.2), arm_l=10, arm_r=20)
note_paper(c, 1420, 740, 0.62, -0.06, 0)
big_text(c, "700 m", 1320, 170, 200, (1.0, 0.92, 0.2), rot=-0.03)
big_text(c, "BAJO TIERRA", 1320, 370, 120, PAPER, rot=-0.03)
arrow(c, [(950, 880), (1060, 860), (1150, 820), (1210, 790)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "mineros-atacama"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
