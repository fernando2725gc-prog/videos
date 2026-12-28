# Graficos para videos explicativos ("como funcionan las cosas"), estilo plano con grano.
# Personaje explicador, etiquetas con linea guia, flujos de particulas, cortes transversales,
# vistas explosionadas, comparacion de escala, termometro, manometro y tarjetas de pasos.
import math, random, cairo
from comun import *

OUT = (0.08, 0.08, 0.11)          # contorno
WHITE = (0.99, 0.99, 0.98)
HEAT, COLD = (0.95, 0.33, 0.20), (0.25, 0.62, 0.95)

# ------------------------------------------------------------ fondos
def bg_warm(ctx, color=(0.98, 0.80, 0.45), floor=None, t=0.0):
    """fondo plano calido de explicador, con suelo opcional"""
    rgb(ctx, color); ctx.paint()
    g = cairo.RadialGradient(W / 2, H * 0.4, 100, W / 2, H * 0.4, W * 0.8)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.18); g.add_color_stop_rgba(1, 0, 0, 0, 0.10); ctx.set_source(g); ctx.paint()
    if floor:
        ctx.rectangle(0, floor, W, H - floor); rgb(ctx, tuple(c * 0.86 for c in color)); ctx.fill()
        ctx.move_to(0, floor); ctx.line_to(W, floor); ctx.set_line_width(6); rgb(ctx, OUT, 0.85); ctx.stroke()

def bg_dark(ctx, t=0.0):
    """fondo oscuro de documental para objetos y escalas"""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.10, 0.11, 0.14); g.add_color_stop_rgb(1, 0.03, 0.03, 0.05)
    ctx.set_source(g); ctx.paint()
    r = cairo.RadialGradient(W / 2, H * 0.55, 50, W / 2, H * 0.55, 800); r.add_color_stop_rgba(0, 1, 0.95, 0.85, 0.10); r.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(r); ctx.paint()

