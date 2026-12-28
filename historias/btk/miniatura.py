# Miniatura v7 "casos reales" (2026-12-28): piezas 3D Fluent (kit/estilo3d.py) + brillo. 3 versiones para "Probar y comparar" de YouTube.
# PROMESA: este video muestra cómo atraparon a BTK revelando la pista que lo delató: un disquete y sus metadatos.
# Título (CUENTA): "Cómo atraparon a BTK después de 31 años | Caso real"  ·  Miniatura (MUESTRA): el disquete + "UN DISQUETE".
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit"))
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "btk"); os.makedirs(out, exist_ok=True)
A = "Anton"; INK = (0.04, 0.04, 0.08)

def fondo(c, cx, cy, warm=(0.95, 0.55, 0.20)):
    g = cairo.RadialGradient(cx, cy, 40, cx, cy, 1250)
    g.add_color_stop_rgb(0, *warm); g.add_color_stop_rgb(0.35, 0.22, 0.10, 0.16); g.add_color_stop_rgb(1, 0.02, 0.03, 0.08)
    c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()

def disquete(c, x, y, L, rot=-0.12, body=(0.36, 0.20, 0.55)):
    c.save(); c.translate(x, y); c.rotate(rot); h = L / 2
    rrect(c, -h + 14, -h + 22, L, L, 26); c.set_source_rgba(0, 0, 0, 0.5); c.fill()          # sombra
    c.move_to(-h, -h); c.line_to(h - 70, -h); c.line_to(h, -h + 70); c.line_to(h, h); c.line_to(-h, h); c.close_path()
    g = cairo.LinearGradient(0, -h, 0, h); g.add_color_stop_rgb(0, *[min(1, v * 1.5) for v in body]); g.add_color_stop_rgb(1, *[v * 0.6 for v in body])
    c.set_source(g); c.fill_preserve(); c.set_line_width(12); c.set_source_rgb(*INK); c.stroke()
    rrect(c, -h * 0.55, -h, h * 1.1, h * 0.72, 10)                                              # obturador metálico
    gm = cairo.LinearGradient(-h, 0, h, 0); gm.add_color_stop_rgb(0, 0.62, 0.66, 0.72); gm.add_color_stop_rgb(0.5, 0.92, 0.94, 0.97); gm.add_color_stop_rgb(1, 0.55, 0.59, 0.66)
    c.set_source(gm); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(*INK); c.stroke()
    rrect(c, h * 0.12, -h * 0.9, h * 0.25, h * 0.5, 6); c.set_source_rgb(0.18, 0.20, 0.24); c.fill()
    rrect(c, -h * 0.72, h * 0.02, h * 1.44, h * 0.86, 14)                                       # etiqueta
    c.set_source_rgb(0.97, 0.96, 0.92); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(*INK); c.stroke()
    for k in range(4):
        c.move_to(-h * 0.6, h * (0.22 + k * 0.17)); c.line_to(h * 0.6, h * (0.22 + k * 0.17)); c.set_line_width(4); c.set_source_rgba(0.3, 0.35, 0.6, 0.5); c.stroke()
    c.restore()

import estilo3d as E
VIOLET = (0.55, 0.40, 1.0); RED = (0.95, 0.12, 0.12)

def base(c, warm=(0.95, 0.55, 0.20), cx=1500, cy=380):
    fondo(c, cx, cy, warm)

def fin(s, nombre):
    c = cairo.Context(s); vignette(c, 0.4); bloom_img(s, 0.72, 0.5); save_v2(s, os.path.join(out, nombre))

# ---------- A: silueta + disquete 3D brillando + "UN / DISQUETE"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base(c)
silueta(c, 1560, 1120, 1020)
hero3d(c, "floppy_disk", 1090, 650, 520, rot=-0.10, glow_col=VIOLET, glow_r=430, glow_a=0.75)
mglow(c, 380, 330, 560, (0, 0, 0), 0.5)
big_text(c, "UN", 300, 220, 230, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "DISQUETE", 430, 470, 230, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(420, 640), (440, 840), (620, 900), (800, 800)], RED, 34)
fin(s, "miniatura.jpg")

# ---------- B: la lupa 3D sobre el disquete revela "Dennis" (la pista) + "¿QUIÉN ES / DENNIS?"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base(c, warm=(0.25, 0.55, 1.0), cx=1300, cy=520)
silueta(c, 1700, 1140, 900, rim=(0.5, 0.75, 1.0))
hero3d(c, "floppy_disk", 1180, 620, 600, rot=0.06, glow_col=VIOLET, glow_r=460, glow_a=0.7)
hero3d(c, "magnifying_glass_tilted_left", 1262, 858, 540, rot=0.0, shadow=True)
# el nombre que apareció en los metadatos, visto a través de la lupa
lx, ly = 1262 - 0.13 * 540, 858 - 0.13 * 540
c.save(); c.translate(lx, ly); c.rotate(-0.08)
c.select_font_face("Anton"); c.set_font_size(92); e = c.text_extents("Dennis")
c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.text_path("Dennis")
c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
c.set_source_rgb(0.05, 0.08, 0.30); c.fill(); c.restore()
mglow(c, 400, 330, 600, (0, 0, 0), 0.55)
big_text(c, "¿QUIÉN ES", 420, 230, 190, PAPER, rot=-0.03, font=A, ow=24)
big_text(c, "DENNIS?", 420, 460, 250, YELLOW, rot=-0.03, font=A, ow=28)
fin(s, "miniatura_b.jpg")

# ---------- C: la trampa del periódico: periódico 3D + disquete, "LE MINTIERON" (la policía)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base(c, warm=(1.0, 0.35, 0.25), cx=1350, cy=450)
hero3d(c, "newspaper", 1250, 560, 640, rot=-0.08, border=14, glow_col=(1.0, 0.6, 0.3), glow_r=480, glow_a=0.5)
hero3d(c, "floppy_disk", 1600, 800, 330, rot=0.18, border=12, glow_col=VIOLET, glow_r=260)
hero3d(c, "police_car_light", 1700, 250, 260, rot=0.1, glow_col=(1, 0.2, 0.2), glow_r=260, glow_a=0.8)
mglow(c, 400, 330, 600, (0, 0, 0), 0.55)
big_text(c, "LE", 260, 230, 230, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "MINTIERON", 450, 470, 220, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(420, 640), (440, 840), (640, 900), (860, 760)], RED, 34)
fin(s, "miniatura_c.jpg")
print("ok")
