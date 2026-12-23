# Miniaturas del pago con tarjeta (versión cinemática, fórmula "cómo funciona").
# A = terminal con APROBADO y monedas tachadas: "SIN DINERO" + "TODAVÍA" (rompe el mito: el aprobado no mueve dinero). La que se sube.
# B = cara del explicador en shock junto a una tarjeta enorme con el chip encendido: "2 SEGUNDOS" + "4 EMPRESAS". Para "Probar y comparar".
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "tarjeta-bancaria"); os.makedirs(out, exist_ok=True)

def base(c, col):
    vgrad(c, BP_T, BP_B); E.floor_grid(c, 1.0, 860); E.glow(c, 1300, 520, 800, col, 0.22)

# ---------- A
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base(c, GREEN)
E.terminal(c, 1080, 580, 1.55, 1.0, ok=1.0)
E.card(c, 1340, 250, 460, 1.0, rot=0.22, chip_lit=1.0, name=False, num=None)
E.glow(c, 1600, 600, 260, GOLD, 0.35)
E.coins(c, 1600, 680, 6, 1.0, s=1.6)
c.move_to(1430, 430); c.line_to(1780, 760); c.move_to(1780, 430); c.line_to(1430, 760); c.set_line_width(38); rgb(c, (0.95, 0.15, 0.15)); c.stroke()
big_text(c, "SIN", 430, 330, 230, YELLOW, rot=-0.03)
big_text(c, "DINERO", 430, 560, 230, YELLOW, rot=-0.03)
tape_text(c, "TODAVÍA", 430, 790, 110)
corner_tag(c, "CÓMO FUNCIONA")
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base(c, GOLD)
E.card(c, 1380, 560, 900, 1.0, rot=-0.10, chip_lit=1.0, antenna=0.8, name=False)
face_cut(c, 420, 560, 250, rot=0.05, expr="shock", explicador=True)
marrow(c, [(700, 380), (850, 300), (980, 330), (1090, 450)], (0.95, 0.15, 0.15), 24)
big_text(c, "2 SEGUNDOS", 1330, 170, 170, YELLOW, rot=-0.02)
tape_text(c, "4 EMPRESAS", 1330, 940, 100)
corner_tag(c, "CÓMO FUNCIONA")
vignette(c, 0.3)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
