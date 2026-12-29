# Miniatura v7 "casos reales" (Golden State Killer): piezas 3D Fluent + brillo. 3 versiones para "Probar y comparar".
# PROMESA: este video muestra cómo atraparon al asesino de Golden State revelando la técnica que lo encontró:
# el ADN de parientes lejanos subido a una página de genealogía.
# Título (CUENTA): "Cómo atraparon al asesino de Golden State 42 años después | Caso real"
# Miniatura (MUESTRA, sin repetir palabras del título): A = hélice de ADN + "EL ADN / DE SUS PRIMOS";
# B = el hisopo en la manija del auto; C = el árbol de familia que lo señaló.
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit"))
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "golden-state"); os.makedirs(out, exist_ok=True)
A = "Anton"; INK = (0.04, 0.04, 0.08)
CYAN3 = (0.25, 0.80, 1.0); VIOLET = (0.55, 0.40, 1.0); RED = (0.95, 0.12, 0.12); GOLD3 = (1.0, 0.78, 0.18)

def fondo(c, cx, cy, warm=(0.95, 0.55, 0.20)):
    g = cairo.RadialGradient(cx, cy, 40, cx, cy, 1250)
    g.add_color_stop_rgb(0, *warm); g.add_color_stop_rgb(0.35, 0.16, 0.10, 0.20); g.add_color_stop_rgb(1, 0.02, 0.03, 0.08)
    c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()

