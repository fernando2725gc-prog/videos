# -*- coding: utf-8 -*-
"""El robo del Museo Nacional de Antropología (1985) — escenas 1920x1080.
Estilo cine v2 (kit/acabado.py), mapas reales de México (kit/mapas.py),
iconos vectoriales Lucide (kit/iconos.py) y tipografía de documental (kit/tipo.py).
Nada de violencia: es un robo sin víctimas. No se glorifica a los ladrones."""
import sys, os, math, random, cairo
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "kit"))
from papel import *
from comun import make_wrap, card, push
import comun
from cine import (vgrad, glow, night_sky, skyline, rain, god_rays, blueprint, neon_line, neon_rect,
                  neon_arrow, label, big_number, letterbox, pantalla_final, GOLD, CYAN, WHITE, AMBER, WARN, RUBIK)
from miniatura import silueta
from estilo3d import icon, pop_icon, float_icon, rol, Guia
import mapas as M
import iconos as IC
import tipo as TP

W, H = 1920, 1080
RED    = WARN
VIOLET = (0.68, 0.56, 1.00)
JADE   = (0.26, 0.70, 0.52)
JADE2  = (0.16, 0.50, 0.40)
TURQ   = (0.30, 0.74, 0.76)
ORO    = (0.96, 0.76, 0.22)
OBSI   = (0.14, 0.13, 0.19)
PIEDRA = (0.52, 0.50, 0.47)

_st, _tg = sticker, tag
def sticker(ctx, s, x, y, t, t0, **k): _st(ctx, s, x, min(y, 850), t, t0, **k)
def tag(ctx, s, x, y, t, t0, **k):     _tg(ctx, s, x, min(y, 850), t, t0, **k)

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def sc(ctx, p, q=None):
    ctx.scale(max(abs(p), 1e-3) * (1 if p >= 0 else -1), max(abs(q if q is not None else p), 1e-3))
def prog(t, t0, t1): return clamp((t - t0) / max(1e-6, t1 - t0))
def ease(p): return 1 - (1 - p) ** 3
def pop(t, t0, d=0.5):
    p = prog(t, t0, t0 + d)
    return 0 if p <= 0 else 1.08 * math.sin(p * math.pi * 0.5) ** 0.8 - 0.08 * math.cos(p * math.pi * 2)
def lerp(a, b, p): return a + (b - a) * p
def rgba(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def rrect(ctx, x, y, w, h, r):
    ctx.new_path()
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi)
    ctx.close_path()

def cam(ctx, t, T, a=1.0, b=1.06, dx=0, dy=0):
    p = ease(prog(t, 0, T)); s = lerp(a, b, p)
    ctx.translate(W / 2 + dx * p, H / 2 + dy * p); sc(ctx, s, s); ctx.translate(-W / 2, -H / 2)

def title(ctx, s, t, t0, y=170, size=86, col=WHITE, sub=None):
    p = ease(prog(t, t0, t0 + 0.6))
    if p <= 0: return
    ctx.save(); ctx.translate(0, -26 * (1 - p)); ctx.push_group()
    TP.titulo(ctx, s, 960, y, size, col, ow=11)
    if sub: TP.rotulo(ctx, sub, 960, y + 58, 36, (0.85, 0.88, 0.95))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(p); ctx.restore()

# ------------------------------------------------------------------ fondos
def noche(ctx, t, seed=1, a=1.0):
    night_sky(ctx, t, top=(0.045, 0.050, 0.095), bottom=(0.012, 0.015, 0.032), seed=seed)

def salon(ctx, t, warm=0.0):
    """interior de museo: muro de piedra con foco cenital"""
    vgrad(ctx, (0.085 + warm * 0.05, 0.082, 0.098), (0.020, 0.022, 0.034))
    g = cairo.RadialGradient(960, 180, 40, 960, 560, 900)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.74, 0.16 + warm * 0.08); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    ctx.set_source_rgba(0.5, 0.55, 0.7, 0.05); ctx.set_line_width(2)
    for x in range(0, W + 1, 240): ctx.move_to(x, 0); ctx.line_to(x, H); ctx.stroke()
    for y in range(140, H, 190): ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()

def calido(ctx, t):
    vgrad(ctx, (0.13, 0.09, 0.07), (0.035, 0.025, 0.030))
    god_rays(ctx, 400, -200, t, n=7, a=0.05)

def archivo(ctx, t):
    vgrad(ctx, (0.055, 0.060, 0.085), (0.015, 0.018, 0.030))
    ctx.push_group(); blueprint(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.30)

