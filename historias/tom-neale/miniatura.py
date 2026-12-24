# Miniaturas de Tom Neale (fórmula v3 de aislamiento + letra Anton de la v4; sin cuota de IA de Canva: dibujada en código).
# A = atolón ancho al atardecer, la choza de lámina encendida y Tom pequeño y solo; "16 AÑOS" amarillo + "SIN RADIO" blanco. La que se sube.
# B = noche, la choza encendida en el islote; "NADIE LO" blanco + "OBLIGÓ" amarillo. Para "Probar y comparar".
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "tom-neale"); os.makedirs(out, exist_ok=True)
A = "Anton"

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
E.sky(c, 1.0, "dusk", sun=(620, 610))
glow(c, 620, 600, 1000, (1.0, 0.60, 0.30), 0.5)
E.sea(c, 1.0, 690, top=(0.62, 0.40, 0.32), bot=(0.04, 0.10, 0.18), shine=(620, (1, 0.8, 0.5)))
# laguna turquesa delante
c.move_to(0, 860); c.curve_to(500, 820, 1100, 830, 1920, 870); c.line_to(1920, 1080); c.line_to(0, 1080); c.close_path()
g = cairo.LinearGradient(0, 840, 0, 1080); g.add_color_stop_rgba(0, 0.15, 0.55, 0.60, 1); g.add_color_stop_rgba(1, 0.03, 0.18, 0.25, 1); c.set_source(g); c.fill()
E.motu(c, 620, 800, 1300, (0.03, 0.03, 0.07), 1.0, seed=3, palms=9, ph=300)
E.tin_hut(c, 470, 806, 0.95, (0.03, 0.03, 0.07), True, 1.2)
E.man(c, 640, 668, 190, 1.0, SIL)
E.cat(c, 720, 668, 0.6, 1.0)
glow(c, 1450, 420, 700, (0, 0, 0), 0.55)
big_text(c, "16 AÑOS", 1450, 330, 270, YELLOW, rot=-0.03, font=A, ow=24)
big_text(c, "SIN RADIO", 1450, 600, 170, PAPER, rot=-0.03, font=A, ow=20)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
night_sky(c, 2.0, moon=(1720, 150))
E.sea(c, 2.0, 660, shine=(1720, (0.85, 0.90, 1.0)))
E.motu(c, 560, 900, 1400, (0.03, 0.05, 0.08), 2.0, seed=5, palms=8, ph=420)
c.move_to(0, 1080); c.line_to(0, 900); c.curve_to(400, 860, 900, 860, 1300, 920); c.line_to(1300, 1080); c.close_path(); rgb(c, (0.03, 0.05, 0.08)); c.fill()
E.tin_hut(c, 460, 905, 1.6, (0.03, 0.05, 0.08), True, 2.0, tanks=False)
glow(c, 1060, 760, 260, (0.6, 0.7, 0.95), 0.35)
E.man(c, 1060, 912, 280, 2.0, SIL)
big_text(c, "NADIE LO", 1450, 330, 210, PAPER, rot=-0.03, font=A, ow=22)
big_text(c, "OBLIGÓ", 1450, 580, 250, YELLOW, rot=-0.03, font=A, ow=24)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
