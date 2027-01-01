# -*- coding: utf-8 -*-
"""El robo al Banco Río de Acassuso (2006) — escenas 1920x1080.
Estilo cine v2 (kit/acabado.py), mapas reales (kit/mapas.py), iconos Lucide (kit/iconos.py),
kit 3D (kit/estilo3d.py) y tipografía de documental (kit/tipo.py).
Sobriedad: sin violencia gráfica, sin caras reales, sin glorificar a la banda y sin
reproducir el texto del cartel que dejaron."""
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
CONC   = (0.42, 0.44, 0.48)
CONC_D = (0.20, 0.22, 0.26)
TIERRA = (0.34, 0.26, 0.20)
TIERRA2= (0.22, 0.17, 0.13)
ORO    = (0.96, 0.76, 0.22)
ACERO  = (0.62, 0.68, 0.76)
AGUA   = (0.26, 0.48, 0.62)
AZUL_P = (0.30, 0.52, 0.95)
GRIS_T = (0.52, 0.54, 0.60)       # el traje gris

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

def chip3(ctx, nombre, texto, x, y, t, t0, col=CYAN, w=660):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(x, y + (1 - p) * 18); ctx.push_group()
    IC.chip(ctx, nombre, texto, 0, 0, w=w, color=col)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(p); ctx.restore()

# ---------------------------------------------------------------- fondos
def noche(ctx, t, seed=1, top=(0.05, 0.06, 0.11), bottom=(0.10, 0.11, 0.17)):
    night_sky(ctx, t, top=top, bottom=bottom, seed=seed)

def tarde(ctx, t):
    """Tarde de enero en Buenos Aires: verano, luz baja y cálida."""
    vgrad(ctx, (0.16, 0.14, 0.20), (0.34, 0.24, 0.20))
    glow(ctx, 1560, 300, 900, (1.0, 0.62, 0.26), 0.30)
    glow(ctx, 1560, 300, 340, (1.0, 0.84, 0.50), 0.26)

def subsuelo(ctx, t, cielo=0.30, calido=False):
    yg = H * cielo
    if calido: vgrad(ctx, (0.18, 0.14, 0.17), (0.34, 0.24, 0.20), 0, yg)
    else:      vgrad(ctx, (0.06, 0.07, 0.12), (0.12, 0.14, 0.20), 0, yg)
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

# ---------------------------------------------------------------- piezas
def banco(ctx, x, y, s=1.0, luz=True):
    """Fachada de sucursal: zócalo de granito, columnas, cartel y puerta de vidrio."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0.05, 0.05, 0.08), 0.5); ctx.rectangle(-330, 14, 680, 26); ctx.fill()
    g = cairo.LinearGradient(0, -420, 0, 20)
    g.add_color_stop_rgb(0, 0.40, 0.40, 0.44); g.add_color_stop_rgb(1, 0.19, 0.20, 0.24)
    ctx.rectangle(-320, -420, 640, 440); ctx.set_source(g); ctx.fill()
    for k in range(5):                                   # columnas
        rgba(ctx, (0.52, 0.53, 0.56), 0.85)
        ctx.rectangle(-290 + k * 140, -330, 46, 350); ctx.fill()
        rgba(ctx, (0.70, 0.72, 0.76), 0.35)
        ctx.rectangle(-290 + k * 140, -330, 12, 350); ctx.fill()
    rgba(ctx, (0.09, 0.10, 0.14), 1); ctx.rectangle(-320, -420, 640, 74); ctx.fill()
    if luz: glow(ctx, 0, -383, 300, (0.35, 0.72, 1.0), 0.30)
    TP.rotulo(ctx, "B A N C O", 0, -372, 42, (0.72, 0.88, 1.0), track=10)
    rgba(ctx, (0.10, 0.16, 0.22), 0.95); ctx.rectangle(-86, -206, 172, 226); ctx.fill()
    rgba(ctx, (0.55, 0.78, 0.95), 0.18); ctx.rectangle(-86, -206, 80, 226); ctx.fill()
    rgba(ctx, (0.70, 0.74, 0.80), 0.7); ctx.set_line_width(4); ctx.rectangle(-86, -206, 172, 226); ctx.stroke()
    ctx.restore()

def figura(ctx, x, y, h=150, col=(0.06, 0.06, 0.10), rim=(1.0, 0.72, 0.34), a=0.9):
    """Silueta genérica, nunca una cara real."""
    ctx.save(); ctx.translate(x, y); ctx.push_group()
    silueta(ctx, 0, 0, h, col=col, rim=rim, rim_a=0.75)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def patrulla(ctx, x, y, s=1.0, t=0.0, sirena=True):
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0.05, 0.05, 0.08), 0.45); ctx.save(); ctx.translate(0, 46); sc(ctx, 1, 0.26)
    ctx.arc(0, 0, 112, 0, 6.3); ctx.fill(); ctx.restore()
    rgba(ctx, (0.82, 0.84, 0.88), 1); rrect(ctx, -110, -34, 220, 74, 16); ctx.fill()
    rgba(ctx, (0.14, 0.18, 0.30), 1); rrect(ctx, -66, -78, 126, 50, 14); ctx.fill()
    rgba(ctx, (0.52, 0.72, 0.92), 0.5); rrect(ctx, -58, -72, 54, 38, 8); ctx.fill()
    rgba(ctx, (0.16, 0.34, 0.66), 1); ctx.rectangle(-110, -8, 220, 22); ctx.fill()
    for dx in (-66, 62):
        rgba(ctx, (0.07, 0.07, 0.10), 1); ctx.arc(dx, 42, 26, 0, 6.3); ctx.fill()
        rgba(ctx, (0.40, 0.43, 0.48), 1); ctx.arc(dx, 42, 11, 0, 6.3); ctx.fill()
    if sirena:
        f = 0.5 + 0.5 * math.sin(t * 7.0)
        rgba(ctx, (0.95, 0.22, 0.20), 0.55 + 0.45 * f); rrect(ctx, -34, -96, 32, 20, 6); ctx.fill()
        rgba(ctx, (0.30, 0.56, 1.0), 0.55 + 0.45 * (1 - f)); rrect(ctx, 2, -96, 32, 20, 6); ctx.fill()
        glow(ctx, -18, -86, 120, (1.0, 0.25, 0.22), 0.30 * f)
        glow(ctx, 18, -86, 120, (0.30, 0.56, 1.0), 0.30 * (1 - f))
    ctx.restore()

def cinta(ctx, y, t, p=1.0, col=(0.98, 0.78, 0.12)):
    """Cinta de cordón policial cruzando la pantalla."""
    ctx.save()
    rgba(ctx, col, 0.95)
    ctx.rectangle(0, y, W * p, 42); ctx.fill()
    rgba(ctx, (0.08, 0.08, 0.10), 0.85)
    for k in range(-2, 34):
        x = k * 70 + (t * 22) % 70
        ctx.save(); ctx.translate(x, y); ctx.move_to(0, 0); ctx.line_to(26, 0); ctx.line_to(-8, 42)
        ctx.line_to(-34, 42); ctx.close_path()
        ctx.clip(); ctx.rectangle(-40, 0, 80, 42)
        if x < W * p: ctx.fill()
        ctx.restore()
    rgba(ctx, (0.10, 0.09, 0.05), 0.5); ctx.set_line_width(3)
    ctx.move_to(0, y); ctx.line_to(W * p, y); ctx.move_to(0, y + 42); ctx.line_to(W * p, y + 42); ctx.stroke()
    ctx.restore()

def cajas_muro(ctx, x, y, cols=9, rows=6, s=1.0, abiertas=0, t=0.0):
    """Muro de cajas de seguridad; 'abiertas' cuántas se ven abiertas."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    cw, ch, gx, gy = 96, 74, 8, 8
    tw = cols * (cw + gx) - gx; th = rows * (ch + gy) - gy
    ctx.translate(-tw / 2, -th / 2)
    rgba(ctx, (0.10, 0.11, 0.14), 1); ctx.rectangle(-22, -22, tw + 44, th + 44); ctx.fill()
    n = 0
    random.seed(5)
    for r in range(rows):
        for c in range(cols):
            bx, by = c * (cw + gx), r * (ch + gy)
            ab = n < abiertas
            n += 1
            if ab:
                rgba(ctx, (0.02, 0.02, 0.03), 1); ctx.rectangle(bx, by, cw, ch); ctx.fill()
                rgba(ctx, (0.85, 0.52, 0.18), 0.22); ctx.rectangle(bx, by, cw, ch * 0.4); ctx.fill()
                rgba(ctx, (0.60, 0.64, 0.70), 0.8); ctx.set_line_width(3)
                ctx.rectangle(bx, by, cw, ch); ctx.stroke()
            else:
                g = cairo.LinearGradient(bx, by, bx, by + ch)
                g.add_color_stop_rgb(0, 0.52, 0.55, 0.60); g.add_color_stop_rgb(1, 0.30, 0.33, 0.38)
                ctx.rectangle(bx, by, cw, ch); ctx.set_source(g); ctx.fill()
                rgba(ctx, (0.18, 0.19, 0.22), 0.9); ctx.set_line_width(2)
                ctx.rectangle(bx, by, cw, ch); ctx.stroke()
                rgba(ctx, (0.80, 0.83, 0.88), 0.9)
                ctx.arc(bx + cw * 0.76, by + ch / 2, 8, 0, 6.3); ctx.fill()
                rgba(ctx, (0.75, 0.78, 0.84), 0.55); ctx.set_line_width(4)
                ctx.move_to(bx + 14, by + ch / 2); ctx.line_to(bx + cw * 0.56, by + ch / 2); ctx.stroke()
    ctx.restore()

