# Miniatura v5 "cómo funciona" (2026-12-26, tras calificar el canal: las v4 en código se veían oscuras y de líneas finas en el celular).
# Reglas v5: fondo BRILLANTE y saturado con rayos; UN objeto grande, SÓLIDO y sombreado (no de líneas) con la pieza clave
# a la vista y brillando; flecha roja gruesa; 2 líneas en Anton (blanca + amarilla); cara del Explicador en shock como apoyo.
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from miniatura import *
from miniatura import glow as mglow, arrow as marrow
out = os.path.join(ROOT, "salida", "inodoro"); os.makedirs(out, exist_ok=True)
A = "Anton"

def burst(c, inner, outer, cx, cy):
    g = cairo.RadialGradient(cx, cy, 50, cx, cy, 1300)
    g.add_color_stop_rgb(0, *inner); g.add_color_stop_rgb(1, *outer); c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()
    for k in range(20):
        a0 = k * 2 * math.pi / 20
        c.move_to(cx, cy); c.arc(cx, cy, 1600, a0, a0 + math.pi / 40); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.07); c.fill()

def porcelain(c, x0, y0, x1, y1):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(0.55, 0.90, 0.93, 0.97); g.add_color_stop_rgb(1, 0.62, 0.68, 0.78)
    return g

def solid_toilet(c, x, y, s):
    """inodoro sólido de porcelana en corte: tanque atrás, taza delante; el sifón brilla dentro"""
    c.save(); c.translate(x, y); c.scale(s, s)
    # sombra en el suelo
    c.save(); c.scale(1, 0.18); c.arc(40, 230, 470, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    # tanque
    rrect(c, -360, -800, 330, 400, 34); c.set_source(porcelain(c, -360, -800, -30, -400)); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(0.08, 0.10, 0.16); c.stroke()
    rrect(c, -385, -840, 380, 60, 24); c.set_source(porcelain(c, -385, -840, -5, -780)); c.fill_preserve(); c.stroke()
    # palanca
    rrect(c, -340, -760, 90, 26, 12); c.set_source_rgb(0.75, 0.78, 0.84); c.fill_preserve(); c.set_line_width(6); c.set_source_rgb(0.08, 0.10, 0.16); c.stroke()
    # cuerpo (taza + base)
    body = [(-90, -440), (360, -440), (360, -400), (320, -290), (250, -190), (185, -120), (175, -30), (205, 40),
            (-195, 40), (-175, -60), (-160, -200), (-120, -330), (-90, -440)]
    c.move_to(*body[0]); [c.line_to(*p) for p in body[1:]]; c.close_path()
    c.set_source(porcelain(c, -200, -440, 360, 40)); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(0.08, 0.10, 0.16); c.stroke()
    # agua de la taza vista desde arriba
    c.save(); c.scale(1, 0.32); c.arc(130, -1330, 180, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.25, 0.62, 1.0); c.fill()
    # aro y tapa abierta
    rrect(c, -110, -480, 490, 52, 26); c.set_source(porcelain(c, -110, -480, 380, -428)); c.fill_preserve(); c.stroke()
    # ventana de corte (rayos X) dentro del cuerpo
    win = [(-75, -330), (40, -330), (120, -225), (130, -150), (110, -60), (120, 10), (-150, 10), (-140, -80), (-125, -200)]
    c.move_to(*win[0]); [c.line_to(*p) for p in win[1:]]; c.close_path()
    c.save(); c.clip_preserve(); c.set_source_rgb(0.03, 0.06, 0.13); c.fill()
    # agua de la taza
    
    # sifón en S grueso y brillante
    pts = [(95, -190), (40, -205), (0, -240), (-35, -282), (-70, -290), (-100, -262), (-112, -200), (-115, -110), (-115, 40)]
    for w, a in ((120, 0.18), (90, 0.35), (64, 1.0)):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w)
        c.set_source_rgba(0.25, 0.75, 1.0, a) if a < 1 else c.set_source_rgb(0.30, 0.78, 1.0); c.stroke()
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_width(22); c.set_source_rgba(0.85, 0.97, 1, 0.9); c.stroke()
    c.restore()
    c.set_line_width(8); c.set_source_rgb(1.0, 0.85, 0.15); c.set_dash([26, 14]); c.stroke(); c.set_dash([])
    c.restore()
    return [(x + px * s, y + py * s) for px, py in pts]

def base_v5(c):
    burst(c, (1.0, 0.55, 0.15), (0.55, 0.05, 0.10), 1350, 520)

# ---------- A (v5): fondo cálido brillante + inodoro sólido con el sifón azul + "NO EMPUJA / JALA"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
base_v5(c)
pts = solid_toilet(c, 1400, 990, 1.02)
marrow(c, [(pts[0][0] + 40, pts[0][1] - 10), pts[3], pts[5], pts[7], (pts[8][0], pts[8][1] - 30)], (0.95, 0.12, 0.12), 34)
mglow(c, 480, 520, 620, (0, 0, 0), 0.45)
big_text(c, "NO EMPUJA", 520, 300, 210, PAPER, rot=-0.03, font=A, ow=24)
big_text(c, "JALA", 520, 640, 400, YELLOW, rot=-0.03, font=A, ow=30)
vignette(c, 0.25)
save_v2(s, os.path.join(out, "miniatura_v5.jpg"))

# ---------- B (v5): misma base con la cara del explicador en shock + "SIN MOTOR / NI BOMBAS"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
burst(c, (0.25, 0.85, 1.0), (0.02, 0.15, 0.45), 1350, 520)
solid_toilet(c, 1430, 990, 1.0)
face_cut(c, 380, 700, 240, rot=0.06, expr="shock", explicador=True)
big_text(c, "SIN MOTOR", 600, 200, 200, YELLOW, rot=-0.03, font=A, ow=24)
big_text(c, "NI BOMBAS", 600, 410, 160, PAPER, rot=-0.03, font=A, ow=20)
vignette(c, 0.25)
save_v2(s, os.path.join(out, "miniatura_v5_b.jpg"))
print("ok")
