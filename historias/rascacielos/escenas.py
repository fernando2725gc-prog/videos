# Cómo funciona un rascacielos (formato explicativo, acabado cinemático: kit/cine.py)
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *
from cine import _windows

IA = lambda n: os.path.join(_HERE, "ia", n + ".jpg")
GLASS_L = (0.30, 0.40, 0.55); GLASS_D = (0.10, 0.14, 0.24); STEEL = (0.62, 0.68, 0.76)
BRICK = (0.55, 0.28, 0.20); BRICK_D = (0.36, 0.17, 0.12); CONC = (0.55, 0.56, 0.58); SOIL = (0.36, 0.26, 0.18)
CLAY = (0.48, 0.40, 0.30); ROCK = (0.30, 0.30, 0.34)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

# ------------------------------------------------------------------ torres
def tower(ctx, x, base, w, h, t, bend=0.0, seed=1, lit=0.45, body=(GLASS_L, GLASS_D), crown=None, strip=6, wc=(1.0, 0.82, 0.50)):
    """torre de cristal que se curva: el desplazamiento crece con el cuadrado de la altura (como una regla que se dobla)"""
    rnd = random.Random(seed)
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, *body[0]); g.add_color_stop_rgb(1, *body[1])
    n = int(h / strip) + 1
    for i in range(n):
        y = base - i * strip; f = (i * strip / h) ** 2; dx = bend * f
        ctx.rectangle(x - w / 2 + dx, y - strip, w, strip + 0.6); ctx.set_source(g)
        ctx.save(); ctx.translate(dx, 0); ctx.set_source(g); ctx.restore()
        ctx.fill()
    # ventanas por filas
    rows = int(h / 22)
    for r in range(1, rows):
        y = base - r * 22; f = ((r * 22) / h) ** 2; dx = bend * f
        for c in range(int(w / 18)):
            if rnd.random() < lit:
                fl = 0.7 + 0.3 * math.sin(t * 0.5 + r * 1.3 + c)
                ctx.rectangle(x - w / 2 + dx + 6 + c * 18, y + 4, 9, 9); ctx.set_source_rgba(wc[0], wc[1], wc[2], 0.8 * fl); ctx.fill()
    top = bend
    if crown == "spire":
        ctx.move_to(x + top - 6, base - h); ctx.line_to(x + top * 1.15, base - h - 90); ctx.line_to(x + top + 6, base - h); ctx.close_path()
        rgb(ctx, STEEL); ctx.fill()
        glow(ctx, x + top * 1.15, base - h - 90, 22, WARN, 0.8 * (0.5 + 0.5 * math.sin(t * 3)))
    elif crown == "slant":
        ctx.move_to(x - w / 2 + top, base - h); ctx.line_to(x + w / 2 + top, base - h - w * 0.9); ctx.line_to(x + w / 2 + top, base - h); ctx.close_path()
        rgb(ctx, STEEL); ctx.fill()
    return x + top, base - h

def burj(ctx, x, base, H, t, bend=0.0, col=(0.62, 0.70, 0.82), lit=0.35):
    tiers = [(1.00, 0.24), (0.80, 0.20), (0.62, 0.18), (0.46, 0.14), (0.32, 0.10), (0.20, 0.07)]
    y = base; W0 = H * 0.22
    for i, (wf, hf) in enumerate(tiers):
        hh = H * hf * 0.95; w = W0 * wf
        f = ((base - y) / H) ** 2; dx = bend * f
        g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, col[0] * 0.45, col[1] * 0.45, col[2] * 0.5)
        ctx.rectangle(x - w / 2 + dx, y - hh, w, hh); ctx.set_source(g); ctx.fill()
        _windows(ctx, x - w / 2 + dx, y - hh, w, hh, 40 + i, t, lit=lit, cell=(10, 14))
        y -= hh
    dx = bend
    ctx.move_to(x - 5 + dx, y); ctx.line_to(x + dx * 1.1, y - H * 0.10); ctx.line_to(x + 5 + dx, y); ctx.close_path(); rgb(ctx, STEEL); ctx.fill()
    glow(ctx, x + dx * 1.1, y - H * 0.10, 16, WARN, 0.7 * (0.5 + 0.5 * math.sin(t * 3)))

def taipei(ctx, x, base, H, t, bend=0.0, cut=False, sphere_dx=0.0, col=(0.38, 0.58, 0.55)):
    bw = H * 0.16; y = base
    ctx.rectangle(x - bw * 0.6, y - H * 0.18, bw * 1.2, H * 0.18); rgb(ctx, (col[0] * 0.7, col[1] * 0.7, col[2] * 0.7)); ctx.fill()
    y -= H * 0.18; segh = H * 0.075
    for i in range(8):
        dx = bend * ((base - y) / H) ** 2
        ctx.move_to(x - bw * 0.42 + dx, y); ctx.line_to(x - bw * 0.55 + dx, y - segh); ctx.line_to(x + bw * 0.55 + dx, y - segh); ctx.line_to(x + bw * 0.42 + dx, y); ctx.close_path()
        g = cairo.LinearGradient(x - bw / 2, 0, x + bw / 2, 0); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, col[0] * 0.4, col[1] * 0.4, col[2] * 0.45)
        ctx.set_source(g); ctx.fill()
        _windows(ctx, x - bw * 0.45 + dx, y - segh, bw * 0.9, segh, 70 + i, t, lit=0.35, cell=(9, 12))
        y -= segh
    dx = bend
    ctx.rectangle(x - bw * 0.25 + dx, y - H * 0.05, bw * 0.5, H * 0.05); rgb(ctx, col); ctx.fill(); y -= H * 0.05
    ctx.move_to(x - 4 + dx, y); ctx.line_to(x + dx * 1.05, y - H * 0.13); ctx.line_to(x + 4 + dx, y); ctx.close_path(); rgb(ctx, STEEL); ctx.fill()
    if cut:  # corte con la esfera dorada entre los pisos 87 y 92
        sy = base - H * 0.18 - segh * 7.2; dxs = bend * ((base - sy) / H) ** 2
        ctx.rectangle(x - bw * 0.40 + dxs, sy - segh * 0.9, bw * 0.8, segh * 1.3); rgb(ctx, (0.04, 0.06, 0.10)); ctx.fill()
        cx, cy = x + dxs + sphere_dx, sy - segh * 0.1
        for k in (-1, 1):
            ctx.move_to(x + dxs + k * bw * 0.25, sy - segh * 0.9); ctx.line_to(cx + k * 10, cy); ctx.set_line_width(2); rgb(ctx, STEEL); ctx.stroke()
        glow(ctx, cx, cy, segh * 1.2, GOLD, 0.5)
        g = cairo.RadialGradient(cx - 6, cy - 6, 2, cx, cy, segh * 0.42); g.add_color_stop_rgb(0, 1, 0.95, 0.7); g.add_color_stop_rgb(1, 0.75, 0.50, 0.10)
        ctx.arc(cx, cy, segh * 0.42, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        return cx, cy

def latino(ctx, x, base, H, t, bend=0.0, col=(0.55, 0.66, 0.78)):
    """silueta inspirada en la Torre Latinoamericana: cuerpo con retranqueos y antena"""
    parts = [(0.17, 0.62), (0.14, 0.12), (0.11, 0.08), (0.07, 0.05)]
    y = base
    for i, (wf, hf) in enumerate(parts):
        w, hh = H * wf, H * hf; dx = bend * ((base - y) / H) ** 2
        g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, col[0] * 0.4, col[1] * 0.42, col[2] * 0.5)
        ctx.rectangle(x - w / 2 + dx, y - hh, w, hh); ctx.set_source(g); ctx.fill()
        _windows(ctx, x - w / 2 + dx, y - hh, w, hh, 90 + i, t, lit=0.4, cell=(9, 12)); y -= hh
    dx = bend
    ctx.move_to(x + dx, y); ctx.line_to(x + dx * 1.05, y - H * 0.13); ctx.set_line_width(4); rgb(ctx, STEEL); ctx.stroke()
    glow(ctx, x + dx * 1.05, y - H * 0.13, 14, WARN, 0.8 * (0.5 + 0.5 * math.sin(t * 3)))

