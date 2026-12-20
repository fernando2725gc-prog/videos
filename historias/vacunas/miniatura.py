# Miniatura: python3 historias/vacunas/miniatura.py -> salida/vacunas/miniatura.jpg (+ _b)
# Fórmula "cómo funciona": texto que rompe un mito en amarillo + Explicador sorprendido + contraste + flecha roja.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
import escenas as E
out = os.path.join(ROOT, "salida", "vacunas"); os.makedirs(out, exist_ok=True)

def dark(c, top=(0.10, 0.14, 0.30), bot=(0.03, 0.05, 0.12)):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def vac_and_virus(cc):
    rgb(cc, (0.93, 0.96, 1.0)); cc.rectangle(-330, -330, 660, 660); cc.fill()
    E.syringe(cc, -150, 60, 0.62, 0.35, rot=0.5)
    E.virus(cc, 120, -30, 135, 1.1, mood="angry")

# A: no mata virus
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c, (0.08, 0.22, 0.30), (0.02, 0.06, 0.10))
glow(c, 1400, 600, 620, (1.0, 0.45, 0.45), 0.40)
cutout(c, vac_and_virus, 1400, 620, 620, 620, border=16, rot=0.04)
glow(c, 470, 600, 650, (0.55, 0.95, 1.0), 0.35)
face_cut(c, 470, 620, 250, rot=0.04, expr="shock", look=(1, -0.1), explicador=True)
arrow(c, [(780, 760), (900, 720), (1030, 690), (1180, 580)], color=HOT, w=24)
big_text(c, "NO MATA VIRUS", 960, 150, 180, YELLOW, rot=-0.03)
tape_text(c, "¿ENTONCES?", 760, 975, 110, rot=0.02, seed=4)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: la vaca de 1796
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c, (0.30, 0.20, 0.10), (0.08, 0.05, 0.03))
glow(c, 1440, 560, 650, (1.0, 0.85, 0.45), 0.40)
face_cut(c, 1440, 600, 250, rot=-0.04, expr="shock", look=(-1, 0.1), explicador=True)
cutout(c, lambda cc: (rgb(cc, (0.62, 0.82, 0.95)), cc.paint(), E.cow(cc, -20, 0, 1.05, 0.3)), 560, 620, 640, 520, border=16, rot=0.04)
ring(c, 560, 600, 340, 290, w=16, rot=-0.1)
big_text(c, "1796", 560, 160, 200, YELLOW, rot=-0.03)
tape_text(c, "UNA VACA", 620, 980, 120, rot=0.03, seed=5)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
