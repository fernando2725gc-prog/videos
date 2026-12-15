# Cómo funciona la pantalla táctil (formato explicativo, kit/explicar.py)
import sys, os, importlib.util
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *

# reutiliza utilidades del explicativo del GPS (que a su vez trae las de cables submarinos)
_spec = importlib.util.spec_from_file_location("gps_escenas", os.path.join(_HERE, "..", "gps", "escenas.py"))
_gps = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_gps)
pop, boxed, timeline, draw_poly, counter = _gps.pop, _gps.boxed, _gps.timeline, _gps.draw_poly, _gps.counter

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74)
ALERT = (0.92, 0.22, 0.18); ROWC = (0.98, 0.55, 0.25); COLC = (0.25, 0.70, 0.85); FIELD = (0.45, 0.95, 0.75)
GLASS = (0.80, 0.92, 0.98); BODY = (0.18, 0.19, 0.24); SCREEN = (0.10, 0.14, 0.24); SKINF = (0.96, 0.78, 0.64)
SAUS = (0.85, 0.36, 0.30); SNOW = (0.92, 0.95, 1.0)
GUIA = Explicador(acc=TEAL)

# ------------------------------------------------------------ objetos
def phone(ctx, x, y, s, t, inner=None, rot=0.0, glow=False):
    """celular de frente (300x600 a escala 1). inner(ctx, w, h) dibuja la pantalla con origen arriba a la izquierda."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -150 + 10, -300 + 14, 300, 600, 44); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -150, -300, 300, 600, 44); rgb(ctx, BODY); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); rrect(ctx, -134, -284, 268, 568, 32); ctx.clip()
    rgb(ctx, SCREEN); ctx.paint()
    if inner:
        ctx.translate(-134, -284); inner(ctx, 268, 568)
    ctx.restore()
    rrect(ctx, -40, -276, 80, 18, 9); rgb(ctx, OUT); ctx.fill()
    if glow:
        rrect(ctx, -134, -284, 268, 568, 32); ctx.set_line_width(6); rgb(ctx, FIELD, 0.5 + 0.3 * math.sin(t * 5)); ctx.stroke()
    ctx.restore()

def chat_screen(ctx, w, h, t, n=None):
    rgb(ctx, (0.95, 0.96, 0.98)); ctx.paint()
    ctx.rectangle(0, 0, w, 70); rgb(ctx, TEAL); ctx.fill()
    msgs = [(0, 160), (1, 120), (0, 190), (1, 140), (0, 110)]
    k = len(msgs) if n is None else n
    for i, (side, ww) in enumerate(msgs[:k]):
        yy = 100 + i * 62
        rrect(ctx, 16 if side == 0 else w - 16 - ww, yy, ww, 44, 18); rgb(ctx, (0.85, 0.87, 0.92) if side == 0 else (0.70, 0.90, 0.75)); ctx.fill()
    ctx.rectangle(0, h - 190, w, 190); rgb(ctx, (0.85, 0.86, 0.90)); ctx.fill()
    for r in range(3):
        for c in range(7):
            rrect(ctx, 12 + c * 36, h - 176 + r * 52, 30, 42, 6); rgb(ctx, WHITE); ctx.fill()

def photo_screen(ctx, w, h, t, zoom=1.0):
    rgb(ctx, (0.08, 0.08, 0.10)); ctx.paint()
    ctx.save(); ctx.translate(w / 2, h / 2); ctx.scale(zoom, zoom)
    ctx.rectangle(-120, -90, 240, 180); rgb(ctx, SKYB); ctx.fill()
    ctx.move_to(-120, 90); ctx.line_to(-40, -10); ctx.line_to(20, 50); ctx.line_to(70, 0); ctx.line_to(120, 90); ctx.close_path(); rgb(ctx, (0.35, 0.62, 0.40)); ctx.fill()
    ctx.arc(70, -50, 20, 0, 6.283); rgb(ctx, YEL); ctx.fill()
    ctx.restore()

def finger(ctx, x, y, s=1.0, rot=0.0, col=SKINF, nail=True, glove=None):
    """dedo que baja desde arriba; (x, y) es la yema"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    c = glove or col
    ctx.new_path(); ctx.move_to(-60, -700); ctx.line_to(-60, -40); ctx.curve_to(-60, 20, 60, 20, 60, -40); ctx.line_to(60, -700); ctx.close_path()
    rgb(ctx, c); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    if nail and not glove:
        rrect(ctx, -36, -120, 72, 90, 30); rgb(ctx, (0.99, 0.88, 0.84)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT, 0.6); ctx.stroke()
    for k in range(2):
        ctx.move_to(-40, -260 - k * 26); ctx.curve_to(-10, -250 - k * 26, 10, -250 - k * 26, 40, -260 - k * 26); ctx.set_line_width(4); rgb(ctx, OUT, 0.35); ctx.stroke()
    ctx.restore()

def sausage(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -50, -380, 100, 400, 50); rgb(ctx, SAUS); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(3):
        ctx.move_to(-30, -300 + k * 90); ctx.curve_to(-10, -310 + k * 90, 10, -310 + k * 90, 30, -300 + k * 90); ctx.set_line_width(4); rgb(ctx, (1, 1, 1), 0.4); ctx.stroke()
    ctx.restore()

