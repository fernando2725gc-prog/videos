# Miniatura: python3 historias/pantalla-tactil/miniatura.py -> salida/pantalla-tactil/miniatura.jpg (+ _b)
# Fórmula "cómo funciona": texto que rompe un mito en amarillo + Explicador sorprendido + contraste + flecha roja.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
import escenas as E
phone, grid, finger = E.phone, E.grid, E.finger
out = os.path.join(ROOT, "salida", "pantalla-tactil"); os.makedirs(out, exist_ok=True)

def dark(c, top=(0.10, 0.14, 0.30), bot=(0.03, 0.05, 0.12)):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def phone_with(extra):
    def f(cc):
        phone(cc, 0, 0, 1.0, 0.0, inner=lambda k, w, h: chat_screen(k, w, h, 0.0, n=3))
        extra(cc)
    return f

# A: ¿una salchicha? sí funciona
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c)
glow(c, 470, 560, 700, (0.55, 0.95, 1.0), 0.40)
face_cut(c, 460, 580, 250, rot=0.04, expr="shock", look=(1, -0.2), explicador=True)
glow(c, 1400, 640, 420, (1.0, 0.85, 0.5), 0.35)
cutout(c, phone_with(lambda cc: (sausage(cc, 30, -40, 0.9, rot=0.25), tap_rings(cc, 30, -40, 0.3))), 1400, 660, 420, 760, border=16, rot=0.05)
arrow(c, [(1000, 640), (1080, 600), (1160, 600), (1250, 620)], color=HOT, w=24)
big_text(c, "¿SALCHICHA?", 1180, 160, 170, YELLOW, rot=-0.03)
tape_text(c, "SÍ FUNCIONA", 900, 960, 96, rot=0.02, seed=4)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: no es presión
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
dark(c, (0.30, 0.10, 0.10), (0.08, 0.03, 0.05))
glow(c, 1420, 520, 650, (1.0, 0.55, 0.35), 0.40)
face_cut(c, 1440, 560, 245, rot=-0.04, expr="terror", look=(-1, 0.1), explicador=True)
def gridfinger(cc):
    rgb(cc, SCREEN); cc.rectangle(-260, -260, 520, 520); cc.fill()
    grid(cc, -260, -260, 520, 520, 0.0, nx=6, ny=6, lw=7, touches=[(0, 60, 180)])
    finger(cc, 0, 60, 0.6)
cutout(c, gridfinger, 520, 620, 560, 560, border=16, rot=0.04)
ring(c, 520, 680, 220, 200, w=16, rot=-0.1)
big_text(c, "NO ES", 560, 150, 200, YELLOW, rot=-0.03)
tape_text(c, "PRESIÓN", 560, 960, 120, rot=0.03, seed=5)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