# ------------------------------------------------------------------ piezas del museo
def mascara_pakal(ctx, x, y, s=1.0, t=0.0, brillo=1.0, roto=False):
    """máscara funeraria de jade de Pakal: mosaico de placas irregulares, ojos de concha y obsidiana"""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    if brillo > 0:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, 340)
        g.add_color_stop_rgba(0, *JADE, 0.38 * brillo); g.add_color_stop_rgba(1, *JADE, 0)
        ctx.set_source(g); ctx.arc(0, 0, 340, 0, 2 * math.pi); ctx.fill()
    def cara(ctx):                                        # silueta de la máscara (frente ancha, mentón)
        ctx.new_path(); ctx.move_to(0, -196)
        ctx.curve_to(112, -196, 150, -120, 150, -36)
        ctx.curve_to(150, 70, 96, 182, 0, 204)
        ctx.curve_to(-96, 182, -150, 70, -150, -36)
        ctx.curve_to(-150, -120, -112, -196, 0, -196)
        ctx.close_path()
    for sx in (-1, 1):                                    # orejeras de jade
        ctx.save(); ctx.translate(sx * 168, -10)
        ctx.arc(0, 0, 46, 0, 2 * math.pi); rgba(ctx, JADE2); ctx.fill()
        ctx.arc(0, 0, 46, 0, 2 * math.pi); rgba(ctx, (0.55, 0.92, 0.75), 0.5); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(0, 0, 18, 0, 2 * math.pi); rgba(ctx, (0.04, 0.12, 0.10)); ctx.fill()
        ctx.restore()
    cara(ctx); rgba(ctx, (0.04, 0.12, 0.10)); ctx.fill()  # fondo oscuro = juntas del mosaico
    rnd = random.Random(11)
    ctx.save(); cara(ctx); ctx.clip()
    for row in range(-7, 9):                              # placas irregulares de jade
        for col in range(-6, 7):
            cx = col * 27 + (13 if row % 2 else 0) + rnd.uniform(-3, 3)
            cy = row * 28 + rnd.uniform(-3, 3)
            k = rnd.uniform(0, 1) * (1 - 0.35 * abs(cx) / 160)
            c = (lerp(JADE2[0], 0.46, k), lerp(JADE2[1], 0.86, k), lerp(JADE2[2], 0.62, k))
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(rnd.uniform(-0.18, 0.18))
            w2, h2 = 11.5 + rnd.uniform(-2, 2), 12 + rnd.uniform(-2, 2)
            ctx.move_to(-w2, -h2 + 2); ctx.line_to(-w2 + 3, -h2); ctx.line_to(w2, -h2 + 1)
            ctx.line_to(w2 - 1, h2); ctx.line_to(-w2 + 2, h2 - 1); ctx.close_path()
            rgba(ctx, c, 0.99); ctx.fill()
            ctx.move_to(-w2, -h2 + 2); ctx.line_to(w2, -h2 + 1)
            ctx.set_source_rgba(1, 1, 1, 0.14); ctx.set_line_width(2); ctx.stroke()
            ctx.restore()
    g = cairo.LinearGradient(-150, -200, 130, 200)        # volumen
    g.add_color_stop_rgba(0, 1, 1, 1, 0.14); g.add_color_stop_rgba(0.5, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.30)
    ctx.set_source(g); ctx.paint()
    ctx.restore()
    ctx.save(); cara(ctx); ctx.clip()                     # rasgos encima del mosaico
    for sx in (-1, 1):                                    # arcos de las cejas
        ctx.move_to(sx * 18, -92); ctx.curve_to(sx * 56, -118, sx * 96, -104, sx * 108, -74)
        rgba(ctx, (0.03, 0.11, 0.09), 0.85); ctx.set_line_width(13); ctx.stroke()
    ctx.move_to(-20, -96); ctx.curve_to(-6, -30, -16, 12, -34, 26)   # nariz (perfil maya)
    ctx.curve_to(0, 44, 0, 44, 34, 26); ctx.curve_to(16, 12, 6, -30, 20, -96)
    rgba(ctx, (0.10, 0.34, 0.26), 0.92); ctx.fill()
    ctx.move_to(-20, -96); ctx.curve_to(-6, -30, -16, 12, -34, 26)
    rgba(ctx, (0.02, 0.09, 0.08), 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    for sx in (-62, 62):                                  # ojos: concha + pupila de obsidiana
        ctx.save(); ctx.translate(sx, -52); sc(ctx, 1.45, 1.0)
        ctx.arc(0, 0, 25, 0, 2 * math.pi); rgba(ctx, (0.03, 0.10, 0.09)); ctx.fill()
        ctx.arc(0, 0, 21, 0, 2 * math.pi); rgba(ctx, (0.94, 0.92, 0.85)); ctx.fill()
        ctx.restore()
        ctx.arc(sx, -52, 11, 0, 2 * math.pi); rgba(ctx, OBSI); ctx.fill()
        ctx.arc(sx - 4, -56, 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    ctx.save(); ctx.translate(0, 92)                      # boca entreabierta
    ctx.move_to(-46, 0); ctx.curve_to(-20, -16, 20, -16, 46, 0)
    ctx.curve_to(20, 24, -20, 24, -46, 0); ctx.close_path()
    rgba(ctx, (0.04, 0.13, 0.11)); ctx.fill()
    ctx.move_to(-46, 0); ctx.curve_to(-20, 8, 20, 8, 46, 0)
    rgba(ctx, (0.55, 0.90, 0.72), 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    cara(ctx); rgba(ctx, (0.60, 0.95, 0.78), 0.55); ctx.set_line_width(5); ctx.stroke()
    if roto:
        ctx.move_to(-120, -80); ctx.line_to(-20, 20); ctx.line_to(60, 150)
        ctx.set_source_rgba(0, 0, 0, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def mono_obsidiana(ctx, x, y, s=1.0, t=0.0, brillo=1.0):
    """vaso de obsidiana en forma de mono (mexica): vidrio volcánico negro, pulido"""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    if brillo > 0:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, 260)
        g.add_color_stop_rgba(0, 0.55, 0.52, 0.82, 0.28 * brillo); g.add_color_stop_rgba(1, 0.55, 0.52, 0.82, 0)
        ctx.set_source(g); ctx.arc(0, 0, 260, 0, 2 * math.pi); ctx.fill()
    for sx in (-1, 1):                                        # orejas salientes
        ctx.save(); ctx.translate(sx * 92, -52); sc(ctx, 0.62, 1.0)
        ctx.arc(0, 0, 32, 0, 2 * math.pi); rgba(ctx, (0.11, 0.10, 0.15)); ctx.fill()
        ctx.arc(0, 0, 32, 0, 2 * math.pi); rgba(ctx, (0.68, 0.66, 0.90), 0.30); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(0, 0, 15, 0, 2 * math.pi); rgba(ctx, (0.05, 0.05, 0.08)); ctx.fill()
        ctx.restore()
    ctx.move_to(-78, -116)                                    # cuerpo de la vasija
    ctx.curve_to(-106, -4, -84, 100, 0, 118)
    ctx.curve_to(84, 100, 106, -4, 78, -116); ctx.close_path()
    g = cairo.LinearGradient(-90, -130, 100, 130)
    g.add_color_stop_rgba(0, 0.26, 0.25, 0.35, 1); g.add_color_stop_rgba(0.42, 0.06, 0.06, 0.10, 1)
    g.add_color_stop_rgba(0.75, 0.13, 0.12, 0.19, 1); g.add_color_stop_rgba(1, 0.05, 0.05, 0.08, 1)
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(0, -116); sc(ctx, 1.0, 0.28)   # boca de la vasija
    ctx.arc(0, 0, 78, 0, 2 * math.pi); rgba(ctx, (0.03, 0.03, 0.05)); ctx.fill()
    ctx.arc(0, 0, 78, 0, 2 * math.pi); rgba(ctx, (0.72, 0.70, 0.95), 0.55); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 0, 60, 0, 2 * math.pi); rgba(ctx, (0.55, 0.53, 0.75), 0.18); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    for sx in (-34, 34):                                       # ojos tallados (hundidos)
        ctx.save(); ctx.translate(sx, -24); sc(ctx, 1.2, 1.0)
        ctx.arc(0, 0, 19, 0, 2 * math.pi); rgba(ctx, (0.02, 0.02, 0.04)); ctx.fill()
        ctx.arc(0, -3, 19, 2.9, 6.1); rgba(ctx, (0.62, 0.60, 0.84), 0.45); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.move_to(-16, 8); ctx.curve_to(-6, 22, 6, 22, 16, 8)     # hocico
    rgba(ctx, (0.60, 0.58, 0.82), 0.35); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, -32, 44, 64, 20, 5)                              # boca tallada (hendidura recta)
    rgba(ctx, (0.02, 0.02, 0.04), 0.95); ctx.fill()
    for i in range(5):
        ctx.rectangle(-30 + i * 13, 46, 3, 16); rgba(ctx, (0.60, 0.58, 0.82), 0.35); ctx.fill()
    rrect(ctx, -32, 44, 64, 20, 5)
    rgba(ctx, (0.66, 0.64, 0.88), 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(-40, -58); ctx.rotate(-0.42)      # reflejo de vidrio volcánico
    sc(ctx, 1.0, 3.6); ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.20); ctx.fill()
    ctx.save(); ctx.translate(44, 24); ctx.rotate(-0.42)
    sc(ctx, 1.0, 2.2); ctx.arc(0, 0, 5, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    ctx.restore()

def disco_oro(ctx, x, y, s=1.0, t=0.0):
    """disco de oro y turquesa de la Tumba 7 de Monte Albán"""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s); ctx.rotate(math.sin(t * 0.4) * 0.05)
    g = cairo.RadialGradient(-30, -30, 8, 0, 0, 130)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.55, 1); g.add_color_stop_rgba(0.6, *ORO, 1)
    g.add_color_stop_rgba(1, 0.60, 0.42, 0.08, 1)
    ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    for i in range(16):
        a = i * math.pi / 8
        ctx.save(); ctx.rotate(a); ctx.translate(0, -92)
        ctx.arc(0, 0, 11, 0, 2 * math.pi); rgba(ctx, TURQ); ctx.fill()
        ctx.restore()
    ctx.arc(0, 0, 62, 0, 2 * math.pi); rgba(ctx, (0.70, 0.52, 0.10)); ctx.fill()
    ctx.arc(0, 0, 44, 0, 2 * math.pi); rgba(ctx, TURQ, 0.95); ctx.fill()
    ctx.arc(0, 0, 22, 0, 2 * math.pi); rgba(ctx, ORO); ctx.fill()
    ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.95, 0.7, 0.5); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def vitrina(ctx, x, y, w=320, h=400, t=0.0, vacia=False, dibujo=None, col=CYAN, luz=1.0):
    """vitrina de museo: pedestal, caja de cristal y foco"""
    ctx.save()
    rrect(ctx, x - w / 2 - 14, y + h / 2, w + 28, 120, 8); rgba(ctx, (0.10, 0.10, 0.14)); ctx.fill()
    if luz > 0:
        g = cairo.LinearGradient(x, y - h / 2 - 60, x, y + h / 2)
        c = (0.95, 0.85, 0.6) if not vacia else (0.5, 0.56, 0.72)
        g.add_color_stop_rgba(0, *c, 0.22 * luz); g.add_color_stop_rgba(1, *c, 0)
        ctx.set_source(g); ctx.move_to(x - 40, y - h / 2 - 60); ctx.line_to(x + 40, y - h / 2 - 60)
        ctx.line_to(x + w / 2, y + h / 2); ctx.line_to(x - w / 2, y + h / 2); ctx.close_path(); ctx.fill()
    if dibujo and not vacia:
        ctx.save(); ctx.translate(x, y + 20); dibujo(ctx, t); ctx.restore()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 6)
    ctx.set_source_rgba(0.75, 0.88, 1.0, 0.055); ctx.fill_preserve()
    ctx.set_source_rgba(*(RED if vacia else col), 0.85 if vacia else 0.55); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(x - w / 2 + 26, y - h / 2 + 18); ctx.line_to(x - w / 2 + 96, y + h / 2 - 30)
    ctx.set_source_rgba(1, 1, 1, 0.07); ctx.set_line_width(26); ctx.stroke()
    if vacia:
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12)
        TP.rotulo(ctx, "VACÍA", 0, 10, 46, RED, track=8)
        ctx.restore()
    ctx.restore()

