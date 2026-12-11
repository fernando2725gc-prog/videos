# Miniatura v2 (reemplazo para el video publicado): python3 historias/hiroo-onoda/miniatura_v2.py
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "hiroo-onoda"); os.makedirs(out, exist_ok=True)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
jungle_bg(c, 0.4, rays=True, dark=0.10)
glow(c, 520, 520, 700, (1.0, 0.88, 0.55), 0.50)
calendar("AGOSTO", 15, 1945, RED).blit(c, 1500, 700, rot=0.06, scale=1.15)
stamp(c, "FIN", 1500, 980, 5, 0, size=110, rot=-0.12)
face_cut(c, 520, 470, 250, rot=0.03, expr="duda", look=(1, 0), skin=SKIN, hair=HAIR_DARK, style="short", outfit=KHAKI, cap=OLIVE)
big_text(c, "29 AÑOS", 1350, 150, 190, YELLOW, rot=-0.03)
tape_text(c, "ESCONDIDO", 1350, 345, 120, rot=-0.03)
arrow(c, [(860, 560), (980, 520), (1120, 540), (1260, 620)], color=HOT)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_v2.jpg"))
