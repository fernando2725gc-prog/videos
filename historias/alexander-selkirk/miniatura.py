# Miniaturas de Alexander Selkirk (fórmula v3, versión cinemática dibujada en código).
# A = isla ancha al atardecer, Selkirk pequeño y solo junto al fuego, el barco que se va; "4 AÑOS" + "ÉL LO ELIGIÓ". La que se sube.
# B = noche, la fogata en la orilla y los barcos que llegan; "4 AÑOS" + tira roja "SIN HABLAR". Para "Probar y comparar".
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "alexander-selkirk"); os.makedirs(out, exist_ok=True)

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
E.sky(c, 1.0, "dusk", sun=(560, 640))
glow(c, 560, 620, 900, (1.0, 0.60, 0.30), 0.45)
E.sea(c, 1.0, 700, top=(0.60, 0.38, 0.30), bot=(0.06, 0.06, 0.14), shine=(560, (1, 0.8, 0.5)))
E.ship(c, 250, 712, 0.16, 1.0, lantern=False)
E.island(c, 760, 1100, 1700, 640, (0.04, 0.04, 0.08), seed=21)
c.move_to(430, 1100); c.line_to(500, 668); c.line_to(560, 652); c.line_to(770, 650); c.line_to(830, 672); c.line_to(900, 1100); c.close_path(); rgb(c, (0.04, 0.04, 0.08)); c.fill()
E.fire(c, 700, 652, 0.45, 1.3)
E.man(c, 600, 656, 150, 1.0, SIL, skins=True)
big_text(c, "4 AÑOS", 1440, 330, 260, YELLOW, rot=-0.03)
big_text(c, "ÉL LO ELIGIÓ", 1440, 560, 118, PAPER, rot=-0.03, ow=18)
corner_tag(c)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
night_sky(c, 2.0, moon=(1700, 150))
E.sea(c, 2.0, 640, shine=(1700, (0.85, 0.90, 1.0)))
E.ship(c, 1450, 760, 0.55, 2.0); E.ship(c, 1760, 790, 0.40, 3.0)
E.island(c, 420, 1100, 1300, 560, (0.04, 0.06, 0.08), seed=4)
c.move_to(0, 1080); c.line_to(0, 940); c.line_to(300, 928); c.line_to(700, 905); c.line_to(820, 930); c.line_to(900, 1080); c.close_path(); rgb(c, (0.04, 0.06, 0.08)); c.fill()
E.fire(c, 560, 912, 0.9, 2.0)
E.man(c, 330, 940, 420, 2.0, SIL, pose="wave", skins=True)
big_text(c, "4 AÑOS", 1300, 300, 240, YELLOW, rot=-0.03)
tape_text(c, "SIN HABLAR", 1300, 520, 100)
corner_tag(c)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
