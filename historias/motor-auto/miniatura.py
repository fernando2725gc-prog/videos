# Miniatura: python3 historias/motor-auto/miniatura.py -> salida/motor-auto/miniatura.jpg (+ _b)
# Fórmula "cómo funciona": texto que rompe un mito en amarillo + Explicador sorprendido + contraste + flecha roja.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
import escenas as E
out = os.path.join(ROOT, "salida", "motor-auto"); os.makedirs(out, exist_ok=True)

def dark(c, top=(0.10, 0.14, 0.30), bot=(0.03, 0.05, 0.12)):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def eng(phi):
    def f(cc):
        rgb(cc, (0.13, 0.15, 0.20)); cc.rectangle(-330, -380, 660, 760); cc.fill()
        E.engine(cc, 0, 300, 0.78, phi, 0.0)
    return f

# A: no explota
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c, (0.30, 0.12, 0.08), (0.08, 0.04, 0.04))
glow(c, 1400, 600, 600, (1.0, 0.70, 0.30), 0.45)
cutout(c, eng(388), 1400, 620, 600, 720, border=16, rot=0.04)
glow(c, 470, 600, 650, (0.55, 0.95, 1.0), 0.35)
face_cut(c, 470, 620, 250, rot=0.04, expr="shock", look=(1, -0.1), explicador=True)
arrow(c, [(780, 760), (900, 720), (1020, 700), (1180, 560)], color=HOT, w=24)
big_text(c, "NO EXPLOTA", 960, 150, 190, YELLOW, rot=-0.03)
tape_text(c, "100 POR SEGUNDO", 820, 975, 86, rot=0.02, seed=4)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: gasolina premium
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c)
glow(c, 1440, 540, 650, (1.0, 0.85, 0.45), 0.40)
face_cut(c, 1440, 580, 250, rot=-0.04, expr="terror", look=(-1, 0.1), explicador=True)
cutout(c, lambda cc: E.pump(cc, 0, 230, 1.05, "premium", (0.95, 0.80, 0.30), price="$$$"), 540, 620, 460, 600, border=16, rot=0.04)
ring(c, 540, 600, 280, 330, w=16, rot=-0.1)
big_text(c, "¿PREMIUM?", 620, 150, 190, YELLOW, rot=-0.03)
tape_text(c, "NO AYUDA", 620, 970, 120, rot=0.03, seed=5)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
