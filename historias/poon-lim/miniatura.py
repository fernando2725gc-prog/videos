# Miniaturas de Poon Lim.
# A = fórmula v3 (océano ancho, balsa pequeña y sola, luz detrás, duración enorme): la que se sube.
# B = fórmula v2 (cara gigante con terror, balsa marcada, "IGNORADO"): para "Probar y comparar".
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "poon-lim"); os.makedirs(out, exist_ok=True)

# ---------- A: v3
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
sky(c, (0.98, 0.52, 0.25), (1.0, 0.84, 0.55), 610)
glow(c, 560, 520, 700, (1.0, 0.92, 0.65), 0.75)
sun(c, 560, 500, 140, (1.0, 0.95, 0.72))
ocean(c, 1.0, 610, (0.12, 0.30, 0.45), (0.03, 0.08, 0.16), rough=1.6, light=0.3)
E.on_raft(c, 0.0, 560, 820, 0.62, [(E.POON_R, 0, "scared", (1, -0.2), 20, -20)], rough=0.0)
for k in range(2): E.shark(c, 250 + k * 640, 900 + k * 40, 0.9, 0.0, fin_only=True, flip=k == 1)
for k, (x, y) in enumerate(((240, 260), (900, 200))): bird_draw(c, x, y, 0.35, 0.3 + k)
big_text(c, "133 DÍAS", 1380, 380, 230, YELLOW, rot=-0.03)
big_text(c, "SOLO EN EL MAR", 1380, 600, 104, PAPER, rot=-0.03, ow=18)
corner_tag(c)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B: v2
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
bg_burst(c, (0.20, 0.45, 0.65), (0.04, 0.10, 0.22))
glow(c, 560, 500, 520, (1.0, 0.85, 0.55), 0.45)
face_cut(c, 560, 600, 250, rot=-0.04, expr="terror", skin=(0.86, 0.66, 0.46), hair=HAIR_DARK, style="short",
         outfit=(0.80, 0.76, 0.64), look=(1, 0), sweat=True)
c.save(); E.freighter(c, 1420, 700, 0.62); c.restore()
ring(c, 1420, 640, 340, 170)
big_text(c, "133 DÍAS", 1400, 300, 170, YELLOW, rot=-0.03)
tape_text(c, "IGNORADO", 1400, 960, 100)
vignette(c, 0.3); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