def desague(ctx, x, y, r=150, nivel=0.42, t=0.0, luz=True):
    """Boca de desagüe pluvial en sección, con agua."""
    ctx.save(); ctx.translate(x, y)
    rgba(ctx, (0.30, 0.31, 0.35), 1); ctx.arc(0, 0, r + 22, 0, 6.3); ctx.fill()
    rgba(ctx, (0.015, 0.015, 0.03), 1); ctx.arc(0, 0, r, 0, 6.3); ctx.fill()
    ctx.save(); ctx.arc(0, 0, r, 0, 6.3); ctx.clip()
    yw = r - 2 * r * nivel
    g = cairo.LinearGradient(0, yw, 0, r)
    g.add_color_stop_rgba(0, AGUA[0] + 0.12, AGUA[1] + 0.14, AGUA[2] + 0.12, 0.95)
    g.add_color_stop_rgba(1, 0.05, 0.10, 0.14, 1)
    ctx.rectangle(-r, yw, 2 * r, 2 * r); ctx.set_source(g); ctx.fill()
    rgba(ctx, (0.75, 0.90, 1.0), 0.40); ctx.set_line_width(4)
    ctx.move_to(-r, yw)
    for i in range(41):
        xx = -r + i * (2 * r / 40.0)
        ctx.line_to(xx, yw + 6 * math.sin(i * 0.5 + t * 2.4))
    ctx.stroke()
    if luz: glow(ctx, 0, yw - 20, r * 1.1, (1.0, 0.72, 0.30), 0.18)
    ctx.restore()
    rgba(ctx, (0.60, 0.64, 0.70), 0.55); ctx.set_line_width(5); ctx.arc(0, 0, r, 0, 6.3); ctx.stroke()
    ctx.restore()

def bote(ctx, x, y, s=1.0, t=0.0, carga=True):
    """Bote neumático con motor y bolsas."""
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 2.2)); sc(ctx, s, s)
    rgba(ctx, (0.05, 0.05, 0.08), 0.4); ctx.save(); ctx.translate(0, 34); sc(ctx, 1, 0.2)
    ctx.arc(0, 0, 150, 0, 6.3); ctx.fill(); ctx.restore()
    if carga:
        for k, dx in enumerate((-46, 4, 48)):
            rgba(ctx, (0.30, 0.26, 0.22), 1)
            ctx.save(); ctx.translate(dx, -34 - (k % 2) * 8); ctx.rotate(0.08 * (k - 1))
            rrect(ctx, -34, -34, 68, 58, 12); ctx.fill()
            rgba(ctx, (0.52, 0.46, 0.38), 0.45); ctx.rectangle(-34, -34, 68, 12); ctx.fill()
            ctx.restore()
    g = cairo.LinearGradient(0, -24, 0, 26)
    g.add_color_stop_rgb(0, 0.26, 0.29, 0.34); g.add_color_stop_rgb(1, 0.12, 0.14, 0.17)
    rrect(ctx, -150, -22, 300, 48, 24); ctx.set_source(g); ctx.fill()
    rgba(ctx, (0.62, 0.66, 0.72), 0.5); ctx.set_line_width(4); rrect(ctx, -150, -22, 300, 48, 24); ctx.stroke()
    rgba(ctx, (0.16, 0.18, 0.22), 1); rrect(ctx, 138, -44, 34, 52, 8); ctx.fill()
    rgba(ctx, (0.40, 0.44, 0.50), 1); ctx.rectangle(150, 6, 10, 34); ctx.fill()
    ctx.restore()

def alcantarilla(ctx, x, y, s=1.0, abierta=True, t=0.0):
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s)
    rgba(ctx, (0.26, 0.27, 0.30), 1); ctx.save(); sc(ctx, 1, 0.34); ctx.arc(0, 0, 96, 0, 6.3); ctx.fill(); ctx.restore()
    if abierta:
        rgba(ctx, (0.02, 0.02, 0.03), 1); ctx.save(); sc(ctx, 1, 0.34); ctx.arc(0, 0, 76, 0, 6.3); ctx.fill(); ctx.restore()
        glow(ctx, 0, -6, 150, (1.0, 0.66, 0.26), 0.20)
        rgba(ctx, (0.34, 0.36, 0.40), 1)
        ctx.save(); ctx.translate(118, -10); ctx.rotate(0.5); sc(ctx, 1, 0.34)
        ctx.arc(0, 0, 80, 0, 6.3); ctx.fill(); ctx.restore()
    else:
        rgba(ctx, (0.34, 0.36, 0.40), 1); ctx.save(); sc(ctx, 1, 0.34); ctx.arc(0, 0, 76, 0, 6.3); ctx.fill(); ctx.restore()
        rgba(ctx, (0.20, 0.21, 0.24), 0.8); ctx.set_line_width(4)
        for k in range(5):
            ctx.save(); sc(ctx, 1, 0.34); ctx.move_to(-60, -50 + k * 25); ctx.line_to(60, -50 + k * 25); ctx.restore(); ctx.stroke()
    ctx.restore()

def cartel_mano(ctx, x, y, s=1.0, t=0.0):
    """Un cartel escrito a mano. Garabatos: NO se reproduce el texto real."""
    ctx.save(); ctx.translate(x, y); sc(ctx, s, s); ctx.rotate(-0.05)
    rgba(ctx, (0.05, 0.05, 0.08), 0.45); ctx.rectangle(-188, -120, 390, 252); ctx.fill()
    g = cairo.LinearGradient(0, -130, 0, 130)
    g.add_color_stop_rgb(0, 0.94, 0.92, 0.85); g.add_color_stop_rgb(1, 0.80, 0.77, 0.69)
    ctx.rectangle(-196, -130, 392, 254); ctx.set_source(g); ctx.fill()
    random.seed(11)
    rgba(ctx, (0.14, 0.15, 0.20), 0.80); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        y0 = -86 + k * 44; x0 = -160
        ctx.move_to(x0, y0)
        n = random.randint(10, 16)
        for i in range(n):
            ctx.curve_to(x0 + i * 20 + 6, y0 - random.uniform(4, 14),
                         x0 + i * 20 + 12, y0 + random.uniform(4, 14),
                         x0 + i * 20 + 20, y0 + random.uniform(-3, 3))
        ctx.stroke()
    ctx.restore()

def contador(ctx, x, y, v, t, t0, sufijo="", size=200, col=ORO, dur=1.1):
    p = ease(prog(t, t0, t0 + dur))
    if p <= 0: return
    big_number(ctx, ("{:,}".format(int(v * p))).replace(",", ".") + sufijo, x, y,
               t, t0, size=size, col=col)

def fila_figuras(ctx, n, x0, y, dx=110, t=0.0, t0=0.0, h=140, col=(0.07, 0.07, 0.11)):
    for k in range(n):
        p = pop(t, t0 + k * 0.07, 0.4)
        if p <= 0: continue
        ctx.save(); ctx.translate(x0 + k * dx, y); sc(ctx, p, p)
        figura(ctx, 0, 0, h, col=col); ctx.restore()

def mapa_ar(ctx, t, lugares=("Acassuso",), zoom=1.0, hilo_de=None, p_hilo=1.0,
            centro=(-60, -34)):
    proj = M.mapa_mundo(ctx, 360, 120, 1200, 860, centro=centro, zoom=zoom)
    if hilo_de: M.hilo(ctx, proj, hilo_de, p=p_hilo, color=RED, lw=5)
    for k, lug in enumerate(lugares):
        M.pin(ctx, proj, lug, t=t, t0=0.4 + k * 0.4, color=RED if k == 0 else CYAN, label=lug)
    return proj

