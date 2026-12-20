# Miniaturas de Steven Callahan (versión cinemática, desde el 2026-12-20).
# A = fórmula v3 con ilustración IA: océano al atardecer, balsa naranja pequeña y sola, "76 DÍAS" enorme. La que se sube.
# B = ilustración IA del barco que pasa junto a la bengala, "9 BARCOS" + "NO LO VIERON". Para "Probar y comparar".
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "steven-callahan"); os.makedirs(out, exist_ok=True)

def photo(c, name, z=1.0, cx=0, cy=0):
    surf = E.ia_surface(name); k = z * 1920 / 2112
    c.save(); c.translate(960 + cx, 540 + cy); c.scale(k, k); c.translate(-1056, -594); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
photo(c, "mini", 1.12, cx=-80, cy=-30)
g = cairo.LinearGradient(900, 0, 1920, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); c.set_source(g); c.paint()
big_text(c, "76 DÍAS", 1400, 400, 250, YELLOW, rot=-0.03)
big_text(c, "A LA DERIVA", 1400, 640, 116, PAPER, rot=-0.03, ow=18)
corner_tag(c)
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
photo(c, "s25", 1.08, cx=120, cy=40)
g = cairo.LinearGradient(0, 0, 1100, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
ring(c, 1300, 430, 300, 130)
big_text(c, "9 BARCOS", 520, 330, 190, YELLOW, rot=-0.03)
tape_text(c, "NO LO VIERON", 520, 560, 100)
corner_tag(c)
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
