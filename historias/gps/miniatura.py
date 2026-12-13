# Miniatura: python3 historias/gps/miniatura.py -> salida/gps/miniatura.jpg (+ _b)
# Fórmula "cómo funciona": texto que rompe un mito en amarillo + Explicador sorprendido + contraste + flecha roja del flujo.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "gps"); os.makedirs(out, exist_ok=True)

def space(c):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *SPACE1); g.add_color_stop_rgb(1, *SPACE2); c.set_source(g); c.paint()
    rnd = random.Random(7)
    for k in range(110):
        c.arc(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(1.5, 4), 0, 6.283); rgb(c, WHITE, rnd.uniform(0.3, 0.9)); c.fill()

def cross(c, x, y, r=60, w=26):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((w + 14, (0, 0, 0)), (w, HOT)):
        c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r)
        c.set_line_width(lw); rgb(c, col); c.stroke()

# A: el mito roto -> el satélite NO te ve
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
space(c)
globe(c, 1350, 1500, 760, 0.0)
glow(c, 480, 560, 700, (0.55, 0.95, 1.0), 0.40)
face_cut(c, 470, 560, 250, rot=0.04, expr="shock", look=(1, -0.4), explicador=True)
glow(c, 1520, 250, 300, (1.0, 0.9, 0.5), 0.35)
cutout(c, lambda cc: satellite(cc, 0, 0, 1.6, rot=0.15), 1530, 230, 520, 260, border=14)
cutout(c, lambda cc: phone_map(cc, 0, 0, 1.25, 0.0), 1180, 720, 300, 500, border=14, rot=-0.06)
arrow(c, [(1500, 370), (1450, 470), (1350, 520), (1290, 560)], color=HOT, w=24)   # la señal BAJA
arrow(c, [(1080, 470), (1100, 380), (1200, 320), (1330, 300)], color=WHITE, w=18)   # el teléfono NO le habla
cross(c, 1170, 360, r=48)
big_text(c, "NO TE VE", 1000, 150, 200, YELLOW, rot=-0.03)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: Einstein -> 10 km de error al día
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
space(c)
glow(c, 1400, 520, 650, (1.0, 0.55, 0.35), 0.40)
face_cut(c, 1420, 540, 245, rot=-0.04, expr="terror", look=(-1, 0.2), explicador=True)
cutout(c, lambda cc: atomic_clock(cc, 0, 0, 1.4, 1.3), 520, 620, 460, 460, border=16, rot=0.05)
ring(c, 520, 620, 290, 290, w=16, rot=-0.1)
big_text(c, "+10 KM", 620, 170, 230, YELLOW, rot=-0.03)
tape_text(c, "CADA DÍA", 620, 950, 104, rot=0.03, seed=5)
vignette(c, 0.28); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