# ---------------------------------------------------------------- el gráfico firma
def corte_acassuso(ctx, t, p=1.0, foco=None, medidas=False, cordon=False,
                   botes=False, etiquetas=True, luz=True):
    """Corte transversal: la sucursal, el túnel, el desagüe pluvial y la alcantarilla
    de salida a diez cuadras. Es el gráfico que vuelve durante todo el video."""
    subsuelo(ctx, t, cielo=0.34, calido=True)
    ys = H * 0.34                                   # nivel de calle
    yd = 780                                        # eje del desagüe
    # --- calle
    rgba(ctx, (0.17, 0.17, 0.20), 1); ctx.rectangle(0, ys, W, 40); ctx.fill()
    rgba(ctx, (0.90, 0.88, 0.80), 0.35)
    for k in range(20):
        ctx.rectangle(30 + k * 100, ys + 17, 52, 6); ctx.fill()
    # --- la sucursal
    ctx.save(); ctx.translate(250, ys); sc(ctx, 0.52, 0.52)
    banco(ctx, 0, 0, 1.0, luz=luz); ctx.restore()
    # --- patrullas arriba
    if cordon:
        for k, xx in enumerate((470, 640, 92)):
            q = pop(t, 0.5 + k * 0.2, 0.45)
            if q <= 0: continue
            ctx.save(); ctx.translate(xx, ys - 12); sc(ctx, 0.34 * q, 0.34 * q)
            patrulla(ctx, 0, 0, 1.0, t); ctx.restore()
    # --- casa / local de la obra
    ctx.save(); ctx.translate(1700, ys)
    rgba(ctx, (0.40, 0.29, 0.22), 1); ctx.rectangle(-110, -150, 220, 150); ctx.fill()
    rgba(ctx, (0.24, 0.17, 0.13), 0.7); ctx.set_line_width(3)
    for r in range(5):
        ctx.move_to(-110, -150 + r * 30); ctx.line_to(110, -150 + r * 30); ctx.stroke()
    rgba(ctx, (0.02, 0.02, 0.03), 1); ctx.rectangle(-34, -80, 68, 80); ctx.fill()
    ctx.restore()
    # --- el desagüe pluvial (galería horizontal)
    dh = 96
    rgba(ctx, (0.015, 0.015, 0.03), 1); ctx.rectangle(240, yd - dh / 2, 1560, dh); ctx.fill()
    g = cairo.LinearGradient(0, yd + 6, 0, yd + dh / 2)
    g.add_color_stop_rgba(0, AGUA[0] + 0.10, AGUA[1] + 0.12, AGUA[2] + 0.10, 0.92)
    g.add_color_stop_rgba(1, 0.04, 0.09, 0.13, 1)
    ctx.rectangle(240, yd + 6, 1560, dh / 2 - 6); ctx.set_source(g); ctx.fill()
    rgba(ctx, (0.75, 0.90, 1.0), 0.28); ctx.set_line_width(3)
    ctx.move_to(240, yd + 8)
    for i in range(79): ctx.line_to(240 + i * 20, yd + 8 + 4 * math.sin(i * 0.6 + t * 2.0))
    ctx.stroke()
    rgba(ctx, (0.52, 0.56, 0.62), 0.55); ctx.set_line_width(5)
    ctx.move_to(240, yd - dh / 2); ctx.line_to(1800, yd - dh / 2)
    ctx.move_to(240, yd + dh / 2); ctx.line_to(1800, yd + dh / 2); ctx.stroke()
    # --- el túnel que baja desde el banco
    pt = clamp(p * 1.4)
    if pt > 0:
        ctx.save()
        rgba(ctx, (0.015, 0.015, 0.03), 1)
        ctx.rectangle(214, ys + 36, 76, (yd - dh / 2 - ys - 36) * pt); ctx.fill()
        rgba(ctx, (0.60, 0.50, 0.38), 0.55); ctx.set_line_width(4)
        ctx.rectangle(214, ys + 36, 76, (yd - dh / 2 - ys - 36) * pt); ctx.stroke()
        if luz: glow(ctx, 252, ys + 60 + (yd - ys) * 0.5 * pt, 220, (1.0, 0.60, 0.22), 0.16)
        ctx.restore()
    # --- la alcantarilla de salida, a la derecha
    ctx.save(); ctx.translate(1660, yd - dh / 2)
    rgba(ctx, (0.015, 0.015, 0.03), 1); ctx.rectangle(-38, -(yd - dh / 2 - ys - 36), 76, yd - dh / 2 - ys - 36); ctx.fill()
    rgba(ctx, (0.60, 0.50, 0.38), 0.45); ctx.set_line_width(4)
    ctx.rectangle(-38, -(yd - dh / 2 - ys - 36), 76, yd - dh / 2 - ys - 36); ctx.stroke()
    ctx.restore()
    alcantarilla(ctx, 1660, ys + 30, 0.7, abierta=True, t=t)
    # --- botes avanzando
    if botes:
        q = clamp(prog(t, 0.8, 6.0))
        for k in range(2):
            bx = lerp(380, 1560, clamp(q - k * 0.12))
            ctx.save(); ctx.translate(bx, yd + 2); sc(ctx, 0.34, 0.34)
            bote(ctx, 0, 0, 1.0, t + k, carga=True); ctx.restore()
    # --- medidas
    if medidas:
        rgba(ctx, CYAN, 0.85); ctx.set_line_width(4)
        ctx.move_to(170, ys + 36); ctx.line_to(170, yd - dh / 2); ctx.stroke()
        for yy in (ys + 36, yd - dh / 2):
            ctx.move_to(146, yy); ctx.line_to(194, yy); ctx.stroke()
        TP.cifra(ctx, "¿10? ¿15? ¿18?", 470, yd - 240, 60, CYAN, align="c")
        TP.rotulo(ctx, "METROS, SEGÚN LA FUENTE", 470, yd - 188, 28, CYAN)
        rgba(ctx, CYAN, 0.55); ctx.set_line_width(3); ctx.set_dash([10, 8])
        ctx.move_to(300, yd - 214); ctx.line_to(170, yd - 214); ctx.stroke(); ctx.set_dash([])
        rgba(ctx, ORO, 0.8); ctx.set_line_width(4); ctx.set_dash([16, 12])
        ctx.move_to(290, yd + 150); ctx.line_to(1620, yd + 150); ctx.stroke(); ctx.set_dash([])
        TP.rotulo(ctx, "DIEZ CUADRAS", 955, yd + 186, 30, ORO)
    if etiquetas:
        TP.rotulo(ctx, "LA SUCURSAL", 250, 96, 30, WHITE)
        TP.rotulo(ctx, "SALIDA", 1660, 96, 30, ORO)
        TP.rotulo(ctx, "DESAGÜE PLUVIAL", 1050, yd - dh / 2 - 34, 28, CYAN)
    if foco:
        ctx.save(); rgba(ctx, (0.02, 0.02, 0.04), 0.60); ctx.rectangle(0, 0, W, H)
        ctx.arc(foco[0], foco[1], foco[2], 0, 6.3); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.fill()
        ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.restore()

# ================================================================ ESCENAS
def s01(ctx, t, T):
    cam(ctx, t, T, 1.0, 1.07)
    tarde(ctx, t)
    rgba(ctx, (0.04, 0.04, 0.07), 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    banco(ctx, 700, 760, 0.95)
    for k, xx in enumerate((1330, 1620)):
        ctx.save(); ctx.translate(xx, 790); sc(ctx, 0.78, 0.78); patrulla(ctx, 0, 0, 1.0, t); ctx.restore()
    fila_figuras(ctx, 4, 1180, 800, 96, t, 0.4, 130)
    cinta(ctx, 620, t, clamp(prog(t, 0.4, 1.6)))
    tag(ctx, "13 DE ENERO DE 2006 · ACASSUSO", 300, 150, t, 0.6)
    title(ctx, "19:00", t, 1.4, y=300, size=150, col=ORO)

def s02(ctx, t, T):
    cam(ctx, t, T, 1.06, 1.0)
    vgrad(ctx, (0.10, 0.11, 0.16), (0.05, 0.05, 0.09))
    glow(ctx, 960, 620, 760, (1.0, 0.70, 0.30), 0.16)
    banco(ctx, 960, 900, 1.25, luz=False)
    fila_figuras(ctx, 7, 560, 880, 130, t, 0.5, 120)
    sticker(ctx, "23 REHENES, TODOS VIVOS", 960, 250, t, 1.2, style="paper", size=66)
    p = prog(t, 2.6, 3.4)
    if p > 0:
        ctx.save(); ctx.push_group()
        TP.titulo(ctx, "Y NINGÚN LADRÓN", 960, 430, 92, RED, ow=12)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(p)); ctx.restore()

def s03(ctx, t, T):
    noche(ctx, t, 3)
    cam(ctx, t, T, 1.0, 1.05)
    glow(ctx, 960, 540, 700, (0.35, 0.60, 1.0), 0.14)
    pop_icon(ctx, "telephone_receiver", 960, 520, 300, t, 0.4)
    title(ctx, "NO LOS ATRAPÓ", t, 0.9, y=200, size=78)
    title(ctx, "LA POLICÍA", t, 1.5, y=290, size=78, col=ORO)
    sticker(ctx, "FUE UNA LLAMADA", 960, 810, t, 2.4, style="paper", size=62)

def s04(ctx, t, T):
    vgrad(ctx, (0.07, 0.08, 0.14), (0.13, 0.10, 0.16))
    glow(ctx, 960, 480, 800, (1.0, 0.62, 0.24), 0.16)
    cam(ctx, t, T, 1.0, 1.04)
    pop_icon(ctx, "bank", 960, 500, 330, t, 0.2)
    title(ctx, "EL ROBO AL BANCO RÍO", t, 0.8, y=820, size=92, col=ORO)
    title(ctx, "ACASSUSO, 2006", t, 1.4, y=920, size=44, col=WHITE)