# ------------------------------------------------------------ personaje explicador
class ExplicadorPlano:
    """personaje blanco de contorno negro (cabeza grande, extremidades de linea)"""
    def __init__(self, acc=None):
        self.acc = acc   # color de accesorio (bufanda/corbata) o None

    def draw(self, ctx, x, y, s, t, mood="neutral", look=(0, 0), arm_l=-20, arm_r=20, walk=0.0, sweat=False, flip=False, prop=None):
        ctx.save(); ctx.translate(x, y + math.sin(t * 2.4) * 4 * s); ctx.scale(s * (-1 if flip else 1), s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        sw = math.sin(walk * 7) * 0.5 if walk else 0
        # piernas
        for lx, a in ((-22, sw), (22, -sw)):
            ctx.move_to(lx, 120); ctx.line_to(lx + 70 * math.sin(a), 120 + 90 * math.cos(a)); ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke()
        # brazos (angulo desde la vertical hacia abajo; positivo = hacia afuera)
        hands = []
        for side, ang in ((-1, arm_l), (1, arm_r)):
            a = math.radians(ang) * side
            ex, ey = side * 40 + 95 * math.sin(a), 30 + 95 * math.cos(a)
            ctx.move_to(side * 40, 30); ctx.line_to(ex, ey); ctx.set_line_width(13); rgb(ctx, OUT); ctx.stroke()
            ctx.arc(ex, ey, 13, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
            hands.append((ex, ey))
        # cuerpo
        ctx.move_to(-46, 0); ctx.curve_to(-58, 60, -50, 120, -30, 130); ctx.line_to(30, 130); ctx.curve_to(50, 120, 58, 60, 46, 0); ctx.close_path()
        rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        if self.acc:
            ctx.move_to(-22, 2); ctx.line_to(0, 22); ctx.line_to(22, 2); ctx.close_path(); rgb(ctx, self.acc); ctx.fill()
            ctx.move_to(0, 18); ctx.line_to(-10, 70); ctx.line_to(0, 84); ctx.line_to(10, 70); ctx.close_path(); ctx.fill()
        # cabeza
        ctx.arc(0, -70, 78, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        blink = 0.12 if (t % 3.3) < 0.12 else 1.0
        er = 9 if mood not in ("surprised", "scared") else 12
        for ex in (-26, 26):
            ctx.save(); ctx.translate(ex + look[0] * 8, -78 + look[1] * 6); ctx.scale(1, blink * (1.25 if mood in ("surprised", "scared") else 1))
            ctx.arc(0, 0, er, 0, 6.283); rgb(ctx, OUT); ctx.fill(); ctx.restore()
        ctx.set_line_width(6); rgb(ctx, OUT)
        if mood == "angry":
            ctx.move_to(-44, -112); ctx.line_to(-14, -100); ctx.move_to(44, -112); ctx.line_to(14, -100); ctx.stroke()
        elif mood in ("surprised", "scared", "think"):
            ctx.move_to(-42, -110); ctx.line_to(-14, -114); ctx.move_to(42, -110); ctx.line_to(14, -114); ctx.stroke()
        if mood in ("surprised", "scared"):
            ctx.save(); ctx.translate(0, -36); ctx.scale(1, 1.3); ctx.arc(0, 0, 11, 0, 6.283); ctx.restore(); rgb(ctx, OUT); ctx.fill()
        elif mood == "happy":
            ctx.arc(0, -50, 24, 0.2, math.pi - 0.2); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
        elif mood == "think":
            ctx.move_to(-12, -40); ctx.line_to(14, -44); ctx.stroke()
        elif mood == "angry":
            ctx.arc(0, -28, 16, math.pi + 0.5, 2 * math.pi - 0.5); ctx.stroke()
        else:
            ctx.arc(0, -52, 18, 0.35, math.pi - 0.35); ctx.stroke()
        if sweat:
            ctx.move_to(70, -120); ctx.curve_to(84, -96, 86, -86, 72, -80); ctx.curve_to(58, -86, 60, -96, 70, -120); rgb(ctx, COLD); ctx.fill()
        ctx.restore()
        return [(x + (hx * s * (-1 if flip else 1)), y + hy * s) for hx, hy in hands]

# ------------------------------------------------------------ anotaciones
def callout(ctx, tx, ty, lx, ly, label, t, t0, size=40, color=ORANGE):
    """punto sobre la pieza + linea guia que se dibuja + etiqueta de papel"""
    p = prog(t, t0, t0 + 0.5)
    if p <= 0: return
    r = 12 + 4 * math.sin(t * 5)
    ctx.arc(tx, ty, r * 1.8, 0, 6.283); rgb(ctx, color, 0.25); ctx.fill()
    ctx.arc(tx, ty, 11, 0, 6.283); rgb(ctx, color); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    mx, my = lerp(tx, lx, ease(p)), lerp(ty, ly, ease(p))
    ctx.move_to(tx, ty); ctx.line_to(mx, my); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    tag(ctx, label, lx, ly, t, t0 + 0.35, size=size, rot=0.0)

def flow(ctx, pts, t, color=HEAT, n=14, speed=0.25, r=9, width=10, alpha=1.0, closed=False, tube=True):
    """tuberia con particulas que la recorren (calor, gas, electricidad)"""
    segs = list(zip(pts, pts[1:] + ([pts[0]] if closed else [])))
    lens = [math.dist(a, b) for a, b in segs]; L = sum(lens)
    if tube:
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        if closed: ctx.close_path()
        ctx.set_line_width(width + 10); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgb(ctx, OUT, alpha); ctx.stroke_preserve()
        ctx.set_line_width(width); rgb(ctx, (0.88, 0.88, 0.90), alpha); ctx.stroke()
    def at(d):
        d %= L
        for (a, b), l in zip(segs, lens):
            if d <= l:
                f = d / l if l else 0; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
            d -= l
        return pts[-1]
    for k in range(n):
        x, y = at((k / n + t * speed) * L)
        c = color((k / n + t * speed) % 1) if callable(color) else color
        ctx.new_sub_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, c, alpha); ctx.fill()

def heat_waves(ctx, x, y, t, n=3, h=120, color=HEAT, alpha=1.0):
    for k in range(n):
        ph = (t * 0.8 + k / n) % 1
        yy = y - ph * h; a = alpha * (1 - ph)
        ctx.move_to(x - 40 + k * 40, yy)
        for i in range(1, 9): ctx.line_to(x - 40 + k * 40 + 10 * math.sin(i + t * 6), yy - i * 6)
        ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, color, a); ctx.stroke()

def cold_flakes(ctx, x, y, t, n=6, spread=120, alpha=1.0):
    rnd = random.Random(3)
    for k in range(n):
        ph = (t * 0.3 + rnd.random()) % 1
        fx, fy = x + rnd.uniform(-spread, spread), y + ph * 90
        for a in range(3):
            ang = a * math.pi / 3
            ctx.move_to(fx - 10 * math.cos(ang), fy - 10 * math.sin(ang)); ctx.line_to(fx + 10 * math.cos(ang), fy + 10 * math.sin(ang))
        ctx.set_line_width(4); rgb(ctx, COLD, alpha * (1 - ph)); ctx.stroke()

def reveal(ctx, x, y, w, h, p, draw_inner):
    """corte transversal: abre una ventana rectangular que muestra el interior"""
    if p <= 0: return
    ww = w * ease(p)
    ctx.save(); rrect(ctx, x - ww / 2, y - h / 2, ww, h, 16); ctx.clip(); draw_inner(ctx); ctx.restore()
    rrect(ctx, x - ww / 2, y - h / 2, ww, h, 16); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()

def exploded(ctx, parts, p):
    """vista explosionada: parts = [(dibujar(ctx), dx, dy)], separa cada pieza segun p"""
    for draw, dx, dy in parts:
        ctx.save(); ctx.translate(dx * ease_io(p), dy * ease_io(p)); draw(ctx); ctx.restore()

def human_silhouette(ctx, x, base, h, color=(0.35, 0.36, 0.42)):
    s = h / 180.0
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    ctx.arc(0, -165, 15, 0, 6.283); rgb(ctx, color); ctx.fill()
    rrect(ctx, -22, -148, 44, 80, 16); ctx.fill()
    rrect(ctx, -20, -72, 17, 72, 8); ctx.fill(); rrect(ctx, 3, -72, 17, 72, 8); ctx.fill()
    ctx.restore()

def measure(ctx, x1, y1, x2, y2, label, t, t0, color=PAPER):
    """regla de medida con topes y etiqueta (ej. '~10 m')"""
    p = ease(prog(t, t0, t0 + 0.6))
    if p <= 0: return
    mx, my = lerp(x1, x2, p), lerp(y1, y2, p)
    ang = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
    for (px, py) in ((x1, y1), (mx, my)):
        ctx.move_to(px + 14 * math.cos(ang), py + 14 * math.sin(ang)); ctx.line_to(px - 14 * math.cos(ang), py - 14 * math.sin(ang))
    ctx.move_to(x1, y1); ctx.line_to(mx, my); ctx.set_line_width(4); rgb(ctx, color); ctx.stroke()
    if p > 0.9: tag(ctx, label, (x1 + x2) / 2, (y1 + y2) / 2 - 40, t, t0 + 0.5, size=36)

def thermometer(ctx, x, y, value, vmin=-20, vmax=40, h=360, label=None):
    """termometro con mercurio animable (value en grados)"""
    f = clamp((value - vmin) / (vmax - vmin))
    rrect(ctx, x - 30, y - h / 2, 60, h, 30); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    col = lerp_c(COLD, HEAT, f)
    ctx.arc(x, y + h / 2, 44, 0, 6.283); rgb(ctx, col); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    top = y + h / 2 - (h - 30) * f
    rrect(ctx, x - 14, top, 28, y + h / 2 - top, 14); rgb(ctx, col); ctx.fill()
    for k in range(7):
        yy = y + h / 2 - 30 - k * (h - 60) / 6; ctx.move_to(x + 30, yy); ctx.line_to(x + 48, yy)
    ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, f"{int(round(value))} °C", x + 70, y - h / 2 + 30, 42, OUT, LILITA, align="l")
    if label: tag(ctx, label, x, y + h / 2 + 90, 9, 0, size=32)

