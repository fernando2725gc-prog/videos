# -*- coding: utf-8 -*-
"""La fuga del Altiplano (2015) y la recaptura en Los Mochis (2016) — escenas 1920x1080.
Estilo cine v2 (kit/acabado.py), mapas reales de México (kit/mapas.py), iconos Lucide
(kit/iconos.py), kit 3D (kit/estilo3d.py) y tipografía de documental (kit/tipo.py).
Sobriedad: sin violencia gráfica, sin caras reales y sin glorificar al personaje."""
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
CONC   = (0.42, 0.44, 0.48)       # concreto
CONC_D = (0.20, 0.22, 0.26)
TIERRA = (0.34, 0.26, 0.20)
TIERRA2= (0.22, 0.17, 0.13)
ORO    = (0.96, 0.76, 0.22)
ACERO  = (0.62, 0.68, 0.76)
AGUA   = (0.28, 0.52, 0.66)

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

def caja(ctx, x, y, w, h, t, t0, col=GOLD, a=0.12, r=18):
    p = ease(prog(t, t0, t0 + 0.45))
    if p <= 0: return
    ctx.save(); ctx.translate(x, y + (1 - p) * 16)
    rrect(ctx, -w / 2, -h / 2, w, h, r); rgba(ctx, col, a * p); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, r); rgba(ctx, col, 0.55 * p); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- fondos
def noche(ctx, t, seed=1, top=(0.05, 0.06, 0.11), bottom=(0.10, 0.11, 0.17)):
    night_sky(ctx, t, top=top, bottom=bottom, seed=seed)

def subsuelo(ctx, t, cielo=0.30):
    """Fondo de corte transversal: cielo arriba, tierra abajo, con estratos."""
    yg = H * cielo
    vgrad(ctx, (0.06, 0.07, 0.12), (0.12, 0.14, 0.20), 0, yg)
    vgrad(ctx, TIERRA, TIERRA2, yg, H)
    random.seed(7)
    for i in range(26):
        y = yg + 20 + (H - yg) * (i / 26.0) + random.uniform(-8, 8)
        rgba(ctx, (0.10, 0.08, 0.06), 0.18 + 0.12 * random.random()); ctx.set_line_width(random.uniform(1.5, 4))
        ctx.move_to(0, y)
        for x in range(0, W + 1, 120): ctx.line_to(x, y + random.uniform(-7, 7))
        ctx.stroke()
    for i in range(70):
        x = random.uniform(0, W); y = random.uniform(yg + 30, H)
        rgba(ctx, (0.50, 0.44, 0.38), 0.14); ctx.arc(x, y, random.uniform(2, 6), 0, 6.3); ctx.fill()
    rgba(ctx, (0.02, 0.02, 0.04), 0.6); ctx.rectangle(0, yg - 4, W, 7); ctx.fill()

def archivo(ctx, t):
    ctx.push_group(); blueprint(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.30)

def frio(ctx, t):
    vgrad(ctx, (0.05, 0.08, 0.13), (0.09, 0.13, 0.19), 0, H)
    glow(ctx, 960, 300, 900, (0.25, 0.55, 0.85), 0.16)

# ---------------------------------------------------------------- props
def muro(ctx, t, y=700, h=380, torres=True):
    """Muro de concreto con torres de vigilancia y reflector."""
    rgba(ctx, CONC_D, 1); ctx.rectangle(0, y, W, h); ctx.fill()
    random.seed(3)
    for i in range(12):
        for j in range(5):
            x = i * 165 + (j % 2) * 80; yy = y + 12 + j * 70
            rgba(ctx, CONC, 0.30 + 0.10 * random.random())
            rrect(ctx, x, yy, 150, 56, 4); ctx.fill()
    rgba(ctx, (0.75, 0.78, 0.84), 0.22); ctx.rectangle(0, y - 7, W, 9); ctx.fill()
    if torres:
        for x in (250, 1670):
            rgba(ctx, CONC_D, 1); rrect(ctx, x - 55, y - 190, 110, 196, 6); ctx.fill()
            rgba(ctx, (0.08, 0.09, 0.12), 1); rrect(ctx, x - 72, y - 240, 144, 56, 8); ctx.fill()
            rgba(ctx, ORO, 0.55 + 0.25 * math.sin(t * 2 + x)); ctx.arc(x, y - 212, 11, 0, 6.3); ctx.fill()
            glow(ctx, x, y - 212, 90, ORO, 0.16)

