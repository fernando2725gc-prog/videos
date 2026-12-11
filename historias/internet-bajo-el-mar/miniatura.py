# Miniatura: python3 historias/internet-bajo-el-mar/miniatura.py -> salida/internet-bajo-el-mar/miniatura.jpg (+ _b)
# Fórmula v2: cara grande (guía, explicador=True) + objeto clave + 3-4 palabras que no repiten el título.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "internet-bajo-el-mar"); os.makedirs(out, exist_ok=True)

def deep_bg(c):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *SEA1); g.add_color_stop_rgb(0.6, *SEA2); g.add_color_stop_rgb(1, *SEA3)
    c.set_source(g); c.paint()
    rnd = random.Random(3)
    for k in range(60):
        c.arc(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(2, 5), 0, 6.283); rgb(c, WHITE, 0.18); c.fill()

def bed_cable(c, y=900):
    c.new_path(); c.move_to(0, 1080); c.line_to(0, y + 30)
    for i in range(21): c.line_to(i * 96, y + 20 * math.sin(i * 1.1))
    c.line_to(1920, 1080); c.close_path(); rgb(c, (0.42, 0.36, 0.30)); c.fill_preserve(); c.set_line_width(8); rgb(c, OUT); c.stroke()
    pts = [(i * 96, y - 14 + 20 * math.sin(i * 1.1)) for i in range(21)]
    draw_poly(c, pts, 1, col=OUT, lw=26); draw_poly(c, pts, 1, col=POLY, lw=16)
    for k in range(7):
        x, yy = polyline_at(pts, k / 7 + 0.05)
        c.arc(x, yy, 22, 0, 6.283); rgb(c, LIGHT, 0.3); c.fill(); c.arc(x, yy, 10, 0, 6.283); rgb(c, LIGHT); c.fill()
    return pts

# A: el cable tan delgado que lleva todo Internet
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
deep_bg(c); bed_cable(c, 960)
glow(c, 520, 500, 700, (0.55, 0.95, 1.0), 0.45)
face_cut(c, 500, 480, 255, rot=0.04, expr="shock", look=(1, 0.2), explicador=True)
cutout(c, lambda cc: cross_section(cc, 0, 0, 230, 0.0, p=1.0), 1390, 640, 520, 520, border=18)
ring(c, 1390, 640, 300, 290, w=18, rot=-0.1)
big_text(c, "2 cm", 1390, 200, 230, YELLOW, rot=-0.04)
tape_text(c, "TODO INTERNET", 1040, 930, 96, rot=-0.03)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# B: ¿quién corta los cables? (para "Probar y comparar")
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
deep_bg(c); pts = bed_cable(c, 900)
glow(c, 1380, 470, 650, (0.55, 0.95, 1.0), 0.40)
face_cut(c, 1400, 450, 250, rot=-0.04, expr="terror", look=(-1, 0.4), explicador=True)
cutout(c, lambda cc: shark(cc, 0, 0, 1.3, 0.0, bite=1.0), 560, 700, 820, 300, border=16)
ring(c, 560, 830, 380, 120, w=16, rot=-0.05)
crack(c, 700, polyline_at(pts, 700 / 1920)[1], 1.6, 1)
big_text(c, "¿TIBURÓN?", 560, 200, 190, YELLOW, rot=0.03)
tape_text(c, "CORTADO", 560, 420, 120, rot=0.03, seed=5)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
