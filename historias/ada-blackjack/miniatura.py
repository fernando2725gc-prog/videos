# Miniatura: python3 historias/ada-blackjack/miniatura.py -> salida/ada-blackjack/miniatura.jpg (+ miniatura_b.jpg)
# Fórmula v2: cara grande de Ada (protagonista mujer) + objeto clave + 3-4 palabras que no repiten el título.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "ada-blackjack"); os.makedirs(out, exist_ok=True)
ADA_F = dict(skin=ASKIN, hair=HAIR_DARK, style="long", outfit=PARKA, cap=(0.62, 0.46, 0.30))

# A: sola frente al oso
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
polar_bg(c, 0.0, night=True, aurora=True, horizon=760)
snow(c, 0.0, 80, 0.6)
glow(c, 540, 500, 700, (1.0, 0.82, 0.55), 0.45)
cutout(c, lambda cc: polar_bear().blit(cc, 0, 0, scale=1.6), 1420, 760, 860, 520, border=18)
ring(c, 1420, 740, 430, 260, w=18, rot=-0.08)
face_cut(c, 520, 470, 255, rot=0.04, expr="terror", look=(1, 0.2), **ADA_F)
big_text(c, "SOLA", 1400, 190, 230, YELLOW, rot=-0.04)
tape_text(c, "ATRAPADA", 1400, 400, 110, rot=-0.04)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: los cuatro que no volvieron (para "Probar y comparar")
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
polar_bg(c, 0.0, night=False, horizon=700)
snow(c, 0.0, 90, 0.7, wind=0)
glow(c, 1380, 480, 650, (1.0, 0.85, 0.60), 0.40)
for i, ch in enumerate(MEN): ch.draw(c, 260 + i * 130, 820 - i * 20, 0.55, 0.3 * i, "neutral", look=(-1, 0))
arrow(c, [(820, 900), (620, 960), (380, 960), (200, 900)], color=HOT)
face_cut(c, 1380, 470, 250, rot=-0.04, expr="llanto", look=(-1, 0.3), tears=True, **ADA_F)
big_text(c, "4 HOMBRES", 560, 190, 170, YELLOW, rot=0.03)
tape_text(c, "NO VOLVIERON", 560, 390, 100, rot=0.03, seed=5)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