def alambre(ctx, y, t):
    rgba(ctx, ACERO, 0.5); ctx.set_line_width(2.5)
    for k in range(3):
        ctx.move_to(0, y + k * 13)
        for x in range(0, W + 1, 26):
            ctx.line_to(x, y + k * 13 + (6 if (x // 26) % 2 else -6))
        ctx.stroke()

def monitor(ctx, x, y, w, h, t, t0, ruido=0.0, etiqueta=None, dentro=None):
    """Monitor de videovigilancia."""
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc(ctx, lerp(0.94, 1.0, p), lerp(0.94, 1.0, p))
    rrect(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 14); rgba(ctx, (0.07, 0.08, 0.11), p); ctx.fill()
    rrect(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 14); rgba(ctx, ACERO, 0.35 * p); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 6); ctx.clip()
    rgba(ctx, (0.10, 0.13, 0.13), p); ctx.paint()
    if dentro: dentro(ctx, w, h, t)
    random.seed(int(t * 24) % 97)
    for i in range(int(260 * (0.25 + ruido))):
        rgba(ctx, (1, 1, 1), random.uniform(0.02, 0.10 + 0.5 * ruido))
        ctx.rectangle(random.uniform(-w / 2, w / 2), random.uniform(-h / 2, h / 2), random.uniform(2, 9), 2); ctx.fill()
    ys = (-h / 2 + (t * 150) % h)
    rgba(ctx, (1, 1, 1), 0.07); ctx.rectangle(-w / 2, ys, w, 26); ctx.fill()
    for i in range(int(h / 4)):
        rgba(ctx, (0, 0, 0), 0.12); ctx.rectangle(-w / 2, -h / 2 + i * 4, w, 2); ctx.fill()
    ctx.restore()
    if etiqueta:
        TP.rotulo(ctx, etiqueta, 0, h / 2 - 44, 30, (0.70, 1.0, 0.80), align="c", track=3)
    rgba(ctx, RED, 0.8 if math.sin(t * 6) > 0 else 0.25); ctx.arc(-w / 2 + 26, -h / 2 + 26, 8, 0, 6.3); ctx.fill()
    ctx.restore()

def preso_camina(ctx, w, h, t):
    """Figura anónima que cruza el monitor hacia la derecha (silueta, sin cara)."""
    rgba(ctx, (0.16, 0.20, 0.20), 1); ctx.rectangle(-w / 2, h / 2 - 60, w, 60); ctx.fill()
    rgba(ctx, (0.24, 0.28, 0.28), 0.8)
    for i in range(5):
        ctx.rectangle(-w / 2 + i * (w / 5.0), -h / 2, 3, h); ctx.fill()
    x = lerp(-w * 0.30, w * 0.26, clamp(t / 2.6))
    ctx.save(); ctx.translate(x, h / 2 - 58); sc(ctx, 1, 1)
    silueta(ctx, 0, 0, h * 0.52, col=(0.04, 0.05, 0.06), rim=(0.55, 0.85, 0.65), rim_a=0.5)
    ctx.restore()
    rgba(ctx, (0.30, 0.55, 0.45), 0.35); rrect(ctx, w * 0.22, h / 2 - 130, 90, 74, 6); ctx.fill()

def celda_vacia(ctx, w, h, t):
    rgba(ctx, (0.16, 0.20, 0.20), 1); ctx.rectangle(-w / 2, h / 2 - 60, w, 60); ctx.fill()
    rgba(ctx, (0.24, 0.28, 0.28), 0.8)
    for i in range(5):
        ctx.rectangle(-w / 2 + i * (w / 5.0), -h / 2, 3, h); ctx.fill()
    rgba(ctx, (0.30, 0.55, 0.45), 0.35); rrect(ctx, w * 0.22, h / 2 - 130, 90, 74, 6); ctx.fill()

def camara_cctv(ctx, x, y, s, t, cono=0.0, col=(0.55, 0.95, 0.75)):
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    if cono > 0:
        ctx.save(); ctx.rotate(0.55)
        g = cairo.LinearGradient(0, 0, 0, 520)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.30 * cono)
        g.add_color_stop_rgba(1, col[0], col[1], col[2], 0.0)
        ctx.move_to(0, 0); ctx.line_to(-215, 520); ctx.line_to(215, 520); ctx.close_path()
        ctx.set_source(g); ctx.fill(); ctx.restore()
    rgba(ctx, (0.10, 0.11, 0.14), 1); rrect(ctx, -46, -22, 92, 44, 8); ctx.fill()
    rgba(ctx, ACERO, 0.45); rrect(ctx, -46, -22, 92, 44, 8); ctx.set_line_width(2.5); ctx.stroke()
    rgba(ctx, (0.05, 0.06, 0.08), 1); ctx.arc(34, 0, 17, 0, 6.3); ctx.fill()
    rgba(ctx, col, 0.75); ctx.arc(34, 0, 7, 0, 6.3); ctx.fill()
    rgba(ctx, ACERO, 0.4); ctx.set_line_width(5); ctx.move_to(-20, -22); ctx.line_to(-20, -54); ctx.stroke()
    rgba(ctx, RED, 0.85 if math.sin(t * 5) > 0 else 0.2); ctx.arc(-30, -4, 5, 0, 6.3); ctx.fill()
    ctx.restore()

def regadera(ctx, x, y, s, t, hueco=0.0, murito=True, cono=0.0):
    """Zona de regadera: azulejo, murito que tapa la vista y el hueco que aparece."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0.30, 0.36, 0.38), 1); ctx.rectangle(-300, -420, 600, 540); ctx.fill()
    for i in range(10):
        for j in range(9):
            rgba(ctx, (0.46, 0.53, 0.55), 0.35 + 0.18 * ((i + j) % 2))
            ctx.rectangle(-296 + i * 60, -416 + j * 60, 55, 55); ctx.fill()
    rgba(ctx, (0.22, 0.26, 0.28), 1); ctx.rectangle(-300, 120, 600, 90); ctx.fill()
    rgba(ctx, ACERO, 0.55); ctx.set_line_width(7)
    ctx.move_to(150, -420); ctx.line_to(150, -300); ctx.stroke()
    rgba(ctx, ACERO, 0.75); rrect(ctx, 118, -312, 64, 26, 8); ctx.fill()
    for k in range(6):
        rgba(ctx, (0.75, 0.9, 1.0), 0.18)
        ctx.arc(126 + k * 11, -270 + ((t * 170 + k * 40) % 300), 3, 0, 6.3); ctx.fill()
    if murito:
        rgba(ctx, (0.20, 0.24, 0.26), 1); rrect(ctx, 180, -120, 150, 330, 6); ctx.fill()
        rgba(ctx, (0.55, 0.60, 0.62), 0.30); ctx.rectangle(180, -126, 150, 10); ctx.fill()
    if hueco > 0:
        wq = 160 * hueco
        ctx.save(); ctx.translate(95, 168)
        # losetas rotas alrededor
        random.seed(21)
        for k in range(9):
            ang = k * 0.7; rr = wq * (0.62 + 0.30 * random.random())
            rgba(ctx, (0.34, 0.39, 0.41), 0.75)
            ctx.save(); ctx.translate(math.cos(ang) * rr, math.sin(ang) * rr * 0.45)
            ctx.rotate(random.uniform(-0.6, 0.6)); ctx.rectangle(-13, -9, 26, 18); ctx.fill(); ctx.restore()
        # boca del hueco (trapecio en perspectiva)
        ctx.move_to(-wq * 0.46, -wq * 0.30); ctx.line_to(wq * 0.46, -wq * 0.30)
        ctx.line_to(wq * 0.60, wq * 0.22); ctx.line_to(-wq * 0.60, wq * 0.22); ctx.close_path()
        rgba(ctx, (0.015, 0.015, 0.025), 1); ctx.fill()
        # pared interior iluminada muy débilmente
        ctx.save()
        ctx.move_to(-wq * 0.46, -wq * 0.30); ctx.line_to(wq * 0.46, -wq * 0.30)
        ctx.line_to(wq * 0.60, wq * 0.22); ctx.line_to(-wq * 0.60, wq * 0.22); ctx.close_path(); ctx.clip()
        g = cairo.LinearGradient(0, -wq * 0.30, 0, wq * 0.22)
        g.add_color_stop_rgba(0, 0.26, 0.16, 0.08, 0.85)
        g.add_color_stop_rgba(0.45, 0.04, 0.03, 0.03, 1.0)
        g.add_color_stop_rgba(1, 0.0, 0.0, 0.0, 1.0)
        ctx.set_source(g); ctx.paint(); ctx.restore()
        # canto del hueco
        ctx.move_to(-wq * 0.46, -wq * 0.30); ctx.line_to(wq * 0.46, -wq * 0.30)
        ctx.line_to(wq * 0.60, wq * 0.22); ctx.line_to(-wq * 0.60, wq * 0.22); ctx.close_path()
        rgba(ctx, (0.60, 0.65, 0.67), 0.55); ctx.set_line_width(4); ctx.stroke()
        glow(ctx, 0, wq * 0.10, wq * 1.3, (0.95, 0.52, 0.18), 0.16 * hueco)
        ctx.restore()
    ctx.restore()
    if cono > 0: camara_cctv(ctx, x + 230 * s, y - 400 * s, 0.9 * s, t, cono=cono)

def escalera(ctx, x, y0, y1, w=54):
    rgba(ctx, ACERO, 0.55); ctx.set_line_width(6)
    ctx.move_to(x - w / 2, y0); ctx.line_to(x - w / 2, y1); ctx.stroke()
    ctx.move_to(x + w / 2, y0); ctx.line_to(x + w / 2, y1); ctx.stroke()
    n = max(2, int((y1 - y0) / 34))
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y); ctx.stroke()

def rieles(ctx, x0, x1, y, col=ACERO, a=0.5):
    rgba(ctx, col, a); ctx.set_line_width(4)
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    ctx.move_to(x0, y + 14); ctx.line_to(x1, y + 14); ctx.stroke()
    rgba(ctx, (0.30, 0.24, 0.18), 0.7)
    x = x0
    while x < x1:
        ctx.rectangle(x, y - 4, 10, 24); ctx.fill(); x += 46

def moto(ctx, x, y, s, t, col=(0.80, 0.26, 0.20)):
    """Motocicleta adaptada sobre rieles, de perfil, con vagoneta."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0.0, 0.0, 0.0), 0.35); ctx.save(); sc(ctx, 1, 0.22); ctx.arc(0, 180, 110, 0, 6.3); ctx.fill(); ctx.restore()
    for cx in (-52, 56):
        rgba(ctx, (0.08, 0.08, 0.10), 1); ctx.arc(cx, 0, 38, 0, 6.3); ctx.fill()
        rgba(ctx, ACERO, 0.6); ctx.set_line_width(4); ctx.arc(cx, 0, 24, 0, 6.3); ctx.stroke()
        ctx.save(); ctx.translate(cx, 0); ctx.rotate(t * 5)
        for k in range(5):
            ctx.save(); ctx.rotate(k * 1.26); rgba(ctx, ACERO, 0.45); ctx.set_line_width(3)
            ctx.move_to(0, 0); ctx.line_to(0, -24); ctx.stroke(); ctx.restore()
        ctx.restore()
    rgba(ctx, col, 1); rrect(ctx, -36, -54, 78, 40, 10); ctx.fill()
    rgba(ctx, (0.12, 0.12, 0.14), 1); rrect(ctx, -58, -40, 36, 32, 6); ctx.fill()
    rgba(ctx, ACERO, 0.7); ctx.set_line_width(7)
    ctx.move_to(44, -46); ctx.line_to(66, -86); ctx.stroke()
    ctx.move_to(56, -88); ctx.line_to(84, -78); ctx.stroke()
    rgba(ctx, ORO, 0.85); ctx.arc(88, -2, 13, 0, 6.3); ctx.fill()
    glow(ctx, 110, -2, 150, ORO, 0.26)
    # vagoneta con tierra
    ctx.save(); ctx.translate(-190, 0)
    rgba(ctx, (0.26, 0.28, 0.32), 1); rrect(ctx, -70, -58, 148, 62, 6); ctx.fill()
    rgba(ctx, TIERRA, 1)
    ctx.move_to(-62, -56)
    for k in range(9): ctx.line_to(-62 + k * 17, -56 - (10 if k % 2 else 18))
    ctx.line_to(70, -56); ctx.close_path(); ctx.fill()
    for cx in (-44, 50):
        rgba(ctx, (0.08, 0.08, 0.10), 1); ctx.arc(cx, 10, 26, 0, 6.3); ctx.fill()
    ctx.restore()
    ctx.restore()

def casa_obra(ctx, x, y, s, t, col=(0.58, 0.44, 0.34)):
    """Casa en obra negra: ladrillo, varillas y hueco de puerta."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0, 0, 0), 0.35); ctx.save(); sc(ctx, 1, 0.2); ctx.arc(0, 60, 230, 0, 6.3); ctx.fill(); ctx.restore()
    rgba(ctx, col, 1); ctx.rectangle(-200, -260, 400, 300); ctx.fill()
    random.seed(11)
    for j in range(10):
        for i in range(9):
            rgba(ctx, (0.40, 0.29, 0.22), 0.30 + 0.16 * random.random())
            ctx.rectangle(-196 + i * 45 + (j % 2) * 22, -256 + j * 30, 40, 25); ctx.fill()
    rgba(ctx, (0.04, 0.04, 0.06), 1); rrect(ctx, -60, -130, 120, 170, 4); ctx.fill()
    rgba(ctx, (0.30, 0.22, 0.17), 1); ctx.rectangle(-210, -278, 420, 24); ctx.fill()
    rgba(ctx, ACERO, 0.55); ctx.set_line_width(5)
    for i in range(7):
        xx = -170 + i * 57
        ctx.move_to(xx, -278); ctx.line_to(xx + math.sin(i) * 7, -348); ctx.stroke()
    ctx.restore()

def camion(ctx, x, y, s, col=(0.80, 0.66, 0.22)):
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, col, 1); ctx.move_to(-60, -10); ctx.line_to(44, -10); ctx.line_to(36, -44); ctx.line_to(-52, -44); ctx.close_path(); ctx.fill()
    rgba(ctx, TIERRA, 1); ctx.move_to(-50, -44); ctx.line_to(34, -44); ctx.line_to(26, -56); ctx.line_to(-42, -56); ctx.close_path(); ctx.fill()
    rgba(ctx, col, 1); rrect(ctx, 44, -40, 34, 30, 4); ctx.fill()
    for cx in (-36, 20, 60):
        rgba(ctx, (0.08, 0.08, 0.10), 1); ctx.arc(cx, -2, 11, 0, 6.3); ctx.fill()
    ctx.restore()

def tubo_drenaje(ctx, x, y, r, t, nivel=0.0):
    """Corte de una tubería de alcantarillado con el agua subiendo."""
    ctx.save(); ctx.translate(x, y)
    rgba(ctx, (0.16, 0.16, 0.18), 1); ctx.arc(0, 0, r + 30, 0, 6.3); ctx.fill()
    rgba(ctx, (0.07, 0.08, 0.10), 1); ctx.arc(0, 0, r, 0, 6.3); ctx.fill()
    if nivel > 0:
        ctx.save(); ctx.arc(0, 0, r - 2, 0, 6.3); ctx.clip()
        yl = r - 2 * r * nivel
        rgba(ctx, AGUA, 0.80); ctx.rectangle(-r, yl, 2 * r, 2 * r); ctx.fill()
        rgba(ctx, (0.65, 0.85, 0.95), 0.55); ctx.set_line_width(4)
        ctx.move_to(-r, yl)
        for xx in range(int(-r), int(r) + 1, 14):
            ctx.line_to(xx, yl + math.sin(xx * 0.05 + t * 4) * 7)
        ctx.stroke()
        for k in range(10):
            rgba(ctx, (0.85, 0.95, 1.0), 0.25)
            ctx.arc(math.sin(k * 2.1 + t) * r * 0.6, yl + 30 + ((t * 90 + k * 40) % (r * 1.4)), 5, 0, 6.3); ctx.fill()
        ctx.restore()
    rgba(ctx, ACERO, 0.35); ctx.set_line_width(5); ctx.arc(0, 0, r, 0, 6.3); ctx.stroke()
    ctx.restore()

def carretera(ctx, t, y=840, desp=0.0):
    rgba(ctx, (0.13, 0.13, 0.16), 1); ctx.rectangle(0, y, W, H - y); ctx.fill()
    rgba(ctx, (0.55, 0.58, 0.62), 0.5); ctx.rectangle(0, y, W, 5); ctx.fill()
    rgba(ctx, ORO, 0.55)
    x = -((t * 420 + desp) % 260)
    while x < W:
        ctx.rectangle(x, y + 95, 140, 10); ctx.fill(); x += 260

def auto(ctx, x, y, s, t, col=(0.72, 0.74, 0.78), patrulla=False):
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0, 0, 0), 0.35); ctx.save(); sc(ctx, 1, 0.2); ctx.arc(0, 60, 130, 0, 6.3); ctx.fill(); ctx.restore()
    rgba(ctx, col, 1); rrect(ctx, -110, -28, 220, 58, 14); ctx.fill()
    rgba(ctx, col, 1); ctx.move_to(-62, -28); ctx.line_to(56, -28); ctx.line_to(34, -74); ctx.line_to(-38, -74); ctx.close_path(); ctx.fill()
    rgba(ctx, (0.10, 0.14, 0.18), 0.9); ctx.move_to(-54, -34); ctx.line_to(48, -34); ctx.line_to(28, -68); ctx.line_to(-32, -68); ctx.close_path(); ctx.fill()
    for cx in (-66, 66):
        rgba(ctx, (0.07, 0.07, 0.09), 1); ctx.arc(cx, 30, 26, 0, 6.3); ctx.fill()
        rgba(ctx, ACERO, 0.5); ctx.arc(cx, 30, 11, 0, 6.3); ctx.fill()
    if patrulla:
        f = math.sin(t * 9) > 0
        rgba(ctx, (0.20, 0.45, 1.0) if f else (0.25, 0.25, 0.3), 1); rrect(ctx, -42, -96, 40, 22, 6); ctx.fill()
        rgba(ctx, (1.0, 0.25, 0.25) if not f else (0.3, 0.25, 0.25), 1); rrect(ctx, 2, -96, 40, 22, 6); ctx.fill()
        glow(ctx, -22, -86, 170, (0.20, 0.45, 1.0) if f else (1.0, 0.25, 0.25), 0.30)
    ctx.restore()

def contador(ctx, x, y, n, t, t0, etiqueta, col=GOLD, size=150, dur=1.0):
    p = ease(prog(t, t0, t0 + dur))
    if p <= 0: return
    TP.cifra(ctx, str(int(round(n * p))), x, y, size, col, ow=10)
    TP.rotulo(ctx, etiqueta, x, y + 54, 32, (0.88, 0.90, 0.96), track=3)

def fila_figuras(ctx, x, y, n, t, t0, col=(0.05, 0.06, 0.08), rim=ORO, h=150, paso=84, por_fila=10):
    for i in range(n):
        p = pop(t, t0 + i * 0.045, 0.4)
        if p <= 0: continue
        fx = x + (i % por_fila) * paso; fy = y + (i // por_fila) * (h + 26)
        ctx.save(); ctx.translate(fx, fy); sc(ctx, p, p)
        silueta(ctx, 0, 0, h, col=col, rim=rim, rim_a=0.75)
        ctx.restore()

def chip3(ctx, nombre, texto, x, y, t, t0, col=GOLD, w=640):
    p = ease(prog(t, t0, t0 + 0.45))
    if p <= 0: return
    ctx.save(); ctx.translate(x + (1 - p) * -30, y); ctx.push_group()
    IC.chip(ctx, nombre, texto, 0, 0, w=w, h=124, color=col, size=40)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(p); ctx.restore()

def mapa_mx(ctx, t, destacar=(), pines=(), hilo=None, x=460, y=90, w=1000, h=900, zoom=1.0, centro=None, ap=1.0):
    proj = M.mapa_mexico(ctx, x, y, w, h, destacar=destacar, t=t, zoom=zoom, aparicion=ap, centro=centro)
    if hilo:
        lug, p = hilo
        M.hilo(ctx, proj, lug, p=p, color=RED, lw=5, curva=0.24)
    for (nom, t0, lab, col) in pines:
        if t > t0: M.pin(ctx, proj, nom, t=t, t0=t0, color=col, r=14, label=lab, size=30)
    return proj

# ---------------------------------------------------------------- corte del túnel
def corte_tunel(ctx, t, p=1.0, foco=None, medidas=False, luz=False, con_moto=0.0, etiquetas=True):
    """Corte transversal: penal a la izquierda, pozo, túnel y casa en obra negra a la derecha."""
    subsuelo(ctx, t, cielo=0.34)
    yg = H * 0.34
    yt = 790                      # profundidad del túnel
    x0, x1 = 300, 1680            # pozo y salida
    # penal arriba a la izquierda
    rgba(ctx, CONC_D, 1); rrect(ctx, 60, yg - 210, 520, 212, 6); ctx.fill()
    rgba(ctx, CONC, 0.30); 
    for i in range(6):
        ctx.rectangle(70 + i * 86, yg - 204, 78, 200); ctx.fill()
    rgba(ctx, (0.75, 0.78, 0.84), 0.20); ctx.rectangle(55, yg - 218, 530, 10); ctx.fill()
    if etiquetas: TP.rotulo(ctx, "PENAL DEL ALTIPLANO", 320, yg - 272, 30, (0.86, 0.90, 0.97), track=3)
    # casa en obra negra a la derecha
    casa_obra(ctx, 1680, yg - 2, 0.52, t)
    if etiquetas: TP.rotulo(ctx, "CASA A MEDIO CONSTRUIR", 1680, yg - 272, 30, (0.95, 0.80, 0.55), track=3)
    # pozo
    ctx.save()
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(x0 - 34, yg, 68, (yt - yg) * clamp(p * 1.6)); ctx.fill()
    ctx.restore()
    if p > 0.05: escalera(ctx, x0, yg + 10, yg + (yt - yg) * clamp(p * 1.6) - 6)
    # túnel
    xe = lerp(x0, x1, clamp((p - 0.25) / 0.6))
    if xe > x0 + 4:
        rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(x0 - 34, yt - 62, xe - x0 + 34, 92); ctx.fill()
        rgba(ctx, (0.45, 0.36, 0.28), 0.5); ctx.set_line_width(4)
        ctx.move_to(x0 - 34, yt - 62); ctx.line_to(xe, yt - 62); ctx.stroke()
        ctx.move_to(x0 - 34, yt + 30); ctx.line_to(xe, yt + 30); ctx.stroke()
        rieles(ctx, x0 - 10, xe, yt + 8)
        if luz:
            k = int((xe - x0) / 170)
            for i in range(max(0, k)):
                lx = x0 + 60 + i * 170
                rgba(ctx, ORO, 0.85); ctx.arc(lx, yt - 46, 7, 0, 6.3); ctx.fill()
                glow(ctx, lx, yt - 46, 120, ORO, 0.16)
            rgba(ctx, (0.55, 0.60, 0.66), 0.45); ctx.set_line_width(9)
            ctx.move_to(x0 - 10, yt - 34); ctx.line_to(xe, yt - 34); ctx.stroke()
    # subida final a la casa
    if p > 0.92:
        rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(x1 - 34, yg + 20, 68, yt - yg - 20); ctx.fill()
        escalera(ctx, x1, yg + 26, yt - 10)
    if con_moto > 0 and xe > x0 + 300:
        mx = lerp(x0 + 240, xe - 120, con_moto)
        moto(ctx, mx, yt + 2, 0.46, t)
    if medidas:
        M_ = M
        # profundidad
        rgba(ctx, CYAN, 0.8); ctx.set_line_width(3)
        ctx.move_to(x0 - 120, yg); ctx.line_to(x0 - 120, yt - 62); ctx.stroke()
        for yy in (yg, yt - 62):
            ctx.move_to(x0 - 148, yy); ctx.line_to(x0 - 92, yy); ctx.stroke()
        TP.rotulo(ctx, "10 m", x0 - 190, (yg + yt) / 2 - 40, 34, CYAN, track=2)
        # alto del túnel
        rgba(ctx, GOLD, 0.85)
        ctx.move_to(x1 - 320, yt - 62); ctx.line_to(x1 - 320, yt + 30); ctx.stroke()
        TP.rotulo(ctx, "1,70 m", x1 - 320, yt + 70, 32, GOLD, track=2)
    if foco is not None:
        ctx.save(); rgba(ctx, (0, 0, 0), 0.55); ctx.rectangle(0, 0, W, H)
        ctx.new_sub_path(); ctx.arc(foco[0], foco[1], foco[2], 0, 6.3)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.restore()

# ================================================================ ESCENAS
def s01(ctx, t, T):
    noche(ctx, t, seed=1, top=(0.04, 0.05, 0.09), bottom=(0.08, 0.09, 0.14))
    ctx.save(); cam(ctx, t, T, 1.0, 1.05, dx=-18)
    muro(ctx, t, y=690, h=390); alambre(ctx, 676, t)
    god_rays(ctx, 250, 450, t, n=5, a=0.05)
    ctx.restore()
    monitor(ctx, 960, 470, 980, 560, t, 0.35, ruido=0.04,
            etiqueta="CEFERESO No. 1 · PASILLO 2 · ESTANCIA 20", dentro=preso_camina)
    if t > 1.2: TP.chyron(ctx, "11 DE JULIO DE 2015", "20:52 h · Almoloya de Juárez, Estado de México", 120, 820, t=t, t0=1.2, col=ORO)
    if t > 3.0: sticker(ctx, "ÚLTIMA IMAGEN", 1560, 190, t, 3.0, style="red", size=62)

def s02(ctx, t, T):
    noche(ctx, t, seed=2)
    ctx.save(); cam(ctx, t, T, 1.02, 1.0)
    muro(ctx, t, y=700, h=380)
    ctx.restore()
    r = 0.55 if t < 1.0 else 0.05
    monitor(ctx, 960, 460, 980, 560, t, 0.1, ruido=r,
            etiqueta="ESTANCIA 20 · SIN OCUPANTE", dentro=celda_vacia)
    if t > 2.0: title(ctx, "LA CELDA ESTÁ VACÍA", t, 2.0, y=828, size=76, col=RED)
    if t > 1.2: sticker(ctx, "MÁXIMA SEGURIDAD", 330, 180, t, 1.2, style="paper", size=52)

def s03(ctx, t, T):
    corte_tunel(ctx, t, p=clamp(prog(t, 0.2, 3.4)), luz=True, etiquetas=False)
    letterbox(ctx, 70, 0.9)
    if t > 1.0:
        TP.cifra(ctx, "1,5 km", 960, 160, 170, GOLD, ow=12)
        TP.rotulo(ctx, "DE TÚNEL PARA SALIR DE LA CÁRCEL", 960, 236, 40, (0.92, 0.94, 1.0), track=4)
    if t > 4.2: caja(ctx, 960, 790, 1340, 130, t, 4.2, RED, 0.16)
    if t > 4.4: TP.rotulo(ctx, "NO CAYÓ POR UN TÚNEL", 960, 800, 54, (1, 0.86, 0.84), ow=0)

def s04(ctx, t, T):
    noche(ctx, t, seed=4); archivo(ctx, t)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05)
    corte = clamp(prog(t, 0.0, 2.2))
    rgba(ctx, GOLD, 0.45); ctx.set_line_width(4)
    ctx.move_to(260, 700); ctx.line_to(260 + 1400 * corte, 700); ctx.stroke()
    ctx.restore()
    title(ctx, "LA FUGA DEL ALTIPLANO", t, 0.3, y=330, size=104, col=WHITE)
    if t > 1.0: TP.rotulo(ctx, "LA FUGA MEJOR PLANEADA DE LA HISTORIA DE MÉXICO", 960, 420, 44, GOLD, track=4)
    if t > 2.2: contador(ctx, 960, 650, 181, t, 2.2, "DÍAS PARA ENCONTRARLO", col=RED, size=210, dur=1.4)

def s05(ctx, t, T):
    frio(ctx, t)
    ctx.save(); ctx.translate(430, 600); sc(ctx, 0.95, 0.95)
    Guia().draw(ctx, 0, 0, 1.0, t, mood="think", look=(0.6, 0))
    ctx.restore()
    chip3(ctx, "ruler", "INGENIERÍA", 1270, 330, t, 0.5, col=CYAN, w=680)
    chip3(ctx, "eye", "VIGILANCIA", 1270, 490, t, 1.2, col=GOLD, w=680)
    chip3(ctx, "circle-exclamation-point", "UN ERROR DE CÁLCULO", 1270, 650, t, 2.0, col=RED, w=680)
    if t > 3.2: sticker(ctx, "ESTO NO VA DE ADMIRAR A NADIE", 960, 850, t, 3.2, style="paper", size=50)

def s06(ctx, t, T):
    noche(ctx, t, seed=6); archivo(ctx, t)
    ctx.save(); cam(ctx, t, T, 1.0, 1.06)
    # planta del penal, vista cenital
    rgba(ctx, CYAN, 0.16); rrect(ctx, 560, 300, 800, 520, 10); ctx.fill()
    rgba(ctx, CYAN, 0.7); ctx.set_line_width(4); rrect(ctx, 560, 300, 800, 520, 10); ctx.stroke()
    rgba(ctx, CYAN, 0.5); ctx.set_line_width(3); rrect(ctx, 620, 360, 680, 400, 8); ctx.stroke()
    for i in range(5):
        ctx.move_to(620, 360 + i * 100); ctx.line_to(1300, 360 + i * 100); ctx.stroke()
    for i in range(7):
        x = 620 + i * 113
        p = pop(t, 0.6 + i * 0.12, 0.4)
        if p > 0:
            ctx.save(); ctx.translate(x, 330); sc(ctx, p * 0.8, p * 0.8)
            IC.icono(ctx, "cctv" if IC.existe("cctv") else "camera", 0, 0, 54, (0.65, 0.95, 1.0))
            ctx.restore()
    ctx.restore()
    if t > 1.6: contador(ctx, 330, 430, 300, t, 1.6, "CÁMARAS", col=CYAN, size=150)
    if t > 2.8: caja(ctx, 1640, 560, 460, 200, t, 2.8, GOLD, 0.14)
    if t > 3.0: TP.rotulo(ctx, "NADIE SE HABÍA", 1640, 530, 40, (1, 1, 1), ow=0)
    if t > 3.0: TP.rotulo(ctx, "ESCAPADO DE AHÍ", 1640, 590, 40, GOLD, ow=0)
    if t > 0.4: TP.chyron(ctx, "CEFERESO No. 1 \u00abALTIPLANO\u00bb", "Almoloya de Juárez, Estado de México", 120, 830, t=t, t0=0.4, col=CYAN)

def s07(ctx, t, T):
    noche(ctx, t, seed=7)
    mapa_mx(ctx, t, destacar=("Jalisco",), pines=(("Puente Grande", 0.8, "Puente Grande, Jalisco", RED),), ap=ease(prog(t, 0, 1.0)))
    if t > 2.2:
        ctx.save(); ctx.translate(1520, 420); sc(ctx, pop(t, 2.2, 0.5), pop(t, 2.2, 0.5))
        rgba(ctx, (0.30, 0.33, 0.38), 1); rrect(ctx, -130, -90, 260, 180, 16); ctx.fill()
        rgba(ctx, (0.88, 0.90, 0.94), 0.9)
        for i in range(5): ctx.rectangle(-110 + i * 46, -70 - (i % 2) * 10, 38, 150); ctx.fill()
        for cx in (-80, 80):
            rgba(ctx, (0.08, 0.08, 0.10), 1); ctx.arc(cx, 104, 22, 0, 6.3); ctx.fill()
        ctx.restore()
        TP.rotulo(ctx, "UN CARRO DE LAVANDERÍA", 1520, 560, 38, GOLD, track=3)
    if t > 0.5: TP.chyron(ctx, "19 DE ENERO DE 2001", "Primera fuga: penal de Puente Grande", 120, 830, t=t, t0=0.5, col=ORO)

def s08(ctx, t, T):
    noche(ctx, t, seed=8)
    fila_figuras(ctx, 420, 620, 15, t, 0.4, rim=RED, h=190, paso=92, por_fila=8)
    if t > 2.0: contador(ctx, 960, 250, 15, t, 2.0, "FUNCIONARIOS IMPLICADOS", col=RED, size=190)
    if t > 3.4: sticker(ctx, "LA PUERTA NO SE ABRE SOLA", 960, 850, t, 3.4, style="red", size=58)

def s09(ctx, t, T):
    noche(ctx, t, seed=9)
    mapa_mx(ctx, t, destacar=("Sinaloa",), pines=(("Mazatlán", 0.9, "Mazatlán, Sinaloa", GOLD),), ap=ease(prog(t, 0, 1.0)))
    if t > 2.0: contador(ctx, 1560, 330, 13, t, 2.0, "AÑOS PRÓFUGO", col=GOLD, size=190)
    if t > 3.4: caja(ctx, 1560, 620, 620, 150, t, 3.4, CYAN, 0.14)
    if t > 3.6: TP.rotulo(ctx, "NI UN SOLO DISPARO", 1560, 630, 46, (0.80, 0.95, 1.0), ow=0)
    if t > 0.5: TP.chyron(ctx, "22 DE FEBRERO DE 2014", "Detenido en un departamento de Mazatlán", 120, 830, t=t, t0=0.5, col=GOLD)

def s10(ctx, t, T):
    noche(ctx, t, seed=10); archivo(ctx, t)
    if t > 0.3:
        ctx.save(); ctx.translate(430, 500); sc(ctx, pop(t, 0.3, 0.5) * 1.0, pop(t, 0.3, 0.5) * 1.0)
        IC.icono(ctx, "scale", 0, 0, 220, (0.75, 0.85, 1.0))
        ctx.restore()
        TP.rotulo(ctx, "ESTADOS UNIDOS PIDE", 430, 680, 40, (0.85, 0.90, 1.0), track=3)
        TP.rotulo(ctx, "LA EXTRADICIÓN", 430, 736, 40, (0.85, 0.90, 1.0), track=3)
    if t > 1.8: neon_arrow(ctx, 640, 480, 1180, 480, CYAN, p=ease(prog(t, 1.8, 2.8)))
    if t > 3.0:
        ctx.save(); ctx.translate(1430, 480)
        ctx.restore()
        stamp(ctx, "AÑOS", 1430, 480, t, 3.0, size=120, rot=-0.18, color=(0.85, 0.25, 0.22))
        TP.rotulo(ctx, "EL TRÁMITE LLEVARÍA AÑOS", 1430, 680, 38, RED, track=3)
    if t > 4.4: sticker(ctx, "AL ALTIPLANO", 960, 850, t, 4.4, style="orange", size=58)

def s11(ctx, t, T):
    noche(ctx, t, seed=11)
    ctx.save(); cam(ctx, t, T, 1.0, 1.08)
    muro(ctx, t, y=640, h=440); alambre(ctx, 626, t)
    ctx.restore()
    if t > 0.2: contador(ctx, 960, 400, 13, t, 0.2, "MESES DESPUÉS, SALIÓ DE AHÍ", col=RED, size=300, dur=1.0)

def s12(ctx, t, T):
    noche(ctx, t, seed=12); archivo(ctx, t)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05, dx=20)
    # planta de la celda
    rgba(ctx, CYAN, 0.14); rrect(ctx, 520, 300, 880, 520, 8); ctx.fill()
    rgba(ctx, CYAN, 0.75); ctx.set_line_width(4); rrect(ctx, 520, 300, 880, 520, 8); ctx.stroke()
    rgba(ctx, CYAN, 0.5); ctx.set_line_width(3)
    ctx.move_to(1180, 300); ctx.line_to(1180, 820); ctx.stroke()
    TP.rotulo(ctx, "ESTANCIA 20 · PASILLO 2", 850, 350, 34, (0.75, 0.95, 1.0), track=3)
    TP.rotulo(ctx, "REGADERA", 1290, 350, 30, (0.95, 0.80, 0.45), track=3)
    ctx.restore()
    camara_cctv(ctx, 600, 250, 0.85, t, cono=ease(prog(t, 0.8, 1.8)))
    if t > 2.6: chip3(ctx, "cctv", "CÁMARA 24 HORAS", 1610, 560, t, 2.6, col=CYAN, w=560)
    if t > 3.6: chip3(ctx, "activity", "BRAZALETE EN EL TOBILLO", 1610, 700, t, 3.6, col=GOLD, w=560)

def s13(ctx, t, T):
    noche(ctx, t, seed=13)
    ctx.save(); cam(ctx, t, T, 1.06, 1.0, dx=-30)
    regadera(ctx, 820, 560, 1.05, t, hueco=0, murito=True, cono=ease(prog(t, 0.6, 1.6)))
    ctx.restore()
    if t > 2.4:
        p = ease(prog(t, 2.4, 3.2))
        ctx.save(); rgba(ctx, RED, 0.22 * p)
        ctx.rectangle(828, 614, 178, 164); ctx.fill()
        rgba(ctx, RED, 0.85 * p); ctx.set_line_width(5); ctx.set_dash([18, 12])
        ctx.rectangle(828, 614, 178, 164); ctx.stroke(); ctx.set_dash([]); ctx.restore()
    if t > 3.4: sticker(ctx, "PUNTO CIEGO", 1480, 400, t, 3.4, style="red", size=66)
    if t > 4.2: TP.rotulo(ctx, "UN MURITO TAPA LA VISTA", 1480, 540, 40, (1, 0.88, 0.85), track=3)

def s14(ctx, t, T):
    frio(ctx, t)
    ctx.save(); ctx.translate(520, 560); sc(ctx, 0.9, 0.9)
    regadera(ctx, 0, 0, 0.72, t, hueco=0, murito=True)
    ctx.restore()
    chip3(ctx, "eye-off", "DERECHO A LA INTIMIDAD", 1300, 400, t, 0.5, col=CYAN, w=700)
    if t > 1.8: contador(ctx, 1300, 650, 2, t, 1.8, "METROS CUADRADOS SIN VIGILANCIA", col=RED, size=190)
    if t > 3.4: sticker(ctx, "AHÍ EMPEZÓ TODO", 960, 850, t, 3.4, style="orange", size=56)

def s15(ctx, t, T):
    noche(ctx, t, seed=15)
    ctx.save(); cam(ctx, t, T, 1.0, 1.14, dy=-30)
    regadera(ctx, 900, 540, 1.1, t, hueco=ease(prog(t, 0.4, 2.0)), murito=True)
    ctx.restore()
    if t > 1.8: glow(ctx, 1005, 705, 420, (0.95, 0.45, 0.15), 0.22)
    if t > 2.2: title(ctx, "EL AGUJERO", t, 2.2, y=200, size=110, col=RED)

def s16(ctx, t, T):
    subsuelo(ctx, t, cielo=0.24)
    yg = H * 0.24
    ctx.save(); cam(ctx, t, T, 1.0, 1.05)
    rgba(ctx, (0.30, 0.36, 0.38), 1); ctx.rectangle(640, yg - 180, 640, 184); ctx.fill()
    for i in range(10):
        for j in range(3):
            rgba(ctx, (0.46, 0.53, 0.55), 0.3 + 0.18 * ((i + j) % 2))
            ctx.rectangle(646 + i * 63, yg - 176 + j * 60, 58, 55); ctx.fill()
    pz = ease(prog(t, 0.6, 2.6))
    rgba(ctx, (0.02, 0.02, 0.04), 1); ctx.rectangle(900, yg, 120, (H * 0.80 - yg) * pz); ctx.fill()
    if pz > 0.08: escalera(ctx, 960, yg + 12, yg + (H * 0.80 - yg) * pz - 8, w=70)
    ctx.restore()
    if t > 0.3:
        rgba(ctx, GOLD, 0.9); ctx.set_line_width(3)
        ctx.move_to(900, yg - 42); ctx.line_to(1020, yg - 42); ctx.stroke()
        for xx in (900, 1020): ctx.move_to(xx, yg - 62); ctx.line_to(xx, yg - 22); ctx.stroke()
        TP.rotulo(ctx, "50 × 50 cm", 960, yg - 100, 36, GOLD, track=2)
    if t > 2.4:
        rgba(ctx, CYAN, 0.9); ctx.set_line_width(3)
        ctx.move_to(1130, yg); ctx.line_to(1130, H * 0.80); ctx.stroke()
        for yy in (yg, H * 0.80): ctx.move_to(1104, yy); ctx.line_to(1156, yy); ctx.stroke()
        TP.rotulo(ctx, "10 m", 1250, (yg + H * 0.80) / 2, 44, CYAN, track=2)
    if t > 3.6: sticker(ctx, "UN POZO VERTICAL", 420, 420, t, 3.6, style="paper", size=56)

def s17(ctx, t, T):
    corte_tunel(ctx, t, p=clamp(prog(t, 0.2, 3.0)), medidas=True)
    if t > 3.2: chip3(ctx, "ruler", "1,70 m DE ALTO", 1030, 130, t, 3.2, col=GOLD, w=540)
    if t > 4.0: chip3(ctx, "ruler", "70-80 cm DE ANCHO", 1030, 262, t, 4.0, col=CYAN, w=540)
    if t > 5.0: sticker(ctx, "SE CAMINA ENCORVADO", 760, 850, t, 5.0, style="orange", size=52)

def s18(ctx, t, T):
    subsuelo(ctx, t, cielo=0.12)
    yt = 620
    ctx.save(); cam(ctx, t, T, 1.0, 1.07, dx=-40)
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(0, yt - 110, W, 320); ctx.fill()
    rgba(ctx, (0.45, 0.36, 0.28), 0.5); ctx.set_line_width(5)
    ctx.move_to(0, yt - 110); ctx.line_to(W, yt - 110); ctx.stroke()
    ctx.move_to(0, yt + 210); ctx.line_to(W, yt + 210); ctx.stroke()
    n = int(5 * ease(prog(t, 0.3, 2.2)))
    for i in range(n):
        lx = 180 + i * 390
        rgba(ctx, ORO, 0.9); ctx.arc(lx, yt - 56, 11, 0, 6.3); ctx.fill()
        glow(ctx, lx, yt - 56, 230, ORO, 0.20)
    pv = ease(prog(t, 1.6, 3.4))
    if pv > 0:
        rgba(ctx, (0.60, 0.66, 0.72), 0.65); ctx.set_line_width(26)
        ctx.move_to(0, yt - 20); ctx.line_to(W * pv, yt - 20); ctx.stroke()
        rgba(ctx, (0.85, 0.90, 0.95), 0.25); ctx.set_line_width(8)
        ctx.move_to(0, yt - 30); ctx.line_to(W * pv, yt - 30); ctx.stroke()
    rieles(ctx, 0, W, yt + 150)
    ctx.restore()
    if t > 2.0: chip3(ctx, "lightbulb", "ALUMBRADO ELÉCTRICO", 500, 200, t, 2.0, col=ORO, w=640)
    if t > 3.2: chip3(ctx, "wind", "TUBERÍA DE PVC: AIRE", 1420, 200, t, 3.2, col=CYAN, w=640)
    if t > 4.4: sticker(ctx, "Y RIELES", 960, 850, t, 4.4, style="red", size=64)

def s19(ctx, t, T):
    subsuelo(ctx, t, cielo=0.10)
    yt = 640
    ctx.save(); cam(ctx, t, T, 1.04, 1.0)
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(0, yt - 150, W, 340); ctx.fill()
    for i in range(5):
        lx = 160 + i * 400
        rgba(ctx, ORO, 0.75); ctx.arc(lx, yt - 96, 9, 0, 6.3); ctx.fill()
        glow(ctx, lx, yt - 96, 200, ORO, 0.16)
    rieles(ctx, 0, W, yt + 110)
    moto(ctx, lerp(1750, 620, ease(prog(t, 0.3, 4.0))), yt + 104, 1.0, t)
    ctx.restore()
    if t > 1.4: title(ctx, "UNA MOTOCICLETA ADAPTADA", t, 1.4, y=180, size=72, col=GOLD)
    if t > 3.0: TP.rotulo(ctx, "PARA SACAR LA TIERRA Y METER LAS HERRAMIENTAS", 960, 262, 38, (0.90, 0.93, 1.0), track=3)
    if t > 4.6: sticker(ctx, "SEGÚN EL COMISIONADO", 1540, 400, t, 4.6, style="paper", size=46)

def s20(ctx, t, T):
    corte_tunel(ctx, t, p=1.0, luz=True, con_moto=ease(prog(t, 0.2, 4.2)), etiquetas=False)
    letterbox(ctx, 60, 0.85)
    if t > 1.0: caja(ctx, 960, 170, 1500, 150, t, 1.0, RED, 0.14)
    if t > 1.2: TP.rotulo(ctx, "MESES EXCAVANDO BAJO UNA CÁRCEL DE MÁXIMA SEGURIDAD", 960, 180, 44, (1, 0.88, 0.86), ow=0)
    if t > 4.0: sticker(ctx, "NADIE OYÓ NADA", 960, 850, t, 4.0, style="red", size=66)

def s21(ctx, t, T):
    noche(ctx, t, seed=21)
    ctx.save(); cam(ctx, t, T, 1.0, 1.06, dx=-30)
    vgrad(ctx, (0.07, 0.08, 0.13), (0.16, 0.14, 0.12), 0, H)
    rgba(ctx, (0.18, 0.15, 0.12), 1); ctx.rectangle(0, 740, W, H - 740); ctx.fill()
    casa_obra(ctx, 1280, 740, 1.15, t)
    god_rays(ctx, 1500, 120, t, n=5, a=0.06)
    ctx.restore()
    if t > 1.2: TP.chyron(ctx, "LA SALIDA", "Una casa a medio construir al suroeste del penal", 120, 830, t=t, t0=1.2, col=GOLD)
    if t > 2.4: TP.cifra(ctx, "1,5 km", 480, 390, 150, CYAN, ow=10)
    if t > 2.4: TP.rotulo(ctx, "EN LÍNEA RECTA", 480, 462, 34, (0.80, 0.95, 1.0), track=3)
    if t > 4.0: sticker(ctx, "A NOMBRE DE OTROS", 480, 640, t, 4.0, style="paper", size=50)

def s22(ctx, t, T):
    noche(ctx, t, seed=22); archivo(ctx, t)
    ctx.save(); cam(ctx, t, T, 1.0, 1.04)
    ax, bx, yy = 330, 1590, 560
    for (x, lab, col) in ((ax, "PENAL", CYAN), (bx, "CASA", GOLD)):
        rgba(ctx, col, 0.9); ctx.arc(x, yy, 16, 0, 6.3); ctx.fill()
        glow(ctx, x, yy, 120, col, 0.20)
        TP.rotulo(ctx, lab, x, yy + 70, 32, col, track=3)
    p1 = ease(prog(t, 0.4, 1.8))
    rgba(ctx, CYAN, 0.9); ctx.set_line_width(6); ctx.set_dash([18, 14])
    ctx.move_to(ax, yy); ctx.line_to(lerp(ax, bx, p1), yy); ctx.stroke(); ctx.set_dash([])
    if t > 2.2:
        p2 = ease(prog(t, 2.2, 4.0))
        rgba(ctx, RED, 0.85); ctx.set_line_width(7)
        ctx.move_to(ax, yy)
        n = 60
        for i in range(1, int(n * p2) + 1):
            q = i / n
            ctx.line_to(lerp(ax, bx, q), yy + math.sin(q * 9.2) * 130 * math.sin(q * 3.14))
        ctx.stroke()
    ctx.restore()
    if t > 1.4: TP.rotulo(ctx, "1,5 km EN LÍNEA RECTA, DE PUNTO A PUNTO", 960, 400, 42, CYAN, track=3)
    if t > 3.4: TP.rotulo(ctx, "LA LONGITUD EXCAVADA NO SE DETERMINÓ", 960, 810, 42, RED, track=3)
    if t > 4.4: sticker(ctx, "OJO CON ESTA CIFRA", 960, 230, t, 4.4, style="red", size=58)

def s23(ctx, t, T):
    noche(ctx, t, seed=23)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05)
    for k in range(6):
        p = pop(t, 0.3 + k * 0.16, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(360 + k * 245, 760); sc(ctx, p, p)
        random.seed(90 + k)
        ctx.move_to(-150, 0)
        for i in range(13):
            q = i / 12.0
            ctx.line_to(-150 + i * 25, -230 * math.sin(q * math.pi) ** 0.75 + random.uniform(-14, 14))
        ctx.line_to(150, 0); ctx.close_path()
        rgba(ctx, TIERRA, 0.95); ctx.fill()
        rgba(ctx, (0.46, 0.36, 0.28), 0.45); ctx.set_line_width(4); ctx.stroke()
        for i in range(10):
            rgba(ctx, (0.55, 0.47, 0.40), 0.22)
            ctx.arc(random.uniform(-120, 120), random.uniform(-150, -10), random.uniform(4, 9), 0, 6.3); ctx.fill()
        ctx.restore()
    ctx.restore()
    if t > 1.6: TP.cifra(ctx, "1.800 m³", 960, 300, 170, GOLD, ow=12)
    if t > 2.0: TP.rotulo(ctx, "DE TIERRA", 960, 378, 40, (0.92, 0.94, 1.0), track=4)
    if t > 3.4: stamp(ctx, "ESTIMACIÓN DE PRENSA", 1420, 760, t, 3.4, size=58, rot=-0.14, color=(0.85, 0.25, 0.22))
    if t > 4.2: sticker(ctx, "NO ES UN DATO OFICIAL", 500, 790, t, 4.2, style="red", size=50)

def s24(ctx, t, T):
    noche(ctx, t, seed=24); archivo(ctx, t)
    ctx.save(); cam(ctx, t, T, 1.0, 1.04)
    n = int(40 * ease(prog(t, 0.2, 3.4)))
    for i in range(n):
        camion(ctx, 230 + (i % 10) * 160, 420 + (i // 10) * 150, 1.0,
               col=(0.80, 0.66, 0.22) if i % 3 else (0.72, 0.58, 0.20))
    ctx.restore()
    if t > 2.0: contador(ctx, 960, 230, 200, t, 2.0, "CAMIONES DE VOLTEO DE TIERRA", col=GOLD, size=190)
    if t > 4.0: sticker(ctx, "Y NADIE PREGUNTÓ", 960, 850, t, 4.0, style="red", size=62)

def s25(ctx, t, T):
    frio(ctx, t)
    ctx.save(); ctx.translate(480, 580); sc(ctx, 0.95, 0.95)
    Guia().draw(ctx, 0, 0, 1.0, t, mood="doubt", look=(0.7, 0.1))
    ctx.restore()
    if t > 0.6: caja(ctx, 1320, 420, 1020, 200, t, 0.6, RED, 0.14)
    if t > 0.8: TP.rotulo(ctx, "NO BASTA CON DINERO", 1320, 390, 48, (1, 1, 1), ow=0)
    if t > 1.4: TP.rotulo(ctx, "HACE FALTA QUE MUCHA GENTE", 1320, 450, 42, RED, ow=0)
    if t > 1.4: TP.rotulo(ctx, "MIRE PARA OTRO LADO", 1320, 500, 42, RED, ow=0)
    if t > 2.8:
        for i in range(5):
            p = pop(t, 2.8 + i * 0.18, 0.4)
            if p <= 0: continue
            ctx.save(); ctx.translate(1000 + i * 190, 740); sc(ctx, p * 0.9, p * 0.9)
            IC.icono(ctx, "eye-off", 0, 0, 72, (0.95, 0.55, 0.45))
            ctx.restore()

def s26(ctx, t, T):
    noche(ctx, t, seed=26); archivo(ctx, t)
    for i in range(7):
        p = pop(t, 0.3 + i * 0.22, 0.45)
        if p <= 0: continue
        ctx.save(); ctx.translate(370 + (i % 4) * 400, 420 + (i // 4) * 300); sc(ctx, p, p)
        rgba(ctx, (0.96, 0.95, 0.90), 0.95); rrect(ctx, -140, -100, 280, 200, 8); ctx.fill()
        rgba(ctx, (0.25, 0.22, 0.20), 0.55); ctx.set_line_width(3); rrect(ctx, -140, -100, 280, 200, 8); ctx.stroke()
        for k in range(5):
            rgba(ctx, (0.35, 0.32, 0.30), 0.35); ctx.rectangle(-110, -60 + k * 26, 180 - k * 18, 8); ctx.fill()
        ctx.save(); ctx.rotate(-0.16)
        TP.rotulo(ctx, "ORDEN DE", 0, -14, 30, (0.78, 0.22, 0.18), ow=0)
        TP.rotulo(ctx, "APREHENSIÓN", 0, 22, 30, (0.78, 0.22, 0.18), ow=0)
        ctx.restore(); ctx.restore()
    if t > 2.4: contador(ctx, 1610, 740, 7, t, 2.4, "FUNCIONARIOS DEL PENAL", col=RED, size=170)
    if t > 0.4: TP.chyron(ctx, "JULIO DE 2015", "Un juez libra las primeras órdenes", 120, 830, t=t, t0=0.4, col=ORO)

def s27(ctx, t, T):
    noche(ctx, t, seed=27)
    fila_figuras(ctx, 230, 480, 30, t, 0.2, rim=GOLD, h=120, paso=58, por_fila=15)
    if t > 2.2: contador(ctx, 460, 270, 30, t, 2.2, "RETENIDOS PARA DECLARAR", col=GOLD, size=150)
    if t > 3.4: fila_figuras(ctx, 1240, 760, 13, t, 3.4, rim=RED, h=110, paso=56, por_fila=13)
    if t > 4.4: contador(ctx, 1480, 650, 13, t, 4.4, "EXMANDOS EN SEPTIEMBRE", col=RED, size=150)

def s28(ctx, t, T):
    noche(ctx, t, seed=28); archivo(ctx, t)
    if t > 0.4:
        caja(ctx, 960, 380, 1280, 190, t, 0.4, GOLD, 0.14)
        TP.rotulo(ctx, "EXCOORDINADORA GENERAL", 960, 350, 48, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "DE LOS PENALES FEDERALES", 960, 410, 44, GOLD, ow=0)
    if t > 1.8: neon_arrow(ctx, 960, 490, 960, 590, CYAN, p=ease(prog(t, 1.8, 2.4)))
    if t > 2.4:
        caja(ctx, 960, 690, 1060, 170, t, 2.4, CYAN, 0.14)
        TP.rotulo(ctx, "DIRECTOR DEL ALTIPLANO", 960, 680, 46, (0.82, 0.96, 1.0), ow=0)
    if t > 3.8: sticker(ctx, "QUÉDATE CON LOS CARGOS", 960, 180, t, 3.8, style="red", size=58)

def s29(ctx, t, T):
    noche(ctx, t, seed=29)
    fila_figuras(ctx, 520, 600, 3, t, 0.3, rim=RED, h=200, paso=180, por_fila=3)
    if t > 1.4:
        ctx.save(); ctx.translate(1300, 600); sc(ctx, pop(t, 1.4, 0.5), pop(t, 1.4, 0.5))
        silueta(ctx, 0, 0, 210, col=(0.05, 0.06, 0.08), rim=GOLD, rim_a=0.85)
        ctx.restore()
        TP.rotulo(ctx, "JEFE DE SUPERVISORES", 1300, 690, 32, GOLD, track=3)
    if t > 2.6: caja(ctx, 960, 290, 1180, 160, t, 2.6, RED, 0.16)
    if t > 2.8: TP.rotulo(ctx, "DELITO: EVASIÓN DE REO", 960, 300, 54, (1, 0.88, 0.86), ow=0)
    if t > 4.0: sticker(ctx, "DEJAR ESCAPAR A ALGUIEN", 960, 850, t, 4.0, style="paper", size=52)

def s30(ctx, t, T):
    noche(ctx, t, seed=30)
    proj = mapa_mx(ctx, t, destacar=("México", "Sinaloa", "Durango"), ap=ease(prog(t, 0, 1.0)))
    # barrido de radar
    ctx.save(); ctx.translate(960, 560)
    for k in range(3):
        r = ((t * 170 + k * 200) % 620)
        rgba(ctx, CYAN, max(0.0, 0.26 * (1 - r / 620))); ctx.set_line_width(4)
        ctx.arc(0, 0, r, 0, 6.3); ctx.stroke()
    ctx.restore()
    if t > 1.6: title(ctx, "LA BÚSQUEDA", t, 1.6, y=180, size=90, col=CYAN)
    if t > 3.0: sticker(ctx, "ESTABA AFUERA", 960, 850, t, 3.0, style="red", size=62)

def s31(ctx, t, T):
    subsuelo(ctx, t, cielo=0.42)
    yg = H * 0.42
    ctx.save(); cam(ctx, t, T, 1.0, 1.04)
    rgba(ctx, (0.75, 0.78, 0.84), 0.30); ctx.set_line_width(7); ctx.set_dash([26, 20])
    ctx.move_to(0, yg - 6); ctx.line_to(W, yg - 6); ctx.stroke(); ctx.set_dash([])
    TP.rotulo(ctx, "FRONTERA", 960, yg - 54, 34, (0.85, 0.88, 0.95), track=5)
    n = int(5 * ease(prog(t, 0.3, 2.4)))
    for i in range(n):
        x = 260 + i * 350
        rgba(ctx, (0.03, 0.03, 0.05), 1)
        ctx.move_to(x - 140, yg + 40); ctx.line_to(x - 140, yg + 110); ctx.line_to(x + 140, yg + 110); ctx.line_to(x + 140, yg + 40)
        ctx.close_path(); ctx.fill()
        rgba(ctx, GOLD, 0.6); ctx.set_line_width(3); ctx.move_to(x - 140, yg + 40); ctx.line_to(x - 140, yg + 110)
        ctx.line_to(x + 140, yg + 110); ctx.line_to(x + 140, yg + 40); ctx.stroke()
    ctx.restore()
    if t > 2.6: TP.rotulo(ctx, "AÑOS PERFORANDO TÚNELES BAJO LA FRONTERA", 960, 140, 42, GOLD, track=3)
    if t > 4.0: caja(ctx, 960, 290, 1260, 130, t, 4.0, RED, 0.16)
    if t > 4.2: TP.rotulo(ctx, "LO NUEVO: APUNTAR UNO CONTRA UNA CÁRCEL", 960, 300, 42, (1, 0.88, 0.86), ow=0)

def s32(ctx, t, T):
    noche(ctx, t, seed=32)
    glow(ctx, 960, 540, 820, (0.85, 0.30, 0.22), 0.14)
    ctx.save(); cam(ctx, t, T, 1.0, 1.07)
    corte = clamp(prog(t, 0.0, 2.0))
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(240, 640, 1440, 110); ctx.fill()
    rieles(ctx, 250, 1670, 712)
    rgba(ctx, (0.35, 0.90, 0.55), 0.8); ctx.set_line_width(7)
    ctx.arc(1480, 694, 120 * corte, -0.6, 0.6); ctx.stroke()
    ctx.restore()
    if t > 0.5: title(ctx, "EL ERROR NO FUE EL TÚNEL", t, 0.5, y=280, size=96, col=RED)
    if t > 2.2: TP.rotulo(ctx, "EL TÚNEL FUNCIONÓ PERFECTAMENTE", 960, 400, 46, (0.70, 0.96, 0.78), track=3)
    if t > 3.6: sticker(ctx, "EL ERROR FUE OTRO", 960, 850, t, 3.6, style="red", size=66)

def s33(ctx, t, T):
    noche(ctx, t, seed=33)
    mapa_mx(ctx, t, destacar=("Durango", "Sinaloa"),
            pines=(("Tamazula", 0.9, "Tamazula, Durango", RED),),
            ap=ease(prog(t, 0, 1.0)), zoom=1.25, centro=(-106.9, 24.6))
    if t > 2.2: contador(ctx, 1600, 320, 3, t, 2.2, "MESES DESPUÉS DE LA FUGA", col=GOLD, size=190)
    if t > 3.6: chip3(ctx, "mountain" if IC.existe("mountain") else "triangle", "PEGADO A LA SIERRA", 1600, 620, t, 3.6, col=CYAN, w=560)
    if t > 0.5: TP.chyron(ctx, "OCTUBRE DE 2015", "Lo localizan en la zona de Tamazula", 120, 830, t=t, t0=0.5, col=ORO)

def s34(ctx, t, T):
    noche(ctx, t, seed=34)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05)
    # sierra en capas
    for k, col in enumerate(((0.10, 0.13, 0.19), (0.13, 0.17, 0.24), (0.17, 0.21, 0.29))):
        rgba(ctx, col, 1); ctx.move_to(-50, H)
        y0 = 560 + k * 110
        random.seed(40 + k)
        x = -50
        while x < W + 60:
            ctx.line_to(x, y0 + random.uniform(-90, 60)); x += 190
        ctx.line_to(W + 60, H); ctx.close_path(); ctx.fill()
    ctx.restore()
    if t > 0.6:
        ctx.save(); ctx.translate(1420, 440)
        for k in range(3):
            r = ((t * 130 + k * 150) % 430)
            rgba(ctx, RED, max(0.0, 0.28 * (1 - r / 430))); ctx.set_line_width(4)
            ctx.arc(0, 0, r, 0, 6.3); ctx.stroke()
        ctx.restore()
    if t > 1.4: caja(ctx, 700, 340, 1000, 200, t, 1.4, RED, 0.14)
    if t > 1.6: TP.rotulo(ctx, "ESCAPA, PERO ESCAPA HERIDO", 700, 310, 46, (1, 1, 1), ow=0)
    if t > 2.2: TP.rotulo(ctx, "EL GABINETE NEGÓ UN ENFRENTAMIENTO", 700, 372, 34, RED, ow=0)
    if t > 3.6: sticker(ctx, "SE LES FUE POR POCO", 960, 850, t, 3.6, style="orange", size=58)

def s35(ctx, t, T):
    frio(ctx, t)
    ctx.save(); ctx.translate(500, 590); sc(ctx, 0.95, 0.95)
    Guia().draw(ctx, 0, 0, 1.0, t, mood="think", look=(0.6, -0.1))
    ctx.restore()
    if t > 0.5:
        ctx.save(); ctx.translate(1340, 440); sc(ctx, pop(t, 0.5, 0.6) * 1.0, pop(t, 0.5, 0.6) * 1.0)
        IC.icono_glow(ctx, "circle-question-mark", 0, 0, 300, (0.98, 0.78, 0.30))
        ctx.restore()
    if t > 2.0: TP.rotulo(ctx, "TRES MESES SIN RASTRO", 1340, 660, 44, (0.95, 0.85, 0.55), track=3)
    if t > 2.8: TP.rotulo(ctx, "¿CÓMO SUPIERON DE PRONTO DÓNDE ESTABA?", 960, 790, 42, WHITE, track=3)

def s36(ctx, t, T):
    noche(ctx, t, seed=36)
    glow(ctx, 960, 520, 760, (0.95, 0.70, 0.25), 0.16)
    if t > 0.3:
        p = pop(t, 0.3, 0.6)
        ctx.save(); ctx.translate(960, 500); sc(ctx, p * 1.0, p * 1.0); ctx.rotate(-0.10 + 0.05 * math.sin(t * 2))
        rgba(ctx, (0.08, 0.09, 0.12), 1); rrect(ctx, -300, -120, 600, 330, 12); ctx.fill()
        rgba(ctx, (0.96, 0.96, 0.98), 1)
        for i in range(6):
            ctx.save(); ctx.translate(-260 + i * 100, -150); ctx.rotate(0.12 if i % 2 else -0.08)
            ctx.rectangle(-40, -22, 80, 46); ctx.fill(); ctx.restore()
        rgba(ctx, (0.08, 0.09, 0.12), 1)
        for i in range(6):
            ctx.save(); ctx.translate(-260 + i * 100, -150); ctx.rotate(0.12 if i % 2 else -0.08)
            ctx.rectangle(-40, -22, 40, 46); ctx.fill(); ctx.restore()
        rgba(ctx, (0.75, 0.80, 0.88), 0.6); ctx.set_line_width(3)
        for k in range(3):
            ctx.move_to(-250, -40 + k * 70); ctx.line_to(250, -40 + k * 70); ctx.stroke()
        ctx.restore()
    if t > 2.0: title(ctx, "QUERÍA QUE HICIERAN UNA PELÍCULA", t, 2.0, y=190, size=74, col=GOLD, sub="sobre su vida")
    if t > 3.6: sticker(ctx, "LO DIJO LA PROCURADORA", 960, 850, t, 3.6, style="paper", size=52)

def s37(ctx, t, T):
    noche(ctx, t, seed=37); archivo(ctx, t)
    nodos = (("scale", "ABOGADOS", 420, CYAN), ("clapperboard", "ACTRICES", 960, GOLD), ("film", "PRODUCTORES", 1500, VIOLET))
    for i, (ic, lab, x, col) in enumerate(nodos):
        p = pop(t, 0.3 + i * 0.6, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 500); sc(ctx, p, p)
        rgba(ctx, col, 0.14); ctx.arc(0, 0, 120, 0, 6.3); ctx.fill()
        rgba(ctx, col, 0.7); ctx.set_line_width(4); ctx.arc(0, 0, 120, 0, 6.3); ctx.stroke()
        IC.icono(ctx, ic, 0, 0, 96, col)
        ctx.restore()
        TP.rotulo(ctx, lab, x, 670, 34, col, track=3)
    for i, (a, b, t0) in enumerate(((420, 960, 1.1), (960, 1500, 1.7))):
        if t > t0: neon_arrow(ctx, a + 130, 500, b - 130, 500, GOLD, p=ease(prog(t, t0, t0 + 0.6)))
    if t > 3.0: caja(ctx, 960, 250, 1340, 150, t, 3.0, GOLD, 0.14)
    if t > 3.2: TP.rotulo(ctx, "UNO DE LOS ASPECTOS QUE PERMITIERON UBICARLO", 960, 260, 40, (1, 0.93, 0.72), ow=0)
    if t > 4.4: sticker(ctx, "NO DIO NOMBRES", 960, 800, t, 4.4, style="red", size=54)

def s38(ctx, t, T):
    noche(ctx, t, seed=38)
    ctx.save(); cam(ctx, t, T, 1.0, 1.04)
    rgba(ctx, (0.06, 0.07, 0.11), 1); ctx.rectangle(0, 0, 960, H); ctx.fill()
    vgrad(ctx, (0.20, 0.14, 0.05), (0.10, 0.08, 0.05), 0, H, x=960, w=960)
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(60, 560, 840, 90); ctx.fill()
    rieles(ctx, 70, 890, 622)
    ctx.restore()
    if t > 0.4: TP.rotulo(ctx, "1,5 km PARA QUE NADIE", 480, 300, 44, CYAN, track=3)
    if t > 0.4: TP.rotulo(ctx, "SUPIERA DÓNDE ESTABA", 480, 358, 44, CYAN, track=3)
    if t > 1.8:
        for i in range(7):
            p = pop(t, 1.8 + i * 0.16, 0.4)
            if p <= 0: continue
            ctx.save(); ctx.translate(1120 + (i % 4) * 190, 540 + (i // 4) * 170); sc(ctx, p * 0.9, p * 0.9)
            IC.icono(ctx, "megaphone" if IC.existe("megaphone") else "radio", 0, 0, 76, (0.98, 0.78, 0.35))
            ctx.restore()
    if t > 2.6: TP.rotulo(ctx, "Y UNA LÍNEA ABIERTA", 1440, 300, 44, GOLD, track=3)
    if t > 2.6: TP.rotulo(ctx, "PARA QUE EL MUNDO SUPIERA QUIÉN ERA", 1440, 358, 34, GOLD, track=3)

def s39(ctx, t, T):
    noche(ctx, t, seed=39)
    proj = mapa_mx(ctx, t, destacar=("Durango", "Sinaloa"), ap=ease(prog(t, 0, 0.8)), zoom=1.15, centro=(-106.5, 24.5))
    random.seed(5)
    pts = [(960 + random.uniform(-330, 330), 520 + random.uniform(-250, 250)) for _ in range(16)]
    n = int(16 * ease(prog(t, 0.6, 3.4)))
    for i in range(n):
        x, y = pts[i]
        rgba(ctx, CYAN, 0.85); ctx.arc(x, y, 9, 0, 6.3); ctx.fill()
        glow(ctx, x, y, 70, CYAN, 0.18)
        if i > 0:
            px, py = pts[i - 1]
            rgba(ctx, CYAN, 0.30); ctx.set_line_width(2.5); ctx.move_to(px, py); ctx.line_to(x, y); ctx.stroke()
    if t > 3.2: caja(ctx, 960, 230, 1400, 160, t, 3.2, CYAN, 0.14)
    if t > 3.4: TP.rotulo(ctx, "LA INTELIGENCIA VIVE DE LOS PUNTOS,", 960, 205, 42, (0.85, 0.96, 1.0), ow=0)
    if t > 3.4: TP.rotulo(ctx, "NO DE LAS PALABRAS", 960, 258, 42, CYAN, ow=0)

def s40(ctx, t, T):
    frio(ctx, t)
    if t > 0.3:
        for i in range(4):
            p = pop(t, 0.3 + i * 0.2, 0.45)
            if p <= 0: continue
            ctx.save(); ctx.translate(560 + i * 270, 520); sc(ctx, p, p)
            rgba(ctx, CYAN if i < 3 else (0.35, 0.37, 0.42), 0.18 if i < 3 else 0.10)
            rrect(ctx, -110, -110, 220, 220, 18); ctx.fill()
            rgba(ctx, CYAN if i < 3 else RED, 0.75); ctx.set_line_width(4)
            rrect(ctx, -110, -110, 220, 220, 18); ctx.stroke()
            if i < 3: IC.icono(ctx, "check", 0, 0, 90, CYAN) if IC.existe("check") else None
            else: IC.icono(ctx, "circle-question-mark", 0, 0, 96, RED)
            ctx.restore()
    if t > 1.8: title(ctx, "FALTABA UNA PIEZA", t, 1.8, y=240, size=88, col=RED)
    if t > 3.0: sticker(ctx, "LA QUE CIERRA EL CÍRCULO", 960, 800, t, 3.0, style="orange", size=58)

def s41(ctx, t, T):
    noche(ctx, t, seed=41)
    ctx.save(); ctx.translate(430, 620); sc(ctx, 1.05, 1.05)
    silueta(ctx, 0, 0, 300, col=(0.05, 0.06, 0.08), rim=GOLD, rim_a=0.9, hat=True)
    ctx.restore()
    if t > 0.6: TP.rotulo(ctx, "SU CONSTRUCTOR DE TÚNELES", 430, 790, 36, GOLD, track=3)
    if t > 1.6: neon_arrow(ctx, 640, 500, 1180, 500, RED, p=ease(prog(t, 1.6, 2.6)))
    if t > 2.6:
        ctx.save(); ctx.translate(1480, 500); sc(ctx, pop(t, 2.6, 0.5), pop(t, 2.6, 0.5))
        IC.icono_glow(ctx, "map-pin", 0, 0, 200, RED)
        ctx.restore()
        TP.rotulo(ctx, "UNA COLONIA DE LOS MOCHIS", 1480, 680, 38, RED, track=3)
    if t > 4.0: sticker(ctx, "ÉL SEÑALÓ LA CASA", 960, 190, t, 4.0, style="red", size=62)

def s42(ctx, t, T):
    noche(ctx, t, seed=42)
    glow(ctx, 960, 540, 820, (0.85, 0.30, 0.22), 0.12)
    ctx.save(); cam(ctx, t, T, 1.0, 1.06)
    rgba(ctx, (0.03, 0.03, 0.05), 1); ctx.rectangle(180, 560, 700, 100); ctx.fill()
    rieles(ctx, 190, 870, 618)
    ctx.restore()
    if t > 0.5: neon_arrow(ctx, 900, 610, 1120, 610, RED, p=ease(prog(t, 0.5, 1.2)))
    if t > 1.2:
        ctx.save(); ctx.translate(1420, 600); sc(ctx, pop(t, 1.2, 0.5) * 1.0, pop(t, 1.2, 0.5) * 1.0)
        rgba(ctx, (0.10, 0.12, 0.15), 1); rrect(ctx, -170, -190, 340, 380, 10); ctx.fill()
        rgba(ctx, ACERO, 0.7); ctx.set_line_width(9)
        for i in range(6):
            ctx.move_to(-140 + i * 56, -170); ctx.line_to(-140 + i * 56, 170); ctx.stroke()
        ctx.move_to(-150, -60); ctx.line_to(150, -60); ctx.stroke()
        ctx.move_to(-150, 70); ctx.line_to(150, 70); ctx.stroke()
        ctx.restore()
    if t > 2.6: caja(ctx, 960, 250, 1500, 190, t, 2.6, RED, 0.16)
    if t > 2.8: TP.rotulo(ctx, "LO QUE LO SACÓ DEL PENAL", 960, 215, 48, (1, 1, 1), ow=0)
    if t > 3.4: TP.rotulo(ctx, "FUE LO QUE LO METIÓ EN UNA CELDA PEOR", 960, 275, 44, RED, ow=0)

def s43(ctx, t, T):
    noche(ctx, t, seed=43)
    mapa_mx(ctx, t, destacar=("Sinaloa",), pines=(("Los Mochis", 0.8, "Los Mochis, Sinaloa", RED),),
            ap=ease(prog(t, 0, 0.9)), zoom=1.3, centro=(-108.2, 25.6))
    if t > 2.0: chip3(ctx, "phone-call", "DENUNCIA ANÓNIMA", 1520, 330, t, 2.0, col=GOLD, w=600)
    if t > 3.0: chip3(ctx, "users", "ARMADOS Y ENCAPUCHADOS", 1520, 480, t, 3.0, col=RED, w=600)
    if t > 4.0: chip3(ctx, "map-pin", "FRACC. LAS PALMAS", 1520, 630, t, 4.0, col=CYAN, w=600)
    if t > 0.4: TP.chyron(ctx, "PRINCIPIOS DE DICIEMBRE DE 2015", "Los Mochis, Sinaloa", 120, 830, t=t, t0=0.4, col=ORO)

def s44(ctx, t, T):
    noche(ctx, t, seed=44); archivo(ctx, t)
    n = int(30 * ease(prog(t, 0.3, 3.0)))
    for i in range(30):
        x = 560 + (i % 6) * 140; y = 330 + (i // 6) * 105
        rgba(ctx, (0.30, 0.34, 0.42), 0.35); rrect(ctx, x - 58, y - 44, 116, 88, 8); ctx.fill()
        if i < n:
            rgba(ctx, CYAN, 0.22); rrect(ctx, x - 58, y - 44, 116, 88, 8); ctx.fill()
            rgba(ctx, CYAN, 0.7); ctx.set_line_width(3); rrect(ctx, x - 58, y - 44, 116, 88, 8); ctx.stroke()
            ctx.save(); ctx.translate(x, y); sc(ctx, 0.55, 0.55)
            IC.icono(ctx, "eye", 0, 0, 72, (0.75, 0.95, 1.0)); ctx.restore()
    if t > 2.4: contador(ctx, 280, 520, 30, t, 2.4, "DÍAS VIGILANDO LA CASA", col=CYAN, size=170)
    if t > 3.8: sticker(ctx, "ARMADA · PGR · FEDERALES", 960, 850, t, 3.8, style="paper", size=50)

def s45(ctx, t, T):
    noche(ctx, t, seed=45)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05, dx=-20)
    rgba(ctx, (0.12, 0.12, 0.15), 1); ctx.rectangle(0, 780, W, H - 780); ctx.fill()
    # casa vigilada
    rgba(ctx, (0.14, 0.15, 0.19), 1); rrect(ctx, 700, 420, 520, 370, 8); ctx.fill()
    rgba(ctx, ORO, 0.35 + 0.25 * math.sin(t * 2.2)); rrect(ctx, 790, 520, 120, 100, 6); ctx.fill()
    rgba(ctx, (0.04, 0.05, 0.07), 1); rrect(ctx, 1010, 600, 110, 190, 4); ctx.fill()
    rgba(ctx, (0.30, 0.33, 0.40), 1); ctx.move_to(680, 420); ctx.line_to(1240, 420); ctx.line_to(1180, 370); ctx.line_to(740, 370); ctx.close_path(); ctx.fill()
    ctx.restore()
    if t > 1.2: auto(ctx, lerp(2100, 1500, ease(prog(t, 1.2, 3.0))), 800, 0.8, t)
    camara_cctv(ctx, 330, 360, 0.9, t, cono=ease(prog(t, 0.3, 1.2)))
    if t > 2.0: sticker(ctx, "MOVIMIENTOS RAROS", 480, 650, t, 2.0, style="red", size=54)
    if t > 3.4: sticker(ctx, "YA NO PODÍAN ESPERAR", 1420, 230, t, 3.4, style="orange", size=54)

def s46(ctx, t, T):
    noche(ctx, t, seed=46); archivo(ctx, t)
    if t > 0.3:
        caja(ctx, 960, 420, 1520, 300, t, 0.3, GOLD, 0.10, r=24)
        TP.rotulo(ctx, "VERSIÓN OFICIAL", 960, 320, 36, GOLD, track=5)
        TP.rotulo(ctx, "EL OBJETIVO ORIGINAL DEL OPERATIVO", 960, 400, 44, (1, 1, 1), ow=0)
        TP.rotulo(ctx, "NO ERA ÉL, SINO UN JEFE DE SICARIOS.", 960, 456, 44, (1, 1, 1), ow=0)
    if t > 2.4: TP.rotulo(ctx, "LO ENCONTRARON A ÉL TAMBIÉN", 960, 520, 42, GOLD, ow=0)
    if t > 3.6: stamp(ctx, "ASÍ QUEDÓ REGISTRADO", 1420, 740, t, 3.6, size=52, rot=-0.12, color=(0.80, 0.62, 0.22))

def s47(ctx, t, T):
    noche(ctx, t, seed=47, top=(0.03, 0.04, 0.08), bottom=(0.07, 0.08, 0.12))
    ctx.save(); cam(ctx, t, T, 1.0, 1.08)
    rgba(ctx, (0.10, 0.11, 0.14), 1); ctx.rectangle(0, 760, W, H - 760); ctx.fill()
    rgba(ctx, (0.13, 0.14, 0.18), 1); rrect(ctx, 620, 400, 680, 370, 8); ctx.fill()
    glow(ctx, 960, 520, 620, (0.25, 0.45, 0.95), 0.12)
    ctx.restore()
    if t > 0.3: TP.cifra(ctx, "04:00", 960, 240, 200, CYAN, ow=12)
    if t > 1.4: title(ctx, "OPERACIÓN CISNE NEGRO", t, 1.4, y=360, size=84, col=WHITE)
    if t > 2.6: TP.chyron(ctx, "8 DE ENERO DE 2016", "Los Mochis, Sinaloa · Fuerzas especiales de la Armada", 120, 830, t=t, t0=2.6, col=ORO)

def s48(ctx, t, T):
    noche(ctx, t, seed=48)
    ctx.save(); cam(ctx, t, T, 1.0, 1.06)
    rgba(ctx, (0.10, 0.11, 0.14), 1); ctx.rectangle(0, 780, W, H - 780); ctx.fill()
    rgba(ctx, (0.13, 0.14, 0.18), 1); rrect(ctx, 560, 420, 800, 360, 8); ctx.fill()
    pd = ease(prog(t, 1.4, 2.0))
    ctx.save(); ctx.translate(960, 700); ctx.rotate(-0.9 * pd)
    rgba(ctx, (0.26, 0.20, 0.15), 1); ctx.rectangle(-70, -170, 140, 170); ctx.fill()
    ctx.restore()
    if pd > 0.2: glow(ctx, 960, 640, 420, (1.0, 0.75, 0.35), 0.24 * pd)
    ctx.restore()
    if t > 0.4: contador(ctx, 400, 330, 17, t, 0.4, "MARINOS", col=CYAN, size=170)
    if t > 1.2: contador(ctx, 1520, 330, 11, t, 1.2, "PERSONAS ARMADAS DENTRO", col=RED, size=170)
    if t > 2.2: sticker(ctx, "LA PUERTA, CON UN MAZO", 960, 850, t, 2.2, style="red", size=58)

def s49(ctx, t, T):
    vgrad(ctx, (0.05, 0.05, 0.08), (0.09, 0.08, 0.10), 0, H)
    glow(ctx, 960, 540, 900, (0.6, 0.2, 0.18), 0.08)
    if t > 0.4: contador(ctx, 620, 480, 5, t, 0.4, "AGRESORES MUERTOS", col=RED, size=200)
    if t > 1.8: contador(ctx, 1320, 480, 1, t, 1.8, "MARINO HERIDO", col=GOLD, size=200)
    if t > 3.2: caja(ctx, 960, 760, 1260, 130, t, 3.2, (0.6, 0.62, 0.68), 0.10)
    if t > 3.4: TP.rotulo(ctx, "NO VAMOS A ENTRAR EN MÁS DETALLES", 960, 770, 40, (0.80, 0.83, 0.90), ow=0)

def s50(ctx, t, T):
    subsuelo(ctx, t, cielo=0.42)
    yg = H * 0.42
    ctx.save(); cam(ctx, t, T, 1.0, 1.06, dy=40)
    rgba(ctx, (0.13, 0.14, 0.18), 1); rrect(ctx, 620, yg - 240, 680, 244, 8); ctx.fill()
    rgba(ctx, (1.0, 0.75, 0.35), 0.18 + 0.10 * math.sin(t * 7)); rrect(ctx, 640, yg - 230, 640, 224, 6); ctx.fill()
    pz = ease(prog(t, 0.5, 3.0))
    rgba(ctx, (0.02, 0.02, 0.04), 1); ctx.rectangle(920, yg, 110, (H - yg) * pz); ctx.fill()
    if pz > 0.1: escalera(ctx, 975, yg + 10, yg + (H - yg) * pz - 10, w=64)
    ctx.restore()
    if t > 1.4: TP.rotulo(ctx, "ÉL NO ESTÁ PELEANDO", 1480, 300, 44, (1, 0.88, 0.86), track=3)
    if t > 2.4: title(ctx, "ESTÁ BAJANDO", t, 2.4, y=180, size=96, col=RED)

def s51(ctx, t, T):
    subsuelo(ctx, t, cielo=0.22)
    yg = H * 0.22
    ctx.save(); cam(ctx, t, T, 1.0, 1.05, dx=-30)
    rgba(ctx, (0.13, 0.14, 0.18), 1); rrect(ctx, 180, yg - 170, 420, 174, 8); ctx.fill()
    TP.rotulo(ctx, "LA CASA", 390, yg - 212, 30, (0.88, 0.90, 0.97), track=3)
    pz = ease(prog(t, 0.3, 1.6))
    rgba(ctx, (0.02, 0.02, 0.04), 1); ctx.rectangle(350, yg, 90, 330 * pz); ctx.fill()
    pt = ease(prog(t, 1.2, 3.0))
    if pt > 0:
        rgba(ctx, (0.02, 0.02, 0.04), 1); ctx.rectangle(350, yg + 300, (1180) * pt, 120); ctx.fill()
        rgba(ctx, (0.45, 0.36, 0.28), 0.45); ctx.set_line_width(4)
        ctx.move_to(350, yg + 300); ctx.line_to(350 + 1180 * pt, yg + 300); ctx.stroke()
    ctx.restore()
    if t > 2.6: tubo_drenaje(ctx, 1560, 620, 140, t, nivel=0.25)
    if t > 2.8: TP.rotulo(ctx, "ALCANTARILLADO DE LA CIUDAD", 1560, 800, 32, AGUA, track=3)
    if t > 3.6: sticker(ctx, "OTRA VEZ POR ABAJO", 700, 250, t, 3.6, style="red", size=62)

def s52(ctx, t, T):
    vgrad(ctx, (0.05, 0.07, 0.12), (0.08, 0.11, 0.16), 0, H)
    rain(ctx, t, n=200, alpha=0.22)
    tubo_drenaje(ctx, 960, 520, 240, t, nivel=ease(prog(t, 0.4, 3.2)) * 0.82)
    if t > 1.0: sticker(ctx, "HABÍA LLOVIDO", 420, 250, t, 1.0, style="paper", size=62)
    if t > 2.4: chip3(ctx, "droplets", "EL AGUA SUBIÓ", 1480, 300, t, 2.4, col=AGUA, w=540)
    if t > 3.6: TP.rotulo(ctx, "TUVIERON QUE SALIR A LA CALLE", 960, 835, 46, (0.85, 0.95, 1.0), track=3)

def s53(ctx, t, T):
    noche(ctx, t, seed=53)
    ctx.save(); cam(ctx, t, T, 1.0, 1.04)
    carretera(ctx, t, y=820)
    ctx.restore()
    auto(ctx, lerp(500, 820, ease(prog(t, 0.2, 2.2))), 850, 1.0, t)
    if t > 2.0: auto(ctx, lerp(2150, 1380, ease(prog(t, 2.0, 4.0))), 850, 1.05, t, col=(0.90, 0.92, 0.96), patrulla=True)
    if t > 0.6: sticker(ctx, "ROBAN UN AUTO", 480, 250, t, 0.6, style="red", size=58)
    if t > 3.4: sticker(ctx, "POLICÍA FEDERAL", 1400, 250, t, 3.4, style="orange", size=58)

def s54(ctx, t, T):
    noche(ctx, t, seed=54)
    mapa_mx(ctx, t, destacar=("Sinaloa",),
            pines=(("Los Mochis", 0.6, "Los Mochis", GOLD), ("Juan José Ríos", 1.6, "Juan José Ríos", RED)),
            hilo=(("Los Mochis", "Juan José Ríos"), ease(prog(t, 1.8, 3.0))),
            ap=ease(prog(t, 0, 0.9)), zoom=1.9, centro=(-108.9, 25.75))
    if t > 2.8: contador(ctx, 1580, 360, 20, t, 2.8, "KILÓMETROS AL SUR", col=RED, size=180)
    if t > 4.0: caja(ctx, 1580, 680, 620, 170, t, 4.0, CYAN, 0.14)
    if t > 4.2: TP.rotulo(ctx, "NO SABÍAN A QUIÉN", 1580, 650, 40, (0.85, 0.96, 1.0), ow=0)
    if t > 4.2: TP.rotulo(ctx, "HABÍAN DETENIDO", 1580, 702, 40, CYAN, ow=0)

def s55(ctx, t, T):
    noche(ctx, t, seed=55)
    ctx.save(); cam(ctx, t, T, 1.0, 1.05)
    carretera(ctx, t, y=880)
    rgba(ctx, (0.16, 0.14, 0.18), 1); rrect(ctx, 560, 420, 800, 460, 6); ctx.fill()
    for i in range(5):
        rgba(ctx, (0.04, 0.05, 0.07), 1); rrect(ctx, 600 + i * 150, 560, 100, 320, 4); ctx.fill()
        if i == 2: rgba(ctx, (1.0, 0.78, 0.38), 0.30 + 0.12 * math.sin(t * 3)); rrect(ctx, 600 + i * 150, 560, 100, 320, 4); ctx.fill()
    rgba(ctx, (0.95, 0.35, 0.30), 0.55 + 0.25 * math.sin(t * 2.6)); ctx.set_line_width(9)
    rrect(ctx, 760, 320, 400, 74, 10); ctx.stroke()
    TP.rotulo(ctx, "MOTEL", 960, 348, 46, (1, 0.62, 0.55), track=6)
    ctx.restore()
    if t > 1.2: fila_figuras(ctx, 300, 800, 4, t, 1.2, rim=CYAN, h=150, paso=86, por_fila=4)
    if t > 2.4: contador(ctx, 430, 560, 4, t, 2.4, "POLICÍAS", col=CYAN, size=150)
    if t > 3.6: sticker(ctx, "ESPERANDO REFUERZOS", 1520, 560, t, 3.6, style="red", size=52)

def s56(ctx, t, T):
    noche(ctx, t, seed=56)
    glow(ctx, 960, 480, 820, (0.95, 0.70, 0.25), 0.14)
    if t > 0.2: contador(ctx, 960, 430, 181, t, 0.2, "DÍAS DESPUÉS DEL 11 DE JULIO", col=GOLD, size=330, dur=1.6)
    if t > 2.4: TP.rotulo(ctx, "EL HOMBRE MÁS BUSCADO DE MÉXICO,", 960, 700, 44, WHITE, track=3)
    if t > 2.4: TP.rotulo(ctx, "EN UN CUARTO DE MOTEL DE CARRETERA", 960, 760, 44, GOLD, track=3)

def s57(ctx, t, T):
    noche(ctx, t, seed=57); archivo(ctx, t)
    for i, (d, lab, col, t0) in enumerate(((8, "LA CAPTURA", CYAN, 0.4), (9, "LA ENTREVISTA", RED, 1.6))):
        p = pop(t, t0, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(620 + i * 680, 500); sc(ctx, p, p)
        rgba(ctx, (0.96, 0.95, 0.92), 0.95); rrect(ctx, -170, -190, 340, 380, 14); ctx.fill()
        rgba(ctx, col, 0.85); rrect(ctx, -170, -190, 340, 78, 14); ctx.fill()
        TP.rotulo(ctx, "ENERO 2016", 0, -165, 30, (0.08, 0.09, 0.12), ow=0)
        TP.cifra(ctx, str(d), 0, 40, 190, (0.16, 0.16, 0.20), ow=0)
        ctx.restore()
        TP.rotulo(ctx, lab, 620 + i * 680, 760, 36, col, track=3)
    if t > 2.8: neon_arrow(ctx, 810, 500, 1120, 500, GOLD, p=ease(prog(t, 2.8, 3.4)))
    if t > 3.6: caja(ctx, 960, 210, 1200, 140, t, 3.6, RED, 0.16)
    if t > 3.8: TP.rotulo(ctx, "LA ENTREVISTA SALIÓ UN DÍA TARDE", 960, 220, 44, (1, 0.88, 0.86), ow=0)

def s58(ctx, t, T):
    noche(ctx, t, seed=58); archivo(ctx, t)
    hitos = (("19 ENE 2017", "ENTREGADO A EE. UU.", 0.3, CYAN),
             ("5 NOV 2018", "EMPIEZA EL JUICIO (BROOKLYN)", 1.4, GOLD))
    rgba(ctx, (0.6, 0.65, 0.75), 0.35); ctx.set_line_width(4)
    ctx.move_to(300, 560); ctx.line_to(1620, 560); ctx.stroke()
    for i, (f, lab, t0, col) in enumerate(hitos):
        p = pop(t, t0, 0.5)
        if p <= 0: continue
        x = 560 + i * 760
        ctx.save(); ctx.translate(x, 560); sc(ctx, p, p)
        rgba(ctx, col, 0.9); ctx.arc(0, 0, 22, 0, 6.3); ctx.fill()
        glow(ctx, 0, 0, 140, col, 0.20); ctx.restore()
        TP.rotulo(ctx, f, x, 450, 42, col, track=3)
        TP.rotulo(ctx, lab, x, 650, 34, (0.90, 0.92, 0.98), track=2)
    if t > 2.8: sticker(ctx, "ALGUNAS FUENTES DICEN EL 20", 960, 820, t, 2.8, style="paper", size=46)

def s59(ctx, t, T):
    noche(ctx, t, seed=59)
    if t > 0.3:
        ctx.save(); ctx.translate(380, 460); sc(ctx, pop(t, 0.3, 0.6) * 1.0, pop(t, 0.3, 0.6) * 1.0)
        icon(ctx, "judge", 0, 0, 300)
        ctx.restore()
    if t > 1.0: contador(ctx, 960, 350, 10, t, 1.0, "DELITOS: CULPABLE", col=RED, size=190)
    if t > 2.2: caja(ctx, 1180, 600, 1180, 180, t, 2.2, GOLD, 0.14)
    if t > 2.4: TP.rotulo(ctx, "CADENA PERPETUA MÁS 30 AÑOS", 1180, 590, 46, (1, 0.93, 0.72), ow=0)
    if t > 3.0: TP.rotulo(ctx, "17 DE JULIO DE 2019", 1180, 646, 34, GOLD, ow=0)
    if t > 4.0: sticker(ctx, "FLORENCE, COLORADO", 960, 850, t, 4.0, style="red", size=56)

def s60(ctx, t, T):
    noche(ctx, t, seed=60); archivo(ctx, t)
    datos = (("1,5 km", "DE TÚNEL", 0.3, CYAN), ("10 m", "DE PROFUNDIDAD", 1.2, GOLD), ("2 m²", "SIN VIGILANCIA", 2.1, RED))
    for i, (n, lab, t0, col) in enumerate(datos):
        p = pop(t, t0, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(430 + i * 530, 520); sc(ctx, p, p)
        rgba(ctx, col, 0.12); rrect(ctx, -210, -150, 420, 300, 20); ctx.fill()
        rgba(ctx, col, 0.65); ctx.set_line_width(4); rrect(ctx, -210, -150, 420, 300, 20); ctx.stroke()
        ctx.restore()
        TP.cifra(ctx, n, 430 + i * 530, 500, 130, col, ow=10)
        TP.rotulo(ctx, lab, 430 + i * 530, 590, 32, (0.90, 0.92, 0.98), track=3)
    if t > 3.2: title(ctx, "EL PROBLEMA FÍSICO, RESUELTO", t, 3.2, y=200, size=72, col=WHITE)
    if t > 4.4: sticker(ctx, "¿Y EL OTRO?", 960, 820, t, 4.4, style="orange", size=60)

def s61(ctx, t, T):
    frio(ctx, t)
    if t > 0.3:
        caja(ctx, 960, 300, 1560, 160, t, 0.3, GOLD, 0.12)
        TP.rotulo(ctx, "UN PLAN SOLO ES SECRETO MIENTRAS NADIE NECESITE CONTARLO", 960, 310, 40, (1, 0.95, 0.80), ow=0)
    items = (("hard-hat", "EL CONSTRUCTOR HABLÓ", 1.4, RED),
             ("clapperboard", "LOS INTERMEDIARIOS DEJARON RASTRO", 2.4, GOLD))
    for i, (ic, lab, t0, col) in enumerate(items):
        if t > t0: chip3(ctx, ic, lab, 960, 520 + i * 150, t, t0, col=col, w=1120)
    if t > 3.8: TP.rotulo(ctx, "NINGÚN TÚNEL PROTEGE DE ESO", 960, 800, 50, RED, track=3)

def s62(ctx, t, T):
    noche(ctx, t, seed=62)
    compra = (("ruler", "INGENIERÍA", 0.3, CYAN), ("eye-off", "SILENCIO", 1.0, GOLD), ("clock", "TIEMPO", 1.7, VIOLET))
    for i, (ic, lab, t0, col) in enumerate(compra):
        p = pop(t, t0, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(430 + i * 530, 450); sc(ctx, p, p)
        rgba(ctx, col, 0.14); ctx.arc(0, 0, 118, 0, 6.3); ctx.fill()
        rgba(ctx, col, 0.65); ctx.set_line_width(4); ctx.arc(0, 0, 118, 0, 6.3); ctx.stroke()
        IC.icono(ctx, ic, 0, 0, 94, col); ctx.restore()
        TP.rotulo(ctx, lab, 430 + i * 530, 610, 34, col, track=3)
    if t > 2.8: caja(ctx, 960, 790, 1480, 150, t, 2.8, RED, 0.16)
    if t > 3.0: TP.rotulo(ctx, "LO QUE NUNCA HA PODIDO COMPRAR ES QUE LA GENTE NO HABLE", 960, 800, 38, (1, 0.88, 0.86), ow=0)

def s63(ctx, t, T):
    noche(ctx, t, seed=63)
    ctx.save(); ctx.translate(960, 230); sc(ctx, 1, 1)
    ctx.restore()
    if t > 0.3: title(ctx, "¿QUÉ FALLÓ MÁS?", t, 0.3, y=210, size=92, col=WHITE)
    op = (("cctv", "TECNOLOGÍA", 620, CYAN, 1.2), ("users", "PERSONAS", 1300, RED, 2.0))
    for (ic, lab, x, col, t0) in op:
        p = pop(t, t0, 0.5)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 530); sc(ctx, p, p)
        rgba(ctx, col, 0.14); rrect(ctx, -250, -150, 500, 300, 22); ctx.fill()
        rgba(ctx, col, 0.7); ctx.set_line_width(5); rrect(ctx, -250, -150, 500, 300, 22); ctx.stroke()
        IC.icono(ctx, ic, 0, -30, 110, col); ctx.restore()
        TP.rotulo(ctx, lab, x, 620, 44, col, track=3)
    if t > 3.0: TP.rotulo(ctx, "300 CÁMARAS, UN BRAZALETE... Y ALGUIEN CAVÓ DEBAJO", 960, 790, 40, (0.90, 0.92, 0.98), track=3)

def s64(ctx, t, T):
    frio(ctx, t)
    ctx.save(); ctx.translate(430, 590); sc(ctx, 0.95, 0.95)
    Guia().draw(ctx, 0, 0, 1.0, t, mood="happy", look=(0.5, 0))
    ctx.restore()
    if t > 0.5: caja(ctx, 1320, 420, 1020, 160, t, 0.5, CYAN, 0.14)
    if t > 0.7: TP.rotulo(ctx, "ESCRIBE \u00abTECNOLOGÍA\u00bb O \u00abPERSONAS\u00bb", 1320, 430, 40, (0.85, 0.96, 1.0), ow=0)
    if t > 1.8: caja(ctx, 1320, 610, 1020, 160, t, 1.8, GOLD, 0.14)
    if t > 2.0: TP.rotulo(ctx, "¿DESDE QUÉ PAÍS NOS VES?", 1320, 620, 44, (1, 0.93, 0.72), ow=0)
    if t > 3.2: sticker(ctx, "LEO TODOS LOS COMENTARIOS", 960, 850, t, 3.2, style="orange", size=52)

def s65(ctx, t, T):
    noche(ctx, t, seed=65)
    pantalla_final(ctx, t, T, titulo="SIGUIENTE CASO",
                   izq="El robo del Museo de Antropología", der="elegido para ti")

SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine2")