def museo_paraguas(ctx, t, x=960, y=620, s=1.0):
    """el 'paraguas' del Museo Nacional de Antropología: cubierta cuadrada sobre una columna y la cortina de agua"""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    ctx.move_to(-620, -180); ctx.line_to(620, -180); ctx.line_to(600, -120); ctx.line_to(-600, -120)
    ctx.close_path(); rgba(ctx, (0.17, 0.17, 0.21)); ctx.fill()
    ctx.move_to(-620, -180); ctx.line_to(620, -180); ctx.line_to(620, -196); ctx.line_to(-620, -196)
    ctx.close_path(); rgba(ctx, (0.30, 0.32, 0.38)); ctx.fill()
    ctx.rectangle(-34, -120, 68, 300); rgba(ctx, (0.22, 0.22, 0.27)); ctx.fill()
    ctx.rectangle(-34, -120, 16, 300); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    rnd = random.Random(3)
    for i in range(130):                                        # cortina de agua
        px = -600 + (i * 9.3 + t * 40) % 1200
        py = -118 + ((i * 53 + t * 620) % 300)
        ctx.rectangle(px, py, 2, 22)
        ctx.set_source_rgba(0.68, 0.84, 1.0, 0.16 + 0.1 * rnd.random()); ctx.fill()
    ctx.save(); sc(ctx, 1.0, 0.22); ctx.arc(0, 180 / 0.22, 320, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.35, 0.55, 0.8, 0.22); ctx.fill()
    for i in range(10):                                          # salas alrededor
        bx = -900 + i * 200
        ctx.rectangle(bx, 180, 170, 90); rgba(ctx, (0.14, 0.14, 0.18)); ctx.fill()
        ctx.rectangle(bx, 180, 170, 6); rgba(ctx, (0.30, 0.32, 0.38)); ctx.fill()
        if (i * 7 + int(t * 0.6)) % 3 == 0:
            ctx.rectangle(bx + 40, 206, 90, 40); ctx.set_source_rgba(1, 0.86, 0.55, 0.30); ctx.fill()
    ctx.restore()

def conducto(ctx, x, y, t, p=1.0, ancho=460, alto=150):
    """conducto de aire acondicionado con rejilla que se abre"""
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -ancho / 2, -alto / 2, ancho, alto, 12); rgba(ctx, (0.16, 0.17, 0.21)); ctx.fill_preserve()
    ctx.set_source_rgba(0.55, 0.68, 0.85, 0.55); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, -ancho / 2 + 16, -alto / 2 + 14, ancho - 32, alto - 28, 8)
    rgba(ctx, (0.03, 0.04, 0.07)); ctx.fill()
    ctx.save(); ctx.translate(0, -alto / 2 - 10 * p); ctx.rotate(-0.55 * p)      # rejilla abriéndose
    rrect(ctx, -ancho / 2 + 16, 14, ancho - 32, alto - 28, 8)
    rgba(ctx, (0.26, 0.28, 0.34)); ctx.fill()
    for i in range(6):
        yy = 14 + 12 + i * ((alto - 52) / 6)
        ctx.rectangle(-ancho / 2 + 28, yy, ancho - 56, 7); rgba(ctx, (0.40, 0.44, 0.52)); ctx.fill()
    ctx.restore()
    for i in range(14):                                                          # aire
        a = (t * 1.3 + i * 0.4) % 1.0
        ctx.arc(-ancho / 2 + 40 + a * (ancho - 80), -16 + 26 * math.sin(a * 5 + i), 3.5, 0, 2 * math.pi)
        ctx.set_source_rgba(0.6, 0.85, 1.0, 0.25 * (1 - a)); ctx.fill()
    ctx.restore()

def closet(ctx, x, y, t, p_puerta=1.0, p_bolsa=0.0):
    """clóset de casa con una bolsa de lona dentro"""
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -300, -340, 600, 700, 10); rgba(ctx, (0.11, 0.10, 0.12)); ctx.fill()
    rrect(ctx, -280, -320, 560, 660, 8); rgba(ctx, (0.05, 0.05, 0.07)); ctx.fill()
    ctx.rectangle(-280, -150, 560, 10); rgba(ctx, (0.26, 0.21, 0.17)); ctx.fill()
    if p_bolsa > 0:                                                               # bolsa de lona
        ctx.save(); ctx.translate(0, 150); sc(ctx, p_bolsa, p_bolsa)
        ctx.move_to(-190, 40); ctx.curve_to(-200, -70, -120, -110, 0, -110)
        ctx.curve_to(120, -110, 200, -70, 190, 40); ctx.close_path()
        g = cairo.LinearGradient(-180, -110, 180, 50)
        g.add_color_stop_rgba(0, 0.42, 0.38, 0.30, 1); g.add_color_stop_rgba(1, 0.26, 0.23, 0.18, 1)
        ctx.set_source(g); ctx.fill()
        ctx.move_to(-190, 40); ctx.line_to(190, 40); ctx.line_to(176, 86); ctx.line_to(-176, 86)
        ctx.close_path(); rgba(ctx, (0.20, 0.18, 0.14)); ctx.fill()
        ctx.move_to(-120, -104); ctx.curve_to(-70, -168, 70, -168, 120, -104)
        ctx.set_source_rgba(0.20, 0.18, 0.14, 1); ctx.set_line_width(14); ctx.stroke()
        ctx.rectangle(-190, -34, 380, 12); ctx.set_source_rgba(0.9, 0.88, 0.8, 0.25); ctx.fill()
        ctx.restore()
    for sx, sg in ((-1, 1), (1, -1)):                                             # puertas
        ctx.save(); ctx.translate(sx * 300, 0); sc(ctx, 1 - 0.92 * p_puerta, 1)
        rrect(ctx, -300 if sx > 0 else 0, -340, 300, 700, 8)
        g = cairo.LinearGradient(0, -340, 0, 360)
        g.add_color_stop_rgba(0, 0.30, 0.24, 0.19, 1); g.add_color_stop_rgba(1, 0.19, 0.15, 0.12, 1)
        ctx.set_source(g); ctx.fill_preserve()
        ctx.set_source_rgba(0.1, 0.08, 0.06, 0.8); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.restore()

def telefono_carcel(ctx, x, y, t, p=1.0, escuchando=False):
    """teléfono de pared tras unos barrotes; si 'escuchando', ondas que salen hacia la derecha"""
    ctx.save(); ctx.translate(x, y)
    for i in range(7):
        bx = -220 + i * 74
        ctx.rectangle(bx, -300, 13, 620); rgba(ctx, (0.30, 0.33, 0.40), 0.55); ctx.fill()
    rrect(ctx, -92, -120, 184, 250, 12); rgba(ctx, (0.14, 0.15, 0.19)); ctx.fill_preserve()
    ctx.set_source_rgba(0.55, 0.68, 0.9, 0.5); ctx.set_line_width(3); ctx.stroke()
    for r in range(3):
        for c in range(3):
            ctx.arc(-46 + c * 46, -60 + r * 46, 13, 0, 2 * math.pi)
            rgba(ctx, (0.33, 0.36, 0.44)); ctx.fill()
    ctx.save(); ctx.translate(-150, -60); ctx.rotate(0.25)
    rrect(ctx, -22, -70, 44, 150, 20); rgba(ctx, (0.12, 0.13, 0.17)); ctx.fill()
    ctx.arc(0, -60, 25, 0, 2 * math.pi); rgba(ctx, (0.18, 0.19, 0.24)); ctx.fill()
    ctx.arc(0, 70, 25, 0, 2 * math.pi); rgba(ctx, (0.18, 0.19, 0.24)); ctx.fill()
    ctx.restore()
    ctx.move_to(-150, 12)                                                          # cable rizado
    for i in range(26):
        ctx.line_to(-150 + i * 3.2 + 12 * math.sin(i * 1.1), 12 + i * 5.0)
    ctx.set_source_rgba(0.26, 0.28, 0.34, 0.95); ctx.set_line_width(7); ctx.stroke()
    if escuchando:
        for i in range(4):
            a = (t * 0.9 + i * 0.25) % 1.0
            ctx.arc(110, -40, 60 + a * 240, -0.7, 0.7)
            ctx.set_source_rgba(*CYAN, 0.55 * (1 - a)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def caja(ctx, cx, cy, w, h, t, t0, col=CYAN, a=0.13):
    p = pop(t, t0)
    if p <= 0.01: return 0
    ctx.save(); ctx.translate(cx, cy); sc(ctx, p, p)
    rrect(ctx, -w / 2, -h / 2, w, h, 16); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.85); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    return p

def card_box(ctx, x, y, w, h, col=CYAN, a=0.13, r=16):
    rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.8); ctx.set_line_width(3); ctx.stroke()

def chip(ctx, nombre, texto, x, y, t, t0, col=CYAN, w=680, size=42):
    IC.chip(ctx, nombre, texto, x, y, w=w, h=132, color=col, p=pop(t, t0), size=size)

def calendar_card(ctx, x, y, t, t0, dia, mes, anio, col=RED):
    p = pop(t, t0)
    if p <= 0.01: return
    ctx.save(); ctx.translate(x, y); sc(ctx, p, p)
    rrect(ctx, -140, -170, 280, 340, 18); ctx.set_source_rgba(0.95, 0.94, 0.90, 0.97); ctx.fill()
    rrect(ctx, -140, -170, 280, 88, 18); ctx.set_source_rgba(*col, 0.95); ctx.fill()
    ctx.rectangle(-140, -112, 280, 30); ctx.set_source_rgba(*col, 0.95); ctx.fill()
    TP.rotulo(ctx, mes, 0, -112, 44, (1, 1, 1), track=4)
    TP.cifra(ctx, dia, 0, 60, 170, (0.10, 0.10, 0.13), ow=0)
    TP.rotulo(ctx, anio, 0, 130, 40, (0.35, 0.35, 0.40), track=5, ow=0)
    ctx.restore()