def citicorp(ctx, x, base, H, t, stilt=0.13, col=(0.70, 0.74, 0.80), church=True, braces=0.0, tmd=None, lit=0.40):
    """torre sobre cuatro columnas en el centro de cada lado, techo inclinado y la iglesia bajo la esquina"""
    w = H * 0.30; sh = H * stilt; body = H - sh
    if church:
        cx = x - w * 0.30
        ctx.rectangle(cx - w * 0.16, base - sh * 0.48, w * 0.32, sh * 0.48); rgb(ctx, (0.40, 0.34, 0.30)); ctx.fill()
        ctx.move_to(cx - w * 0.19, base - sh * 0.48); ctx.line_to(cx, base - sh * 0.78); ctx.line_to(cx + w * 0.19, base - sh * 0.48); ctx.close_path(); rgb(ctx, (0.28, 0.24, 0.22)); ctx.fill()
        glow(ctx, cx, base - sh * 0.25, 40, AMBER, 0.5)
    ctx.rectangle(x - w * 0.07, base - sh, w * 0.14, sh); rgb(ctx, (0.50, 0.53, 0.58)); ctx.fill()  # columna central del lado
    ctx.rectangle(x - w / 2 - w * 0.0, base - sh, w * 0.05, sh); rgb(ctx, (0.0, 0.0, 0.0), 0.0); ctx.fill()
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, col[0] * 0.45, col[1] * 0.47, col[2] * 0.55)
    top = base - sh - body
    ctx.move_to(x - w / 2, base - sh); ctx.line_to(x - w / 2, top + w * 0.5); ctx.line_to(x + w / 2, top); ctx.line_to(x + w / 2, base - sh); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    for yy in range(int(top + w * 0.5) + 8, int(base - sh) - 4, 12):  # franjas horizontales de ventanas
        ctx.rectangle(x - w / 2 + 4, yy, w - 8, 4); ctx.set_source_rgba(0.85, 0.90, 1.0, 0.18); ctx.fill()
    _windows(ctx, x - w / 2, top + w * 0.5, w, body - w * 0.5, 123, t, lit=lit * 0.5, cell=(12, 12))
    if braces > 0:  # diagonales en V invertida (chevrones) de cada cara
        n = 6; hh = (body - w * 0.5) / n
        for i in range(n):
            y1 = base - sh - i * hh
            neon_line(ctx, [(x - w / 2 + 6, y1), (x, y1 - hh), (x + w / 2 - 6, y1)], GOLD, 3, clamp(braces * n - i), glow_w=10)
    if tmd is not None:  # amortiguador en la azotea
        bx = x + w * 0.12 + tmd; by = top + w * 0.34
        ctx.rectangle(bx - w * 0.10, by - w * 0.05, w * 0.20, w * 0.10); rgb(ctx, CONC); ctx.fill()
        glow(ctx, bx, by, w * 0.22, CYAN, 0.35)
    return w, sh

def bolt(ctx, x, y, r=9):
    ctx.arc(x, y, r, 0, 2 * math.pi); rgb(ctx, (0.75, 0.78, 0.82)); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, (0.3, 0.3, 0.35)); ctx.stroke()
    for k in range(6):
        a = k * math.pi / 3; ctx.line_to(x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a))
    ctx.close_path(); rgb(ctx, (0.55, 0.58, 0.62)); ctx.fill()

def sparks(ctx, x, y, t, n=18, seed=4):
    rnd = random.Random(seed + int(t * 12))
    glow(ctx, x, y, 70, (0.7, 0.85, 1.0), 0.6 + 0.3 * math.sin(t * 40))
    for i in range(n):
        a = rnd.uniform(-math.pi, 0.2); L = rnd.uniform(15, 80)
        ctx.move_to(x, y); ctx.line_to(x + math.cos(a) * L, y + math.sin(a) * L + L * 0.3)
        ctx.set_line_width(2); ctx.set_source_rgba(1, 0.85, 0.45, rnd.uniform(0.5, 1)); ctx.stroke()

def ground(ctx, y=930, col=(0.04, 0.05, 0.09)):
    ctx.rectangle(0, y, 1920, 1080 - y); rgb(ctx, col); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + 40); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.12); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.rectangle(0, y, 1920, 40); ctx.fill()

def city_night(ctx, t, base=930, moon=(1560, 190), storm=False):
    night_sky(ctx, t, moon=None if storm else moon)
    if storm: clouds(ctx, t, 140, 0.9, (0.25, 0.28, 0.40))
    skyline(ctx, t, base, seed=5)
    ground(ctx, base)

def sway(t, a=1.0, f=0.55): return a * math.sin(t * 2 * math.pi * f)

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    ia_bg(ctx, IA("torre"), t, T, 1.12, 1.0, pan=(0, 40))
    lightning(ctx, t + 1.2, period=3.6, x=1250)
    rain(ctx, t, 160, 0.25)
    tag(ctx, "Nueva York, 1978", 330, 120, t, 0.4, size=46)
    tag(ctx, "59 pisos", 330, 210, t, 1.0, size=38)
    sticker(ctx, "¿SE CAE?", 1560, 860, t, T * 0.62, style="orange", size=92, rot=0.04)

def s02(ctx, t, T):
    city_night(ctx, t)
    b = sway(t, 26, 0.35)
    glow(ctx, 960, 560, 420, CYAN, 0.12)
    tower(ctx, 960, 930, 230, 720, t, bend=b, seed=3, crown="spire")
    neon_arrow(ctx, 960 - 260, 300, 960 - 160, 300, CYAN, 5, prog(t, 1.0, 1.6))
    neon_arrow(ctx, 960 + 260, 300, 960 + 160, 300, CYAN, 5, prog(t, 1.0, 1.6))
    if t > T * 0.25:
        label(ctx, "MITO: duro e inmóvil", 420, 470, 44, (0.85, 0.85, 0.90))
        if t > T * 0.42:
            ctx.move_to(220, 470); ctx.line_to(220 + 400 * ease(prog(t, T * 0.42, T * 0.5)), 470); ctx.set_line_width(7); rgb(ctx, WARN); ctx.stroke()
    sticker(ctx, "ESTÁ HECHO PARA MOVERSE", 1430, 470, t, T * 0.62, style="orange", size=58, rot=0.03)

def s03(ctx, t, T):
    ia_bg(ctx, IA("torre"), t, T, 1.25, 1.15, pan=(-60, 0), dark=0.45)
    # huracán que gira
    cx, cy = 1560, 300; ctx.save(); ctx.translate(cx, cy); ctx.rotate(-t * 0.8)
    for k in range(4):
        ctx.save(); ctx.rotate(k * math.pi / 2); pts = [(math.cos(a / 10) * (20 + a * 6), math.sin(a / 10) * (20 + a * 6)) for a in range(0, 32)]
        neon_line(ctx, pts, (0.85, 0.90, 1.0), 6, 1.0, glow_w=20); ctx.restore()
    ctx.restore(); glow(ctx, cx, cy, 60, WHITE, 0.4)
    label(ctx, "?", 380, 520, 220, GOLD)
    sticker(ctx, "EN SECRETO", 700, 820, t, T * 0.4, style="paper", size=70, rot=-0.04)
    tag(ctx, "de noche", 1080, 930, t, T * 0.55, size=40)

