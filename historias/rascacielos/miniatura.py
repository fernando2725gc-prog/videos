# Miniaturas del rascacielos (versión cinemática).
# A = ilustración IA del Citicorp Center en la tormenta, columnas marcadas con un aro, "PODÍA CAERSE" + "EN SECRETO". La que se sube.
# B = dibujo cinemático en código: torre que se dobla con el viento y el péndulo dorado, "NO ES RÍGIDO" (rompe el mito). Para "Probar y comparar".
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "rascacielos"); os.makedirs(out, exist_ok=True)

def photo(c, path, z=1.0, cx=0, cy=0):
    surf = ia_surface(path); k = z * 1920 / 2112
    c.save(); c.translate(960 + cx, 540 + cy); c.scale(k, k); c.translate(-1056, -594); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
photo(c, IA("torre"), 1.30, cx=200, cy=-40)
g = cairo.LinearGradient(0, 0, 1150, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.70); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
ring(c, 1190, 820, 270, 170)
big_text(c, "PODÍA", 470, 360, 200, YELLOW, rot=-0.03)
big_text(c, "CAERSE", 470, 560, 200, YELLOW, rot=-0.03)
tape_text(c, "EN SECRETO", 470, 780, 96)
corner_tag(c)
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
night_sky(c, 2.0, moon=(1750, 150)); clouds(c, 2.0, 120, 0.8, (0.25, 0.28, 0.40))
skyline(c, 2.0, 1000, seed=5); E.ground(c, 1000)
glow(c, 1350, 500, 600, CYAN, 0.18)
tower(c, 1350, 1000, 300, 900, 2.0, bend=120, seed=3, crown="spire")
mx, my = 1350 + 120 * ((900 - 140) / 900) ** 2 - 150, 1000 - 900 + 140
glow(c, mx, my, 120, GOLD, 0.6); c.arc(mx, my, 55, 0, 2 * math.pi); rgb(c, GOLD); c.fill()
for i in range(5):
    y = 260 + i * 110; arrow(c, [(1900, y), (1820, y + 6), (1730, y - 6), (1650, y)], (0.85, 0.92, 1.0), 14)
big_text(c, "NO ES", 520, 360, 210, YELLOW, rot=-0.03)
big_text(c, "RÍGIDO", 520, 580, 210, YELLOW, rot=-0.03)
tape_text(c, "SE MUEVE", 520, 800, 96)
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