def s05(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.10), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.02, 1.0)
    title(ctx, "ESTO NO CELEBRA A NADIE", t, 0.2, y=230, size=72, col=WHITE)
    for k, (ic, tx) in enumerate((("gem_stone", "ERAN AHORROS"), ("ring_buoy" if False else "money_bag", "DE GENTE COMÚN"))):
        pop_icon(ctx, ic, 680 + k * 560, 580, 190, t, 0.8 + k * 0.4)
        TP.rotulo(ctx, tx, 680 + k * 560, 760, 34, (0.88, 0.90, 0.96))
    sticker(ctx, "CASI TODO SE PERDIÓ", 960, 850, t, 2.2, style="paper", size=58)

def s06(ctx, t, T):
    archivo(ctx, t)
    vgrad(ctx, (0.05, 0.07, 0.12), (0.07, 0.09, 0.15))
    archivo(ctx, t)
    cam(ctx, t, T, 1.0, 1.05)
    title(ctx, "LAS CIFRAS NO COINCIDEN", t, 0.2, y=190, size=76, col=CYAN)
    for k, (a, b) in enumerate((("TÚNEL", "10 · 15 · 18 m"), ("CAJAS", "143 · 147"), ("BOTÍN", "8 · 15 · 19 M US$"))):
        q = pop(t, 0.9 + k * 0.4, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(960, 400 + k * 150); sc(ctx, q, q)
        caja(ctx, 0, 0, 900, 118, 9, 0, col=CYAN, a=0.10)
        TP.rotulo(ctx, a, -340, 12, 40, CYAN)
        TP.cifra(ctx, b, 160, 22, 62, WHITE, align="c")
        ctx.restore()

def s07(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.09, 0.10, 0.15))
    cam(ctx, t, T, 1.0, 1.04)
    proj = mapa_ar(ctx, t, ("Acassuso",), zoom=7.0, centro=(-58.6, -34.6))
    tag(ctx, "PARTIDO DE SAN ISIDRO", 420, 160, t, 1.2)
    sticker(ctx, "LIBERTADOR Y PERÚ", 1450, 790, t, 2.0, style="paper", size=56)

def s08(ctx, t, T):
    vgrad(ctx, (0.09, 0.08, 0.12), (0.05, 0.05, 0.08))
    glow(ctx, 960, 520, 700, (1.0, 0.70, 0.28), 0.14)
    cam(ctx, t, T, 1.0, 1.05)
    cajas_muro(ctx, 960, 520, 9, 5, 0.92, abiertas=0, t=t)
    title(ctx, "CAJAS DE SEGURIDAD", t, 0.6, y=160, size=70, col=ORO)
    sticker(ctx, "EN UN BARRIO RICO, VAN LLENAS", 960, 850, t, 1.8, style="paper", size=56)