def _icon_card(ctx, x, y, title, t, t0, kind, active):
    p = prog(t, t0, t0 + 0.45)
    if p <= 0: return
    s = 0.7 + 0.3 * back(p); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = GOLD if active else CYAN
    glow(ctx, 0, 0, 260, col, 0.16 if active else 0.06)
    rrect(ctx, -230, -220, 460, 440, 30); ctx.set_source_rgba(0.04, 0.10, 0.18, 0.85); ctx.fill()
    neon_line(ctx, [(-230, -220), (230, -220), (230, 220), (-230, 220)], col, 3, 1.0, closed=True, glow_w=12)
    if kind == "peso":
        for i in range(3): neon_arrow(ctx, -80 + i * 80, -120, -80 + i * 80, 20 + 10 * math.sin(t * 3 + i), col, 6, 1)
        ctx.rectangle(-140, 50, 280, 26); rgb(ctx, col); ctx.fill()
    elif kind == "viento":
        for i in range(4):
            y0 = -110 + i * 55; ph = (t * 1.5 + i * 0.3) % 1
            neon_line(ctx, [(-170, y0), (-170 + 300 * ph, y0 + 10 * math.sin(i + t * 3))], col, 5, 1)
    else:
        pts = [(-180 + k * 20, 20 * math.sin(k * 1.9 + t * 9) * (1 if k % 2 else -1)) for k in range(19)]
        neon_line(ctx, [(a, b - 40) for a, b in pts], col, 5, 1)
        ctx.rectangle(-180, 50, 360, 20); rgb(ctx, col); ctx.fill()
    label(ctx, title, 0, 150, 52, col, font=LILITA)
    ctx.restore()

def s04(ctx, t, T):
    blueprint(ctx, t)
    label(ctx, "TRES ENEMIGOS", 960, 140, 76, WHITE, font=LILITA)
    k = min(2, int(prog(t, T * 0.45, T) * 3)) if t > T * 0.45 else -1
    for i, (n, kind) in enumerate((("PESO", "peso"), ("VIENTO", "viento"), ("SISMOS", "sismo"))):
        _icon_card(ctx, 420 + i * 540, 560, n, t, 0.8 + i * 0.6, kind, k == i)

def _cutaway(ctx, x, base, w, floors, fh, t, show=1.0, people=True):
    """corte de un edificio por pisos (plano técnico)"""
    n = int(floors * show + 0.999)
    for i in range(n):
        y = base - (i + 1) * fh; a = clamp(floors * show - i)
        ctx.rectangle(x - w / 2, y, w, fh); ctx.set_source_rgba(0.08, 0.20, 0.32, 0.8 * a); ctx.fill()
        neon_line(ctx, [(x - w / 2, y + fh), (x + w / 2, y + fh)], CYAN, 3, a, glow_w=8)
        if people and i % 2 == 0:
            human_silhouette(ctx, x - w / 2 + 40 + (i * 53) % (w - 80), y + fh, fh * 0.6, (0.5, 0.75, 0.9))
    neon_line(ctx, [(x - w / 2, base), (x - w / 2, base - n * fh)], CYAN, 3, 1, glow_w=8)
    neon_line(ctx, [(x + w / 2, base), (x + w / 2, base - n * fh)], CYAN, 3, 1, glow_w=8)

def s05(ctx, t, T):
    blueprint(ctx, t)
    show = ease(prog(t, 0.3, T * 0.55)); floors = 12
    _cutaway(ctx, 700, 960, 420, floors, 62, t, show)
    k = int(floors * show)
    for i in range(k):
        y = 960 - (i + 0.5) * 62; neon_arrow(ctx, 960, y - 14, 960, y + 14, GOLD, 4, 1, head=14)
    big_number(ctx, f"{k} pisos", 1400, 380, t, 0.6, 96, GOLD)
    neon_arrow(ctx, 1400, 500, 1400, 900, GOLD, 10, prog(t, T * 0.55, T * 0.8), head=40)
    label(ctx, "todo baja hasta el suelo", 1400, 960, 40)
    sticker(ctx, "PESO", 1680, 180, t, 1.2, style="orange", size=70)

