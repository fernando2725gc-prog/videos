# Miniatura v5 "cómo funciona" del submarino (fondo brillante, objeto sólido, pieza clave brillando, Anton blanco/amarillo).
import sys, os, math, random, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit"))
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "submarino"); os.makedirs(out, exist_ok=True)
A = "Anton"
INK = (0.06, 0.08, 0.14)

def burst(c, inner, outer, cx, cy):
    g = cairo.RadialGradient(cx, cy, 50, cx, cy, 1300)
    g.add_color_stop_rgb(0, *inner); g.add_color_stop_rgb(1, *outer); c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()
    for k in range(20):
        a0 = k * 2 * math.pi / 20
        c.move_to(cx, cy); c.arc(cx, cy, 1600, a0, a0 + math.pi / 40); c.close_path(); c.set_source_rgba(1, 1, 1, 0.07); c.fill()

def steel(x0, y0, x1, y1):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgb(0, 0.42, 0.47, 0.55); g.add_color_stop_rgb(0.35, 0.20, 0.23, 0.29); g.add_color_stop_rgb(1, 0.06, 0.07, 0.10)
    return g

def outer(c):
    c.move_to(-470, 0); c.curve_to(-470, -80, -400, -120, -300, -125); c.line_to(330, -125)
    c.curve_to(450, -125, 530, -70, 530, 0); c.curve_to(530, 70, 450, 125, 330, 125); c.line_to(-300, 125)
    c.curve_to(-400, 120, -470, 80, -470, 0); c.close_path()

def solid_sub(c, x, y, s, fill=0.7):
    c.save(); c.translate(x, y); c.scale(s, s)
    # vela, timones, hélice
    rrect(c, -110, -240, 200, 130, 26); c.set_source(steel(0, -240, 0, -110)); c.fill_preserve(); c.set_line_width(9); c.set_source_rgb(*INK); c.stroke()
    c.move_to(20, -240); c.line_to(20, -310); c.line_to(55, -310); c.set_line_width(12); c.stroke()
    c.move_to(-470, 0); c.line_to(-560, -120); c.line_to(-520, -120); c.line_to(-440, -10); c.close_path(); c.set_source(steel(0, -120, 0, 0)); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(*INK); c.stroke()
    for k in range(3):
        c.save(); c.translate(-600, 0); c.scale(0.4, 1); c.rotate(k * 2.1 + 0.3)
        c.move_to(0, 0); c.curve_to(25, -25, 25, -75, 0, -85); c.curve_to(-25, -75, -12, -25, 0, 0); c.set_source_rgb(1.0, 0.70, 0.20); c.fill(); c.restore()
    # casco
    outer(c); c.set_source(steel(0, -125, 0, 125)); c.fill()
    # cortes de los tanques de lastre (proa y popa): agua azul brillante
    for (x0, x1) in ((300, 530), (-470, -300)):
        c.save(); outer(c); c.clip()
        c.rectangle(x0, -125, x1 - x0, 250); c.set_source_rgb(0.04, 0.08, 0.16); c.fill()
        lv = 125 - 250 * fill
        g = cairo.LinearGradient(0, lv, 0, 125); g.add_color_stop_rgb(0, 0.45, 0.85, 1.0); g.add_color_stop_rgb(1, 0.10, 0.45, 0.95)
        c.rectangle(x0, lv, x1 - x0, 125 - lv); c.set_source(g); c.fill()
        c.rectangle(x0, lv - 6, x1 - x0, 12); c.set_source_rgba(0.85, 0.97, 1, 0.95); c.fill()
        rnd = random.Random(x0)
        for k in range(14):
            c.arc(rnd.uniform(x0 + 15, x1 - 15), rnd.uniform(-115, lv - 15), rnd.uniform(5, 12), 0, 2 * math.pi)
            c.set_source_rgba(0.85, 0.95, 1, 0.8); c.set_line_width(3); c.stroke()
        c.restore()
        c.move_to(x0 if x0 > 0 else x1, -125); c.line_to(x0 if x0 > 0 else x1, 125); c.set_line_width(8); c.set_source_rgb(1.0, 0.85, 0.15); c.stroke()
    # ventanillas del casco
    for k in range(6):
        c.arc(-200 + k * 80, -20, 16, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.86, 0.45); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(*INK); c.stroke()
    outer(c); c.set_line_width(11); c.set_source_rgb(*INK); c.stroke()
    c.restore()

def sphere_cracked(c, x, y, r):
    g = cairo.RadialGradient(x - r * 0.4, y - r * 0.4, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, 0.92, 0.94, 0.97); g.add_color_stop_rgb(1, 0.28, 0.32, 0.40)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(*INK); c.stroke()
    wx, wy, wr = x + r * 0.15, y + r * 0.05, r * 0.42
    c.arc(wx, wy, wr, 0, 2 * math.pi); c.set_source_rgb(0.35, 0.80, 1.0); c.fill_preserve(); c.set_line_width(12); c.set_source_rgb(0.15, 0.17, 0.2); c.stroke()
    rnd = random.Random(7)
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi); L = wr * rnd.uniform(0.6, 1.0)
        c.move_to(wx, wy); mx, my = wx + L * 0.5 * math.cos(a + 0.2), wy + L * 0.5 * math.sin(a + 0.2)
        c.line_to(mx, my); c.line_to(wx + L * math.cos(a), wy + L * math.sin(a))
    c.set_line_width(11); c.set_source_rgb(1, 1, 1); c.stroke()

# ---------- A: fondo cálido + submarino GRANDE y oscuro con los tanques de agua brillando + "SE LLENA / DE AGUA"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
burst(c, (1.0, 0.78, 0.30), (0.42, 0.03, 0.06), 1250, 560)
mglow(c, 1880, 640, 330, (0.35, 0.90, 1.0), 0.55)
mglow(c, 830, 640, 300, (0.35, 0.90, 1.0), 0.45)
solid_sub(c, 1340, 650, 1.38, fill=0.62)
marrow(c, [(300, 640), (330, 860), (520, 900), (700, 780)], (0.95, 0.12, 0.12), 34)
mglow(c, 400, 300, 560, (0, 0, 0), 0.55)
big_text(c, "SE LLENA", 440, 190, 210, PAPER, rot=-0.03, font=A, ow=26)
big_text(c, "DE AGUA", 440, 425, 245, YELLOW, rot=-0.03, font=A, ow=28)
vignette(c, 0.45)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B: fondo azul + esfera con la ventana agrietada + explicador en shock + "¡CRAC! / A 9.000 M"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
burst(c, (0.25, 0.85, 1.0), (0.02, 0.10, 0.35), 1350, 560)
sphere_cracked(c, 1400, 600, 330)
face_cut(c, 380, 760, 230, rot=0.06, expr="shock", explicador=True)
big_text(c, "¡CRAC!", 560, 230, 230, YELLOW, rot=-0.04, font=A, ow=26)
big_text(c, "A 9.000 M", 560, 450, 150, PAPER, rot=-0.03, font=A, ow=20)
vignette(c, 0.25)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
