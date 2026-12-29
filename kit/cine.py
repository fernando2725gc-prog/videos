# -*- coding: utf-8 -*-
"""Estilo cinemático (desde el 2026-12-21, pedido del usuario: "más llamativos, parecen figuras de niños").
Fondos nocturnos con degradado, siluetas de ciudad con ventanas encendidas, lluvia, rayos, luz volumétrica,
planos técnicos oscuros ("blueprint") con líneas que brillan, e ilustraciones IA a pantalla completa (ia_bg).
Úsalo con make_wrap(SCENES, ORDER, look="cine")."""
import os, math, random
import cairo
from PIL import Image as _PILImage
from papel import *

CYAN = (0.38, 0.86, 1.00); CYAN_D = (0.10, 0.36, 0.52); GOLD = (1.00, 0.78, 0.30); AMBER = (1.00, 0.62, 0.22)
NIGHT_T = (0.03, 0.05, 0.12); NIGHT_B = (0.12, 0.16, 0.30); BP_T = (0.03, 0.09, 0.17); BP_B = (0.05, 0.16, 0.27)
WARN = (0.98, 0.28, 0.22); WHITE = (1, 1, 1)

def vgrad(ctx, top, bottom, y0=0, y1=1080, x=0, w=1920, h=None):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bottom)
    ctx.set_source(g); ctx.rectangle(x, y0, w, (y1 - y0) if h is None else h); ctx.fill()

