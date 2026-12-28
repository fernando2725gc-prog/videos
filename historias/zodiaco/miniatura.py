# Miniatura v7 "casos reales" (2026-12-28): piezas 3D Fluent + brillo. 3 versiones para "Probar y comparar".
# PROMESA: este video muestra cómo se descifró el código del Zodiaco tras medio siglo, y por qué no bastó para atraparlo.
# Título (CUENTA): "Cómo descifraron el CÓDIGO del asesino del Zodiaco… y por qué nunca lo atraparon | Caso real"
# Miniatura (MUESTRA): la hoja de símbolos bajo la lupa + "51 AÑOS / OCULTO" (A), la silueta con su marca (B), la computadora (C).
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.append(HERE)
if sys.path[0] == HERE: sys.path.pop(0)
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
from escenas import cipher_grid, zodiac_mark, PAPERC
out = os.path.join(ROOT, "salida", "zodiaco"); os.makedirs(out, exist_ok=True)
A = "Anton"; RED = (0.95, 0.12, 0.12)

def fondo(c, cx, cy, warm):
    g = cairo.RadialGradient(cx, cy, 40, cx, cy, 1250)
    g.add_color_stop_rgb(0, *warm); g.add_color_stop_rgb(0.35, 0.16, 0.10, 0.20); g.add_color_stop_rgb(1, 0.02, 0.03, 0.08)
    c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()

def hoja(c, x, y, rot, cell=64, cols=8, rows=8, seed=340):
    c.save(); c.translate(x, y); c.rotate(rot)
    cipher_grid(c, -cols * cell / 2, -rows * cell / 2, cols, rows, cell, 0, seed=seed)
    c.restore()

def fin(s, nombre):
    c = cairo.Context(s); vignette(c, 0.4); bloom_img(s, 0.72, 0.5); save_v2(s, os.path.join(out, nombre))

# ---------- A: hoja de símbolos + lupa 3D que revela "CATCH ME" + "51 AÑOS / OCULTO"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1350, 450, (0.95, 0.55, 0.20))
hoja(c, 1300, 560, 0.06, cell=74)
lx, ly, L = 1330, 600, 560
hero3d(c, "magnifying_glass_tilted_left", lx, ly, L, shadow=True, glow_col=(1, 0.8, 0.4), glow_r=420, glow_a=0.45)
cx, cy = lx - 0.13 * L, ly - 0.13 * L
c.save(); c.arc(cx, cy, 150, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85); c.fill(); c.restore()
for i, w in enumerate(("CATCH", "ME")):
    c.save(); c.select_font_face("Anton"); c.set_font_size(96); e = c.text_extents(w)
    c.move_to(cx - e.width / 2 - e.x_bearing, cy - 20 + i * 100); c.set_source_rgb(0.75, 0.05, 0.05); c.show_text(w); c.restore()
mglow(c, 380, 330, 560, (0, 0, 0), 0.55)
big_text(c, "51 AÑOS", 400, 230, 230, YELLOW, rot=-0.03, font=A, ow=28)
big_text(c, "OCULTO", 400, 470, 210, PAPER, rot=-0.03, font=A, ow=26)
marrow(c, [(420, 640), (460, 830), (700, 880), (900, 740)], RED, 34)
fin(s, "miniatura.jpg")

# ---------- B: silueta con su marca brillando + hoja + "SIGUE SIN / NOMBRE"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1450, 430, (0.25, 0.50, 1.0))
hoja(c, 1100, 660, -0.10, cell=56, cols=7, rows=6, seed=408)
silueta(c, 1550, 1140, 980, rim=(0.5, 0.75, 1.0))
mglow(c, 1550, 470, 260, (0.6, 0.85, 1.0), 0.45)
zodiac_mark(c, 1550, 470, 120, (1, 1, 1), 1.0, lw=18)
mglow(c, 400, 330, 600, (0, 0, 0), 0.55)
big_text(c, "SIGUE SIN", 400, 230, 200, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "NOMBRE", 400, 470, 250, YELLOW, rot=-0.03, font=A, ow=28)
fin(s, "miniatura_b.jpg")

# ---------- C: computadora 3D descifrando la hoja + "LO LOGRÓ / UN PC"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1350, 470, (0.30, 0.85, 0.55))
hoja(c, 1520, 420, 0.12, cell=56, cols=7, rows=7, seed=21)
hero3d(c, "laptop", 1180, 680, 640, rot=-0.04, border=14, glow_col=(0.4, 1.0, 0.7), glow_r=470, glow_a=0.6)
hero3d(c, "unlocked", 1690, 820, 260, rot=0.1, border=12, glow_col=(1, 0.85, 0.3), glow_r=230)
mglow(c, 400, 330, 600, (0, 0, 0), 0.55)
big_text(c, "LO LOGRÓ", 400, 230, 200, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "UN PC", 400, 470, 260, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(420, 640), (460, 830), (680, 880), (880, 760)], RED, 34)
fin(s, "miniatura_c.jpg")
print("ok")
