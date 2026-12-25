# Miniaturas del inodoro (fórmula "cómo funciona" + letra Anton de la v4; sin cuota de IA de Canva: dibujada en código).
# A = corte del inodoro con el sifón dorado y flecha roja del flujo: "NO EMPUJA" blanco + "JALA" amarillo (rompe el mito). La que se sube.
# B = nube de gotitas verde sobre un inodoro sin tapa + explicador en shock: "BAJA LA" blanco + "TAPA" amarillo. Para "Probar y comparar".
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "inodoro"); os.makedirs(out, exist_ok=True)
A = "Anton"

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
vgrad(c, BP_T, BP_B); blueprint(c, 1.0); E.glow(c, 1350, 560, 900, GOLD, 0.20)
st = E.flush_state(0.27); st["hi"] = "trap"
E.toilet(c, 1430, 1120, 1.38, 1.3, **st)
pts = [(1430 + x * 1.38, 1120 + y * 1.38) for x, y in E.TRAP]
marrow(c, [pts[0], pts[3], pts[5], pts[7], (pts[8][0], pts[8][1] - 60)], (0.95, 0.15, 0.15), 30)
mglow(c, 520, 520, 650, (0, 0, 0), 0.55)
big_text(c, "NO EMPUJA", 560, 330, 200, PAPER, rot=-0.03, font=A, ow=22)
big_text(c, "JALA", 560, 650, 380, YELLOW, rot=-0.03, font=A, ow=28)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
vgrad(c, (0.01, 0.02, 0.03), (0.03, 0.06, 0.06)); E.glow(c, 1300, 450, 800, E.LASER, 0.12)
for k in range(3):
    c.move_to(0, 250 + k * 34); c.line_to(1920, 270 + k * 34); c.set_line_width(3); c.set_source_rgba(*E.LASER, 0.3); c.stroke()
E.toilet(c, 1350, 1100, 1.12, 1.0, plume=1.0, jets=1.0, bowl=E.WEIR - 50)
face_cut(c, 400, 640, 250, rot=0.05, expr="shock", explicador=True)
big_text(c, "BAJA LA", 1300, 200, 170, PAPER, rot=-0.03, font=A, ow=20)
big_text(c, "TAPA", 1560, 560, 280, YELLOW, rot=-0.04, font=A, ow=26)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