def s06(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.14), (0.45, 0.28, 0.22)); glow(ctx, 1500, 720, 700, AMBER, 0.35)
    skyline(ctx, t, 960, seed=21, layers=((0.10, 0.08, 0.10, 200, 0.15),))
    x, base, w, h = 800, 960, 560, 700
    ctx.rectangle(x - w / 2, base - h, w, h); rgb(ctx, BRICK); ctx.fill()
    for yy in range(base - h, base, 18):
        off = 0 if (yy // 18) % 2 else 22
        for xx in range(int(x - w / 2) + off, int(x + w / 2), 44):
            ctx.rectangle(xx, yy, 42, 16); ctx.set_source_rgba(BRICK_D[0], BRICK_D[1], BRICK_D[2], 0.35); ctx.fill()
    for r in range(16):
        for c in range(6):
            ctx.rectangle(x - w / 2 + 50 + c * 80, base - h + 20 + r * 42, 38, 24); ctx.set_source_rgba(1, 0.78, 0.45, 0.45 if (r * 7 + c) % 3 else 0.1); ctx.fill()
    # corte del muro en la base
    p = ease(prog(t, T * 0.35, T * 0.55))
    if p > 0:
        ctx.rectangle(x - w / 2 - 10, base - 220, 130 * p, 220); rgb(ctx, BRICK_D); ctx.fill()
        measure(ctx, x - w / 2 - 10, base - 250, x - w / 2 + 120, base - 250, "1,8 m", t, T * 0.5)
        human_silhouette(ctx, x - w / 2 + 200, base, 110, (0.08, 0.06, 0.08))
    ground(ctx, 960, (0.06, 0.05, 0.07))
    tag(ctx, "Chicago, 1891", 1450, 200, t, 0.5, size=46)
    tag(ctx, "Monadnock: 16 pisos", 1450, 290, t, 1.0, size=38)
    sticker(ctx, "MUROS GRUESOS", 1450, 760, t, T * 0.6, style="orange", size=64)

def s07(ctx, t, T):
    vgrad(ctx, (0.06, 0.08, 0.14), (0.30, 0.25, 0.30)); glow(ctx, 960, 900, 800, AMBER, 0.25)
    x, base, w, h = 860, 960, 420, 600; floors = 10; fh = h / floors; cols = 5
    p = prog(t, 0.4, T * 0.7)
    for i in range(floors + 1):
        a = clamp(p * (floors + 1) - i)
        if a <= 0: continue
        y = base - i * fh
        neon_line(ctx, [(x - w / 2, y), (x + w / 2, y)], GOLD, 5, a, glow_w=12)
        if i < floors:
            for c in range(cols + 1):
                xx = x - w / 2 + c * w / cols
                neon_line(ctx, [(xx, y), (xx, y - fh)], GOLD, 5, a, glow_w=12)
    ground(ctx, 960)
    tag(ctx, "Chicago, 1885", 1480, 210, t, 0.5, size=46)
    tag(ctx, "Home Insurance Building", 1480, 300, t, 1.0, size=38)
    big_number(ctx, "10 pisos · 42 m", 1480, 560, t, T * 0.45, 70, GOLD)
    sticker(ctx, "ESQUELETO DE ACERO", 1480, 820, t, T * 0.65, style="orange", size=56)

def s08(ctx, t, T):
    blueprint(ctx, t)
    x, base, w, h = 760, 900, 480, 640; floors = 8; fh = h / floors; cols = 4
    for i in range(floors + 1):
        y = base - i * fh; neon_line(ctx, [(x - w / 2, y), (x + w / 2, y)], CYAN, 3, 1, glow_w=8)
        if i < floors:
            for c in range(cols + 1):
                xx = x - w / 2 + c * w / cols; neon_line(ctx, [(xx, y), (xx, y - fh)], CYAN, 3, 1, glow_w=8)
    # muro cortina que se desliza
    cp = ease(prog(t, 0.5, T * 0.3))
    ctx.rectangle(x + w / 2 - w * 0.5 * cp, base - h, w * 0.5 * cp, h); ctx.set_source_rgba(0.45, 0.65, 0.85, 0.35); ctx.fill()
    if cp > 0.5: label(ctx, "muro cortina", x + w / 2 + 160, base - h + 60, 34, CYAN)
    # camino de las cargas
    fp = prog(t, T * 0.35, T * 0.8)
    if fp > 0:
        path = [(x - w / 2 + w / cols, base - h + fh * 0.5), (x - w / 2 + w / cols, base - h), (x - w / 2 + w / cols, base + 60)]
        flow(ctx, [(x - w / 2 + w * 0.35, base - h + 10), (x - w / 2 + w / cols, base - h + 10), (x - w / 2 + w / cols, base + 80)], t, color=GOLD, n=12, speed=0.4, r=8, width=8)
    ctx.rectangle(x - w / 2 - 40, base, w + 80, 70); rgb(ctx, CONC); ctx.fill()
    steps = ["pisos", "vigas", "columnas", "cimientos"]
    for i, s in enumerate(steps):
        a = prog(t, T * 0.4 + i * 0.6, T * 0.4 + i * 0.6 + 0.3)
        if a > 0: label(ctx, ("→ " if i else "") + s, 1420, 330 + i * 120, 54, GOLD if i == min(3, int((t - T * 0.4) / 0.6)) else WHITE, font=LILITA)

def _soil(ctx, top=620, rock=None, t=0.0, wobble=0.0):
    layers = [(top, (0.30, 0.22, 0.15)), (top + 120, (0.36, 0.28, 0.20)), (top + 240, (0.42, 0.34, 0.26))]
    for i, (y, c) in enumerate(layers):
        ctx.move_to(0, y)
        for x in range(0, 1941, 40): ctx.line_to(x, y + 8 * math.sin(x * 0.01 + i) + wobble * math.sin(t * 9 + x * 0.008))
        ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path(); rgb(ctx, c); ctx.fill()
    if rock:
        ctx.rectangle(0, rock, 1920, 1080 - rock); rgb(ctx, ROCK); ctx.fill()
        label(ctx, "capa firme", 1700, rock + 50, 36, (0.85, 0.85, 0.9))

def s09(ctx, t, T):
    night_sky(ctx, t, stars=False, top=(0.05, 0.07, 0.13), bottom=(0.16, 0.20, 0.32))
    _soil(ctx, 600, 960)
    x, w = 760, 520
    ctx.rectangle(x - w / 2, 120, w, 480); rgb(ctx, (0.20, 0.26, 0.38)); ctx.fill()
    _windows(ctx, x - w / 2, 120, w, 480, 9, t, lit=0.4)
    ctx.rectangle(x - w / 2 - 30, 580, w + 60, 50); rgb(ctx, CONC); ctx.fill()
    p = ease(prog(t, 0.6, T * 0.5))
    for i in range(6):
        px = x - w / 2 + 20 + i * (w - 40) / 5
        ctx.rectangle(px - 14, 630, 28, 330 * p); rgb(ctx, (0.62, 0.63, 0.66)); ctx.fill()
    if t > T * 0.55:
        for i in range(3):
            yy = 700 + i * 70; ph = math.sin(t * 4 + i) * 6
            neon_arrow(ctx, x + w / 2 + 80, yy, x + w / 2 + 20 + ph, yy, GOLD, 4, 1, head=16)
        label(ctx, "roce con la tierra", x + w / 2 + 300, 770, 38, GOLD)
    callout(ctx, x - w / 2 + 20, 900, 300, 900, "pilotes", t, T * 0.3, size=44)
    sticker(ctx, "SUELO BLANDO", 1500, 300, t, 0.8, style="orange", size=64)

def s10(ctx, t, T):
    night_sky(ctx, t, moon=(300, 200))
    glow(ctx, 1180, 700, 500, AMBER, 0.15)
    _soil(ctx, 840, None)
    burj(ctx, 1180, 840, 760, t)
    p = ease(prog(t, T * 0.35, T * 0.6))
    ctx.rectangle(1180 - 210, 840, 420, 40); rgb(ctx, CONC); ctx.fill()
    for i in range(11):
        px = 1180 - 190 + i * 38; ctx.rectangle(px - 6, 880, 12, 190 * p); rgb(ctx, (0.68, 0.68, 0.70)); ctx.fill()
    if p > 0.8: label(ctx, "unos 200 pilotes de más de 40 m", 420, 780, 36, GOLD)
    tag(ctx, "Dubái", 420, 420, t, 0.5, size=48)
    big_number(ctx, "828 m", 420, 600, t, 1.0, 150, GOLD, "Burj Khalifa")

def s11(ctx, t, T):
    night_sky(ctx, t, top=(0.02, 0.03, 0.08), bottom=(0.10, 0.12, 0.22))
    base = 1000; k = 0.98  # px por metro
    ground(ctx, base)
    items = [(330, "latino", 182, "Torre Latinoamericana", "44 pisos"), (720, "citi", 279, "Citicorp Center", "279 m"),
             (1130, "taipei", 508, "Taipei 101", "508 m"), (1560, "burj", 828, "Burj Khalifa", "828 m")]
    for i, (x, kind, hm, name, val) in enumerate(items):
        p = ease(prog(t, 0.4 + i * 0.9, 1.2 + i * 0.9))
        if p <= 0: continue
        H = hm * k * p
        ctx.save()
        if kind == "latino": latino(ctx, x, base, H, t)
        elif kind == "citi": citicorp(ctx, x, base, H, t, church=False)
        elif kind == "taipei": taipei(ctx, x, base, H, t)
        else: burj(ctx, x, base, H, t)
        ctx.restore()
        if p > 0.95:
            label(ctx, val, x, base - H - 40, 44, GOLD, font=LILITA)
            label(ctx, name, x, base + 40, 28)
    sticker(ctx, "ESCALA", 220, 150, t, 0.6, style="orange", size=60)

def s12(ctx, t, T):
    city_night(ctx, t, storm=True)
    b = 18 + sway(t, 10, 0.4)
    tower(ctx, 760, 930, 220, 760, t, bend=b, seed=8, crown="spire")
    for i in range(7):
        y = 230 + i * 95; L = 520 - i * 60; ph = (t * (1.6 - i * 0.12) + i * 0.37) % 1
        x0 = 1650 - L * ph * 1.2
        neon_arrow(ctx, x0, y, x0 - L * 0.6, y, (0.80, 0.90, 1.0), 5 - i * 0.4, 1, head=18)
    label(ctx, "más fuerte arriba", 1430, 160, 42, CYAN)
    sticker(ctx, "EL VIENTO", 1500, 900, t, T * 0.45, style="orange", size=70)
    rain(ctx, t, 90, 0.18)

def s13(ctx, t, T):
    blueprint(ctx, t)
    b = sway(t, 80, 0.45) * min(1, t / 1.5)
    # regla
    ctx.rectangle(200, 880, 600, 40); rgb(ctx, (0.25, 0.20, 0.15)); ctx.fill()
    pts = [(460 + b * (i / 20) ** 2, 880 - i * 30) for i in range(21)]
    neon_line(ctx, pts, GOLD, 20, 1, glow_w=34)
    ctx.rectangle(430, 860, 60, 40); rgb(ctx, (0.6, 0.6, 0.65)); ctx.fill()
    label(ctx, "regla", 460, 970, 40, GOLD)
    tower(ctx, 1350, 930, 200, 620, t, bend=b * 0.6, seed=12, crown="spire", body=((0.25, 0.45, 0.62), (0.06, 0.14, 0.24)))
    label(ctx, "rascacielos", 1350, 990, 40, CYAN)
    sticker(ctx, "SE DOBLA Y VUELVE", 960, 140, t, T * 0.35, style="orange", size=62)

def s14(ctx, t, T):
    blueprint(ctx, t)
    cx, cy, R = 600, 540, 110
    ctx.arc(cx, cy, R, 0, 2 * math.pi); rgb(ctx, (0.20, 0.28, 0.40)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, CYAN); ctx.stroke()
    label(ctx, "torre vista desde arriba", cx, cy + 190, 32, CYAN)
    for i in range(8):
        y = 540 + (i - 3.5) * 55; ph = (t * 0.8 + i * 0.13) % 1
        neon_line(ctx, [(60 + ph * 300, y), (180 + ph * 300, y)], (0.75, 0.9, 1.0), 3, 1, glow_w=8)
    period = 1.6
    for k in range(6):
        age = (t - k * period / 2) % (period * 3)
        side = 1 if (int((t - k * period / 2) / (period * 3)) + k) % 2 else -1
        x = cx + R + age * 260; y = cy + side * (70 + age * 12)
        a = clamp(1 - age / (period * 3))
        for j in range(3):
            ctx.arc(x, y, 18 + j * 16, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.45 * a / (j + 1)); ctx.set_line_width(4); ctx.stroke()
    pull = math.sin(t * math.pi / (period / 2) * 0.5)
    neon_arrow(ctx, cx, cy, cx, cy + 160 * pull, GOLD, 8, 1, head=30)
    label(ctx, "izquierda… derecha…", 1450, 200, 46, GOLD, font=LILITA)
    sticker(ctx, "REMOLINOS", 1500, 860, t, T * 0.4, style="orange", size=70)

def s15(ctx, t, T):
    blueprint(ctx, t)
    amp = 0.25 + 0.75 * prog(t, 0, T * 0.8)
    ang = amp * 0.7 * math.sin(t * 2.4)
    px, py = 520, 180; L = 520
    sx, sy = px + L * math.sin(ang), py + L * math.cos(ang)
    neon_line(ctx, [(px - 60, py), (sx - 60, sy)], CYAN, 4, 1); neon_line(ctx, [(px + 60, py), (sx + 60, sy)], CYAN, 4, 1)
    ctx.rectangle(sx - 90, sy, 180, 22); rgb(ctx, GOLD); ctx.fill()
    if math.cos(t * 2.4) > 0.95: neon_arrow(ctx, sx - 200, sy - 20, sx - 110, sy - 20, WARN, 6, 1)
    # gráfica de amplitud
    x0, y0, w = 1000, 540, 800
    neon_line(ctx, [(x0, y0), (x0 + w, y0)], (0.5, 0.7, 0.8), 2, 1, glow_w=4)
    pts = [(x0 + i * 4, y0 - 200 * (0.15 + 0.85 * i / 200) * math.sin(i * 0.25)) for i in range(int(200 * prog(t, 0.5, T * 0.85)))]
    if len(pts) > 2: neon_line(ctx, pts, GOLD, 4, 1)
    sticker(ctx, "RESONANCIA", 1400, 880, t, T * 0.5, style="orange", size=76)

def s16(ctx, t, T):
    blueprint(ctx, t)
    cx, cy = 600, 540
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * 0.25)
    for lvl in range(5):
        L = 300 - lvl * 48; a = 0.25 + lvl * 0.18
        ctx.save(); ctx.rotate(lvl * 0.35)
        for k in range(3):
            ang = k * 2 * math.pi / 3; ux, uy = math.cos(ang), math.sin(ang)
            ctx.move_to(-uy * 40, ux * 40); ctx.line_to(ux * L - uy * 40, uy * L + ux * 40); ctx.line_to(ux * L + uy * 40, uy * L - ux * 40); ctx.line_to(uy * 40, -ux * 40); ctx.close_path()
            ctx.set_source_rgba(0.38, 0.86, 1.0, a * 0.5); ctx.fill_preserve(); ctx.set_source_rgba(0.38, 0.86, 1.0, a); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
    ctx.restore()
    label(ctx, "planta en Y, escalonada en espiral", cx, 990, 36, CYAN)
    rnd = random.Random(3)
    for i in range(10):
        y = 200 + i * 70; ph = (t * 0.9 + rnd.random()) % 1; x0 = 1100 + ph * 700
        neon_line(ctx, [(x0, y), (x0 + 90, y + 25 * math.sin(t * 5 + i * 1.7))], (0.75, 0.9, 1.0), 3, 1, glow_w=8)
    label(ctx, "confundir al viento", 1450, 160, 52, GOLD, font=LILITA)
    tag(ctx, "túnel de viento", 1450, 900, t, T * 0.55, size=42)

