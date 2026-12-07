# Miniatura: python3 historias/microondas/miniatura.py  -> salida/microondas/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
bg_warm(c, (0.99, 0.62, 0.30), floor=None)
glow(c, 1300, 620, 620, (1.0, 0.85, 0.3), 0.45)
def ins(ctx, cx, cy, sc):
    for k in range(5):
        molecule(ctx, cx - 140 * sc + k * 70 * sc, cy - 60 * sc + 25 * sc * math.sin(k * 1.7), 0.42 * sc, k * 1.3)
    bowl(ctx, cx, cy + 30 * sc, 0.8 * sc, 0.4, hot_edge=1.0)
microwave(c, 1300, 640, 1.2, 0.4, on=True, inside=ins, timer="0:30", xray=0.95)
GUIA.draw(c, 400, 640, 1.9, 0.5, mood="surprised", look=(1, -0.2), arm_r=100, arm_l=30)
big_text(c, "SIN FUEGO", 1180, 150, 170, (1.0, 0.95, 0.25), rot=-0.03)
big_text(c, "¿CÓMO CALIENTA?", 1180, 980, 130, PAPER, rot=-0.02)
arrow(c, [(700, 500), (780, 530), (840, 570), (880, 620)], color=(0.95, 0.20, 0.18))
vignette(c, 0.40); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "microondas"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