def grid(ctx, x, y, w, h, t, nx=7, ny=12, touches=(), lw=4, dot=True, alpha=1.0, scan=False):
    """rejilla de filas y columnas; touches = [(tx, ty, r)] en coordenadas absolutas"""
    for i in range(nx):
        xx = x + w * (i + 0.5) / nx
        ctx.move_to(xx, y); ctx.line_to(xx, y + h); ctx.set_line_width(lw); rgb(ctx, COLC, alpha); ctx.stroke()
    for j in range(ny):
        yy = y + h * (j + 0.5) / ny
        on = scan and j == int(t * 8) % ny
        ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.set_line_width(lw * (2 if on else 1)); rgb(ctx, YEL if on else ROWC, alpha); ctx.stroke()
    if not dot: return
    for i in range(nx):
        for j in range(ny):
            xx = x + w * (i + 0.5) / nx; yy = y + h * (j + 0.5) / ny
            v = 0.0
            for tx, ty, r in touches:
                d = math.hypot(xx - tx, yy - ty); v = max(v, clamp(1 - d / max(r, 1e-3)))
            ctx.arc(xx, yy, lw * 1.6 + v * lw * 3, 0, 6.283); rgb(ctx, ALERT if v > 0.05 else WHITE, alpha * (0.6 + 0.4 * v)); ctx.fill()

def layer_stack(ctx, cx, cy, p, t, labels=True, t0=0.0, highlight=None):
    """sándwich de capas en perspectiva; p = cuánto se separan (0 juntas, 1 despiece)"""
    specs = [("pantalla de imagen", (0.15, 0.18, 0.30)), ("rejilla táctil", None), ("vidrio", GLASS)]
    for i, (name, col) in enumerate(specs):
        yy = cy + 120 - i * (30 + 170 * p)
        ctx.save(); ctx.translate(cx, yy)
        pts = [(-380, 0), (180, 0), (380, -110), (-180, -110)]
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.close_path()
        if col: rgb(ctx, col, 0.85 if i == 2 else 1); ctx.fill_preserve()
        else: rgb(ctx, (1, 1, 1), 0.15); ctx.fill_preserve()
        ctx.set_line_width(6 if highlight != i else 10); rgb(ctx, OUT if highlight != i else ALERT); ctx.stroke()
        if i == 0:
            rnd = random.Random(2)
            for k in range(60):
                u, v = rnd.random(), rnd.random()
                px = lerp(-380, 180, u) + 200 * v; py = -110 * v
                ctx.arc(px, py, 4, 0, 6.283); rgb(ctx, [ALERT, (0.3, 0.9, 0.4), (0.3, 0.5, 1.0)][k % 3], 0.6 + 0.4 * math.sin(t * 3 + k)); ctx.fill()
        if i == 1:
            for k in range(1, 9):
                u = k / 9
                ctx.move_to(lerp(-380, 180, u), 0); ctx.line_to(lerp(-180, 380, u), -110); ctx.set_line_width(3); rgb(ctx, COLC); ctx.stroke()
            for k in range(1, 5):
                v = k / 5
                ctx.move_to(-380 + 200 * v, -110 * v); ctx.line_to(180 + 200 * v, -110 * v); ctx.set_line_width(3); rgb(ctx, ROWC); ctx.stroke()
        ctx.restore()
        if labels and p > 0.3:
            tag(ctx, name, cx + 520, yy - 50, t, t0 + 0.3 * i, size=36)

def cross_section(ctx, x, y, w, t, finger_d=None, steal=0.0, n=5, glass_h=60):
    """corte de lado: vidrio arriba, electrodos abajo; líneas de campo entre pares"""
    rrect(ctx, x, y - glass_h, w, glass_h, 8); rgb(ctx, GLASS, 0.8); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(x, y + 70, w, 30); rgb(ctx, (0.15, 0.18, 0.30)); ctx.fill()
    for i in range(n):
        ex = x + w * (i + 0.5) / n
        for sx, col in ((-50, ROWC), (50, COLC)):
            rrect(ctx, ex + sx - 30, y + 20, 60, 30, 6); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        near = finger_d is not None and abs(ex - finger_d) < w / n * 0.6
        for k in range(4):
            rr = 30 + k * 18
            a = 0.8 * (1 - (steal if near else 0) * (k / 3 + 0.3))
            ctx.new_path(); ctx.arc(ex, y + 30, rr, math.pi, 2 * math.pi); ctx.set_line_width(4); rgb(ctx, FIELD, clamp(a)); ctx.stroke()
        if near and steal > 0:
            for k in range(3):
                f = (t * 0.8 + k / 3) % 1
                ctx.arc(ex + 20 * math.sin(k), lerp(y - 10, y - glass_h - 40, f), 8, 0, 6.283); rgb(ctx, FIELD, 1 - f); ctx.fill()

def snow(ctx, t, n=80, a=0.8):
    rnd = random.Random(3)
    for k in range(n):
        x = (rnd.uniform(0, W) + 30 * math.sin(t + k)) % W; y = (rnd.uniform(0, H) + t * 80 * rnd.uniform(0.6, 1.3)) % H
        ctx.arc(x, y, rnd.uniform(3, 7), 0, 6.283); rgb(ctx, SNOW, a); ctx.fill()

def blob_map(ctx, x, y, cell, vals, t, centroid=True, show_center_t=0.0):
    """mapa de calor de cruces (vals: lista de filas) con centro calculado"""
    ny = len(vals); nx = len(vals[0]); sx = sy = tot = 0
    for j in range(ny):
        for i in range(nx):
            v = vals[j][i]
            cx, cy = x + i * cell, y + j * cell
            rrect(ctx, cx + 4, cy + 4, cell - 8, cell - 8, 10); rgb(ctx, (lerp(0.95, 0.92, v), lerp(0.95, 0.25, v), lerp(0.95, 0.20, v))); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT, 0.4); ctx.stroke()
            if v > 0: draw_text(ctx, f"{int(v * 100)}", cx + cell / 2, cy + cell / 2 + 2, cell * 0.3, OUT, ARCHIVO)
            sx += v * (cx + cell / 2); sy += v * (cy + cell / 2); tot += v
    if centroid and tot and t > show_center_t:
        mx, my = sx / tot, sy / tot; s = pop(t, show_center_t)
        ctx.save(); ctx.translate(mx, my); ctx.scale(s, s)
        ctx.arc(0, 0, 34, 0, 6.283); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
        ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.move_to(0, -60); ctx.line_to(0, 60); ctx.stroke()
        ctx.restore()
        return mx, my