def s17(ctx, t, T):
    blueprint(ctx, t)
    x, base, w, h = 760, 980, 360, 860
    neon_rect(ctx, x - w / 2, base - h, w, h, CYAN, 3, ease(prog(t, 0.2, 1.2)), fill=(0.05, 0.15, 0.25, 0.7))
    cp = ease(prog(t, 0.8, 2.0))
    ctx.rectangle(x - 50, base - h * cp, 100, h * cp); ctx.set_source_rgba(1.0, 0.78, 0.30, 0.35); ctx.fill()
    neon_rect(ctx, x - 50, base - h * cp, 100, h * cp, GOLD, 4, 1)
    for k in range(2):
        ey = base - 40 - ((t * 120 + k * 400) % (h - 80))
        ctx.rectangle(x - 40 + k * 44, ey - 30, 36, 30); rgb(ctx, WHITE); ctx.fill()
    callout(ctx, x + 50, base - h * 0.5, 1280, base - h * 0.62, "núcleo: elevadores y escaleras", t, 2.2, size=40, color=GOLD)
    if t > T * 0.5:
        cx, cy = 1480, 780
        for k in range(3):
            ang = -math.pi / 2 + k * 2 * math.pi / 3
            neon_line(ctx, [(cx, cy), (cx + 170 * math.cos(ang), cy + 170 * math.sin(ang))], CYAN, 26, 1, glow_w=40)
        ctx.arc(cx, cy, 38, 0, 2 * math.pi); rgb(ctx, GOLD); ctx.fill()
        label(ctx, "se sostienen entre todos", cx, cy + 230, 36, CYAN)
    sticker(ctx, "COLUMNA VERTEBRAL", 1400, 150, t, 1.0, style="orange", size=58)

def s18(ctx, t, T):
    blueprint(ctx, t)
    b = sway(t, 60, 0.45); x, base, w, h = 760, 980, 300, 820
    tower(ctx, x, base, w, h, t, bend=b, seed=14, body=((0.25, 0.45, 0.62), (0.06, 0.14, 0.24)), lit=0.2)
    on = t > T * 0.35
    my = base - h + 120; mx = x + b * ((h - 120) / h) ** 2 - (b * 1.4 if on else 0)
    neon_line(ctx, [(x + b * ((h - 40) / h) ** 2, base - h + 40), (mx, my)], STEEL, 3, 1, glow_w=6)
    glow(ctx, mx, my, 90, GOLD, 0.45)
    ctx.arc(mx, my, 42, 0, 2 * math.pi); rgb(ctx, GOLD); ctx.fill()
    if on:
        neon_arrow(ctx, mx, my - 80, mx - math.copysign(110, b), my - 80, GOLD, 6, 1)
        neon_arrow(ctx, x + b, base - h - 60, x + b + math.copysign(110, b), base - h - 60, CYAN, 6, 1)
    label(ctx, "se mueve al revés", 1450, 380, 52, GOLD, font=LILITA)
    label(ctx, "amortiguador de masa sintonizada", 1450, 470, 36, CYAN)
    sticker(ctx, "PÉNDULO GIGANTE", 1450, 840, t, T * 0.5, style="orange", size=64)

def s19(ctx, t, T):
    night_sky(ctx, t, moon=(1650, 170))
    glow(ctx, 700, 500, 500, (0.3, 0.8, 0.7), 0.12)
    ground(ctx, 1000)
    sp = taipei(ctx, 700, 1000, 900, t, cut=True, sphere_dx=10 * math.sin(t * 1.5))
    if sp:
        callout(ctx, sp[0] + 40, sp[1], 1250, 360, "pisos 87 a 92", t, 1.0, size=40, color=GOLD)
    tag(ctx, "Taipei 101 · Taiwán", 1450, 640, t, 0.5, size=44)
    big_number(ctx, "660 t", 1450, 800, t, T * 0.35, 150, GOLD, "esfera de acero")