def glow(ctx, x, y, r, col, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def night_sky(ctx, t, top=NIGHT_T, bottom=NIGHT_B, stars=True, moon=None, seed=3):
    vgrad(ctx, top, bottom)
    if stars:
        rnd = random.Random(seed)
        for i in range(90):
            x, y = rnd.uniform(0, 1920), rnd.uniform(0, 620); a = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * rnd.uniform(1, 3) + i))
            ctx.arc(x, y, rnd.uniform(0.8, 2.0), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    if moon:
        glow(ctx, moon[0], moon[1], 260, (0.75, 0.82, 1.0), 0.35)
        ctx.arc(moon[0], moon[1], 46, 0, 2 * math.pi); ctx.set_source_rgba(0.94, 0.95, 1.0, 0.95); ctx.fill()

def clouds(ctx, t, y=160, alpha=0.5, col=(0.20, 0.23, 0.34), speed=12, seed=5):
    rnd = random.Random(seed)
    for i in range(9):
        x = (rnd.uniform(-300, 2200) + t * speed * rnd.uniform(0.6, 1.4)) % 2400 - 250; yy = y + rnd.uniform(-90, 90)
        for k in range(5):
            ctx.arc(x + k * 70 - 140, yy + math.sin(k * 1.7) * 18, 70 + 30 * math.sin(k + i), 0, 2 * math.pi)
            ctx.set_source_rgba(col[0], col[1], col[2], alpha * 0.35); ctx.fill()

def _windows(ctx, x, y, w, h, seed, t, cols=None, lit=0.35, wc=(1.0, 0.80, 0.45), cell=(16, 22)):
    rnd = random.Random(seed); cw, ch = cell
    for yy in range(int(y + 12), int(y + h - 6), ch):
        for xx in range(int(x + 8), int(x + w - 10), cw):
            r = rnd.random()
            if r < lit:
                fl = 0.75 + 0.25 * math.sin(t * 0.7 + r * 50)
                ctx.rectangle(xx, yy, cw * 0.55, ch * 0.5); ctx.set_source_rgba(wc[0], wc[1], wc[2], 0.85 * fl); ctx.fill()

def skyline(ctx, t, base=1080, seed=7, layers=((0.08, 0.10, 0.18, 260, 0.20), (0.05, 0.06, 0.12, 420, 0.35)), x0=-40, x1=1960):
    """capas de edificios recortados contra el cielo; cada capa: (r, g, b, altura máx., % de ventanas encendidas)"""
    for li, (r, g, b, hmax, lit) in enumerate(layers):
        rnd = random.Random(seed + li * 31); x = x0
        while x < x1:
            w = rnd.uniform(70, 170); h = rnd.uniform(hmax * 0.35, hmax)
            ctx.rectangle(x, base - h, w, h); ctx.set_source_rgb(r, g, b); ctx.fill()
            if rnd.random() < 0.3:
                ctx.rectangle(x + w * 0.4, base - h - 30, 6, 30); ctx.fill()
            _windows(ctx, x, base - h, w, h, int(x * 7 + li), t, lit=lit)
            x += w + rnd.uniform(-10, 14)

def rain(ctx, t, n=220, alpha=0.35, slant=0.25, speed=1500, seed=11, col=(0.75, 0.82, 0.95)):
    rnd = random.Random(seed); ctx.set_line_width(2)
    for i in range(n):
        x0 = rnd.uniform(-200, 2100); y0 = (rnd.uniform(0, 1200) + t * speed * rnd.uniform(0.8, 1.2)) % 1250 - 100
        L = rnd.uniform(26, 50)
        ctx.move_to(x0 + y0 * slant, y0); ctx.line_to(x0 + (y0 + L) * slant, y0 + L)
        ctx.set_source_rgba(col[0], col[1], col[2], alpha * rnd.uniform(0.5, 1)); ctx.stroke()

def lightning(ctx, t, period=4.3, x=1300, seed=2, flash=True):
    """rayo con destello cada `period` segundos"""
    k = int(t / period); ph = t - k * period
    if ph > 0.35: return
    a = 1 - ph / 0.35
    if flash:
        ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(0.75, 0.82, 1.0, 0.28 * a); ctx.fill()
    rnd = random.Random(seed + k); px, py = x + rnd.uniform(-300, 300), -10
    ctx.move_to(px, py)
    while py < 600:
        px += rnd.uniform(-60, 60); py += rnd.uniform(40, 90); ctx.line_to(px, py)
    ctx.set_line_width(10); ctx.set_source_rgba(0.6, 0.7, 1.0, 0.25 * a); ctx.stroke_preserve()
    ctx.set_line_width(3.5); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.stroke()

def god_rays(ctx, x, y, t, n=7, col=(1.0, 0.85, 0.55), a=0.10, spread=1.2, length=1400):
    for i in range(n):
        ang = math.pi / 2 + (i - (n - 1) / 2) * spread / n + 0.03 * math.sin(t * 0.6 + i)
        ctx.move_to(x, y)
        ctx.line_to(x + math.cos(ang - 0.04) * length, y + math.sin(ang - 0.04) * length)
        ctx.line_to(x + math.cos(ang + 0.04) * length, y + math.sin(ang + 0.04) * length); ctx.close_path()
        ctx.set_source_rgba(col[0], col[1], col[2], a * (0.6 + 0.4 * math.sin(t + i))); ctx.fill()

def blueprint(ctx, t, grid=60, col=CYAN):
    """plano técnico oscuro con cuadrícula fina y brillo central"""
    vgrad(ctx, BP_T, BP_B)
    glow(ctx, 960, 520, 900, (0.10, 0.35, 0.55), 0.35)
    ctx.set_line_width(1)
    for x in range(0, 1921, grid):
        ctx.move_to(x, 0); ctx.line_to(x, 1080); ctx.set_source_rgba(col[0], col[1], col[2], 0.07 if x % (grid * 4) else 0.14); ctx.stroke()
    for y in range(0, 1081, grid):
        ctx.move_to(0, y); ctx.line_to(1920, y); ctx.set_source_rgba(col[0], col[1], col[2], 0.07 if y % (grid * 4) else 0.14); ctx.stroke()

def neon_line(ctx, pts, col=CYAN, lw=4, p=1.0, closed=False, glow_w=14):
    """línea que brilla, dibujada hasta la fracción p de su longitud"""
    if p <= 0 or len(pts) < 2: return
    segs = list(zip(pts, pts[1:] + ([pts[0]] if closed else [])))
    L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs); goal = L * clamp(p); acc = 0
    ctx.move_to(*pts[0])
    for a, b in segs:
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if acc + d >= goal:
            f = (goal - acc) / max(d, 1e-6); ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); break
        ctx.line_to(*b); acc += d
    path = ctx.copy_path()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(glow_w); ctx.set_source_rgba(col[0], col[1], col[2], 0.18); ctx.stroke()
    ctx.append_path(path); ctx.set_line_width(lw); ctx.set_source_rgba(col[0], col[1], col[2], 0.95); ctx.stroke()

def neon_rect(ctx, x, y, w, h, col=CYAN, lw=4, p=1.0, fill=None):
    if fill: ctx.rectangle(x, y, w, h); ctx.set_source_rgba(fill[0], fill[1], fill[2], fill[3] if len(fill) > 3 else 1); ctx.fill()
    neon_line(ctx, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, lw, p, closed=True)

def neon_arrow(ctx, x1, y1, x2, y2, col=GOLD, lw=6, p=1.0, head=26):
    if p <= 0: return
    x2p, y2p = x1 + (x2 - x1) * clamp(p), y1 + (y2 - y1) * clamp(p)
    neon_line(ctx, [(x1, y1), (x2p, y2p)], col, lw)
    a = math.atan2(y2p - y1, x2p - x1)
    pts = [(x2p, y2p), (x2p - head * math.cos(a - 0.45), y2p - head * math.sin(a - 0.45)),
           (x2p - head * math.cos(a + 0.45), y2p - head * math.sin(a + 0.45))]
    ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); rgb(ctx, col); ctx.fill()

def label(ctx, s, x, y, size=38, col=WHITE, align="c", font=RUBIK, shadow=True):
    if shadow: draw_text(ctx, s, x + 3, y + 3, size, (0, 0, 0), font, align)
    draw_text(ctx, s, x, y, size, col, font, align)