def helice(c, x, y, h, w=150, n=22, lw=18, col_a=CYAN3, col_b=VIOLET):
    """doble hélice sólida y gruesa, legible a 168 px"""
    for i in range(n):
        f = i / (n - 1); yy = y - h / 2 + f * h
        a = f * 6.4
        x1 = x + math.cos(a) * w; x2 = x - math.cos(a) * w; z = math.sin(a)
        c.set_line_width(lw * (0.55 + 0.45 * (z + 1) / 2)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x1, yy); c.line_to(x2, yy); c.set_source_rgba(0.75, 0.85, 1.0, 0.45); c.stroke()
    for i in range(n):
        f = i / (n - 1); yy = y - h / 2 + f * h; a = f * 6.4
        x1 = x + math.cos(a) * w; x2 = x - math.cos(a) * w; z = math.sin(a)
        for xx, col in ((x1, col_a), (x2, col_b)):
            r = 20 + 12 * (z + 1) / 2
            c.arc(xx, yy, r + 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
            c.arc(xx, yy, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()

def auto(c, x, y, s, col=(0.62, 0.65, 0.72)):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -70, 660, 170, 34); c.set_source_rgb(*INK); c.fill()
    rrect(c, -320, -60, 640, 150, 30); c.set_source_rgb(*col); c.fill()
    c.move_to(-200, -60); c.line_to(-130, -180); c.line_to(150, -180); c.line_to(228, -60); c.close_path()
    c.set_source_rgb(*[v * 0.8 for v in col]); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(*INK); c.stroke()
    c.move_to(-178, -74); c.line_to(-118, -162); c.line_to(-12, -162); c.line_to(-12, -74); c.close_path()
    c.set_source_rgb(0.16, 0.26, 0.40); c.fill()
    c.move_to(12, -74); c.line_to(12, -162); c.line_to(136, -162); c.line_to(200, -74); c.close_path()
    c.set_source_rgb(0.16, 0.26, 0.40); c.fill()
    for wx in (-190, 190):
        c.arc(wx, 96, 68, 0, 2 * math.pi); c.set_source_rgb(0.05, 0.05, 0.07); c.fill()
        c.arc(wx, 96, 28, 0, 2 * math.pi); c.set_source_rgb(0.62, 0.65, 0.72); c.fill()
    rrect(c, 20, -10, 110, 30, 15); c.set_source_rgb(*INK); c.fill()
    rrect(c, 26, -5, 98, 22, 11); c.set_source_rgb(0.95, 0.96, 1.0); c.fill()
    c.restore()
    return (x + 76 * s, y + 6 * s)

def hisopo(c, x, y, L=300, ang=-0.62):
    c.save(); c.translate(x - math.cos(ang) * L, y - math.sin(ang) * L); c.rotate(ang)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(L, 0); c.set_line_width(28); c.set_source_rgb(*INK); c.stroke()
    c.move_to(0, 0); c.line_to(L, 0); c.set_line_width(16); c.set_source_rgb(0.95, 0.96, 1.0); c.stroke()
    c.arc(L, 0, 40, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(L, 0, 32, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

def arbol(c, cx, cy, w=760, dy=190, hl=5):
    """árbol de 3 niveles, grueso; el nodo resaltado en dorado"""
    pts = {}
    for lv in range(3):
        n = 2 ** lv
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * (w * (lv / 2) / max(1, n - 1)) if n > 1 else cx
            pts[(lv, i)] = (x, cy + lv * dy)
    for lv in range(2):
        for i in range(2 ** lv):
            x0, y0 = pts[(lv, i)]
            for j in (2 * i, 2 * i + 1):
                x1, y1 = pts[(lv + 1, j)]
                c.move_to(x0, y0); c.line_to(x1, y1); c.set_line_width(12); c.set_source_rgba(0.75, 0.85, 1.0, 0.75); c.stroke()
    for k, (lv, i) in enumerate(sorted(pts)):
        x, y = pts[(lv, i)]; on = k == hl
        if on: mglow(c, x, y, 220, GOLD3, 0.85)
        c.arc(x, y, 44 if on else 32, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.arc(x, y, 36 if on else 25, 0, 2 * math.pi); c.set_source_rgb(*(GOLD3 if on else (0.85, 0.90, 1.0))); c.fill()
    return pts[(2, hl - 3)] if hl >= 3 else (cx, cy)

def fin(s, nombre):
    c = cairo.Context(s); vignette(c, 0.42); bloom_img(s, 0.72, 0.5); save_v2(s, os.path.join(out, nombre))

# ---------- A: silueta + hélice de ADN brillando + "EL ADN / DE SUS PRIMOS"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1420, 470, (0.95, 0.52, 0.18))
silueta(c, 1700, 1130, 980)
mglow(c, 1230, 540, 480, CYAN3, 0.55)
helice(c, 1230, 540, 820, w=165, n=22)
mglow(c, 390, 330, 600, (0, 0, 0), 0.55)
big_text(c, "ADN", 330, 230, 260, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "DE SUS PRIMOS", 520, 455, 150, YELLOW, rot=-0.03, font=A, ow=26)
marrow(c, [(430, 640), (470, 850), (720, 930), (990, 820)], RED, 34)
fin(s, "miniatura.jpg")

# ---------- B: el hisopo en la manija del auto + "UN HISOPO / EN SU PUERTA"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1350, 560, (0.20, 0.52, 1.0))
hx, hy = auto(c, 1290, 640, 1.18)
mglow(c, hx, hy, 300, CYAN3, 0.8)
hisopo(c, hx, hy, L=320, ang=-0.62)
mglow(c, 400, 330, 600, (0, 0, 0), 0.6)
big_text(c, "HISOPO", 350, 230, 240, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "EN LA PUERTA", 520, 460, 165, YELLOW, rot=-0.03, font=A, ow=26)
marrow(c, [(430, 620), (520, 800), (820, 830), (hx - 150, hy - 40)], RED, 34)
fin(s, "miniatura_b.jpg")

# ---------- C: el árbol de familia señala a uno + "SU FAMILIA / LO DELATÓ"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
fondo(c, 1400, 430, (1.0, 0.33, 0.22))
nx, ny = arbol(c, 1240, 280, w=900, dy=250, hl=4)
silueta(c, nx, ny + 440, 430)
hero3d(c, "magnifying_glass_tilted_left", nx + 250, ny + 150, 380, rot=0.08, glow_col=GOLD3, glow_r=300, glow_a=0.6)
mglow(c, 380, 330, 580, (0, 0, 0), 0.6)
big_text(c, "SU FAMILIA", 470, 230, 190, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "LO DELATÓ", 490, 460, 200, YELLOW, rot=-0.03, font=A, ow=28)
marrow(c, [(430, 640), (520, 810), (760, 830), (nx - 110, ny + 30)], RED, 34)
fin(s, "miniatura_c.jpg")
print("ok")