def s20(ctx, t, T):
    night_sky(ctx, t, stars=False, top=(0.04, 0.05, 0.10), bottom=(0.14, 0.17, 0.26)); clouds(ctx, t, 120, 1.0, (0.3, 0.32, 0.42), speed=80)
    lightning(ctx, t, period=3.1, x=400)
    ground(ctx, 1000)
    b = sway(t, 14, 0.4)
    sp = taipei(ctx, 620, 1000, 900, t, bend=b, cut=True, sphere_dx=-b * 2.6)
    rain(ctx, t, 260, 0.35, slant=0.5, speed=1900)
    # zoom de la esfera
    cx, cy, R = 1400, 520, 180
    ctx.arc(cx, cy, R + 70, 0, 2 * math.pi); ctx.set_source_rgba(0.02, 0.04, 0.08, 0.85); ctx.fill()
    neon_line(ctx, [(cx + (R + 70) * math.cos(a / 20 * 2 * math.pi), cy + (R + 70) * math.sin(a / 20 * 2 * math.pi)) for a in range(20)], GOLD, 3, 1, closed=True)
    dx = 70 * math.sin(t * 1.3)
    neon_line(ctx, [(cx - 60, cy - 220), (cx + dx - 20, cy)], STEEL, 3, 1); neon_line(ctx, [(cx + 60, cy - 220), (cx + dx + 20, cy)], STEEL, 3, 1)
    g = cairo.RadialGradient(cx + dx - 20, cy - 20, 5, cx + dx, cy, 90); g.add_color_stop_rgb(0, 1, 0.95, 0.7); g.add_color_stop_rgb(1, 0.75, 0.5, 0.1)
    ctx.arc(cx + dx, cy, 90, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    measure(ctx, cx - 70, cy + 130, cx + 70, cy + 130, "1 m", t, T * 0.45)
    tag(ctx, "8 de agosto de 2015", 420, 110, t, 0.4, size=44)
    tag(ctx, "tifón Soudelor", 420, 200, t, 0.9, size=38)
    sticker(ctx, "RÉCORD", 1400, 930, t, T * 0.55, style="orange", size=70)

def s21(ctx, t, T):
    blueprint(ctx, t)
    sh = 40 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)) if t > 1.0 else 0
    ctx.rectangle(0, 900, 1920, 180); rgb(ctx, SOIL); ctx.fill()
    for i in range(12): ctx.rectangle(i * 170 + sh, 905, 120, 8); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    tower(ctx, 700 + sh, 900, 220, 700, t, bend=-sh * 1.6, seed=31, crown="spire", body=((0.25, 0.45, 0.62), (0.06, 0.14, 0.24)))
    neon_arrow(ctx, 700, 980, 700 + 160 * math.copysign(1, math.sin(t * 9)), 980, GOLD, 8, 1 if t > 1 else 0)
    label(ctx, "el suelo mueve la base", 700, 1040, 34, GOLD)
    x0, y0 = 1150, 420
    pts = [(x0 + i * 3.5, y0 + (60 * math.sin(i * 0.9) * (1 if i > 40 else 0.1)) * math.exp(-max(0, i - 120) / 60)) for i in range(int(200 * prog(t, 0.5, T * 0.8)))]
    if len(pts) > 2: neon_line(ctx, pts, WARN, 3, 1)
    label(ctx, "sismógrafo", 1500, 560, 34, WARN)
    sticker(ctx, "SISMOS", 1500, 200, t, 0.6, style="orange", size=76)

def s22(ctx, t, T):
    night_sky(ctx, t, top=(0.05, 0.06, 0.12), bottom=(0.30, 0.22, 0.25))
    skyline(ctx, t, 520, seed=41, layers=((0.10, 0.10, 0.16, 220, 0.3),))
    wob = 6 if t > T * 0.45 else 0
    ctx.move_to(0, 520)
    for x in range(0, 1941, 30): ctx.line_to(x, 520 + wob * math.sin(t * 8 + x * 0.02))
    ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path()
    g = cairo.LinearGradient(0, 520, 0, 1080); g.add_color_stop_rgb(0, 0.45, 0.38, 0.28); g.add_color_stop_rgb(1, 0.28, 0.24, 0.20); ctx.set_source(g); ctx.fill()
    for k in range(5):
        y = 600 + k * 90
        ctx.move_to(0, y)
        for x in range(0, 1941, 30): ctx.line_to(x, y + (wob * 2 + 4) * math.sin(t * (8 if wob else 1) + x * 0.012 + k))
        ctx.set_line_width(3); ctx.set_source_rgba(0.55, 0.75, 0.9, 0.25); ctx.stroke()
    label(ctx, "arcilla blanda con agua (antiguo lago)", 960, 900, 44, (0.85, 0.92, 1.0))
    tag(ctx, "Ciudad de México", 360, 110, t, 0.4, size=48)
    sticker(ctx, "COMO GELATINA", 1500, 700, t, T * 0.5, style="orange", size=66)

def s23(ctx, t, T):
    night_sky(ctx, t, moon=(1650, 160))
    _soil(ctx, 760, None)
    latino(ctx, 640, 760, 640, t)
    p = ease(prog(t, T * 0.4, T * 0.7))
    ctx.rectangle(640 - 140, 760, 280, 30); rgb(ctx, CONC); ctx.fill()
    for i in range(9):
        px = 640 - 125 + i * 31; ctx.rectangle(px - 5, 790, 10, 270 * p); rgb(ctx, (0.7, 0.7, 0.72)); ctx.fill()
    tag(ctx, "Torre Latinoamericana · 44 pisos", 1350, 200, t, 0.5, size=40)
    tag(ctx, "hermanos Zeevaert", 1350, 290, t, 1.2, size=36)
    big_number(ctx, "361 pilotes", 1350, 520, t, T * 0.5, 110, GOLD, "de unos 34 m")

def s24(ctx, t, T):
    vgrad(ctx, (0.05, 0.05, 0.10), (0.20, 0.16, 0.22)); glow(ctx, 640, 500, 600, AMBER, 0.15)
    skyline(ctx, t, 960, seed=51, layers=((0.07, 0.07, 0.12, 260, 0.2),)); ground(ctx, 960)
    sh = 12 * math.sin(t * 9) * clamp(1 - abs(t - T * 0.35) / 2.0)
    latino(ctx, 640, 960, 680, t, bend=-sh * 3)
    tag(ctx, "28 de julio de 1957", 1350, 160, t, 0.4, size=46)
    if t > T * 0.55: stamp(ctx, "EN PIE", 1350, 460, t, T * 0.55, size=110, color=OKG if "OKG" in globals() else (0.15, 0.6, 0.3))
    if t > T * 0.75: label(ctx, "premio del American Institute of Steel Construction", 1350, 700, 30, GOLD)

def s25(ctx, t, T):
    vgrad(ctx, (0.02, 0.02, 0.05), (0.10, 0.10, 0.16))
    skyline(ctx, t, 960, seed=61, layers=((0.06, 0.06, 0.10, 240, 0.12),)); ground(ctx, 960)
    latino(ctx, 960, 960, 700, t)
    glow(ctx, 960, 400, 380, (0.8, 0.85, 1.0), 0.10)
    tag(ctx, "19 de septiembre de 1985", 420, 200, t, 0.5, size=40)
    tag(ctx, "19 de septiembre de 2017", 1500, 200, t, T * 0.6, size=40)
    if t > T * 0.35: label(ctx, "resistió", 960, 1020, 44, GOLD, font=LILITA)

