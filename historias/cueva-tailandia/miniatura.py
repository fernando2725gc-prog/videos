# Miniatura: python3 historias/cueva-tailandia/miniatura.py  -> salida/cueva-tailandia/miniatura.jpg (+ miniatura_b.jpg)
# Fórmula v2 (kit/miniatura.py): cara grande recortada + objeto clave + 3-4 palabras.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "cueva-tailandia"); os.makedirs(out, exist_ok=True)
BOY = dict(skin=KSKIN, hair=HAIR_DARK, style="short", outfit=JERSEY)

# A: el momento en que llega la luz
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
cave_bg(c, 0.3, dark=0.05)
glow(c, 560, 520, 700, (1.0, 0.85, 0.45), 0.55)
beam(c, 1500, 330, math.pi - 0.2, 1100, 0.45, 0.30)
water(c, 0.5, 960, speed=20)
diver(c, 1560, 640, 1.25, 0.5, ang=math.pi)
face_cut(c, 540, 470, 250, rot=0.04, expr="shock", look=(1, -0.3), tears=True, **BOY)
big_text(c, "9 DÍAS", 1360, 175, 220, YELLOW, rot=-0.04)
tape_text(c, "A OSCURAS", 1360, 385, 118, rot=-0.04)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: el agua subía (para "Probar y comparar" de YouTube)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
cave_bg(c, 0.3, dark=0.0)
glow(c, 1300, 480, 650, (0.55, 0.85, 1.0), 0.40)
face_cut(c, 1300, 520, 250, rot=-0.04, expr="terror", look=(-1, -0.2), sweat=True, **BOY)
water(c, 0.5, 880, speed=20)
big_text(c, "12 NIÑOS", 520, 210, 190, YELLOW, rot=0.03)
tape_text(c, "ATRAPADOS", 520, 410, 120, rot=0.03, seed=5)
arrow(c, [(560, 560), (640, 700), (800, 820), (1000, 860)], color=HOT)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