def gauge(ctx, x, y, r, v, label="", color=ORANGE):
    """manometro semicircular; v entre 0 y 1"""
    ctx.arc(x, y, r, math.pi, 2 * math.pi); ctx.close_path(); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(x, y, r - 24, math.pi, math.pi + math.pi * clamp(v)); ctx.set_line_width(18); rgb(ctx, color); ctx.stroke()
    a = math.pi + math.pi * clamp(v)
    ctx.move_to(x, y); ctx.line_to(x + (r - 30) * math.cos(a), y + (r - 30) * math.sin(a)); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(x, y, 14, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    if label: draw_text(ctx, label, x, y + 46, 34, OUT, LILITA)

def step_cards(ctx, steps, x0, y, t, t0, gap=330, active=None, w=290, h=170):
    """tarjetas numeradas 01-02-03 que aparecen en orden; active resalta una"""
    for i, lab in enumerate(steps):
        s = back(prog(t, t0 + i * 0.25, t0 + i * 0.25 + 0.4))
        if s <= 0: continue
        cx = x0 + i * gap
        ctx.save(); ctx.translate(cx, y); ctx.scale(s, s)
        on = active is None or active == i
        rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 18); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
        rrect(ctx, -w / 2, -h / 2, w, h, 18); rgb(ctx, WHITE if on else (0.86, 0.86, 0.88)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        ctx.arc(-w / 2 + 44, -h / 2 + 44, 30, 0, 6.283); rgb(ctx, ORANGE if on else GRAY); ctx.fill()
        draw_text(ctx, f"{i + 1:02d}", -w / 2 + 44, -h / 2 + 46, 30, WHITE, ARCHIVO)
        draw_text(ctx, lab, 18, 24, 40, OUT, LILITA)
        ctx.restore()
        if i < len(steps) - 1 and s >= 1:
            ctx.move_to(cx + w / 2 + 6, y); ctx.line_to(cx + gap - w / 2 - 12, y); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def outline_box(ctx, x, y, w, h, fill, r=16, lw=7):
    rrect(ctx, x, y, w, h, r); rgb(ctx, fill); ctx.fill_preserve(); ctx.set_line_width(lw); rgb(ctx, OUT); ctx.stroke()


# Desde el 2026-12-28 el guía es el personaje 3D de kit/estilo3d.py (pedido del usuario: "los personajes son poco agradables").
# El antiguo sigue disponible como ExplicadorPlano.
from estilo3d import Guia as Explicador