def s26(ctx, t, T):
    blueprint(ctx, t)
    sh = 30 * math.sin(t * 8) if t > 0.8 else 0
    # rígido: se agrieta
    ctx.rectangle(260 + sh * 0.3, 380, 220, 480); rgb(ctx, (0.45, 0.47, 0.52)); ctx.fill()
    if t > T * 0.3:
        neon_line(ctx, [(300, 600), (360, 650), (330, 700), (420, 760)], WARN, 4, prog(t, T * 0.3, T * 0.45))
    label(ctx, "rígido", 370, 930, 46, WARN, font=LILITA)
    # flexible
    tower(ctx, 900 + sh, 860, 200, 480, t, bend=-sh * 1.5, seed=7, body=((0.25, 0.45, 0.62), (0.06, 0.14, 0.24)), lit=0.3)
    label(ctx, "flexible", 900, 930, 46, GOLD, font=LILITA)
    # aislamiento de base
    bx = 1480; ctx.rectangle(bx - 200 + sh, 880, 400, 40); rgb(ctx, SOIL); ctx.fill()
    for k in range(3):
        for j in range(5):
            ctx.rectangle(bx - 170 + k * 130 + sh * (1 - j / 5), 830 + j * 10, 80, 8); rgb(ctx, (0.15, 0.15, 0.18) if j % 2 else STEEL); ctx.fill()
    ctx.rectangle(bx - 180, 380, 360, 450); rgb(ctx, (0.25, 0.40, 0.55)); ctx.fill()
    _windows(ctx, bx - 180, 380, 360, 450, 77, t, lit=0.3)
    label(ctx, "apoyos de goma y acero", bx, 960, 34, CYAN)
    sticker(ctx, "ERROR COMÚN", 960, 140, t, 0.5, style="orange", size=70)

def s27(ctx, t, T):
    ia_bg(ctx, IA("torre"), t, T, 1.0, 1.08, pan=(0, -30), dark=0.15)
    measure(ctx, 1260, 870, 1260, 640, "35 m", t, T * 0.35)
    tag(ctx, "Citicorp Center · 1977", 380, 120, t, 0.4, size=44)
    tag(ctx, "279 m", 380, 210, t, 0.9, size=40)
    sticker(ctx, "COLUMNAS EN EL CENTRO", 1450, 160, t, T * 0.55, style="orange", size=54)

def s28(ctx, t, T):
    night_sky(ctx, t, moon=(1700, 160)); skyline(ctx, t, 980, seed=71); ground(ctx, 980)
    tmd = 18 * math.sin(t * 1.1)
    citicorp(ctx, 760, 980, 860, t, braces=prog(t, T * 0.35, T * 0.7), tmd=tmd)
    tag(ctx, "iglesia de San Pedro", 380, 960, t, 0.8, size=34)
    callout(ctx, 760 + 50, 980 - 860 + 140, 1300, 230, "bloque de ~360 t sobre aceite", t, T * 0.7, size=36, color=CYAN)
    label(ctx, "diagonales en V", 1380, 620, 44, GOLD, font=LILITA)
    tag(ctx, "William LeMessurier", 1380, 760, t, 1.4, size=38)

def s29(ctx, t, T):
    blueprint(ctx, t)
    # unión soldada → atornillada
    for side, x0 in ((0, 520), (1, 1400)):
        ctx.save(); ctx.translate(x0, 540); ctx.rotate(-0.5)
        ctx.rectangle(-320, -40, 640, 80); rgb(ctx, STEEL); ctx.fill()
        ctx.restore()
        ctx.rectangle(x0 - 30, 220, 60, 640); rgb(ctx, (0.50, 0.55, 0.62)); ctx.fill()
    glow(ctx, 520, 540, 90, (0.6, 0.85, 1.0), 0.5); neon_line(ctx, [(470, 500), (570, 580)], (0.9, 0.95, 1.0), 10, 1)
    label(ctx, "soldada (diseño)", 520, 930, 44, CYAN, font=LILITA)
    if t > T * 0.35:
        for k in range(6): bolt(ctx, 1360 + (k % 3) * 40, 510 + (k // 3) * 50)
        label(ctx, "atornillada (obra)", 1400, 930, 44, WARN, font=LILITA)
    neon_arrow(ctx, 760, 540, 1150, 540, GOLD, 6, prog(t, T * 0.25, T * 0.4))
    tag(ctx, "mayo de 1978", 960, 110, t, 0.4, size=44)
    sticker(ctx, "PARA AHORRAR", 960, 260, t, T * 0.45, style="orange", size=66)

def s30(ctx, t, T):
    blueprint(ctx, t)
    cx, cy, s = 560, 560, 300
    neon_rect(ctx, cx - s / 2, cy - s / 2, s, s, CYAN, 4, 1, fill=(0.06, 0.15, 0.25, 0.8))
    label(ctx, "planta", cx, cy, 34, CYAN)
    for i in range(3):
        neon_arrow(ctx, cx - 420, cy - 80 + i * 80, cx - s / 2 - 20, cy - 80 + i * 80, (0.7, 0.85, 1.0), 4, prog(t, 0.4, 1.2))
    if t > T * 0.3:
        for i in range(3):
            o = (i - 1) * 70
            neon_arrow(ctx, cx + 420 + o, cy - 420 + o * 0.0 - o, cx + s / 2 + 10 + o * 0.5, cy - s / 2 - 10 - o * 0.5, GOLD, 6, prog(t, T * 0.3, T * 0.45))
        label(ctx, "viento en diagonal", cx + 300, cy - 360, 36, GOLD)
    tag(ctx, "24 de julio de 1978", 1440, 130, t, T * 0.4, size=40)
    big_number(ctx, "+40 %", 1440, 400, t, T * 0.55, 140, GOLD, "carga del viento")
    big_number(ctx, "+160 %", 1440, 740, t, T * 0.75, 140, WARN, "en las uniones atornilladas")

def s31(ctx, t, T):
    vgrad(ctx, (0.02, 0.02, 0.05), (0.08, 0.06, 0.10))
    off = t > T * 0.25
    citicorp(ctx, 560, 1000, 820, t, church=True, tmd=0 if off else 6 * math.sin(t * 2), lit=0.05 if off else 0.4)
    if off: label(ctx, "sin luz", 560, 120, 44, WARN, font=LILITA)
    big_number(ctx, "1 de 16", 1380, 420, t, T * 0.3, 190, WARN, "cada año")
    if t > T * 0.65: sticker(ctx, "LO CONTÓ", 1380, 820, t, T * 0.65, style="orange", size=72)

def s32(ctx, t, T):
    night_sky(ctx, t, moon=(1700, 150)); skyline(ctx, t, 1000, seed=81); ground(ctx, 1000)
    w, sh = citicorp(ctx, 760, 1000, 900, t, church=True, braces=1.0, lit=0.15)
    joints = [(760 - w / 2 + 8, 1000 - sh - 60), (760, 1000 - sh - 210), (760 + w / 2 - 8, 1000 - sh - 360), (760, 1000 - sh - 480)]
    k = int(t * 0.7) % len(joints)
    sparks(ctx, joints[k][0], joints[k][1], t)
    tag(ctx, "agosto – octubre de 1978", 1420, 180, t, 0.5, size=42)
    label(ctx, "placas de acero soldadas", 1420, 420, 46, GOLD, font=LILITA)
    sticker(ctx, "DE NOCHE", 1420, 640, t, T * 0.45, style="orange", size=72)

COAST = [(-81.0, 25.2), (-80.1, 26.8), (-80.6, 28.5), (-81.4, 30.7), (-80.9, 32.0), (-79.0, 33.6), (-77.9, 34.0), (-76.5, 34.7), (-75.5, 35.25),
         (-75.9, 36.6), (-76.0, 37.5), (-75.2, 38.0), (-75.0, 38.8), (-74.0, 39.7), (-74.0, 40.5), (-73.0, 40.7), (-71.9, 41.1), (-71.0, 41.5),
         (-70.0, 41.7), (-70.6, 42.6), (-70.7, 43.1), (-69.0, 44.0), (-67.0, 44.8), (-67.0, 47.0), (-86.0, 47.0), (-86.0, 25.0)]
def s33(ctx, t, T):
    vgrad(ctx, (0.02, 0.05, 0.10), (0.04, 0.10, 0.18))
    P = lambda lon, lat: (960 + (lon + 72) * 70, 560 - (lat - 37) * 80)
    pts = [P(*q) for q in COAST]
    ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); rgb(ctx, (0.10, 0.14, 0.12)); ctx.fill()
    neon_line(ctx, pts[:23], (0.4, 0.8, 0.6), 3, 1, glow_w=10)
    ny, ha = P(-74.0, 40.7), P(-75.5, 35.25)
    glow(ctx, *ny, 50, GOLD, 0.7); label(ctx, "Nueva York", ny[0] - 30, ny[1] - 50, 36, GOLD, align="r")
    ctx.arc(*ha, 8, 0, 2 * math.pi); rgb(ctx, WHITE); ctx.fill(); label(ctx, "cabo Hatteras", ha[0] - 30, ha[1] + 10, 32, WHITE, align="r")
    track = [P(-73.0, 31.0), P(-73.8, 33.5), P(-74.0, 35.5), P(-72.0, 37.5), P(-67.5, 39.5), P(-62.0, 41.0)]
    p1 = prog(t, 0.5, T * 0.5); p2 = prog(t, T * 0.6, T * 0.9)
    pp = 0.45 * p1 + 0.55 * p2
    neon_line(ctx, track, (0.85, 0.85, 0.95), 4, pp, glow_w=12)
    # posición del huracán
    segs = list(zip(track, track[1:])); L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs); goal = L * pp; acc = 0; hx, hy = track[0]
    for a, b in segs:
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if acc + d >= goal: f = (goal - acc) / d; hx, hy = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; break
        acc += d; hx, hy = b
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-t * 2)
    for k in range(3):
        ctx.save(); ctx.rotate(k * 2 * math.pi / 3)
        neon_line(ctx, [(math.cos(a / 8) * (10 + a * 4), math.sin(a / 8) * (10 + a * 4)) for a in range(22)], WHITE, 5, 1, glow_w=16); ctx.restore()
    ctx.restore()
    label(ctx, "huracán Ella", hx + 90, hy + 70, 36, WHITE, align="l")
    label(ctx, "trayectoria aproximada", 1700, 1020, 24, (0.7, 0.75, 0.8))
    tag(ctx, "1978", 300, 120, t, 0.4, size=46)
    if p2 > 0.5: sticker(ctx, "SE FUE AL MAR", 1500, 820, t, T * 0.8, style="orange", size=66)