def water_drop(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -60); ctx.curve_to(40, -10, 45, 40, 0, 45); ctx.curve_to(-45, 40, -40, -10, 0, -60); ctx.close_path()
    rgb(ctx, (0.55, 0.80, 1.0), 0.85); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(-12, 10, 8, 0, 6.283); rgb(ctx, WHITE, 0.8); ctx.fill()
    ctx.restore()

def card(ctx, x, y, w, h, title, sub, col, t, t0, size=56):
    boxed(ctx, x, y, w, h, col, t, t0, [title, sub] if sub else [title], sizes=(size, 32))

def tap_rings(ctx, x, y, t, col=FIELD, n=3):
    for k in range(n):
        f = (t * 0.9 + k / n) % 1
        ctx.new_path(); ctx.arc(x, y, 20 + f * 90, 0, 6.283); ctx.set_line_width(6); rgb(ctx, col, 1 - f); ctx.stroke()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    sky_g = cairo.LinearGradient(0, 0, 0, H); sky_g.add_color_stop_rgb(0, 0.55, 0.62, 0.75); sky_g.add_color_stop_rgb(1, 0.85, 0.88, 0.94)
    ctx.set_source(sky_g); ctx.paint()
    ctx.rectangle(0, 860, W, 220); rgb(ctx, SNOW); ctx.fill()
    snow(ctx, t)
    phone(ctx, 960, 560, 0.95, t, inner=lambda c, w, h: chat_screen(c, w, h, t, n=1 + int(t * 1.2) % 5))
    p = ease(prog(t, 0.3, 1.4))
    yy = lerp(-100, 520, p) + (12 * math.sin(t * 9) if p >= 1 else 0)
    sausage(ctx, 1010, yy, 0.9, rot=0.2)
    if p >= 1: tap_rings(ctx, 1010, 520, t)
    tag(ctx, "febrero de 2010", 380, 120, t, 0.4, size=46)
    tag(ctx, "Corea del Sur · ola de frío", 430, 210, t, 0.8, size=38)
    sticker(ctx, "¿una salchicha?", 1520, 220, t, T * 0.5, style="orange", size=76, rot=0.03)

def s02(ctx, t, T):
    bg_warm(ctx, SKYB)
    items = [("guante", lambda x, y: finger(ctx, x, y, 0.45, glove=(0.55, 0.30, 0.25)), False),
             ("uña", lambda x, y: finger(ctx, x, y, 0.45, rot=0.5), False),
             ("salchicha", lambda x, y: sausage(ctx, x, y, 0.55, rot=0.1), True)]
    for i, (name, fn, ok) in enumerate(items):
        x = 420 + i * 540; t0 = 0.3 + i * T * 0.22
        phone(ctx, x, 600, 0.7, t, inner=lambda c, w, h: chat_screen(c, w, h, t, n=2), glow=ok and t > t0 + 0.5)
        p = ease(prog(t, t0, t0 + 0.6))
        fn(x + 20, lerp(-50, 520, p) + (6 * math.sin(t * 12) if p >= 1 else 0))
        if t > t0 + 0.7:
            if ok: stamp(ctx, "SÍ", x, 920, t, t0 + 0.7, size=80, rot=-0.06, color=(0.15, 0.60, 0.30))
            else: stamp(ctx, "NO", x, 920, t, t0 + 0.7, size=80, rot=-0.06, color=ALERT)
        tag(ctx, name, x, 160, t, t0, size=42)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC)
    finger(ctx, 520, 640 + 8 * math.sin(t * 2), 0.6, rot=0.5)
    sausage(ctx, 760, 660 + 8 * math.sin(t * 2 + 1), 0.7, rot=-0.15)
    draw_text(ctx, "vs", 640, 760, 80, OUT, LILITA)
    GUIA.draw(ctx, 1400, 720, 0.75, t, mood="think", look=(-1, -0.2), arm_r=-140)
    sticker(ctx, "quédate hasta el final", 960, 140, t, 0.5, style="orange", size=70)
    card(ctx, 1400, 300, 520, 150, "el error común", None, YEL, t, T * 0.5, size=54)

def s04(ctx, t, T):
    bg_dark(ctx, t)
    p = ease(prog(t, 0.4, 2.2))
    layer_stack(ctx, 860, 600, p, t, labels=True, t0=1.6)
    sticker(ctx, "por dentro", 960, 120, t, 0.4, style="orange", size=80)

def s05(ctx, t, T):
    bg_warm(ctx, MINT)
    phone(ctx, 600, 560, 1.0, t, inner=lambda c, w, h: photo_screen(c, w, h, t))
    p = ease(prog(t, T * 0.4, T * 0.9))
    layer_stack(ctx, 1320, 620, p, t, labels=False)
    if t > T * 0.4: draw_poly(ctx, [(800, 560), (1000, 560)], ease(prog(t, T * 0.4, T * 0.55)), col=OUT, lw=8)
    sticker(ctx, "un sándwich de capas", 960, 120, t, T * 0.35, style="orange", size=70)

def s06(ctx, t, T):
    bg_dark(ctx, t)
    layer_stack(ctx, 860, 640, 1.0, t, labels=True, t0=0.3, highlight=1 if t > T * 0.6 else None)
    if t > T * 0.6: callout(ctx, 860, 470, 1450, 860, "la que siente tu dedo", t, T * 0.6, size=40)
    sticker(ctx, "casi invisible", 400, 140, t, T * 0.7, style="orange", size=64)