def mapa_mx(ctx, t, x=70, y=60, w=900, h=960, zoom=1.0, destacar=(), centro=None):
    ctx.save(); rrect(ctx, x - 10, y - 10, w + 20, h + 20, 18)
    ctx.set_source_rgba(0.35, 0.55, 0.85, 0.20); ctx.set_line_width(3); ctx.stroke()
    proj = M.mapa_mexico(ctx, x, y, w, h, destacar=destacar, t=t, zoom=zoom, centro=centro)
    ctx.restore(); return proj

def persona(ctx, x, y, h=420, t=0.0, col=(0.11, 0.12, 0.17), rim=(1.0, 0.75, 0.35)):
    g = cairo.RadialGradient(x, y - h * 0.45, 10, x, y - h * 0.45, h * 0.75)
    g.add_color_stop_rgba(0, 0.30, 0.36, 0.50, 0.30); g.add_color_stop_rgba(1, 0.3, 0.36, 0.5, 0)
    ctx.set_source(g); ctx.arc(x, y - h * 0.45, h * 0.75, 0, 2 * math.pi); ctx.fill()
    silueta(ctx, x, y, h, col=col, rim=rim)

def seg_bar(ctx, x, y, w, h, p, col=CYAN, bg=(0.3, 0.33, 0.4)):
    rrect(ctx, x, y, w, h, h / 2); ctx.set_source_rgba(*bg, 0.30); ctx.fill()
    if p > 0:
        rrect(ctx, x, y, max(h, w * clamp(p)), h, h / 2); ctx.set_source_rgba(*col, 0.95); ctx.fill()

def reloj(ctx, x, y, r, hora, minuto, t, col=CYAN):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(0.06, 0.07, 0.10, 0.95); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.8); ctx.set_line_width(5); ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(x + math.sin(a) * (r - 14), y - math.cos(a) * (r - 14))
        ctx.line_to(x + math.sin(a) * (r - 28), y - math.cos(a) * (r - 28))
        ctx.set_source_rgba(*col, 0.5); ctx.set_line_width(4); ctx.stroke()
    ah = (hora % 12 + minuto / 60) * math.pi / 6
    am = minuto * math.pi / 30
    ctx.move_to(x, y); ctx.line_to(x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5)
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x + math.sin(am) * r * 0.74, y - math.cos(am) * r * 0.74)
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.set_source_rgba(*col); ctx.fill()

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.07)
    letterbox(ctx, 60)
    museo_paraguas(ctx, t, 960, 660, 1.0)
    reloj(ctx, 1520, 300, 110, 8, 2, t, CYAN)
    TP.rotulo(ctx, "25 DE DICIEMBRE DE 1985 · CIUDAD DE MÉXICO", 960, 140, 38, (0.92, 0.94, 1.0))
    if t > 1.6: sticker(ctx, "CAMBIO DE GUARDIA", 470, 300, t, 1.6, style="paper", size=62)

def s02(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.02, 1.09)
    vitrina(ctx, 420, 520, 330, 420, t, vacia=t > 1.0, luz=0.8)
    vitrina(ctx, 960, 520, 330, 420, t, vacia=t > 1.6, luz=0.8)
    vitrina(ctx, 1500, 520, 330, 420, t, vacia=t > 2.2, luz=0.8)
    if t > 2.8: TP.titulo(ctx, "SALA MAYA", 960, 150, 74, RED, ow=11)
    if t > 3.4: sticker(ctx, "VACÍAS", 960, 820, t, 3.4, style="red", size=86)

def s03(ctx, t, T):
    archivo(ctx, t)
    p = pop(t, 0.3)
    if p > 0.01:
        ctx.save(); ctx.translate(960, 440); sc(ctx, p, p)
        card_box(ctx, -520, -150, 1040, 300, GOLD, 0.10, 22)
        TP.titulo(ctx, "¿CUÁNTAS PIEZAS", 0, -40, 72, WHITE, ow=10)
        TP.titulo(ctx, "FALTAN?", 0, 60, 72, GOLD, ow=10)
        ctx.restore()
    if t > 1.4: chip(ctx, "calendar-x", "TRES DÍAS SIN RESPUESTA", 960, 740, t, 1.4, RED, w=760)

def s04(ctx, t, T):
    noche(ctx, t, seed=11); cam(ctx, t, T, 1.0, 1.05)
    title(ctx, "EL ROBO DEL SIGLO", t, 0.1, y=190, size=96, col=GOLD,
          sub="CASO REAL · MUSEO NACIONAL DE ANTROPOLOGÍA · 1985")
    mascara_pakal(ctx, 960, 650, 0.95 * pop(t, 0.8), t)

def s05(ctx, t, T):
    calido(ctx, t)
    TP.rotulo(ctx, "SIN HERIDOS · SIN VÍCTIMAS", 960, 180, 44, (0.92, 0.9, 0.86))
    chip(ctx, "landmark", "LO QUE SE PERDIÓ FUE PATRIMONIO", 960, 470, t, 0.5, GOLD, w=900, size=46)
    chip(ctx, "hourglass", "MIL QUINIENTOS AÑOS BAJO TIERRA", 960, 650, t, 1.3, CYAN, w=900, size=46)