def s34(ctx, t, T):
    night_sky(ctx, t, moon=(1650, 170)); skyline(ctx, t, 1000, seed=91); ground(ctx, 1000)
    citicorp(ctx, 560, 1000, 860, t, braces=1.0, lit=0.45)
    tag(ctx, "octubre de 1978: terminada", 1380, 150, t, 0.4, size=40)
    big_number(ctx, "1 cada 700 años", 1380, 420, t, T * 0.3, 90, GOLD, "según LeMessurier")
    p = prog(t, T * 0.6, T * 0.75)
    if p > 0:
        ctx.save(); ctx.translate(1380, 790); ctx.rotate(-0.04); ctx.scale(0.7 + 0.3 * back(p), 0.7 + 0.3 * back(p))
        rrect(ctx, -230, -130, 460, 260, 12); rgb(ctx, (0.95, 0.93, 0.88)); ctx.fill()
        draw_text(ctx, "THE NEW YORKER", 0, -50, 46, INK, LILITA); draw_text(ctx, "1995", 0, 40, 64, RED, LILITA)
        ctx.restore()

def s35(ctx, t, T):
    blueprint(ctx, t)
    p = prog(t, 0.3, 0.8)
    ctx.save(); ctx.translate(700, 540); ctx.rotate(-0.03)
    rrect(ctx, -330, -400, 660, 800, 14); rgb(ctx, (0.93, 0.93, 0.90)); ctx.fill()
    draw_text(ctx, "NIST", 0, -310, 70, NAVY_D, LILITA)
    for i in range(9):
        ctx.rectangle(-260, -220 + i * 60, 520 * (0.6 + 0.4 * ((i * 37) % 10) / 10) * ease(p), 16); ctx.set_source_rgba(0.3, 0.35, 0.45, 0.5); ctx.fill()
    ctx.restore()
    if t > T * 0.35: stamp(ctx, "REVISADO", 760, 640, t, T * 0.35, size=100, color=RED)
    label(ctx, "los vientos en diagonal:", 1450, 380, 44, WHITE)
    label(ctx, "menos peligrosos de lo que se creyó", 1450, 450, 40, GOLD)
    sticker(ctx, "ANTE LA DUDA, SE REFUERZA", 1450, 780, t, T * 0.6, style="orange", size=52)

def s36(ctx, t, T):
    night_sky(ctx, t, moon=None); glow(ctx, 960, 560, 700, GOLD, 0.18)
    bb = 1 + 0.04 * math.sin(t * 3)
    for i, (x, c) in enumerate(((560, (0.95, 0.30, 0.25)), (960, GOLD), (1360, (0.35, 0.36, 0.40)))):
        y = 560 + 20 * math.sin(t * 2 + i)
        ctx.save(); ctx.translate(x, y); ctx.scale(bb, bb)
        g = cairo.RadialGradient(-30, -30, 10, 0, 0, 150); g.add_color_stop_rgb(0, min(1, c[0] + 0.3), min(1, c[1] + 0.3), min(1, c[2] + 0.3)); g.add_color_stop_rgb(1, c[0] * 0.6, c[1] * 0.6, c[2] * 0.6)
        ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        for k in (-1, 1):
            ctx.arc(k * 42, -10, 14, 0, 2 * math.pi); rgb(ctx, INK); ctx.fill()
        ctx.arc(0, 30, 30, 0.2, math.pi - 0.2); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
        ctx.restore()
    label(ctx, "Damper Babies", 960, 860, 70, GOLD, font=LILITA)
    tag(ctx, "Taipei 101", 960, 160, t, 0.5, size=44)
    sticker(ctx, "DATO CURIOSO", 300, 160, t, 0.9, style="orange", size=58)

def s37(ctx, t, T):
    city_night(ctx, t)
    for i, (x, h, s) in enumerate(((520, 620, 11), (960, 820, 12), (1400, 700, 13))):
        tower(ctx, x, 930, 200, h, t, bend=sway(t + i, 22, 0.35), seed=s, crown="spire")
    label(ctx, "su fuerza está en saber moverse", 960, 1010, 46, GOLD, font=LILITA)

def s38(ctx, t, T):
    blueprint(ctx, t)
    label(ctx, "Si fueras LeMessurier…", 960, 160, 70, WHITE, font=LILITA)
    for i, (L, txt, col) in enumerate((("A", "reparar en secreto", CYAN), ("B", "avisar a todos", GOLD))):
        p = prog(t, 0.8 + i * 0.5, 1.3 + i * 0.5)
        if p <= 0: continue
        x = 560 + i * 800; s = 0.7 + 0.3 * back(p)
        ctx.save(); ctx.translate(x, 560); ctx.scale(s, s)
        glow(ctx, 0, 0, 330, col, 0.15)
        rrect(ctx, -300, -220, 600, 440, 30); ctx.set_source_rgba(0.04, 0.10, 0.18, 0.9); ctx.fill()
        neon_line(ctx, [(-300, -220), (300, -220), (300, 220), (-300, 220)], col, 4, 1, closed=True)
        draw_text(ctx, L, 0, -60, 170, col, LILITA); label(ctx, txt, 0, 120, 46, WHITE, font=LILITA)
        ctx.restore()
    sticker(ctx, "COMENTA A O B", 960, 930, t, T * 0.5, style="orange", size=66)

def s39(ctx, t, T):
    city_night(ctx, t)
    tower(ctx, 960, 930, 240, 760, t, bend=sway(t, 16, 0.35), seed=99, crown="spire")
    sticker(ctx, "SUSCRÍBETE", 480, 420, t, 0.8, style="orange", size=80)
    sticker(ctx, "COMPARTE", 1450, 560, t, 1.6, style="paper", size=70)

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