def s07(ctx, t, T):
    bg_warm(ctx, SKYB)
    p = ease(prog(t, 0.3, 2.0))
    ctx.save(); rrect(ctx, 460, 120, 1000, 820, 30); rgb(ctx, SCREEN); ctx.fill(); ctx.restore()
    nx = 9; ny = 7
    for i in range(nx):
        f = clamp(p * 2 - i * 0.08)
        xx = 460 + 1000 * (i + 0.5) / nx
        ctx.move_to(xx, 140); ctx.line_to(xx, 140 + 780 * f); ctx.set_line_width(8); rgb(ctx, COLC); ctx.stroke()
    q = ease(prog(t, T * 0.4, T * 0.8))
    for j in range(ny):
        f = clamp(q * 2 - j * 0.1)
        yy = 120 + 820 * (j + 0.5) / ny
        ctx.move_to(480, yy); ctx.line_to(480 + 960 * f, yy); ctx.set_line_width(8); rgb(ctx, ROWC); ctx.stroke()
    tag(ctx, "columnas", 300, 300, t, 0.6, size=40)
    if t > T * 0.4: tag(ctx, "filas", 1640, 600, t, T * 0.4, size=40)
    sticker(ctx, "óxido de indio y estaño", 960, 1010, t, T * 0.55, style="orange", size=56)

def s08(ctx, t, T):
    bg_warm(ctx, YEL)
    # un cruce ampliado
    ctx.save(); ctx.translate(760, 560)
    rrect(ctx, -40, -380, 80, 760, 20); rgb(ctx, COLC); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -380, -40, 760, 80, 20); rgb(ctx, ROWC); ctx.fill_preserve(); ctx.stroke()
    rrect(ctx, -60, -60, 120, 120, 16); rgb(ctx, WHITE, 0.6); ctx.fill_preserve(); ctx.stroke()
    for k in range(6):
        a = t * 2 + k * 1.047
        ctx.arc(70 * math.cos(a), 70 * math.sin(a), 10, 0, 6.283); rgb(ctx, FIELD); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    callout(ctx, 800, 520, 1300, 260, "un capacitor", t, 0.8, size=48)
    card(ctx, 1420, 640, 560, 220, "+  aislante  −", "guarda un poquito de carga", PAPER, t, T * 0.45, size=52)
    sticker(ctx, "en cada cruce", 1420, 880, t, T * 0.7, style="orange", size=64)

