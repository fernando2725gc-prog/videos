# Prueba de la fórmula v3 (benchmarking 2026-12-13): escena ancha + duración enorme + etiqueta "HISTORIA REAL".
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "ada-blackjack"); os.makedirs(out, exist_ok=True)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
polar_bg(c, 0.0, night=True, aurora=True, horizon=640)
sea(c, 0.0, y=760, rough=1.6)
for i, (x, y, w) in enumerate(((180, 800, 260), (1500, 830, 320), (1180, 900, 200))):
    floe(w, 60, i + 3).blit(c, x, y, scale=1.0)
glow(c, 640, 560, 520, (1.0, 0.80, 0.50), 0.35)
tent().blit(c, 820, 700, scale=0.55)
ada_on_tower(c, 0.0, x=560, base=760, s=0.55, expr="scared", look=(1, -0.1))
snow(c, 0.0, 120, 0.7)
big_text(c, "2 AÑOS", 1360, 300, 250, YELLOW, rot=-0.03)
big_text(c, "EN EL HIELO", 1360, 520, 120, PAPER, rot=-0.03, ow=18)
corner_tag(c)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_v3.jpg"))