def s09(ctx, t, T):
    tarde(ctx, t)
    rgba(ctx, (0.04, 0.04, 0.07), 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    cam(ctx, t, T, 1.0, 1.05)
    banco(ctx, 700, 840, 1.0)
    for k in range(2):
        q = pop(t, 0.8 + k * 0.4, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(520 + k * 150, 840); sc(ctx, q, q); figura(ctx, 0, 0, 170); ctx.restore()
    chip3(ctx, "clock", "¿12:20?", 1480, 330, t, 1.6, col=CYAN, w=440)
    chip3(ctx, "clock", "¿13:05?", 1480, 470, t, 2.1, col=RED, w=440)
    sticker(ctx, "NI LA HORA ESTÁ CERRADA", 1450, 700, t, 2.8, style="paper", size=48)

def s10(ctx, t, T):
    vgrad(ctx, (0.06, 0.07, 0.12), (0.10, 0.09, 0.13))
    cam(ctx, t, T, 1.0, 1.04)
    fila_figuras(ctx, 5, 560, 640, 130, t, 0.3, 200)
    q = pop(t, 1.8, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(1210, 640); sc(ctx, q, q)
        figura(ctx, 0, 0, 200, col=(0.07, 0.07, 0.11), rim=(0.45, 0.70, 1.0)); ctx.restore()
        TP.cifra(ctx, "¿6?", 1210, 760, 72, CYAN, align="c")
    TP.cifra(ctx, "¿5?", 820, 760, 72, ORO, align="c")
    title(ctx, "CUÁNTOS ERAN, TAMPOCO", t, 0.4, y=180, size=66, col=WHITE)

def s11(ctx, t, T):
    vgrad(ctx, (0.10, 0.07, 0.07), (0.05, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.07)
    glow(ctx, 960, 560, 560, (1.0, 0.45, 0.18), 0.18)
    title(ctx, "LO QUE SÍ ESTÁ PROBADO", t, 0.3, y=300, size=80, col=WHITE)
    title(ctx, "ES CON QUÉ ENTRARON", t, 1.0, y=410, size=80, col=RED)

def s12(ctx, t, T):
    vgrad(ctx, (0.08, 0.09, 0.14), (0.04, 0.05, 0.08))
    cam(ctx, t, T, 1.12, 1.0)
    glow(ctx, 960, 520, 620, (1.0, 0.72, 0.28), 0.22)
    pop_icon(ctx, "water_pistol", 960, 520, 420, t, 0.3)
    title(ctx, "ARMAS DE JUGUETE", t, 1.2, y=840, size=96, col=ORO)
    TP.rotulo(ctx, "NI UNA SOLA PODÍA DISPARAR", 960, 940, 36, (0.92, 0.94, 0.98))

def s13(ctx, t, T):
    tarde(ctx, t)
    rgba(ctx, (0.04, 0.04, 0.07), 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    cam(ctx, t, T, 1.0, 1.05)
    banco(ctx, 620, 860, 0.9)
    fila_figuras(ctx, 8, 300, 880, 92, t, 0.3, 110)
    contador(ctx, 1450, 420, 23, t, 0.8, size=230)
    TP.rotulo(ctx, "REHENES", 1450, 520, 44, WHITE)
    chip3(ctx, "tv", "12:50 · YA ESTÁ EN LA TELE", 1420, 690, t, 2.2, col=RED, w=700)

def s14(ctx, t, T):
    noche(ctx, t, 4, top=(0.06, 0.07, 0.12), bottom=(0.12, 0.10, 0.14))
    cam(ctx, t, T, 1.0, 1.05)
    for k, xx in enumerate((300, 700, 1150, 1560)):
        q = pop(t, 0.3 + k * 0.22, 0.45)
        if q <= 0: continue
        ctx.save(); ctx.translate(xx, 760); sc(ctx, q * 0.9, q * 0.9); patrulla(ctx, 0, 0, 1.0, t); ctx.restore()
    cinta(ctx, 560, t, clamp(prog(t, 1.4, 2.6)))
    title(ctx, "UN OPERATIVO DE REHENES", t, 2.4, y=200, size=72, col=ORO)

def s15(ctx, t, T):
    vgrad(ctx, (0.07, 0.08, 0.13), (0.04, 0.05, 0.08))
    cam(ctx, t, T, 1.0, 1.04)
    glow(ctx, 520, 560, 420, (0.35, 0.62, 1.0), 0.16)
    glow(ctx, 1400, 560, 420, (0.70, 0.72, 0.78), 0.14)
    pop_icon(ctx, "police_officer", 520, 520, 300, t, 0.3)
    q = pop(t, 0.9, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(1400, 700); sc(ctx, q, q)
        figura(ctx, 0, 0, 340, col=(0.30, 0.31, 0.36), rim=(0.90, 0.92, 0.98)); ctx.restore()
    TP.chyron(ctx, "MIGUEL SILEO", "negociador · Policía Federal", x=170, y=800, t=t, t0=1.6)
    TP.rotulo(ctx, "EL HOMBRE DEL TRAJE GRIS", 1400, 840, 36, (0.88, 0.90, 0.96))

def s16(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.10, 0.10, 0.14))
    cam(ctx, t, T, 1.05, 1.0)
    q = pop(t, 0.2, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(960, 760); sc(ctx, q, q)
        figura(ctx, 0, 0, 480, col=GRIS_T, rim=(0.95, 0.96, 1.0)); ctx.restore()
    pop_icon(ctx, "video_camera", 330, 330, 180, t, 1.0)
    pop_icon(ctx, "video_camera", 1600, 360, 160, t, 1.3)
    title(ctx, "ASÍ LO BAUTIZÓ LA PRENSA", t, 1.8, y=180, size=62, col=WHITE)

def s17(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.09, 0.08, 0.12))
    cam(ctx, t, T, 1.0, 1.04)
    for k, (h, tx) in enumerate((("14:00", "PRIMER REHÉN"), ("15:20", "SEGUNDO REHÉN"), ("16:30", "PIDEN COMIDA"))):
        q = pop(t, 0.4 + k * 0.5, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(430 + k * 530, 520); sc(ctx, q, q)
        caja(ctx, 0, 0, 430, 260, 9, 0, col=ORO, a=0.10)
        TP.cifra(ctx, h, 0, 20, 96, ORO, align="c")
        TP.rotulo(ctx, tx, 0, 86, 30, WHITE)
        ctx.restore()
    title(ctx, "LA NEGOCIACIÓN AVANZA", t, 2.2, y=200, size=66, col=WHITE)

def s18(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.06), (0.05, 0.04, 0.05))
    cam(ctx, t, T, 1.0, 1.06)
    glow(ctx, 960, 520, 520, (1.0, 0.62, 0.22), 0.18)
    pop_icon(ctx, "alarm_clock", 960, 500, 360, t, 0.3)
    title(ctx, "CADA GESTO ERA TIEMPO", t, 1.2, y=840, size=84, col=ORO)

def s19(ctx, t, T):
    corte_acassuso(ctx, t, p=0.0, cordon=True, etiquetas=False, luz=True)
    cam(ctx, t, T, 1.0, 1.03)
    title(ctx, "ARRIBA SE NEGOCIABA", t, 0.3, y=130, size=62, col=WHITE)
    p = prog(t, 1.6, 2.4)
    if p > 0:
        ctx.save(); ctx.push_group()
        TP.titulo(ctx, "ABAJO PASABA OTRA COSA", 960, 690, 76, ORO, ow=11)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(p)); ctx.restore()

def s20(ctx, t, T):
    subsuelo(ctx, t, 0.34, calido=True)
    cam(ctx, t, T, 1.0, 1.05)
    ctx.save(); ctx.translate(1400, H * 0.34)
    rgba(ctx, (0.40, 0.29, 0.22), 1); ctx.rectangle(-150, -210, 300, 210); ctx.fill()
    rgba(ctx, (0.24, 0.17, 0.13), 0.7); ctx.set_line_width(4)
    for r in range(7): ctx.move_to(-150, -210 + r * 30); ctx.line_to(150, -210 + r * 30); ctx.stroke()
    rgba(ctx, (0.02, 0.02, 0.03), 1); ctx.rectangle(-46, -110, 92, 110); ctx.fill()
    ctx.restore()
    pop_icon(ctx, "pick" if False else "hammer", 620, 700, 230, t, 0.8)
    IC.icono_glow(ctx, "pickaxe", 960, 700, 180, color=ORO)
    title(ctx, "ALQUILARON UN LOCAL CERCA", t, 0.4, y=140, size=64, col=WHITE)
    sticker(ctx, "Y EMPEZARON A CAVAR", 960, 850, t, 2.0, style="paper", size=58)

def s21(ctx, t, T):
    archivo(ctx, t)
    vgrad(ctx, (0.05, 0.07, 0.12), (0.08, 0.09, 0.14))
    archivo(ctx, t)
    cam(ctx, t, T, 1.0, 1.04)
    title(ctx, "¿CUÁNTO TARDARON?", t, 0.2, y=180, size=72, col=CYAN)
    for k, (v, f) in enumerate((("3 MESES", "un medio"), ("4 MESES", "una pericia"), ("+1 AÑO", "otro medio"))):
        q = pop(t, 0.8 + k * 0.45, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(430 + k * 530, 540); sc(ctx, q, q)
        caja(ctx, 0, 0, 420, 250, 9, 0, col=CYAN, a=0.10)
        TP.cifra(ctx, v, 0, 14, 80, WHITE, align="c")
        TP.rotulo(ctx, f, 0, 82, 30, CYAN)
        ctx.restore()
    sticker(ctx, "NO COINCIDEN", 960, 820, t, 2.6, style="paper", size=58)

def s22(ctx, t, T):
    corte_acassuso(ctx, t, p=1.0, medidas=True, etiquetas=False)
    cam(ctx, t, T, 1.0, 1.03)
    title(ctx, "NO HAY UNA CIFRA OFICIAL", t, 2.2, y=130, size=62, col=ORO)

def s23(ctx, t, T):
    corte_acassuso(ctx, t, p=1.0, etiquetas=True)
    cam(ctx, t, T, 1.0, 1.04)
    p = clamp(prog(t, 0.6, 2.2))
    neon_arrow(ctx, 300, 560, 300, 720, col=ORO, lw=9, p=p)
    sticker(ctx, "NO IBA A LA CALLE", 700, 520, t, 1.4, style="paper", size=56)
    sticker(ctx, "IBA AL DESAGÜE", 1330, 520, t, 2.4, style="paper", size=56)

def s24(ctx, t, T):
    vgrad(ctx, (0.05, 0.08, 0.13), (0.03, 0.05, 0.09))
    cam(ctx, t, T, 1.06, 1.0)
    desague(ctx, 960, 560, 330, 0.40, t)
    q = pop(t, 1.4, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(960, 660); sc(ctx, q, q)
        glow(ctx, 0, -110, 260, (1.0, 0.72, 0.32), 0.40)
        figura(ctx, 0, 0, 250, col=(0.03, 0.03, 0.05), rim=(1.0, 0.78, 0.40)); ctx.restore()
    title(ctx, "SE CAMINA DE PIE", t, 2.2, y=180, size=70, col=CYAN)
    sticker(ctx, "AL LADO DEL RÍO DE LA PLATA", 960, 850, t, 0.6, style="paper", size=52)

def s25(ctx, t, T):
    corte_acassuso(ctx, t, p=1.0, medidas=True, cordon=True, etiquetas=True)
    cam(ctx, t, T, 1.0, 1.03)
    p = clamp(prog(t, 1.0, 3.0))
    neon_arrow(ctx, 330, 800, 1560, 800, col=RED, lw=10, p=p)
    sticker(ctx, "FUERA DEL CERCO", 1250, 560, t, 2.6, style="paper", size=58)

def s26(ctx, t, T):
    vgrad(ctx, (0.09, 0.08, 0.10), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    glow(ctx, 960, 520, 520, (1.0, 0.66, 0.26), 0.16)
    IC.icono_glow(ctx, "drill", 700, 520, 260, color=ORO)
    IC.icono_glow(ctx, "vault", 1240, 520, 260, color=CYAN)
    title(ctx, "SE FABRICARON LA HERRAMIENTA", t, 0.6, y=180, size=64, col=WHITE)
    sticker(ctx, "HIDRÁULICA, HECHA POR ELLOS", 960, 830, t, 1.8, style="paper", size=54)

def s27(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.11), (0.04, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.05)
    ab = int(clamp(prog(t, 0.4, 3.2)) * 45)
    cajas_muro(ctx, 960, 520, 9, 5, 0.92, abiertas=ab, t=t)
    TP.cifra(ctx, "¿143?", 460, 930, 84, ORO, align="c")
    TP.cifra(ctx, "¿147?", 1460, 930, 84, CYAN, align="c")
    title(ctx, "TERCERA CIFRA QUE SE PELEA", t, 2.4, y=140, size=58, col=WHITE)

def s28(ctx, t, T):
    archivo(ctx, t)
    vgrad(ctx, (0.06, 0.06, 0.11), (0.09, 0.08, 0.12))
    archivo(ctx, t)
    cam(ctx, t, T, 1.0, 1.04)
    title(ctx, "EL BOTÍN", t, 0.2, y=170, size=84, col=ORO)
    for k, v in enumerate(("8", "15", "19")):
        q = pop(t, 0.8 + k * 0.4, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(430 + k * 530, 530); sc(ctx, q, q)
        TP.cifra(ctx, v, 0, 30, 190, WHITE, align="c")
        TP.rotulo(ctx, "MILLONES US$", 0, 96, 30, ORO)
        ctx.restore()
    sticker(ctx, "NINGÚN NÚMERO CONFIRMADO", 960, 820, t, 2.6, style="paper", size=58)

def s29(ctx, t, T):
    vgrad(ctx, (0.10, 0.09, 0.12), (0.05, 0.05, 0.07))
    cam(ctx, t, T, 1.0, 1.05)
    glow(ctx, 960, 520, 620, (1.0, 0.72, 0.30), 0.14)
    for k, ic in enumerate(("gem_stone", "ring" if False else "money_bag", "old_key")):
        pop_icon(ctx, ic, 560 + k * 400, 500, 210, t, 0.4 + k * 0.35)
    title(ctx, "ERA DE FAMILIAS DEL BARRIO", t, 1.6, y=820, size=66, col=WHITE)

def s30(ctx, t, T):
    corte_acassuso(ctx, t, p=1.0, cordon=True, botes=True, etiquetas=False)
    cam(ctx, t, T, 1.0, 1.03)
    chip3(ctx, "megaphone", "ARRIBA: SIGUEN HABLANDO", 520, 150, t, 0.5, col=RED, w=740)
    sticker(ctx, "ABAJO: YA SE FUERON", 1360, 560, t, 2.0, style="paper", size=58)

def s31(ctx, t, T):
    vgrad(ctx, (0.04, 0.07, 0.12), (0.02, 0.04, 0.08))
    cam(ctx, t, T, 1.05, 1.0)
    rgba(ctx, (0.015, 0.015, 0.03), 1); ctx.rectangle(0, 300, W, 420); ctx.fill()
    g = cairo.LinearGradient(0, 620, 0, 760)
    g.add_color_stop_rgba(0, AGUA[0] + 0.12, AGUA[1] + 0.14, AGUA[2] + 0.12, 0.95)
    g.add_color_stop_rgba(1, 0.03, 0.07, 0.11, 1)
    ctx.rectangle(0, 620, W, 300); ctx.set_source(g); ctx.fill()
    glow(ctx, 960, 470, 760, (1.0, 0.66, 0.26), 0.30)
    glow(ctx, 720, 620, 360, (1.0, 0.78, 0.38), 0.22)
    bote(ctx, 720, 660, 1.0, t)
    bote(ctx, 1320, 680, 0.85, t + 1.2)
    title(ctx, "DOS BOTES CON MOTOR", t, 0.8, y=200, size=72, col=ORO)

def s32(ctx, t, T):
    noche(ctx, t, 6)
    cam(ctx, t, T, 1.0, 1.05)
    rgba(ctx, (0.15, 0.15, 0.18), 1); ctx.rectangle(0, 700, W, 380); ctx.fill()
    alcantarilla(ctx, 700, 790, 1.5, abierta=True, t=t)
    q = pop(t, 1.0, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(1340, 800); sc(ctx, q, q)
        rgba(ctx, (0.22, 0.24, 0.30), 1); rrect(ctx, -190, -190, 380, 190, 22); ctx.fill()
        rgba(ctx, (0.45, 0.62, 0.78), 0.35); rrect(ctx, -170, -170, 130, 86, 10); ctx.fill()
        for dx in (-120, 110):
            rgba(ctx, (0.07, 0.07, 0.10), 1); ctx.arc(dx, 0, 34, 0, 6.3); ctx.fill()
        ctx.restore()
    tag(ctx, "TRES SARGENTOS Y LIBERTAD", 420, 200, t, 0.6)
    sticker(ctx, "CARGARON Y SE FUERON", 1340, 560, t, 2.2, style="paper", size=56)

def s33(ctx, t, T):
    noche(ctx, t, 7)
    cam(ctx, t, T, 1.0, 1.07)
    for k, xx in enumerate((260, 700, 1200, 1620)):
        ctx.save(); ctx.translate(xx, 800); sc(ctx, 0.85, 0.85); patrulla(ctx, 0, 0, 1.0, t); ctx.restore()
    pop_icon(ctx, "megaphone", 960, 430, 230, t, 0.5)
    title(ctx, "LA NEGOCIACIÓN SEGUÍA", t, 1.2, y=180, size=70, col=WHITE)
    p = prog(t, 2.4, 3.2)
    if p > 0:
        ctx.save(); ctx.push_group()
        TP.titulo(ctx, "CON NADIE", 960, 640, 110, RED, ow=13)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(p)); ctx.restore()

def s34(ctx, t, T):
    noche(ctx, t, 8)
    cam(ctx, t, T, 1.0, 1.05)
    banco(ctx, 700, 880, 1.0, luz=False)
    pop_icon(ctx, "mobile_phone", 1420, 480, 240, t, 0.5)
    IC.icono_glow(ctx, "siren", 1420, 800, 170, color=AZUL_P)
    tag(ctx, "CERCA DE LAS 19:00", 360, 160, t, 0.4)
    sticker(ctx, "ENTRA EL GRUPO HALCÓN", 1420, 660, t, 2.0, style="paper", size=52)

def s35(ctx, t, T):
    vgrad(ctx, (0.08, 0.08, 0.12), (0.04, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    fila_figuras(ctx, 6, 260, 760, 104, t, 0.3, 120)
    pop_icon(ctx, "water_pistol", 1060, 560, 200, t, 1.1)
    cartel_mano(ctx, 1520, 560, 0.85, t)
    TP.rotulo(ctx, "UN CARTEL ESCRITO A MANO", 1520, 760, 30, (0.88, 0.90, 0.96))

def s36(ctx, t, T):
    vgrad(ctx, (0.07, 0.07, 0.11), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.04, 1.0)
    cartel_mano(ctx, 620, 540, 1.15, t)
    q = prog(t, 1.0, 1.8)
    if q > 0:
        ctx.save(); ctx.translate(620, 540); ctx.push_group()
        rgba(ctx, RED, 0.9); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-230, -160); ctx.line_to(230, 160); ctx.stroke()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(q)); ctx.restore()
    title(ctx, "NO TE LO VOY A LEER", t, 0.4, y=250, size=62, col=WHITE)
    TP.rotulo(ctx, "SE CONVIRTIÓ EN ESLOGAN, Y NO ES LO QUE IMPORTA", 1340, 620, 34, (0.88, 0.90, 0.96))

def s37(ctx, t, T):
    vgrad(ctx, (0.07, 0.07, 0.11), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.08)
    ctx.save(); ctx.translate(960, 560)
    rgba(ctx, (0.34, 0.26, 0.20), 1); ctx.rectangle(-420, -260, 840, 520); ctx.fill()
    p = clamp(prog(t, 0.8, 2.2))
    ctx.save(); ctx.translate(-520 * (1 - p), 0)
    rgba(ctx, (0.22, 0.18, 0.15), 1); ctx.rectangle(-420, -260, 420, 520); ctx.fill()
    rgba(ctx, (0.42, 0.34, 0.28), 0.6); ctx.set_line_width(4)
    for r in range(6): ctx.move_to(-420, -240 + r * 92); ctx.line_to(0, -240 + r * 92); ctx.stroke()
    ctx.restore()
    if p > 0.3:
        rgba(ctx, (0.01, 0.01, 0.02), 1); ctx.rectangle(30, -130, 230, 260); ctx.fill()
        rgba(ctx, (0.85, 0.56, 0.22), 0.5); ctx.set_line_width(7); ctx.rectangle(30, -130, 230, 260); ctx.stroke()
        glow(ctx, 145, 0, 300, (1.0, 0.60, 0.22), 0.26)
    ctx.restore()
    tag(ctx, "20:30", 330, 200, t, 0.3)
    sticker(ctx, "EL BOQUETE, DETRÁS DE UN MUEBLE", 960, 850, t, 2.4, style="paper", size=54)

def s38(ctx, t, T):
    subsuelo(ctx, t, 0.20)
    cam(ctx, t, T, 1.0, 1.06)
    glow(ctx, 960, 560, 520, (1.0, 0.40, 0.18), 0.18)
    IC.icono_glow(ctx, "circle-alert" if IC.existe("circle-alert") else "triangle-alert" if IC.existe("triangle-alert") else "siren", 960, 540, 260, color=RED)
    title(ctx, "PARECÍA UNA BOMBA", t, 0.6, y=180, size=72, col=RED)
    sticker(ctx, "DOS HORAS DESPUÉS: ERA FALSA", 960, 840, t, 2.2, style="paper", size=56)

def s39(ctx, t, T):
    vgrad(ctx, (0.09, 0.07, 0.07), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    pop_icon(ctx, "water_pistol", 640, 520, 260, t, 0.3)
    IC.icono_glow(ctx, "siren", 1280, 520, 230, color=RED)
    title(ctx, "TODO ERA FALSO", t, 1.2, y=180, size=80, col=ORO)
    sticker(ctx, "OBJETOS QUE NO PODÍAN HACER DAÑO", 960, 840, t, 2.0, style="paper", size=54)

def s40(ctx, t, T):
    archivo(ctx, t)
    vgrad(ctx, (0.05, 0.07, 0.12), (0.07, 0.08, 0.13))
    archivo(ctx, t)
    cam(ctx, t, T, 1.0, 1.04)
    pop_icon(ctx, "detective", 960, 560, 340, t, 0.3)
    title(ctx, "UN PROBLEMA NUEVO", t, 1.2, y=200, size=74, col=CYAN)

def s41(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.03, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    items = (("fingerprint" if IC.existe("fingerprint") else "search", "SIN HUELLAS ÚTILES"),
             ("shield", "SIN ARMA QUE RASTREAR"),
             ("activity", "SIN UN DISPARO"),
             ("file-text", "SIN DINERO REGISTRADO"))
    for k, (ic, tx) in enumerate(items):
        q = pop(t, 0.3 + k * 0.42, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(520 + (k % 2) * 880, 420 + (k // 2) * 290); sc(ctx, q, q)
        IC.icono_glow(ctx, ic, 0, -40, 130, color=RED)
        TP.rotulo(ctx, tx, 0, 90, 34, WHITE)
        ctx.restore()

def s42(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.11), (0.04, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.05)
    cajas_muro(ctx, 700, 540, 6, 4, 0.85, abiertas=12, t=t)
    IC.icono_glow(ctx, "circle-question-mark", 1450, 500, 280, color=ORO)
    TP.rotulo(ctx, "¿CUÁNTO HABÍA AHÍ DENTRO?", 1450, 720, 34, (0.90, 0.92, 0.97))
    title(ctx, "NI LAS VÍCTIMAS PODÍAN DECIRLO", t, 1.8, y=160, size=58, col=WHITE)

def s43(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.02, 1.0)
    title(ctx, "UN ROBO ENORME", t, 0.3, y=280, size=84, col=WHITE)
    title(ctx, "SIN UNA SOLA PISTA", t, 1.2, y=400, size=84, col=RED)

def s44(ctx, t, T):
    noche(ctx, t, 9)
    cam(ctx, t, T, 1.0, 1.05)
    glow(ctx, 960, 540, 620, (0.40, 0.62, 1.0), 0.14)
    pop_icon(ctx, "microscope" if False else "scientist", 640, 560, 260, t, 0.3)
    IC.icono_glow(ctx, "dna" if IC.existe("dna") else "activity", 1280, 560, 240, color=CYAN)
    q = prog(t, 1.6, 2.4)
    if q > 0:
        ctx.save(); ctx.push_group()
        rgba(ctx, RED, 0.9); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(520, 400); ctx.line_to(1400, 720); ctx.stroke()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(q)); ctx.restore()
    title(ctx, "AQUÍ NO HUBO CIENCIA", t, 2.6, y=170, size=68, col=RED)

def s45(ctx, t, T):
    vgrad(ctx, (0.05, 0.05, 0.09), (0.03, 0.03, 0.05))
    cam(ctx, t, T, 1.0, 1.04)
    for k, (ic, tx) in enumerate((("search", "NI HUELLA"), ("camera", "NI CÁMARA"), ("phone-call", "NI LLAMADA"))):
        q = pop(t, 0.3 + k * 0.45, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(460 + k * 500, 520); sc(ctx, q, q)
        IC.icono_glow(ctx, ic, 0, -30, 160, color=(0.62, 0.66, 0.74))
        TP.rotulo(ctx, tx, 0, 115, 36, (0.84, 0.86, 0.92))
        ctx.restore()

def s46(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.06), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.12, 1.0)
    glow(ctx, 960, 520, 620, (1.0, 0.62, 0.24), 0.22)
    pop_icon(ctx, "telephone_receiver", 960, 500, 380, t, 0.3)
    title(ctx, "LOS DELATÓ UNA PERSONA", t, 1.2, y=860, size=88, col=ORO)

def s47(ctx, t, T):
    vgrad(ctx, (0.06, 0.07, 0.12), (0.04, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    q = pop(t, 0.3, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(620, 780); sc(ctx, q, q)
        figura(ctx, 0, 0, 420, col=(0.08, 0.08, 0.12), rim=(1.0, 0.72, 0.32)); ctx.restore()
    TP.chyron(ctx, "ALICIA DI TULLIO", "entonces esposa de uno de los asaltantes", x=1010, y=560, t=t, t0=1.0)
    tag(ctx, "UN MES DESPUÉS DEL ROBO", 1330, 200, t, 1.8)

def s48(ctx, t, T):
    noche(ctx, t, 10)
    cam(ctx, t, T, 1.0, 1.05)
    for k in range(5):
        q = pop(t, 0.3 + k * 0.25, 0.45)
        if q <= 0: continue
        ctx.save(); ctx.translate(380 + k * 300, 560); sc(ctx, q, q)
        rgba(ctx, (0.10, 0.12, 0.18), 0.95); rrect(ctx, -110, -80, 220, 160, 16); ctx.fill()
        rgba(ctx, ORO, 0.5); ctx.set_line_width(3); rrect(ctx, -110, -80, 220, 160, 16); ctx.stroke()
        IC.icono(ctx, "user", 0, 0, 90, ORO)
        ctx.restore()
    title(ctx, "ELLA DA LOS NOMBRES", t, 1.8, y=200, size=72, col=ORO)
    sticker(ctx, "Y LLEGAN LOS ALLANAMIENTOS", 960, 830, t, 2.6, style="paper", size=56)

def s49(ctx, t, T):
    vgrad(ctx, (0.09, 0.08, 0.10), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    glow(ctx, 1280, 540, 520, (1.0, 0.70, 0.28), 0.16)
    q = pop(t, 0.3, 0.5)
    if q > 0:
        ctx.save(); ctx.translate(560, 800); sc(ctx, q, q)
        figura(ctx, 0, 0, 420, col=(0.07, 0.07, 0.11), rim=(1.0, 0.68, 0.30)); ctx.restore()
    pop_icon(ctx, "money_bag", 1330, 520, 300, t, 1.2)
    contador(ctx, 1330, 830, 700000, t, 1.8, size=110, col=ORO)
    TP.rotulo(ctx, "DÓLARES, EN UN BOLSO", 1330, 900, 32, WHITE)
    TP.chyron(ctx, "EL PRIMER DETENIDO", "un mes después del robo", x=140, y=250, t=t, t0=0.9)

def s50(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.03, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    IC.icono_glow(ctx, "circle-question-mark", 960, 520, 320, color=CYAN)
    title(ctx, "¿POR QUÉ HABLÓ?", t, 0.6, y=180, size=80, col=CYAN)
    sticker(ctx, "AQUÍ TAMPOCO HAY UNA SOLA VERSIÓN", 960, 840, t, 1.8, style="paper", size=52)

def s51(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.10), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.04)
    caja(ctx, 960, 520, 1420, 360, t, 0.3, col=ORO, a=0.10)
    TP.rotulo(ctx, "VERSIÓN 1 · PUBLICADA POR LA PRENSA", 960, 400, 34, ORO)
    TP.titulo(ctx, "PIDIÓ DINERO Y BIENES", 960, 520, 66, WHITE, ow=10)
    TP.rotulo(ctx, "Y AL NO CONSEGUIRLOS, FUE A LA POLICÍA", 960, 610, 32, (0.86, 0.88, 0.94))

def s52(ctx, t, T):
    vgrad(ctx, (0.05, 0.07, 0.11), (0.03, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    caja(ctx, 960, 520, 1420, 360, t, 0.3, col=CYAN, a=0.10)
    TP.rotulo(ctx, "VERSIÓN 2 · LO QUE ELLA SOSTIENE", 960, 400, 34, CYAN)
    TP.titulo(ctx, "HABLÓ POR MIEDO", 960, 520, 66, WHITE, ow=10)
    TP.rotulo(ctx, "POR LAS PRESIONES Y POR SUS HIJOS", 960, 610, 32, (0.86, 0.88, 0.94))

def s53(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    IC.icono_glow(ctx, "scale", 960, 520, 300, color=ORO)
    title(ctx, "NINGÚN TRIBUNAL LO CERRÓ", t, 0.8, y=180, size=66, col=WHITE)
    sticker(ctx, "ASÍ QUE QUEDAN LAS DOS", 960, 840, t, 2.0, style="paper", size=58)

def s54(ctx, t, T):
    noche(ctx, t, 11)
    cam(ctx, t, T, 1.0, 1.05)
    rgba(ctx, (0.13, 0.13, 0.17), 1); ctx.rectangle(0, 700, W, 18); ctx.fill()
    for k in range(5):
        p = ease(clamp(prog(t, 0.5 + k * 0.45, 1.1 + k * 0.45)))
        ctx.save(); ctx.translate(330 + k * 300, 700); ctx.rotate(1.02 * p)
        rgba(ctx, (0.03, 0.03, 0.05), 0.45); ctx.save(); ctx.translate(0, 8); sc(ctx, 1, 0.16)
        ctx.arc(0, 0, 120, 0, 6.3); ctx.fill(); ctx.restore()
        g = cairo.LinearGradient(-62, 0, 62, 0)
        g.add_color_stop_rgb(0, 0.30, 0.32, 0.38); g.add_color_stop_rgb(1, 0.15, 0.16, 0.20)
        rrect(ctx, -62, -250, 124, 250, 14); ctx.set_source(g); ctx.fill()
        rgba(ctx, ORO if p < 1 else RED, 0.75); ctx.set_line_width(4)
        rrect(ctx, -62, -250, 124, 250, 14); ctx.stroke()
        rgba(ctx, (0.80, 0.83, 0.90), 0.5); ctx.set_line_width(3)
        ctx.move_to(-40, -125); ctx.line_to(40, -125); ctx.stroke()
        IC.icono(ctx, "user", 0, -188, 56, (0.88, 0.90, 0.96))
        ctx.restore()
    title(ctx, "CAEN EN CADENA", t, 2.4, y=200, size=78, col=RED)

def s55(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.08, 0.08, 0.12))
    cam(ctx, t, T, 1.0, 1.04)
    proj = mapa_ar(ctx, t, ("Villa Gesell", "San Juan (Argentina)"), zoom=4.0, centro=(-63, -34))
    sticker(ctx, "CONFESÓ CASI ENSEGUIDA", 1420, 300, t, 2.0, style="paper", size=50)

def s56(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.08, 0.08, 0.12))
    cam(ctx, t, T, 1.0, 1.04)
    proj = M.mapa_mundo(ctx, 360, 120, 1200, 860, centro=(-58, -34), zoom=7.0)
    M.pin(ctx, proj, "Montevideo", t=t, t0=0.4, color=CYAN, label="Montevideo")
    M.pin(ctx, proj, "Buenos Aires", t=t, t0=1.2, color=RED, label="Buenos Aires")
    M.hilo(ctx, proj, ["Montevideo", "Buenos Aires"], p=clamp(prog(t, 1.6, 3.2)), color=RED, lw=5)
    sticker(ctx, "VOLVIÓ Y SE ENTREGÓ", 960, 830, t, 3.2, style="paper", size=56)

def s57(ctx, t, T):
    vgrad(ctx, (0.07, 0.07, 0.11), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    pop_icon(ctx, "judge", 960, 520, 340, t, 0.3)
    title(ctx, "15 DE FEBRERO DE 2010", t, 1.0, y=180, size=72, col=ORO)
    sticker(ctx, "CUATRO AÑOS DESPUÉS", 960, 840, t, 1.8, style="paper", size=58)

def s58(ctx, t, T):
    vgrad(ctx, (0.10, 0.07, 0.06), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.07)
    glow(ctx, 960, 540, 560, (1.0, 0.52, 0.18), 0.18)
    pop_icon(ctx, "water_pistol", 960, 520, 340, t, 0.3)
    title(ctx, "Y AQUÍ LLEGA LA ÚLTIMA VUELTA", t, 1.2, y=870, size=62, col=WHITE)

def s59(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.03)
    penas = (("DE LA TORRE", 15), ("ARAUJO", 14), ("ZALLOECHEVERRÍA", 10), ("GARCÍA BOLSTER", 9))
    for k, (n, a) in enumerate(penas):
        q = pop(t, 0.4 + k * 0.42, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(960, 330 + k * 150); sc(ctx, q, q)
        caja(ctx, 0, 0, 1240, 120, 9, 0, col=ORO, a=0.09)
        TP.rotulo(ctx, n, -330, 12, 38, WHITE)
        TP.cifra(ctx, "%d AÑOS" % a, 380, 22, 64, ORO, align="c")
        ctx.restore()

def s60(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    IC.icono_glow(ctx, "gavel", 960, 500, 300, color=RED)
    title(ctx, "CASACIÓN LAS REDUJO", t, 0.8, y=180, size=76, col=RED)
    sticker(ctx, "Y EL MOTIVO YA LO SABES", 960, 840, t, 2.0, style="paper", size=58)

def s61(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.11), (0.03, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.04)
    caja(ctx, 960, 470, 1500, 280, t, 0.3, col=CYAN, a=0.10)
    TP.titulo(ctx, "NO SE PUDO PROBAR", 960, 430, 66, WHITE, ow=10)
    TP.titulo(ctx, "QUE TUVIERAN UN ARMA APTA", 960, 520, 66, CYAN, ow=10)
    pop_icon(ctx, "water_pistol", 960, 760, 210, t, 1.6)

def s62(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.06), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.06)
    glow(ctx, 960, 520, 600, (1.0, 0.62, 0.22), 0.18)
    pop_icon(ctx, "water_pistol", 620, 520, 250, t, 0.3)
    neon_arrow(ctx, 830, 520, 1130, 520, col=ORO, lw=9, p=clamp(prog(t, 0.9, 1.8)))
    IC.icono_glow(ctx, "gavel", 1340, 500, 230, color=ORO)
    title(ctx, "EL JUGUETE ERA UN CÁLCULO", t, 2.0, y=180, size=70, col=ORO)
    sticker(ctx, "LES RECORTÓ AÑOS DE CÁRCEL", 960, 840, t, 2.6, style="paper", size=54)

def s63(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    IC.icono_glow(ctx, "door-open" if IC.existe("door-open") else "key", 960, 500, 300, color=ORO)
    title(ctx, "MEDIADOS DE 2014", t, 0.6, y=180, size=74, col=WHITE)
    sticker(ctx, "TODOS EN LIBERTAD", 960, 840, t, 1.8, style="paper", size=62)

def s64(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.11), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    IC.icono_glow(ctx, "circle-question-mark", 960, 500, 300, color=ORO)
    title(ctx, "¿Y EL DINERO?", t, 0.5, y=180, size=88, col=ORO)
    sticker(ctx, "ESTO NO SALE EN LA PELÍCULA", 960, 840, t, 1.8, style="paper", size=56)

def s65(ctx, t, T):
    archivo(ctx, t)
    vgrad(ctx, (0.05, 0.06, 0.11), (0.08, 0.08, 0.13))
    archivo(ctx, t)
    cam(ctx, t, T, 1.0, 1.03)
    title(ctx, "LO QUE NUNCA APARECIÓ", t, 0.3, y=170, size=62, col=WHITE)
    contador(ctx, 960, 520, 17828000, t, 0.9, size=170, col=RED, dur=1.6)
    TP.rotulo(ctx, "DÓLARES, SEGÚN LA NACIÓN", 960, 610, 38, RED)
    chip3(ctx, "banknote", "RECUPERADO: 1 A 1,5 MILLONES", 960, 780, t, 2.6, col=ORO, w=860)

def s66(ctx, t, T):
    vgrad(ctx, (0.09, 0.08, 0.11), (0.04, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.05)
    fila_figuras(ctx, 9, 260, 700, 180, t, 0.3, 200)
    title(ctx, "CIENTOS DE FAMILIAS", t, 1.6, y=200, size=76, col=WHITE)
    sticker(ctx, "NUNCA RECUPERARON NADA", 960, 850, t, 2.4, style="paper", size=58)

def s67(ctx, t, T):
    vgrad(ctx, (0.07, 0.07, 0.11), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.06, 1.0)
    title(ctx, "VUELVE A ESA TARDE", t, 0.4, y=480, size=92, col=ORO)
    tag(ctx, "13 DE ENERO DE 2006", 960, 620, t, 1.2)

def s68(ctx, t, T):
    tarde(ctx, t)
    rgba(ctx, (0.04, 0.04, 0.07), 0.42); ctx.rectangle(0, 0, W, H); ctx.fill()
    cam(ctx, t, T, 1.0, 1.05)
    banco(ctx, 560, 880, 0.85)
    for k, xx in enumerate((1100, 1420, 1720)):
        ctx.save(); ctx.translate(xx, 840); sc(ctx, 0.72, 0.72); patrulla(ctx, 0, 0, 1.0, t); ctx.restore()
    cinta(ctx, 660, t, clamp(prog(t, 0.3, 1.4)))
    pop_icon(ctx, "video_camera", 300, 300, 170, t, 1.2)
    pop_icon(ctx, "megaphone", 960, 300, 170, t, 1.6)
    TP.cifra(ctx, "300 POLICÍAS", 1450, 300, 76, ORO, align="c")

def s69(ctx, t, T):
    corte_acassuso(ctx, t, p=1.0, cordon=True, botes=True, etiquetas=False, luz=True)
    cam(ctx, t, T, 1.0, 1.04)
    sticker(ctx, "Y DEBAJO, DOS BOTES", 960, 620, t, 1.6, style="paper", size=62)

def s70(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.04)
    title(ctx, "LA LECCIÓN NO ES EL TÚNEL", t, 0.3, y=300, size=76, col=WHITE)
    caja(ctx, 960, 600, 1500, 230, t, 1.2, col=RED, a=0.10)
    TP.titulo(ctx, "RESOLVÍAN EL PROBLEMA", 960, 570, 62, RED, ow=10)
    TP.titulo(ctx, "EQUIVOCADO", 960, 650, 62, RED, ow=10)

def s71(ctx, t, T):
    vgrad(ctx, (0.08, 0.07, 0.10), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.06)
    title(ctx, "EL PLAN AGUANTÓ", t, 0.4, y=420, size=94, col=WHITE)
    title(ctx, "LAS PERSONAS NO", t, 1.4, y=560, size=94, col=ORO)

def s72(ctx, t, T):
    vgrad(ctx, (0.06, 0.06, 0.11), (0.03, 0.04, 0.07))
    cam(ctx, t, T, 1.0, 1.03)
    title(ctx, "¿QUÉ DEBE PESAR MÁS?", t, 0.3, y=190, size=76, col=ORO)
    for k, (tx, col) in enumerate((("EL DAÑO HECHO", CYAN), ("EL DAÑO POSIBLE", RED))):
        q = pop(t, 0.9 + k * 0.5, 0.5)
        if q <= 0: continue
        ctx.save(); ctx.translate(530 + k * 860, 520); sc(ctx, q, q)
        caja(ctx, 0, 0, 760, 230, 9, 0, col=col, a=0.12)
        TP.titulo(ctx, tx, 0, 22, 54, col, ow=9)
        ctx.restore()
    TP.rotulo(ctx, "NO HIRIERON A NADIE · TUVIERON 23 PERSONAS 6 HORAS ENCERRADAS", 960, 790, 32, (0.88, 0.90, 0.96))

def s73(ctx, t, T):
    vgrad(ctx, (0.07, 0.07, 0.11), (0.03, 0.04, 0.06))
    cam(ctx, t, T, 1.0, 1.04)
    pop_icon(ctx, "speech_balloon" if False else "megaphone", 960, 460, 250, t, 0.3)
    title(ctx, "ESCRÍBELO EN LOS COMENTARIOS", t, 1.0, y=740, size=58, col=WHITE)
    sticker(ctx, "Y DESDE QUÉ PAÍS NOS VES", 960, 840, t, 2.0, style="paper", size=54)

def s74(ctx, t, T):
    vgrad(ctx, (0.05, 0.05, 0.09), (0.03, 0.03, 0.06))
    pantalla_final(ctx, t, T, titulo="SIGUIENTE CASO",
                   izq="La fuga del Altiplano", der="elegido para ti")

SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine2")