def s06(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    TP.rotulo(ctx, "MEDIADOS DE 1985", 960, 140, 40, (0.9, 0.92, 1.0))
    for i in range(10):
        p = pop(t, 0.4 + i * 0.18, 0.35)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(360 + (i % 5) * 300, 420 + (i // 5) * 260); sc(ctx, p, p)
        IC.icono(ctx, "footprints", 0, 0, 120, (0.55, 0.78, 1.0), alpha=0.9)
        ctx.restore()
    if t > 2.6:
        TP.cifra(ctx, "50 VISITAS", 960, 900, 110, GOLD)

def s07(ctx, t, T):
    noche(ctx, t, seed=5)
    for i, (x, nom) in enumerate(((600, "ESTUDIANTE 1"), (1320, "ESTUDIANTE 2"))):
        p = pop(t, 0.3 + i * 0.5)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(x, 560); sc(ctx, p, p); persona(ctx, 0, 220, 440, t); ctx.restore()
        if t > 1.6 + i * 0.4: TP.rotulo(ctx, nom, x, 760, 38, (0.85, 0.88, 0.95))
    if t > 2.6: chip(ctx, "graduation-cap", "VETERINARIA · SIN ANTECEDENTES", 960, 880, t, 2.6, CYAN, w=820)

def s08(ctx, t, T):
    archivo(ctx, t)
    datos = (("camera", "DÓNDE ESTÁN LAS CÁMARAS", CYAN), ("clock", "A QUÉ HORA PASAN LOS GUARDIAS", GOLD),
             ("door-open", "QUÉ PUERTAS QUEDAN ABIERTAS", VIOLET), ("banknote", "CUÁNTO VALE CADA PIEZA", RED))
    for i, (ic, s, c) in enumerate(datos):
        chip(ctx, ic, s, 960, 300 + i * 165, t, 0.3 + i * 0.5, c, w=980, size=44)

def s09(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.08)
    conducto(ctx, 960, 470, t, p=ease(prog(t, 0.8, 2.2)), ancho=700, alto=240)
    if t > 2.4:
        TP.titulo(ctx, "UN CONDUCTO DE AIRE", 960, 820, 66, GOLD, ow=10)
        TP.rotulo(ctx, "SIN UNA SOLA PUERTA DE POR MEDIO", 960, 880, 38, (0.9, 0.92, 1.0))

def s10(ctx, t, T):
    archivo(ctx, t)
    calendar_card(ctx, 560, 480, t, 0.3, "1", "ENERO", "1986", (0.4, 0.45, 0.6))
    if t > 1.2:
        ctx.save(); ctx.translate(960, 480); ctx.rotate(0.0)
        IC.icono(ctx, "arrow-right", 0, 0, 150, RED, grosor=2.6); ctx.restore()
    calendar_card(ctx, 1360, 480, t, 1.6, "24", "DICIEMBRE", "1985", RED)
    if t > 2.4: chip(ctx, "wrench", "IBAN A REPARAR EL AIRE", 960, 880, t, 2.4, GOLD, w=700)

def s11(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    for i in range(8):
        p = pop(t, 0.3 + i * 0.1, 0.3)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(820 + (i % 4) * 110, 470 + (i // 4) * 170); sc(ctx, p, p)
        icon(ctx, "police_officer", 0, 0, 120); ctx.restore()
    if t > 1.6: caja(ctx, 1035, 540, 560, 400, t, 1.6, GOLD, 0.06)
    if t > 2.2:
        TP.cifra(ctx, "45.000 m²", 420, 440, 110, GOLD)
        TP.rotulo(ctx, "DE MUSEO", 420, 500, 40, (0.9, 0.92, 1.0))
        TP.rotulo(ctx, "LOS OCHO,", 420, 620, 44, (0.95, 0.95, 1.0))
        TP.rotulo(ctx, "EN UN SOLO PUNTO", 420, 680, 44, RED)

def s12(ctx, t, T):
    noche(ctx, t, seed=9); cam(ctx, t, T, 1.0, 1.06)
    for i, (ic, s) in enumerate((("volume-off", "SIN VIOLENCIA"), ("bell-off", "SIN ALARMAS"), ("ban", "SIN UN DISPARO"))):
        chip(ctx, ic, s, 520, 330 + i * 170, t, 0.3 + i * 0.45, CYAN, w=640, size=44)
    if t > 1.9:
        ctx.save(); ctx.translate(1420, 540); sc(ctx, pop(t, 1.9), pop(t, 1.9))
        IC.icono_glow(ctx, "fence", 0, -120, 220, GOLD)
        IC.icono(ctx, "air-vent", 0, 150, 200, CYAN, grosor=2.3)
        ctx.restore()

def s13(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.02, 1.08)
    for i in range(7):
        p = pop(t, 0.3 + i * 0.22, 0.3)
        if p <= 0.01: continue
        x, y = 360 + (i % 4) * 400, 420 + (i // 4) * 300
        ctx.save(); ctx.translate(x, y); sc(ctx, p * 0.52, p * 0.52)
        vitrina(ctx, 0, 0, 330, 400, t, vacia=True, luz=0.5); ctx.restore()
    if t > 2.2:
        TP.cifra(ctx, "7 VITRINAS · 3 SALAS", 960, 160, 86, GOLD)
    if t > 2.9: TP.rotulo(ctx, "MAYA · MEXICA · OAXACA Y COSTA DEL GOLFO", 960, 860, 38, (0.9, 0.92, 1.0))

def s14(ctx, t, T):
    noche(ctx, t, seed=14); cam(ctx, t, T, 1.0, 1.05)
    p = pop(t, 0.4)
    if p > 0.01:
        ctx.save(); ctx.translate(960, 420); sc(ctx, p, p)
        card_box(ctx, -620, -170, 1240, 340, GOLD, 0.10, 22)
        TP.rotulo(ctx, "\"LAS PUERTAS DE LAS SALAS", 0, -40, 52, (1, 1, 1))
        TP.rotulo(ctx, "ESTABAN ABIERTAS\"", 0, 40, 52, GOLD)
        ctx.restore()
    if t > 1.8: TP.rotulo(ctx, "DECLARACIÓN DE CARLOS PERCHES", 960, 700, 36, (0.8, 0.83, 0.9))
    if t > 2.6: sticker(ctx, "CON RELATIVA FACILIDAD", 960, 840, t, 2.6, style="orange", size=56)

def s15(ctx, t, T):
    calido(ctx, t); cam(ctx, t, T, 1.0, 1.07)
    mascara_pakal(ctx, 700, 540, 1.25 * min(1, pop(t, 0.2)), t)
    if t > 1.4: chip(ctx, "gem", "JADE: 200 Y TANTAS PIEZAS", 1430, 380, t, 1.4, JADE, w=680, size=40)
    if t > 2.0: chip(ctx, "eye", "OJOS DE CONCHA Y OBSIDIANA", 1430, 540, t, 2.0, CYAN, w=680, size=40)
    if t > 2.6: chip(ctx, "crown", "PAKAL · PALENQUE", 1430, 700, t, 2.6, GOLD, w=680, size=40)

def s16(ctx, t, T):
    noche(ctx, t, seed=16); cam(ctx, t, T, 1.0, 1.06)
    mono_obsidiana(ctx, 620, 540, 1.5 * min(1, pop(t, 0.2)), t)
    if t > 1.6:
        TP.rotulo(ctx, "VASO DE OBSIDIANA", 1380, 330, 46, (0.95, 0.95, 1.0))
        TP.rotulo(ctx, "EN FORMA DE MONO", 1380, 390, 46, CYAN)
    if t > 2.4:
        TP.cifra(ctx, "27 MILLONES US$", 1380, 580, 100, GOLD)
        TP.rotulo(ctx, "EN EL MERCADO NEGRO", 1380, 650, 36, (0.88, 0.9, 0.96))
    if t > 3.2: sticker(ctx, "UN SOLO BLOQUE", 1380, 800, t, 3.2, style="paper", size=52)

def s17(ctx, t, T):
    calido(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    disco_oro(ctx, 520, 480, 1.1 * min(1, pop(t, 0.2)), t)
    if t > 1.0: chip(ctx, "circle-dot", "PECTORAL DEL DIOS MURCIÉLAGO", 1300, 300, t, 1.0, VIOLET, w=760, size=40)
    if t > 1.6: chip(ctx, "droplets", "CENOTE SAGRADO DE CHICHÉN ITZÁ", 1300, 460, t, 1.6, CYAN, w=760, size=40)
    if t > 2.2:
        TP.cifra(ctx, "94", 1180, 720, 150, ORO); TP.rotulo(ctx, "DE ORO", 1180, 790, 38, (0.92, 0.9, 0.84))
        TP.cifra(ctx, "+60", 1480, 720, 150, JADE); TP.rotulo(ctx, "DE PALENQUE", 1480, 790, 38, (0.9, 0.95, 0.92))

def s18(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.06)
    reloj(ctx, 520, 480, 170, 8, 0, t, GOLD)
    vitrina(ctx, 1340, 500, 330, 420, t, vacia=True, luz=0.7)
    if t > 1.6: TP.rotulo(ctx, "8:00 DE LA MAÑANA", 520, 740, 46, (0.95, 0.95, 1.0))
    if t > 2.4: sticker(ctx, "EMPIEZA EL SEGUNDO PROBLEMA", 960, 880, t, 2.4, style="red", size=54)

def s19(ctx, t, T):
    archivo(ctx, t)
    if t > 0.3:
        TP.titulo(ctx, "¿CUÁNTAS PIEZAS FALTAN?", 960, 180, 72, WHITE, ow=10)
    for i, (n, s, c, t0) in enumerate((("140", "PRIMERA CIFRA", (0.55, 0.6, 0.72), 1.0),
                                       ("124", "CATÁLOGO OFICIAL", GOLD, 2.0))):
        p = pop(t, t0)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(620 + i * 680, 540); sc(ctx, p, p)
        card_box(ctx, -250, -170, 500, 340, c, 0.10, 20)
        TP.cifra(ctx, n, 0, 50, 200, c, ow=0)
        TP.rotulo(ctx, s, 0, 130, 36, (0.9, 0.92, 0.98), ow=0)
        ctx.restore()
    if t > 3.0: chip(ctx, "circle-question-mark", "NADIE PODÍA ASEGURARLO", 960, 880, t, 3.0, RED, w=700)

def s20(ctx, t, T):
    archivo(ctx, t)
    faltas = (("clipboard-x", "SIN INVENTARIO EXACTO"), ("camera-off", "SIN FOTO DE CADA PIEZA"),
              ("ruler", "SIN MEDIDAS NI PESO EN FICHA"))
    for i, (ic, s) in enumerate(faltas):
        chip(ctx, ic, s, 960, 350 + i * 190, t, 0.3 + i * 0.6, RED, w=980, size=46)
    if t > 2.4: TP.rotulo(ctx, "MÉXICO, 1985", 960, 180, 42, (0.88, 0.9, 0.96))

def s21(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.04)
    TP.titulo(ctx, "SI NO SABES QUÉ TE ROBARON…", 960, 160, 64, GOLD, ow=10)
    pasos = (("ship", "NO PUEDES AVISAR A LAS ADUANAS", CYAN),
             ("globe", "NO PUEDES PEDIRLO A INTERPOL", VIOLET),
             ("gavel", "NO PUEDES PROBAR QUE ES TUYO", RED))
    for i, (ic, s, c) in enumerate(pasos):
        chip(ctx, ic, s, 960, 370 + i * 180, t, 0.4 + i * 0.7, c, w=1000, size=46)

def s22(ctx, t, T):
    noche(ctx, t, seed=22)
    if t > 0.3: chip(ctx, "globe", "INTERPOL", 520, 330, t, 0.3, CYAN, w=560, size=46)
    if t > 1.0:
        p = pop(t, 1.0)
        ctx.save(); ctx.translate(1380, 400); sc(ctx, p, p)
        card_box(ctx, -340, -150, 680, 300, GOLD, 0.10, 20)
        TP.cifra(ctx, "50 MILLONES", 0, -10, 90, GOLD, ow=0)
        TP.rotulo(ctx, "DE PESOS DE RECOMPENSA", 0, 60, 36, (0.92, 0.93, 0.98), ow=0)
        ctx.restore()
    if t > 2.2: sticker(ctx, "NADIE LA COBRÓ", 1380, 660, t, 2.2, style="red", size=58)
    if t > 3.0: chip(ctx, "shield", "700 MILLONES PARA SEGURIDAD", 700, 790, t, 3.0, VIOLET, w=800, size=40)

def s23(ctx, t, T):
    salon(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    for i in range(8):
        p = pop(t, 0.2 + i * 0.09, 0.3)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(430 + (i % 4) * 190, 420 + (i // 4) * 200); sc(ctx, p * 0.9, p * 0.9)
        icon(ctx, "police_officer", 0, 0, 120); ctx.restore()
    if t > 1.6: chip(ctx, "cookie", "GALLETAS Y VASOS CON LICOR", 1430, 420, t, 1.6, GOLD, w=640, size=38)
    if t > 2.2: chip(ctx, "route-off", "SIN RONDINES", 1430, 580, t, 2.2, RED, w=640, size=38)
    if t > 2.8: chip(ctx, "door-open", "PUERTAS SIN CERRAR", 1430, 740, t, 2.8, RED, w=640, size=38)

def s24(ctx, t, T):
    archivo(ctx, t)
    TP.rotulo(ctx, "DÓNDE BUSCÓ LA POLICÍA", 960, 170, 44, (0.9, 0.92, 1.0))
    for i, (ic, s) in enumerate((("store", "ANTICUARIOS"), ("user-round", "COLECCIONISTAS"), ("gavel", "CASAS DE SUBASTAS"))):
        p = pop(t, 0.4 + i * 0.5)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(420 + i * 540, 500); sc(ctx, p, p)
        card_box(ctx, -230, -200, 460, 400, CYAN, 0.10, 20)
        IC.icono(ctx, ic, 0, -60, 150, CYAN, grosor=2.2)
        TP.rotulo(ctx, s, 0, 110, 40, (0.95, 0.95, 1.0), ow=0)
        ctx.restore()
    if t > 2.6: TP.rotulo(ctx, "EUROPA Y ESTADOS UNIDOS", 960, 880, 40, (0.85, 0.88, 0.95))

def s25(ctx, t, T):
    noche(ctx, t, seed=25); cam(ctx, t, T, 1.0, 1.05)
    if t > 0.4:
        TP.cifra(ctx, "3 AÑOS Y MEDIO", 960, 380, 190, (0.72, 0.80, 0.95))
        TP.rotulo(ctx, "SIN UNA SOLA PIEZA EN EL MERCADO", 960, 460, 46, (0.88, 0.9, 0.96))
    if t > 1.8: sticker(ctx, "EL CASO SE ENFRÍA", 960, 650, t, 1.8, style="blue", size=66)
    if t > 2.6: TP.rotulo(ctx, "\"YA ESTÁ EN LA CAJA FUERTE DE ALGÚN COLECCIONISTA\"", 960, 800, 38, (0.78, 0.82, 0.9))

def s26(ctx, t, T):
    calido(ctx, t); cam(ctx, t, T, 1.0, 1.06)
    mascara_pakal(ctx, 960, 480, 1.0, t, brillo=1.0)
    if t > 1.2:
        TP.titulo(ctx, "DEMASIADO FAMOSAS", 960, 840, 72, GOLD, ow=11)

def s27(ctx, t, T):
    archivo(ctx, t)
    p = pop(t, 0.3)
    if p > 0.01:
        ctx.save(); ctx.translate(520, 520); sc(ctx, p, p)
        card_box(ctx, -330, -230, 660, 460, (0.45, 0.5, 0.62), 0.10, 20)
        IC.icono(ctx, "amphora" if IC.existe("amphora") else "flask-conical", 0, -60, 190, (0.7, 0.75, 0.85), grosor=2.0)
        TP.rotulo(ctx, "UNA VASIJA ANÓNIMA", 0, 120, 40, (0.9, 0.92, 0.98), ow=0)
        TP.rotulo(ctx, "SE VENDE EN SECRETO", 0, 176, 36, (0.65, 0.7, 0.8), ow=0)
        ctx.restore()
    p2 = pop(t, 1.4)
    if p2 > 0.01:
        ctx.save(); ctx.translate(1400, 520); sc(ctx, p2, p2)
        card_box(ctx, -330, -230, 660, 460, RED, 0.10, 20)
        mascara_pakal(ctx, 0, -40, 0.62, t, brillo=0.5)
        TP.rotulo(ctx, "LA MÁSCARA DE PAKAL", 0, 150, 40, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "LA RECONOCE CUALQUIERA", 0, 200, 34, RED, ow=0)
        ctx.restore()

def s28(ctx, t, T):
    noche(ctx, t, seed=28); cam(ctx, t, T, 1.0, 1.06)
    proj = mapa_mx(ctx, t, 70, 60, 880, 960, zoom=3.6, centro=(-99.2, 19.47), destacar=("México", "Distrito Federal"))
    M.pin(ctx, proj, "Museo de Antropología", t, 0.5, label="EL MUSEO", dy=-30, size=28, glow_f=glow)
    M.hilo(ctx, proj, ["Museo de Antropología", "Ciudad Satélite"], p=ease(prog(t, 1.2, 2.6)))
    M.pin(ctx, proj, "Ciudad Satélite", t, 2.2, label="UNA CASA, AL NORTE", dy=-30, size=28,
          color=GOLD, glow_f=glow)
    if t > 3.0:
        TP.rotulo(ctx, "LAS PIEZAS NUNCA", 1420, 420, 48, (0.95, 0.95, 1.0))
        TP.rotulo(ctx, "SALIERON DE LA CIUDAD", 1420, 480, 48, GOLD)

def s29(ctx, t, T):
    noche(ctx, t, seed=29)
    proj = mapa_mx(ctx, t, 60, 70, 900, 940, zoom=1.0, destacar=("Guerrero", "Distrito Federal"))
    M.pin(ctx, proj, "Ciudad de México", t, 0.4, label="CDMX", dy=-30, size=26, glow_f=glow)
    M.hilo(ctx, proj, ["Ciudad de México", "Acapulco"], p=ease(prog(t, 1.0, 2.6)))
    M.pin(ctx, proj, "Acapulco", t, 2.2, label="ACAPULCO", dx=-110, dy=30, size=28, color=GOLD, glow_f=glow)
    if t > 2.8:
        ctx.save(); ctx.translate(1430, 420); sc(ctx, pop(t, 2.8), pop(t, 2.8))
        IC.icono_glow(ctx, "tree-palm", 0, 0, 220, GOLD); ctx.restore()
        TP.rotulo(ctx, "DEJAR PASAR EL TIEMPO", 1430, 640, 44, (0.92, 0.94, 1.0))

def s30(ctx, t, T):
    noche(ctx, t, seed=30); cam(ctx, t, T, 1.0, 1.05)
    ctx.save(); ctx.translate(560, 540); sc(ctx, pop(t, 0.3), pop(t, 0.3))
    persona(ctx, 0, 230, 460, t); ctx.restore()
    if t > 1.2:
        ctx.save(); ctx.translate(1340, 540); sc(ctx, pop(t, 1.2), pop(t, 1.2))
        persona(ctx, 0, 230, 460, t, rim=(1.0, 0.45, 0.30)); ctx.restore()
    if t > 2.0:
        TP.chyron(ctx, "SALVADOR GUTIÉRREZ", "alias \"el Cabo\" · Acapulco", x=1000, y=700, t=t, t0=2.0)
    if t > 2.6: sticker(ctx, "CONTACTO", 560, 300, t, 2.6, style="orange", size=56)

def s31(ctx, t, T):
    archivo(ctx, t)
    mascara_pakal(ctx, 560, 470, 0.70 * min(1, pop(t, 0.3)), t, brillo=0.6)
    if t > 1.2:
        ctx.save(); ctx.translate(960, 470)
        IC.icono(ctx, "arrow-left-right", 0, 0, 150, RED, grosor=2.6); ctx.restore()
    if t > 1.8:
        ctx.save(); ctx.translate(1380, 470); sc(ctx, pop(t, 1.8), pop(t, 1.8))
        card_box(ctx, -260, -170, 520, 340, RED, 0.10, 20)
        TP.cifra(ctx, "2 PIEZAS", 0, -20, 110, RED, ow=0)
        TP.rotulo(ctx, "CAMBIADAS POR DROGA", 0, 60, 36, (0.95, 0.9, 0.9), ow=0)
        ctx.restore()
    if t > 2.8: TP.rotulo(ctx, "SEGÚN LA VERSIÓN QUE RECOGEN LAS FUENTES", 960, 830, 34, (0.75, 0.78, 0.86))

def s32(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.04)
    for i, (ic, s, c, sub) in enumerate((("palette", "MERCADO DEL ARTE", (0.45, 0.52, 0.68), "AHÍ BUSCABAN TODOS"),
                                         ("pill", "MERCADO DE LA DROGA", RED, "AHÍ NO MIRABA NADIE"))):
        p = pop(t, 0.4 + i * 0.9)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(560 + i * 800, 500); sc(ctx, p, p)
        card_box(ctx, -330, -240, 660, 480, c, 0.11, 22)
        IC.icono(ctx, ic, 0, -80, 170, c, grosor=2.2)
        TP.rotulo(ctx, s, 0, 90, 44, (1, 1, 1), ow=0)
        TP.rotulo(ctx, sub, 0, 150, 34, c, ow=0)
        ctx.restore()
    if t > 2.6: sticker(ctx, "SALIERON POR EL LADO EQUIVOCADO", 960, 880, t, 2.6, style="orange", size=52)

def s33(ctx, t, T):
    noche(ctx, t, seed=33); cam(ctx, t, T, 1.0, 1.05)
    calendar_card(ctx, 540, 480, t, 0.3, "1", "ENERO", "1989", CYAN)
    if t > 1.2:
        ctx.save(); ctx.translate(1340, 460); sc(ctx, pop(t, 1.2), pop(t, 1.2))
        icon(ctx, "police_car", 0, 0, 300); ctx.restore()
    if t > 2.0: chip(ctx, "file-x", "POR UN ASUNTO SIN RELACIÓN", 1340, 760, t, 2.0, GOLD, w=740, size=40)

def s34(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.04)
    telefono_carcel(ctx, 520, 500, t, escuchando=False)
    if t > 1.0:
        ctx.save(); ctx.translate(1340, 440); sc(ctx, pop(t, 1.0), pop(t, 1.0))
        card_box(ctx, -420, -200, 840, 400, GOLD, 0.10, 22)
        TP.rotulo(ctx, "\"CONOZCO A UN MUCHACHO", 0, -60, 46, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "QUE ME OFRECIÓ PIEZAS", 0, 10, 46, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "PREHISPÁNICAS\"", 0, 80, 46, GOLD, ow=0)
        ctx.restore()
    if t > 2.4: sticker(ctx, "Y DA UN NOMBRE", 1340, 760, t, 2.4, style="red", size=58)

def s35(ctx, t, T):
    archivo(ctx, t)
    for i, (ic, s, c) in enumerate((("message-circle-exclamation-point", "LA PALABRA DE UN DETENIDO", RED),
                                    ("handshake", "QUE GANA ALGO SI HABLA", RED),
                                    ("gavel", "UN JUEZ NO CONDENA CON ESO", (0.5, 0.56, 0.7)))):
        chip(ctx, ic, s, 960, 340 + i * 190, t, 0.3 + i * 0.6, c, w=1000, size=46)
    if t > 2.2:
        TP.titulo(ctx, "ERA UNA PISTA, NO UNA PRUEBA", 960, 170, 60, GOLD, ow=10)

def s36(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.06)
    telefono_carcel(ctx, 620, 520, t, escuchando=t > 1.4)
    if t > 1.0:
        TP.chyron(ctx, "JAVIER COELLO TREJO", "subprocurador", x=1080, y=300, t=t, t0=1.0)
    if t > 2.0: chip(ctx, "phone-call", "INTERVENIR LAS LÍNEAS DE LAS CÁRCELES", 1340, 600, t, 2.0, CYAN, w=900, size=40)

def s37(ctx, t, T):
    archivo(ctx, t)
    n = int(clamp(prog(t, 0.3, 3.2)) * 18)
    for i in range(n):
        x, y = 330 + (i % 6) * 250, 330 + (i // 6) * 210
        ctx.save(); ctx.translate(x, y)
        IC.icono(ctx, "phone-call", 0, 0, 110, CYAN if i % 3 else GOLD, alpha=0.95, grosor=2.2)
        ctx.restore()
    if t > 2.4: TP.rotulo(ctx, "UNA POR UNA, TODAS LAS LLAMADAS", 960, 880, 46, (0.92, 0.94, 1.0))

def s38(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.04)
    if t > 0.3:
        ctx.save(); ctx.translate(520, 470); sc(ctx, pop(t, 0.3), pop(t, 0.3))
        IC.icono_glow(ctx, "antenna", 0, 0, 260, CYAN); ctx.restore()
    for i, (s, c) in enumerate((("YA ESTABA DETENIDO", CYAN), ("LÍNEAS POR UN SOLO LUGAR", GOLD),
                                ("NADIE LO USÓ EN 3 AÑOS", RED))):
        if t > 1.0 + i * 0.6:
            p = pop(t, 1.0 + i * 0.6)
            ctx.save(); ctx.translate(1340, 350 + i * 190); sc(ctx, p, p)
            card_box(ctx, -420, -72, 840, 144, c, 0.12, 18)
            TP.rotulo(ctx, s, 0, 16, 44, (1, 1, 1), ow=0); ctx.restore()

def s39(ctx, t, T):
    noche(ctx, t, seed=39)
    proj = mapa_mx(ctx, t, 70, 60, 880, 960, zoom=5.5, centro=(-99.21, 19.47),
                   destacar=("México", "Distrito Federal"))
    M.pin(ctx, proj, "Museo de Antropología", t, 0.4, label="EL MUSEO", dy=-30, size=26, glow_f=glow)
    M.pin(ctx, proj, "Naucalpan", t, 1.4, label="NAUCALPAN", dy=-30, size=28, color=GOLD, glow_f=glow)
    if t > 2.2:
        TP.chyron(ctx, "CARLOS PERCHES TREVIÑO", "la casa de sus padres", x=1020, y=620, t=t, t0=2.2)

def s40(ctx, t, T):
    archivo(ctx, t)
    if t > 0.3:
        ctx.save(); ctx.translate(560, 470); sc(ctx, pop(t, 0.3), pop(t, 0.3))
        IC.icono_glow(ctx, "binoculars", 0, 0, 280, CYAN); ctx.restore()
    if t > 1.2:
        TP.cifra(ctx, "45", 1360, 440, 300, GOLD)
        TP.rotulo(ctx, "DÍAS DE VIGILANCIA", 1360, 530, 48, (0.92, 0.94, 1.0))
    if t > 2.2: seg_bar(ctx, 1000, 700, 720, 26, ease(prog(t, 2.2, 4.0)), GOLD)
    if t > 2.4: chip(ctx, "eye", "SIN ENTRAR", 560, 790, t, 2.4, RED, w=440, size=42)

def s41(ctx, t, T):
    archivo(ctx, t)
    for i, (ic, s, c) in enumerate((("door-open", "SI ENTRAS PRONTO…", (0.5, 0.56, 0.7)),
                                    ("package-x", "EL BOTÍN DESAPARECE ESA NOCHE", RED),
                                    ("check-check", "LA ÚNICA ENTRADA QUE SIRVE ES LA QUE LAS ENCUENTRA", (0.35, 0.85, 0.6)))):
        chip(ctx, ic, s, 960, 340 + i * 190, t, 0.3 + i * 0.7, c, w=1180, size=42)

def s42(ctx, t, T):
    noche(ctx, t, seed=42); cam(ctx, t, T, 1.0, 1.07)
    calendar_card(ctx, 480, 470, t, 0.3, "", "JUNIO", "1989", RED)
    if t > 1.2:
        ctx.save(); ctx.translate(1300, 450); sc(ctx, pop(t, 1.2), pop(t, 1.2))
        icon(ctx, "police_car_light", 0, 0, 240); ctx.restore()
    if t > 2.0: TP.rotulo(ctx, "TRES AÑOS Y MEDIO DESPUÉS", 960, 850, 48, (0.92, 0.94, 1.0))

def s43(ctx, t, T):
    salon(ctx, t, warm=0.3); cam(ctx, t, T, 1.0, 1.08)
    closet(ctx, 960, 480, t, p_puerta=ease(prog(t, 0.6, 2.0)), p_bolsa=ease(prog(t, 1.8, 2.8)))
    for i, (s, t0) in enumerate((("NO HAY COFRE", 0.4), ("NO HAY CAJA FUERTE", 1.0), ("NO HAY SÓTANO", 1.6))):
        if t > t0: TP.rotulo(ctx, s, 330, 300 + i * 80, 40, (0.65, 0.68, 0.78))
    if t > 2.8: sticker(ctx, "UN CLÓSET", 1520, 360, t, 2.8, style="orange", size=68)

def s44(ctx, t, T):
    calido(ctx, t); cam(ctx, t, T, 1.0, 1.06)
    mascara_pakal(ctx, 620, 500, 1.1 * min(1, pop(t, 0.6)), t)
    if t > 1.4:
        TP.cifra(ctx, "111", 1400, 420, 280, GOLD)
        TP.rotulo(ctx, "PIEZAS RECUPERADAS", 1400, 500, 48, (0.95, 0.94, 0.9))
    if t > 2.4: chip(ctx, "scroll", "ENVUELTAS EN PAPEL HIGIÉNICO", 1400, 680, t, 2.4, CYAN, w=800, size=42)
    if t > 3.2: sticker(ctx, "EL JADE AGUANTÓ", 620, 830, t, 3.2, style="paper", size=54)

def s45(ctx, t, T):
    noche(ctx, t, seed=45)
    proj = mapa_mx(ctx, t, 70, 60, 880, 960, zoom=6.5, centro=(-99.21, 19.46),
                   destacar=("México", "Distrito Federal"))
    M.hilo(ctx, proj, ["Museo de Antropología", "Ciudad Satélite"], p=1.0)
    M.pin(ctx, proj, "Museo de Antropología", t, 0.3, label="MUSEO", dy=-30, size=26, glow_f=glow)
    M.pin(ctx, proj, "Ciudad Satélite", t, 0.9, label="EL CLÓSET", dy=-30, size=26, color=GOLD, glow_f=glow)
    if t > 1.6:
        TP.cifra(ctx, "20 km", 1420, 420, 190, GOLD)
        TP.rotulo(ctx, "DEL MUSEO DEL QUE SALIERON", 1420, 500, 40, (0.92, 0.94, 1.0))
    if t > 2.6: TP.rotulo(ctx, "3 AÑOS Y MEDIO EN UNA BOLSA DEPORTIVA", 1420, 640, 40, (0.85, 0.88, 0.95))

def s46(ctx, t, T):
    archivo(ctx, t)
    for i in range(6):
        p = pop(t, 0.3 + i * 0.16, 0.3)
        if p <= 0.01: continue
        ctx.save(); ctx.translate(420 + (i % 3) * 300, 400 + (i // 3) * 240); sc(ctx, p * 0.8, p * 0.8)
        persona(ctx, 0, 120, 260, t); ctx.restore()
    if t > 1.8:
        TP.cifra(ctx, "2", 1470, 380, 150, RED); TP.rotulo(ctx, "POR DROGA", 1470, 440, 36, (0.95, 0.9, 0.9))
        TP.cifra(ctx, "4", 1470, 620, 150, (0.55, 0.6, 0.72)); TP.rotulo(ctx, "NUNCA APARECIERON", 1470, 680, 36, (0.85, 0.88, 0.95))
    if t > 2.6: TP.rotulo(ctx, "DE LAS 124 DEL CATÁLOGO", 740, 880, 40, (0.9, 0.92, 0.98))

def s47(ctx, t, T):
    noche(ctx, t, seed=47); cam(ctx, t, T, 1.0, 1.06)
    ctx.save(); ctx.translate(640, 520); sc(ctx, pop(t, 0.3), pop(t, 0.3))
    persona(ctx, 0, 250, 520, t); ctx.restore()
    if t > 1.0:
        ctx.save(); ctx.translate(640, 380)
        IC.icono_glow(ctx, "circle-question-mark" if IC.existe("circle-question-mark") else "circle-help",
                      0, 0, 170, GOLD); ctx.restore()
    if t > 1.8:
        TP.chyron(ctx, "RAMÓN SARDINA GARCÍA", "prófugo desde 1989", x=1080, y=360, t=t, t0=1.8)
    if t > 2.6: chip(ctx, "package", "SE QUEDÓ CON 7 PIEZAS", 1380, 620, t, 2.6, RED, w=700, size=42)

def s48(ctx, t, T):
    archivo(ctx, t)
    if t > 0.3: chip(ctx, "lock", "MÁS DE UNA DÉCADA EN PRISIÓN", 960, 420, t, 0.3, (0.5, 0.56, 0.7), w=940, size=46)
    if t > 1.4: chip(ctx, "circle-exclamation-point", "ASESINADO AÑOS DESPUÉS DE SALIR", 960, 600, t, 1.4, RED, w=940, size=46)
    if t > 2.4: TP.rotulo(ctx, "SEGÚN LA VERSIÓN EN INGLÉS DEL CASO", 960, 790, 34, (0.72, 0.76, 0.84))

def s49(ctx, t, T):
    calido(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    vitrina(ctx, 960, 520, 420, 460, t, vacia=False, luz=1.0,
            dibujo=lambda c, tt: mascara_pakal(c, 0, -20, 0.82, tt))
    TP.rotulo(ctx, "13 DE JUNIO DE 1989", 960, 150, 46, (0.95, 0.93, 0.88))
    if t > 2.0: sticker(ctx, "VUELVEN AL MUSEO", 960, 850, t, 2.0, style="paper", size=62)

def s50(ctx, t, T):
    noche(ctx, t, seed=50)
    ctx.save(); ctx.translate(560, 490); sc(ctx, pop(t, 0.3), pop(t, 0.3))
    IC.icono_glow(ctx, "book-open", 0, 0, 300, GOLD); ctx.restore()
    if t > 1.2:
        TP.chyron(ctx, "GABRIEL GARCÍA MÁRQUEZ", "\"voy a escribir una novela sobre esto\"", x=950, y=380, t=t, t0=1.2)
    if t > 2.2: chip(ctx, "book-x", "NUNCA LA ESCRIBIÓ", 1330, 580, t, 2.2, RED, w=640, size=42)
    if t > 2.9: chip(ctx, "film", "\"MUSEO\" (2018)", 1330, 740, t, 2.9, VIOLET, w=640, size=42)

def s51(ctx, t, T):
    archivo(ctx, t)
    if t > 0.2:
        TP.titulo(ctx, "LO QUE DE VERDAD CAMBIÓ", 960, 420, 86, GOLD, ow=11)
        TP.rotulo(ctx, "NO FUE LITERARIO. FUE ADMINISTRATIVO.", 960, 520, 48, (0.92, 0.94, 1.0))
    if t > 1.6: sticker(ctx, "Y CASI NADIE LO CUENTA", 960, 700, t, 1.6, style="orange", size=58)

def s52(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.04)
    cambios = (("bell-ring", "ALARMAS Y VIDEOVIGILANCIA", CYAN),
               ("gavel", "REFORMA DEL CÓDIGO PENAL FEDERAL", VIOLET),
               ("clipboard-list", "INVENTARIAR, MEDIR Y FOTOGRAFIAR", GOLD))
    for i, (ic, s, c) in enumerate(cambios):
        chip(ctx, ic, s, 960, 320 + i * 180, t, 0.3 + i * 0.7, c, w=1060, size=44)
    if t > 2.6: TP.rotulo(ctx, "ESE TRABAJO SIGUE HOY", 960, 860, 44, (0.92, 0.94, 1.0))

def s53(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    if t > 0.3:
        ctx.save(); ctx.translate(560, 480); sc(ctx, pop(t, 0.3), pop(t, 0.3))
        IC.icono_glow(ctx, "ruler", 0, 0, 260, GOLD); ctx.restore()
    if t > 1.2:
        p = pop(t, 1.2)
        ctx.save(); ctx.translate(1340, 480); sc(ctx, p, p)
        card_box(ctx, -440, -220, 880, 440, GOLD, 0.10, 22)
        TP.rotulo(ctx, "LO QUE NADIE HA MEDIDO", 0, -90, 46, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "NI FOTOGRAFIADO", 0, -20, 46, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "ES MUY DIFÍCIL", 0, 70, 46, GOLD, ow=0)
        TP.rotulo(ctx, "DEMOSTRAR QUE ERA TUYO", 0, 140, 46, GOLD, ow=0)
        ctx.restore()

def s54(ctx, t, T):
    noche(ctx, t, seed=54)
    ctx.save(); ctx.translate(430, 560); sc(ctx, 0.9, 0.9)
    Guia().draw(ctx, 0, 0, 1.0, t, mood="think", look=(0.5, 0))
    ctx.restore()
    if t > 0.8: caja(ctx, 1230, 400, 820, 150, t, 0.8, (0.35, 0.85, 0.6), 0.12)
    if t > 0.8: TP.rotulo(ctx, "PERDÓN A CAMBIO DE DEVOLVERLAS", 1230, 415, 44, (0.75, 0.98, 0.85))
    if t > 1.6: caja(ctx, 1230, 610, 820, 150, t, 1.6, RED, 0.12)
    if t > 1.6: TP.rotulo(ctx, "NO SE NEGOCIA CON EL PATRIMONIO", 1230, 625, 44, (1, 0.8, 0.78))
    if t > 2.6: sticker(ctx, "¿TÚ QUÉ OPINAS?", 960, 850, t, 2.6, style="orange", size=62)

def s55(ctx, t, T):
    noche(ctx, t, seed=55)
    pantalla_final(ctx, t, T, titulo="SIGUIENTE CASO", izq="Cómo atraparon a BTK", der="elegido para ti")

SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine2")