def s09(ctx, t, T):
    bg_dark(ctx, t)
    grid(ctx, 360, 140, 760, 800, t, nx=8, ny=9, scan=True, lw=6)
    # osciloscopio con señal plana
    rrect(ctx, 1240, 300, 520, 320, 20); rgb(ctx, (0.05, 0.10, 0.08)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(1260, 460)
    for k in range(0, 481, 8): ctx.line_to(1260 + k, 460 + 10 * math.sin(k / 12 + t * 8) * (1 if (k // 60) % 2 else 0.2))
    ctx.set_line_width(5); rgb(ctx, FIELD); ctx.stroke()
    tag(ctx, "pulsos, línea por línea", 1500, 230, t, 0.6, size=36)
    sticker(ctx, "en silencio", 1500, 760, t, T * 0.6, style="orange", size=70)

def s10(ctx, t, T):
    bg_warm(ctx, PEACH)
    p = ease(prog(t, 0.3, T * 0.5))
    cross_section(ctx, 260, 760, 1400, t, finger_d=960 if p >= 1 else None, steal=ease(prog(t, T * 0.5, T * 0.8)))
    finger(ctx, 960, lerp(200, 640, p), 0.9)
    card(ctx, 1560, 260, 480, 170, "agua + sales", "conduce la electricidad", MINT, t, 0.8, size=54)
    if t > T * 0.6: sticker(ctx, "se roba una parte", 460, 200, t, T * 0.6, style="orange", size=64)

def s11(ctx, t, T):
    bg_dark(ctx, t)
    tx, ty = 740, 560
    grid(ctx, 360, 160, 760, 780, t, nx=8, ny=9, touches=[(tx, ty, 190 * ease(prog(t, 0.4, 1.2)))], lw=6)
    finger(ctx, tx, ty, 0.55, col=SKINF)
    ctx.save(); ctx.translate(0, 0)
    rrect(ctx, 1240, 300, 520, 320, 20); rgb(ctx, (0.05, 0.10, 0.08)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(1260, 420)
    for k in range(0, 481, 8):
        dip = 70 if 200 < k < 300 and t > 1.0 else 0
        ctx.line_to(1260 + k, 420 + dip + 6 * math.sin(k / 12 + t * 8))
    ctx.set_line_width(5); rgb(ctx, FIELD); ctx.stroke(); ctx.restore()
    tag(ctx, "baja un poquito", 1500, 680, t, 1.2, size=40)
    sticker(ctx, "desvías la electricidad", 1500, 180, t, T * 0.6, style="orange", size=58)

def s12(ctx, t, T):
    bg_warm(ctx, MINT)
    cross_section(ctx, 260, 780, 1400, t, finger_d=960, steal=0.8, glass_h=140)
    finger(ctx, 960, 620 + 6 * math.sin(t * 2), 0.9)
    measure(ctx, 1700, 640, 1700, 800, "vidrio", t, 0.6, color=OUT)
    stamp(ctx, "SIN APRETAR", 600, 220, t, T * 0.25, size=80, rot=-0.06, color=ALERT)
    sticker(ctx, "basta con rozar", 1400, 220, t, T * 0.55, style="orange", size=66)

def s13(ctx, t, T):
    bg_warm(ctx, LILAC)
    cross_section(ctx, 160, 800, 760, t, finger_d=None, n=3)
    finger(ctx, 540, 660 + 6 * math.sin(t * 2), 0.7, rot=0.55)
    cross_section(ctx, 1000, 800, 760, t, finger_d=None, n=3)
    finger(ctx, 1380, 640 + 6 * math.sin(t * 2), 0.7, glove=(0.55, 0.30, 0.25))
    tag(ctx, "uña: queratina", 540, 160, t, 0.4, size=40)
    tag(ctx, "guante de lana o cuero", 1380, 160, t, 1.0, size=40)
    stamp(ctx, "AISLANTE", 960, 960, t, T * 0.55, size=80, rot=-0.05, color=ALERT)

def s14(ctx, t, T):
    bg_warm(ctx, PEACH)
    cross_section(ctx, 260, 800, 1400, t, finger_d=960, steal=ease(prog(t, 0.8, 1.6)))
    sausage(ctx, 960, 690 + 6 * math.sin(t * 2), 0.8)
    card(ctx, 1560, 260, 460, 170, "agua + sal", "igual que tu dedo", MINT, t, 0.5, size=56)
    if t > T * 0.6: stamp(ctx, "MISTERIO RESUELTO", 560, 240, t, T * 0.6, size=62, rot=-0.06, color=(0.15, 0.60, 0.30))

def s15(ctx, t, T):
    bg_dark(ctx, t)
    grid(ctx, 300, 160, 820, 780, t, nx=6, ny=6, lw=7, touches=[(700, 560, 200)])
    ctx.arc(700, 560, 150, 0, 6.283); rgb(ctx, SKINF, 0.45); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    measure(ctx, 300 + 820 * 0.5 / 6, 1000, 300 + 820 * 1.5 / 6, 1000, "≈ 5 mm", t, 0.6)
    tag(ctx, "la yema del dedo", 700, 340, t, 1.0, size=36)
    sticker(ctx, "varios cruces a la vez", 1500, 300, t, T * 0.55, style="orange", size=58)

def s16(ctx, t, T):
    bg_warm(ctx, YEL)
    vals = [[0, 0.05, 0.10, 0.02, 0], [0.05, 0.40, 0.75, 0.30, 0.02], [0.10, 0.70, 1.0, 0.55, 0.05], [0.02, 0.25, 0.45, 0.20, 0.0], [0, 0.02, 0.05, 0, 0]]
    s = ease(prog(t, 0.2, 1.4))
    vv = [[v * s for v in row] for row in vals]
    blob_map(ctx, 300, 160, 150, vv, t, centroid=True, show_center_t=T * 0.5)
    if t > T * 0.5: tag(ctx, "el centro de la mancha", 1450, 500, t, T * 0.5, size=42)
    sticker(ctx, "más preciso que la rejilla", 1450, 250, t, T * 0.7, style="orange", size=54)

def s17(ctx, t, T):
    bg_dark(ctx, t)
    n = int(t * 120)
    counter_box = lambda: None
    phone(ctx, 560, 560, 0.95, t, inner=lambda c, w, h: grid(c, 0, 0, w, h, t * 8, nx=5, ny=10, scan=True, lw=4, dot=False))
    card(ctx, 1320, 330, 620, 230, f"{n:,}".replace(",", "."), "revisiones desde que empezó", PAPER, t, 0.2, size=90)
    card(ctx, 1150, 720, 420, 190, "120 / s", "la mayoría", MINT, t, T * 0.35, size=70)
    card(ctx, 1620, 720, 420, 190, "240+ / s", "videojuegos", PEACH, t, T * 0.65, size=70)
    tag(ctx, "una vez cada 8 milésimas", 1320, 950, t, T * 0.5, size=36)

def s18(ctx, t, T):
    bg_warm(ctx, SKYB)
    z = 1.0 + 0.8 * (0.5 + 0.5 * math.sin(t * 1.2))
    phone(ctx, 760, 560, 1.0, t, inner=lambda c, w, h: photo_screen(c, w, h, t, zoom=z))
    d = 60 + 50 * (z - 1)
    finger(ctx, 760 - d, 560 + d, 0.42, rot=0.6)
    finger(ctx, 760 + d, 560 - d, 0.42, rot=-0.6)
    grid(ctx, 1240, 260, 460, 560, t, nx=5, ny=6, lw=5, touches=[(1360, 640, 90), (1580, 400, 90)])
    sticker(ctx, "multitáctil", 1470, 140, t, T * 0.5, style="orange", size=72)

def s19(ctx, t, T):
    bg_dark(ctx, t)
    grid(ctx, 360, 140, 620, 820, t, nx=6, ny=9, lw=6, touches=[(500, 720, 230), (520, 560, 160), (800, 300, 90)])
    ctx.save(); ctx.translate(480, 640); ctx.scale(0.6, 1.4); ctx.arc(0, 0, 160, 0, 6.283); ctx.restore(); rgb(ctx, SKINF, 0.35); ctx.fill()
    if t > T * 0.45:
        ctx.move_to(340, 420); ctx.line_to(640, 900); ctx.move_to(640, 420); ctx.line_to(340, 900); ctx.set_line_width(16); rgb(ctx, ALERT); ctx.stroke()
        ctx.arc(800, 300, 60, 0, 6.283); ctx.set_line_width(10); rgb(ctx, (0.15, 0.70, 0.35)); ctx.stroke()
    card(ctx, 1450, 340, 560, 170, "mancha grande", "la palma o la mejilla", PEACH, t, 0.6, size=54)
    card(ctx, 1450, 620, 560, 170, "la ignora", "solo cuenta el dedo", MINT, t, T * 0.45, size=60)
    sticker(ctx, "programas, no vidrio", 1450, 900, t, T * 0.7, style="orange", size=56)

def s20(ctx, t, T):
    bg_warm(ctx, SAND)
    # cajero automático simple
    ctx.save(); ctx.translate(620, 560)
    rrect(ctx, -260, -380, 520, 760, 30); rgb(ctx, (0.55, 0.60, 0.68)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -200, -300, 400, 280, 14); rgb(ctx, (0.30, 0.55, 0.75)); ctx.fill_preserve(); ctx.stroke()
    for i in range(3): rrect(ctx, -160 + i * 110, 60, 90, 40, 10); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()
    finger(ctx, 640 + 10 * math.sin(t), 400 + 10 * math.sin(t * 3), 0.45)
    # consola de dos pantallas (genérica)
    ctx.save(); ctx.translate(1380, 600); ctx.rotate(-0.08)
    rrect(ctx, -230, -260, 460, 240, 30); rgb(ctx, (0.85, 0.85, 0.90)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -230, -10, 460, 260, 30); rgb(ctx, (0.85, 0.85, 0.90)); ctx.fill_preserve(); ctx.stroke()
    rrect(ctx, -140, 30, 280, 180, 10); rgb(ctx, (0.75, 0.85, 0.75)); ctx.fill()
    ctx.restore()
    sticker(ctx, "resistiva", 960, 140, t, T * 0.4, style="orange", size=80)
    tag(ctx, "cajeros y máquinas", 620, 1000, t, 0.6, size=38)
    tag(ctx, "consolas portátiles", 1380, 1000, t, 1.0, size=38)

def s21(ctx, t, T):
    bg_warm(ctx, MINT)
    press = ease(prog(t, T * 0.3, T * 0.5)) * (1 - ease(prog(t, T * 0.85, T * 0.98)))
    x0, x1, yb = 260, 1660, 720
    ctx.rectangle(x0, yb, x1 - x0, 40); rgb(ctx, COLC); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k in range(12):
        ctx.arc(x0 + 60 + k * 115, yb - 14, 8, 0, 6.283); rgb(ctx, OUT, 0.5); ctx.fill()
    ctx.new_path(); ctx.move_to(x0, yb - 70)
    for k in range(0, 101):
        xx = lerp(x0, x1, k / 100); d = math.exp(-((xx - 960) / 120) ** 2)
        ctx.line_to(xx, yb - 70 + 66 * press * d)
    ctx.set_line_width(14); rgb(ctx, ROWC); ctx.stroke()
    finger(ctx, 960, yb - 80 + 66 * press, 0.8, rot=0.5)
    if press > 0.9:
        ctx.arc(960, yb - 4, 24 + 6 * math.sin(t * 12), 0, 6.283); rgb(ctx, YEL); ctx.fill()
        tag(ctx, "¡contacto!", 1250, 880, t, T * 0.5, size=44)
    tag(ctx, "dos capas flexibles", 600, 180, t, 0.4, size=40)
    sticker(ctx, "midiendo el voltaje", 1350, 200, t, T * 0.6, style="orange", size=60)

def s22(ctx, t, T):
    bg_warm(ctx, PEACH)
    for i, (name, fn) in enumerate((("uña", lambda x, y: finger(ctx, x, y, 0.4, rot=0.5)),
                                    ("guante", lambda x, y: finger(ctx, x, y, 0.4, glove=(0.55, 0.30, 0.25))),
                                    ("lápiz", None))):
        x = 360 + i * 420; t0 = 0.3 + i * 0.5
        if fn: fn(x, 480 + 6 * math.sin(t * 3 + i))
        else:
            ctx.save(); ctx.translate(x, 480); ctx.rotate(0.4); rrect(ctx, -14, -300, 28, 300, 12); rgb(ctx, (0.75, 0.75, 0.80)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
        if t > t0: stamp(ctx, "SÍ", x, 620, t, t0, size=70, rot=-0.06, color=(0.15, 0.60, 0.30))
        tag(ctx, name, x, 720, t, t0, size=36)
    tag(ctx, "consola Nintendo DS · 2004", 1560, 300, t, T * 0.3, size=34)
    for i, it in enumerate(("menos precisa", "se raya más", "un dedo a la vez")):
        tag(ctx, it, 1560, 480 + i * 110, t, T * 0.5 + i * 0.4, size=38)
    sticker(ctx, "necesita presión", 600, 950, t, T * 0.4, style="orange", size=62)

def s23(ctx, t, T):
    bg_warm(ctx, SAND)
    # pantalla de radar
    ctx.save(); ctx.translate(620, 540)
    ctx.arc(0, 0, 330, 0, 6.283); rgb(ctx, (0.04, 0.16, 0.10)); ctx.fill_preserve(); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    for r in (110, 220): ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.set_line_width(3); rgb(ctx, FIELD, 0.4); ctx.stroke()
    a = t * 1.5
    ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, 330, a - 0.5, a); ctx.close_path(); rgb(ctx, FIELD, 0.25); ctx.fill()
    for k, (bx, by) in enumerate(((120, -80), (-150, 60), (60, 180))):
        ctx.arc(bx, by, 10, 0, 6.283); rgb(ctx, FIELD, 0.6 + 0.4 * math.sin(t * 3 + k)); ctx.fill()
    ctx.restore()
    finger(ctx, 740, 460 + 6 * math.sin(t * 2), 0.5)
    timeline(ctx, ["1965", "1968", "1973", "1994", "2007"], 0 if t < T * 0.6 else 1, t, y=960, x0=1150, x1=1800)
    tag(ctx, "Eric Johnson · Malvern, Inglaterra", 1460, 200, t, 0.5, size=34)
    sticker(ctx, "control del tráfico aéreo", 1460, 420, t, T * 0.6, style="orange", size=50)

def s24(ctx, t, T):
    bg_warm(ctx, SKYB)
    # consola de sala de control con botones en pantalla
    ctx.save(); ctx.translate(720, 560)
    rrect(ctx, -420, -300, 840, 600, 30); rgb(ctx, (0.45, 0.48, 0.55)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -340, -230, 680, 440, 20); rgb(ctx, (0.08, 0.12, 0.18)); ctx.fill()
    for r in range(3):
        for c in range(4):
            on = (r * 4 + c) == int(t * 2) % 12
            rrect(ctx, -300 + c * 160, -190 + r * 140, 130, 100, 12); rgb(ctx, YEL if on else (0.20, 0.45, 0.60)); ctx.fill()
    ctx.restore()
    timeline(ctx, ["1965", "1968", "1973", "1994", "2007"], 2, t, y=960, x0=1250, x1=1800)
    tag(ctx, "CERN · Frank Beck y Bent Stumpe", 1500, 220, t, 0.4, size=34)
    sticker(ctx, "1973", 1500, 420, t, T * 0.55, style="orange", size=90)

def s25(ctx, t, T):
    bg_warm(ctx, SAND)
    rrect(ctx, 360, 220, 760, 560, 20); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    grid(ctx, 400, 260, 680, 480, t, nx=10, ny=7, lw=3, dot=False)
    p = ease(prog(t, 0.6, 2.0))
    ctx.arc(lerp(500, 980, p), lerp(650, 330, p), 16, 0, 6.283); rgb(ctx, ALERT); ctx.fill()
    tag(ctx, "Elograph · 1971", 740, 860, t, 0.4, size=42)
    tag(ctx, "Universidad de Kentucky", 1500, 300, t, 0.8, size=38)
    tag(ctx, "Samuel Hurst y sus estudiantes", 1500, 400, t, 1.2, size=34)
    sticker(ctx, "nace la resistiva", 1500, 640, t, T * 0.6, style="orange", size=60)

def s26(ctx, t, T):
    bg_warm(ctx, LILAC)
    # teléfono de 1994: ladrillo con pantalla verde y lápiz
    ctx.save(); ctx.translate(760, 560); ctx.rotate(-0.05)
    rrect(ctx, -170, -330, 340, 660, 30); rgb(ctx, (0.25, 0.26, 0.30)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -130, -230, 260, 360, 10); rgb(ctx, (0.62, 0.74, 0.55)); ctx.fill()
    for r in range(3):
        for c in range(3): rrect(ctx, -110 + c * 80, -200 + r * 90, 60, 60, 8); rgb(ctx, (0.40, 0.52, 0.36)); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(900 + 10 * math.sin(t * 2), 420); ctx.rotate(0.5); rrect(ctx, -12, -340, 24, 340, 10); rgb(ctx, (0.70, 0.70, 0.75)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
    timeline(ctx, ["1965", "1968", "1973", "1994", "2007"], 3, t, y=960, x0=1250, x1=1800)
    tag(ctx, "IBM Simon · 1994", 1500, 260, t, 0.4, size=42)
    sticker(ctx, "con lápiz", 1500, 480, t, T * 0.5, style="orange", size=80)

def s27(ctx, t, T):
    bg_warm(ctx, MINT)
    z = 1.0 + 0.6 * (0.5 + 0.5 * math.sin(t * 1.4))
    phone(ctx, 700, 560, 1.0, t, inner=lambda c, w, h: photo_screen(c, w, h, t, zoom=z))
    d = 60 + 50 * (z - 1)
    finger(ctx, 700 - d, 560 + d, 0.42, rot=0.6); finger(ctx, 700 + d, 560 - d, 0.42, rot=-0.6)
    timeline(ctx, ["1965", "1968", "1973", "1994", "2007"], 4, t, y=960, x0=1180, x1=1800)
    tag(ctx, "2005 · Apple compra FingerWorks", 1490, 220, t, 0.4, size=34)
    tag(ctx, "Wayne Westerman y John Elias", 1490, 320, t, 0.9, size=32)
    sticker(ctx, "enero de 2007", 1490, 540, t, T * 0.5, style="orange", size=76)

def s28(ctx, t, T):
    bg_warm(ctx, PEACH)
    sq = 0.5 + 0.5 * math.sin(t * 8)
    phone(ctx, 760, 600, 0.95, t, inner=lambda c, w, h: chat_screen(c, w, h, t, n=2))
    finger(ctx, 760, 560 + 14 * sq, 0.6)
    for k in range(3):
        ctx.move_to(620 - k * 30, 360 - k * 30); ctx.line_to(660 - k * 30, 400 - k * 30); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    GUIA.draw(ctx, 1480, 740, 0.75, t, mood="angry", look=(-1, 0), arm_l=-150, arm_r=150, sweat=True)
    stamp(ctx, "ERROR COMÚN", 1480, 240, t, 0.4, size=80, rot=-0.06, color=ALERT)
    sticker(ctx, "apretar no sirve", 760, 120, t, T * 0.55, style="orange", size=70)

def s29(ctx, t, T):
    bg_dark(ctx, t)
    p = ease(prog(t, 0.3, 1.6))
    layer_stack(ctx, 760, 640, p, t, labels=False)
    if p > 0.5:
        for k in range(5):
            rrect(ctx, 440 + k * 140, 820, 60, 30, 6); rgb(ctx, YEL); ctx.fill()
        callout(ctx, 720, 830, 1300, 900, "sensores de fuerza", t, 1.6, size=38)
    card(ctx, 1450, 260, 520, 180, "3D Touch", "2015 · iPhone 6s", PEACH, t, 0.6, size=62)
    card(ctx, 1450, 540, 520, 180, "se va", "desde 2019 · iPhone 11", PAPER, t, T * 0.55, size=62)

def s30(ctx, t, T):
    bg_warm(ctx, SKYB)
    phone(ctx, 700, 560, 1.0, t, inner=lambda c, w, h: chat_screen(c, w, h, t, n=3))
    for k, (dx, dy) in enumerate(((-60, -120), (40, 60), (-20, 180))):
        water_drop(ctx, 700 + dx, 560 + dy + 4 * math.sin(t * 3 + k), 0.6)
        if (t * 2 + k) % 3 < 1: tap_rings(ctx, 700 + dx, 560 + dy, t, col=ALERT, n=2)
    tag(ctx, "toques fantasma", 700, 120, t, 0.6, size=44)
    card(ctx, 1450, 330, 520, 180, "el agua conduce", "y parece un dedo", MINT, t, 0.9, size=52)
    sticker(ctx, "dedos mojados", 1450, 640, t, T * 0.6, style="orange", size=66)

def s31(ctx, t, T):
    bg_dark(ctx, t)
    vals_f = [[0.1, 0.5, 0.2], [0.5, 1.0, 0.6], [0.2, 0.6, 0.2]]
    vals_w = [[0.3, 0.3, 0.3], [0.3, 0.35, 0.3], [0.3, 0.3, 0.3]]
    blob_map(ctx, 260, 300, 140, vals_f, t, centroid=False)
    blob_map(ctx, 1240, 300, 140, vals_w, t, centroid=False)
    tag(ctx, "huella de un dedo", 470, 820, t, 0.4, size=40)
    tag(ctx, "huella de agua", 1450, 820, t, 0.8, size=40)
    draw_text(ctx, "≠", 960, 520, 160, PAPER, LILITA)
    sticker(ctx, "no siempre lo logra", 960, 980, t, T * 0.6, style="orange", size=60)

def s32(ctx, t, T):
    bg_warm(ctx, SNOW)
    snow(ctx, t, 60, 0.6)
    finger(ctx, 460, 560 + 6 * math.sin(t * 2), 0.7, col=(0.88, 0.82, 0.90))
    tag(ctx, "dedos fríos y secos", 460, 160, t, 0.4, size=40)
    ctx.save(); ctx.translate(1400, 560)
    finger(ctx, 0, 0, 0.7, glove=(0.25, 0.30, 0.45))
    ctx.restore()
    for k in range(4):
        ctx.arc(1400 - 30 + k * 20, 540, 8, 0, 6.283); rgb(ctx, YEL); ctx.fill()
    callout(ctx, 1410, 540, 1650, 280, "hilo conductor", t, T * 0.55, size=40)
    sticker(ctx, "guantes especiales", 1400, 960, t, T * 0.6, style="orange", size=62)

def s33(ctx, t, T):
    bg_warm(ctx, SAND)
    # botón de elevador
    ctx.save(); ctx.translate(460, 520)
    rrect(ctx, -170, -300, 340, 600, 24); rgb(ctx, (0.75, 0.77, 0.82)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for i, sym in enumerate(("▲", "▼")):
        on = (int(t) + i) % 2 == 0
        ctx.arc(0, -100 + i * 200, 70, 0, 6.283); rgb(ctx, YEL if on else WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "+" if i == 0 else "−", 0, -100 + i * 200, 70, OUT, LILITA)
    ctx.restore()
    # parrilla de estufa
    ctx.save(); ctx.translate(1000, 560)
    rrect(ctx, -220, -200, 440, 400, 24); rgb(ctx, (0.12, 0.12, 0.14)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for cx, cy in ((-100, -70), (100, 70)): ctx.new_path(); ctx.arc(cx, cy, 70, 0, 6.283); ctx.set_line_width(6); rgb(ctx, (0.9, 0.3, 0.2), 0.5 + 0.4 * math.sin(t * 2)); ctx.stroke()
    ctx.restore()
    # lámpara
    ctx.save(); ctx.translate(1520, 640)
    ctx.move_to(-120, -200); ctx.line_to(120, -200); ctx.line_to(80, -380); ctx.line_to(-80, -380); ctx.close_path(); rgb(ctx, YEL, 0.6 + 0.4 * (int(t) % 2)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-10, -200, 20, 300); rgb(ctx, OUT); ctx.fill(); rrect(ctx, -110, 100, 220, 40, 10); ctx.fill()
    ctx.restore()
    tag(ctx, "elevadores", 460, 900, t, 0.4, size=38); tag(ctx, "estufas", 1000, 900, t, 0.7, size=38); tag(ctx, "lámparas", 1520, 900, t, 1.0, size=38)
    sticker(ctx, "nada que se mueva", 960, 130, t, T * 0.5, style="orange", size=70)

def s34(ctx, t, T):
    s01(ctx, t, T * 2)
    if t > T * 0.5:
        for i, it in enumerate(("ni tu peso", "ni tu calor")):
            ctx.save(); stamp(ctx, it, 400, 560 + i * 140, t, T * 0.5 + i * 0.4, size=56, rot=-0.06, color=ALERT); ctx.restore()

def s35(ctx, t, T):
    bg_warm(ctx, LILAC)
    phone(ctx, 560, 560, 0.85, t, inner=lambda c, w, h: chat_screen(c, w, h, t, n=4))
    ctx.save(); ctx.translate(1360, 560)
    rrect(ctx, -120, -260, 240, 520, 30); rgb(ctx, (0.30, 0.32, 0.38)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -90, -220, 180, 160, 10); rgb(ctx, (0.62, 0.74, 0.55)); ctx.fill()
    for r in range(4):
        for c in range(3): rrect(ctx, -80 + c * 60, -20 + r * 60, 44, 44, 8); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()
    draw_text(ctx, "¿o?", 960, 560, 110, OUT, LILITA)
    sticker(ctx, "te leo en los comentarios", 960, 1000, t, T * 0.5, style="orange", size=56)

def s36(ctx, t, T):
    bg_warm(ctx, YEL)
    GUIA.draw(ctx, 960, 560, 0.85, t, mood="happy", look=(0, 0), arm_l=-150, arm_r=150)
    for i, (w, c) in enumerate((("like", PEACH), ("suscríbete", MINT), ("compártelo", SKYB))):
        card(ctx, 420 + i * 540, 220, 400, 140, w, None, c, t, 0.4 + i * 0.4, size=56)
    sticker(ctx, "nos vemos en el próximo video", 960, 1000, t, T * 0.5, style="orange", size=54)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 37)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
