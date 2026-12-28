# Miniatura v6 "casos reales" (prototipo del 2026-12-28; se termina el día de producción).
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

# ---------- A: silueta a la derecha + disquete brillando + "UN / DISQUETE"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1500, 380)
silueta(c, 1560, 1120, 1020)
mglow(c, 1070, 660, 420, (0.35, 0.90, 1.0), 0.55)
disquete(c, 1070, 660, 450)
mglow(c, 380, 330, 560, (0, 0, 0), 0.5)
big_text(c, "UN", 300, 220, 230, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "DISQUETE", 430, 470, 230, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(420, 640), (440, 840), (620, 900), (810, 820)], (0.95, 0.12, 0.12), 34)
vignette(c, 0.4)
save_v2(s, os.path.join(out, "miniatura.jpg"))
print("ok")

# ---------- B (Probar y comparar): misma composición, cambia SOLO el texto: "ARCHIVO / BORRADO"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1500, 380)
silueta(c, 1560, 1120, 1020)
mglow(c, 1070, 660, 420, (0.35, 0.90, 1.0), 0.55)
disquete(c, 1070, 660, 450)
mglow(c, 380, 330, 560, (0, 0, 0), 0.5)
big_text(c, "ARCHIVO", 420, 220, 210, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "BORRADO", 430, 470, 220, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(420, 640), (440, 840), (620, 900), (810, 820)], (0.95, 0.12, 0.12), 34)
vignette(c, 0.4)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok b")