def big_number(ctx, s, x, y, t, t0, size=150, col=GOLD, sub=None, sub_size=40):
    """cifra grande que entra con escala y brillo (los datos clave)"""
    p = prog(t, t0, t0 + 0.45)
    if p <= 0: return
    s_ = 0.6 + 0.4 * back(p)
    ctx.save(); ctx.translate(x, y); ctx.scale(s_, s_)
    glow(ctx, 0, 0, size * 1.6, col, 0.22 * p)
    draw_text(ctx, s, 4, 5, size, (0, 0, 0), LILITA); draw_text(ctx, s, 0, 0, size, col, LILITA)
    if sub: label(ctx, sub, 0, size * 0.75, sub_size)
    ctx.restore()

def letterbox(ctx, h=70, a=1.0):
    ctx.set_source_rgba(0, 0, 0, a); ctx.rectangle(0, 0, 1920, h); ctx.fill(); ctx.rectangle(0, 1080 - h, 1920, h); ctx.fill()

# --- ilustraciones IA a pantalla completa (antes en steven-callahan/escenas.py) ---
_IA = {}
def ia_surface(path):
    if path not in _IA:
        im = _PILImage.open(path).convert("RGB")
        w, h = 2112, 1188; r = max(w / im.width, h / im.height)
        im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), _PILImage.LANCZOS)
        l, tp = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((l, tp, l + w, tp + h)).convert("RGBA")
        b = bytearray(im.tobytes("raw", "BGRA"))
        _IA[path] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, w, h, w * 4), b)
    return _IA[path][0]

def ia_bg(ctx, path, t, T, z0=1.0, z1=1.07, pan=(0.0, 0.0), dark=0.0, mark=True):
    """ilustración IA a pantalla completa con acercamiento lento (Ken Burns); la marca queda dentro del zoom de make_wrap"""
    surf = ia_surface(path); p = ease_io(prog(t, 0, T))
    z = lerp(z0, z1, p) * 1920 / 2112
    ctx.save(); ctx.translate(960 + pan[0] * p, 540 + pan[1] * p); ctx.scale(z, z); ctx.translate(-1056, -594)
    ctx.set_source_surface(surf, 0, 0); ctx.paint(); ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgba(0, 0, 0, 0, 0.25 + dark); g.add_color_stop_rgba(0.35, 0, 0, 0, dark)
    g.add_color_stop_rgba(0.75, 0, 0, 0, dark); g.add_color_stop_rgba(1, 0, 0, 0, 0.30 + dark); ctx.set_source(g); ctx.rectangle(0, 0, 1920, 1080); ctx.fill()
    if mark: draw_text(ctx, "ilustración generada con IA", 1820, 1030, 20, (1, 1, 1), RUBIK, align="r")


# Pantalla final (desde 2026-12-29, plan de rescate): los últimos ~20 s de cada largo dejan dos huecos 16:9
# y un círculo para los elementos de la pantalla final de YouTube Studio (video + "mejor para el espectador"
# + suscribirse). El usuario la copia en Studio con "Importar desde video". Lo que se lee queda por encima
# de y≈880 (abajo van los subtítulos).
END_SLOTS = ((150, 360, 720, 405), (1050, 360, 720, 405))   # x, y, w, h de cada hueco (16:9)
END_SUB = (960, 145, 90)                                    # centro y radio del botón de suscribirse

def pantalla_final(ctx, t, T, titulo="SIGUIENTE CASO", izq="caso anterior", der="elegido para ti", col=GOLD):
    """Fondo azul tinta con foco, dos marcos que respiran y el círculo de suscripción. Los videos reales los pone Studio."""
    vgrad(ctx, (0.06, 0.09, 0.18), (0.02, 0.03, 0.07))
    glow(ctx, 960, 520, 820, (0.25, 0.35, 0.65), 0.35)
    label(ctx, titulo, 960, 315, 60, col, font="Anton")
    for i, ((x, y, w, h), sub) in enumerate(zip(END_SLOTS, (izq, der))):
        p = clamp((t - 0.3 - i * 0.25) / 0.5); br = 0.5 + 0.5 * math.sin(t * 2.4 + i)
        ctx.save(); ctx.set_source_rgba(0, 0, 0, 0.45 * p); rrect(ctx, x, y, w, h, 18); ctx.fill(); ctx.restore()
        neon_rect(ctx, x, y, w, h, col=col if i == 0 else CYAN, lw=5, p=p, fill=None)
        ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.10 + 0.08 * br); rrect(ctx, x + 10, y + 10, w - 20, h - 20, 12); ctx.fill(); ctx.restore()
        label(ctx, sub.upper(), x + w / 2, y + h + 55, 38, WHITE)
    cx, cy, r = END_SUB
    ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.12 + 0.10 * math.sin(t * 3)); ctx.arc(cx, cy, r + 14, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    ctx.save(); ctx.set_line_width(5); ctx.set_source_rgba(*WARN, 0.95); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke(); ctx.restore()
