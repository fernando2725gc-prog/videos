# Apolo 13 (abril de 1970): historia real
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import gauge, thermometer, callout, flow, cold_flakes, outline_box, OUT, WHITE, HEAT, COLD
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_BLOND

SUIT = (0.90, 0.90, 0.87)
LOVELL = Char("lovell", outfit=SUIT, hair=HAIR_BROWN, style="short", skirt=False, shoes=(0.3, 0.3, 0.32))
HAISE = Char("haise", outfit=SUIT, hair=HAIR_DARK, style="short", skirt=False, shoes=(0.3, 0.3, 0.32))
SWIGERT = Char("swigert", outfit=SUIT, hair=HAIR_BLOND, style="short", skirt=False, shoes=(0.3, 0.3, 0.32))
MATT = Char("mattingly", outfit=SUIT, hair=HAIR_BROWN, style="short", skirt=False, glasses=False, shoes=(0.3, 0.3, 0.32))
KRANZ = Char("kranz", outfit=WHITE, hair=HAIR_DARK, style="short", skirt=False, scarf=RED)
ENG1 = Char("eng1", outfit=(0.75, 0.85, 0.95), hair=HAIR_BROWN, style="short", skirt=False, glasses=True, scarf=NAVY)
ENG2 = Char("eng2", outfit=(0.95, 0.92, 0.80), hair=HAIR_DARK, style="short", skirt=False, scarf=RED)
DOC = Char("doc", outfit=WHITE, hair=HAIR_DARK, style="bun", skirt=True, glasses=True)
GOLD = (0.88, 0.70, 0.28); SPACE = (0.03, 0.04, 0.10)
CTRL = (0.20, 0.24, 0.30)

# ------------------------------------------------------------ fondos y piezas
SEA = (0.16, 0.38, 0.55)
def sky(ctx, night=False, storm=False, dawn=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    if storm: g.add_color_stop_rgb(0, 0.10, 0.11, 0.16); g.add_color_stop_rgb(1, 0.22, 0.24, 0.30)
    elif night: g.add_color_stop_rgb(0, 0.03, 0.04, 0.12); g.add_color_stop_rgb(1, 0.12, 0.16, 0.30)
    elif dawn: g.add_color_stop_rgb(0, 0.45, 0.55, 0.75); g.add_color_stop_rgb(1, 0.98, 0.78, 0.60)
    else: g.add_color_stop_rgb(0, 0.45, 0.68, 0.88); g.add_color_stop_rgb(1, 0.85, 0.92, 0.96)
    ctx.set_source(g); ctx.paint()
    if night and not storm:
        rnd = random.Random(2)
        for i in range(120):
            ctx.new_sub_path(); ctx.arc(rnd.random() * W, rnd.random() * 600, rnd.uniform(1, 2.6), 0, 6.283)
        rgb(ctx, PAPER, 0.75); ctx.fill()

def sea(ctx, t, y=760, col=SEA, rough=1.0):
    ctx.rectangle(0, y, W, H - y); rgb(ctx, col); ctx.fill()
    for row in range(4):
        yy = y + 30 + row * 80; ph = t * (1.2 + row * 0.3) * rough
        ctx.move_to(0, yy)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + 14 * rough * math.sin(x / 90 + ph + row))
        ctx.set_line_width(5); rgb(ctx, PAPER, 0.3); ctx.stroke()

def space_bg(ctx, t, camx=0.0):
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, 0.02, 0.03, 0.09); g.add_color_stop_rgb(1, 0.07, 0.08, 0.20)
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(9)
    for i in range(170):
        x = (rnd.random() * W - camx * rnd.uniform(0.2, 1)) % W; y = rnd.random() * H
        a = 0.45 + 0.5 * abs(math.sin(t * rnd.uniform(0.5, 2) + i))
        ctx.new_sub_path(); ctx.arc(x, y, rnd.uniform(0.8, 2.6), 0, 6.283); rgb(ctx, PAPER, a); ctx.fill()

def earth(ctx, x, y, r, t):
    ctx.new_path(); ctx.arc(x, y, r * 1.08, 0, 6.283); rgb(ctx, (0.45, 0.70, 1.0), 0.18); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (0.20, 0.45, 0.80)); ctx.fill()
    ctx.save(); ctx.arc(x, y, r, 0, 6.283); ctx.clip()
    off = (t * r * 0.05) % (2 * r)
    for dx, dy, rw, rh in [(-0.4, -0.3, 0.35, 0.25), (0.3, -0.05, 0.3, 0.45), (-0.2, 0.45, 0.25, 0.2), (0.75, 0.5, 0.2, 0.15)]:
        for sh in (0, -2 * r):
            ctx.save(); ctx.translate(x + dx * r + off + sh, y + dy * r); ctx.scale(rw * r, rh * r); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
            rgb(ctx, (0.30, 0.62, 0.36)); ctx.fill()
    for dx, dy in [(-0.5, 0.1), (0.1, -0.6), (0.4, 0.3)]:
        ctx.save(); ctx.translate(x + dx * r - off * 0.5, y + dy * r); ctx.scale(0.4 * r, 0.07 * r); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        rgb(ctx, WHITE, 0.75); ctx.fill()
    g = cairo.LinearGradient(x - r, 0, x + r, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0.05, 0.75)
    ctx.set_source(g); ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.fill()
    ctx.restore()

def moon_disk(ctx, x, y, r):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (0.78, 0.77, 0.74)); ctx.fill()
    rnd = random.Random(4)
    ctx.save(); ctx.arc(x, y, r, 0, 6.283); ctx.clip()
    for k in range(14):
        a = rnd.random() * 6.283; rr = rnd.random() * r * 0.85; cr = rnd.uniform(0.05, 0.16) * r
        ctx.new_path(); ctx.arc(x + rr * math.cos(a), y + rr * math.sin(a), cr, 0, 6.283); rgb(ctx, (0.62, 0.61, 0.58)); ctx.fill()
    g = cairo.LinearGradient(x - r, 0, x + r, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.6); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); ctx.set_source(g)
    ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.fill(); ctx.restore()

def spacecraft(ctx, x, y, s, t, rot=0.0, lm=True, sm=True, cm=True, damaged=False, dark=False, glow=0.0):
    """pila: modulo lunar (izq) - modulo de mando (cono) - modulo de servicio (cilindro) - tobera"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if sm:
        ctx.new_path(); ctx.move_to(160, -40); ctx.line_to(230, -70); ctx.line_to(230, 70); ctx.line_to(160, 40); ctx.close_path()
        rgb(ctx, (0.35, 0.36, 0.40)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        outline_box(ctx, -20, -75, 180, 150, (0.82, 0.83, 0.86) if not dark else (0.45, 0.46, 0.50), r=6, lw=5)
        for k in range(1, 4):
            ctx.new_path(); ctx.move_to(-20 + k * 45, -75); ctx.line_to(-20 + k * 45, 75); ctx.set_line_width(3); rgb(ctx, OUT, 0.5); ctx.stroke()
        if damaged:
            ctx.new_path(); ctx.move_to(40, -75); ctx.line_to(130, -75); ctx.line_to(120, -20); ctx.line_to(135, 10); ctx.line_to(95, 30); ctx.line_to(60, 5); ctx.line_to(45, -30); ctx.close_path()
            rgb(ctx, (0.08, 0.06, 0.06)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
            for k in range(4):
                ctx.new_path(); ctx.move_to(60 + k * 18, -60 + k * 15); ctx.line_to(75 + k * 18, -30 + k * 10); ctx.set_line_width(4); rgb(ctx, COPPERC); ctx.stroke()
    if cm:
        ctx.new_path(); ctx.move_to(-20, -75); ctx.line_to(-130, -14); ctx.line_to(-130, 14); ctx.line_to(-20, 75); ctx.close_path()
        rgb(ctx, (0.88, 0.88, 0.90) if not dark else (0.45, 0.46, 0.50)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        ctx.new_path(); ctx.rectangle(-75, -28, 20, 16); rgb(ctx, (0.9, 0.85, 0.5) if not dark else (0.15, 0.15, 0.2)); ctx.fill()
        if glow > 0:
            ctx.new_path(); ctx.move_to(-20, -80); ctx.line_to(30, -95); ctx.line_to(30, 95); ctx.line_to(-20, 80); ctx.close_path()
            rgb(ctx, (1, 0.55, 0.15), glow); ctx.fill()
    if lm:
        if cm: outline_box(ctx, -175, -16, 50, 32, (0.70, 0.70, 0.72), r=4, lw=4)
        ctx.save(); ctx.translate(-215, 0)
        outline_box(ctx, -45, -70, 90, 140, GOLD, r=8, lw=5)
        outline_box(ctx, -80, -45, 40, 90, (0.80, 0.78, 0.72), r=6, lw=4)
        for sy in (-1, 1):
            ctx.new_path(); ctx.move_to(-60, sy * 45); ctx.line_to(-110, sy * 95); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
            ctx.new_path(); ctx.arc(-112, sy * 98, 12, 0, 6.283); rgb(ctx, GOLD); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -10, 14, 0, 6.283); rgb(ctx, (0.25, 0.25, 0.30)); ctx.fill()
        ctx.restore()
    ctx.restore()
COPPERC = (0.85, 0.50, 0.25)

def gas_cloud(ctx, x, y, t, amt=1.0, n=14):
    rnd = random.Random(12)
    for k in range(n):
        ph = (t * 0.25 + rnd.random()) % 1
        a = rnd.uniform(-1.2, 0.3); d = 30 + ph * 380 * amt
        ctx.new_path(); ctx.arc(x + d * math.cos(a), y + d * math.sin(a), 18 + ph * 60, 0, 6.283); rgb(ctx, WHITE, 0.55 * (1 - ph) * amt); ctx.fill()

def alarm(ctx, t, a=0.18):
    if (t * 2.5) % 1 < 0.5:
        rgb(ctx, RED, a); ctx.paint()

def shake(ctx, t, t0, dur=0.8, amp=14):
    p = prog(t, t0, t0 + dur)
    if 0 < p < 1:
        ctx.translate(amp * (1 - p) * math.sin(t * 70), amp * (1 - p) * math.cos(t * 55))

def console(ctx, x, y, w, t, red=False, seed=0):
    outline_box(ctx, x - w / 2, y, w, 140, (0.55, 0.57, 0.60), r=10, lw=5)
    for k in range(int(w // 170)):
        sx = x - w / 2 + 30 + k * 170
        outline_box(ctx, sx, y - 120, 140, 110, (0.10, 0.18, 0.16), r=8, lw=5)
        ctx.new_path()
        for i in range(4):
            ln = 30 + 70 * abs(math.sin(i * 1.7 + k + seed + t * 0.7))
            ctx.move_to(sx + 15, y - 100 + i * 24); ctx.line_to(sx + 15 + ln, y - 100 + i * 24)
        ctx.set_line_width(5); rgb(ctx, (1.0, 0.4, 0.3) if red and (t * 3 + k) % 1 < 0.6 else (0.45, 0.9, 0.6)); ctx.stroke()

def big_screen(ctx, x, y, w, h, t, draw=None):
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.05, 0.10, 0.12), r=8, lw=6)
    if draw:
        ctx.save(); ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.clip(); draw(ctx); ctx.restore()

def control_room(ctx, t, red=False):
    rgb(ctx, CTRL); ctx.paint()
    ctx.new_path(); ctx.rectangle(0, 820, W, 260); rgb(ctx, (0.14, 0.16, 0.20)); ctx.fill()

def radio_waves(ctx, x, y, t, ang=0.0, col=PAPER, n=3):
    for k in range(n):
        a = (t * 1.2 + k / n) % 1
        ctx.new_path(); ctx.arc(x, y, 30 + a * 120, ang - 0.6, ang + 0.6); ctx.set_line_width(6); rgb(ctx, col, 1 - a); ctx.stroke()

def quote_card(ctx, s, x, y, t, t0, size=56, col=PAPER, rot=-0.02):
    sp = bubble_sprite(s, size)
    p = back(prog(t, t0, t0 + 0.5))
    if p > 0: sp.blit(ctx, x, y, rot=rot, scale=p)

def rocket(ctx, x, y, s, t, flame=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if flame > 0:
        for k in range(3):
            f = 1 + 0.15 * math.sin(t * 30 + k)
            ctx.new_path(); ctx.move_to(-50 + k * 35, 300); ctx.line_to(-35 + k * 35, 300 + 170 * f * flame); ctx.line_to(-20 + k * 35, 300); ctx.close_path()
            rgb(ctx, (1.0, 0.75, 0.2)); ctx.fill()
    outline_box(ctx, -60, -150, 120, 450, WHITE, r=10, lw=5)
    for yy in (-60, 80, 200):
        ctx.new_path(); ctx.rectangle(-60, yy, 120, 26); rgb(ctx, OUT); ctx.fill()
    ctx.new_path(); ctx.move_to(-60, -150); ctx.line_to(-35, -260); ctx.line_to(35, -260); ctx.line_to(60, -150); ctx.close_path()
    rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-10, -260); ctx.line_to(0, -330); ctx.line_to(10, -260); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    for sx in (-1, 1):
        ctx.new_path(); ctx.move_to(sx * 60, 230); ctx.line_to(sx * 100, 300); ctx.line_to(sx * 60, 300); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    draw_text(ctx, "USA", 0, 20, 34, OUT, ARCHIVO)
    ctx.restore()

def smoke(ctx, x, y, t, amt=1.0):
    rnd = random.Random(21)
    for k in range(22):
        ph = (t * 0.3 + rnd.random()) % 1
        dx = rnd.uniform(-1, 1) * (80 + ph * 500)
        ctx.new_path(); ctx.arc(x + dx, y - ph * 60 + rnd.uniform(-20, 20), 40 + ph * 80, 0, 6.283); rgb(ctx, (0.92, 0.90, 0.86), 0.8 * (1 - ph * 0.6) * amt); ctx.fill()

def clock_face(ctx, x, y, r, hh, mm, label=None):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(12):
        a = k * math.pi / 6
        ctx.new_path(); ctx.move_to(x + (r - 18) * math.cos(a), y + (r - 18) * math.sin(a)); ctx.line_to(x + (r - 6) * math.cos(a), y + (r - 6) * math.sin(a)); ctx.set_line_width(4); ctx.stroke()
    for frac, ln, wd in (((hh % 12 + mm / 60) / 12, 0.5, 10), (mm / 60, 0.78, 6)):
        a = -math.pi / 2 + frac * 2 * math.pi
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + r * ln * math.cos(a), y + r * ln * math.sin(a)); ctx.set_line_width(wd); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, OUT); ctx.stroke()
    if label: draw_text(ctx, label, x, y + r + 60, 64, PAPER, ARCHIVO)

def tv_set(ctx, x, y, s, draw_screen, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -260, -190, 520, 380, WOOD, r=30)
    outline_box(ctx, -220, -160, 360, 300, (0.15, 0.17, 0.18), r=30, lw=6)
    ctx.save(); rrect(ctx, -220, -160, 360, 300, 30); ctx.clip(); ctx.translate(-40, -10); draw_screen(ctx); ctx.restore()
    for k in range(2):
        ctx.new_path(); ctx.arc(200, -90 + k * 90, 22, 0, 6.283); rgb(ctx, WOOD_D); ctx.fill()
    ctx.new_path(); ctx.move_to(-60, -190); ctx.line_to(-140, -300); ctx.move_to(60, -190); ctx.line_to(140, -300); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def trajectory_pts(ex=330, ey=560, mx=1520, my=520):
    pts = []
    for i in range(121):
        u = i / 120
        # ida por arriba, vuelta alrededor de la Luna, regreso por abajo (figura de ocho)
        if u < 0.45:
            v = u / 0.45; x = lerp(ex + 70, mx - 150, v); y = ey - 150 * math.sin(v * math.pi) + (my - ey) * v
        elif u < 0.65:
            v = (u - 0.45) / 0.20; a = math.pi + 0.6 - v * (2 * math.pi - 1.2) * -1
            a = -math.pi * 0.85 + v * math.pi * 1.7
            x = mx + 160 * math.cos(a - math.pi / 2 + math.pi / 2) * -1 * -1; x = mx + 160 * math.sin(a); y = my - 160 * math.cos(a)
        else:
            v = (u - 0.65) / 0.35; x = lerp(mx - 150, ex + 70, v); y = my + 150 * math.sin(v * math.pi) * 1.0 + (ey - my) * v + 30 * (1 - v)
        pts.append((x, y))
    return pts

def draw_path(ctx, pts, p, col=RED, w=7, dash=True):
    n = max(2, int(len(pts) * clamp(p)))
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:n]: ctx.line_to(*q)
    if dash: ctx.set_dash([18, 12])
    ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke(); ctx.set_dash([])
    return pts[n - 1]

def filter_square(ctx, x, y, s, t):
    outline_box(ctx, x - 90 * s, y - 90 * s, 180 * s, 180 * s, (0.80, 0.80, 0.78), r=10 * s, lw=6)
    ctx.new_path()
    for k in range(5):
        ctx.move_to(x - 70 * s, y - 60 * s + k * 30 * s); ctx.line_to(x + 70 * s, y - 60 * s + k * 30 * s)
    ctx.set_line_width(4); rgb(ctx, OUT, 0.5); ctx.stroke()

def round_hole(ctx, x, y, r):
    ctx.new_path(); ctx.arc(x, y, r + 26, 0, 6.283); rgb(ctx, GOLD); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (0.10, 0.10, 0.12)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def tape_roll(ctx, x, y, s):
    ctx.new_path(); ctx.arc(x, y, 70 * s, 0, 6.283); rgb(ctx, (0.62, 0.64, 0.66)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 38 * s, 0, 6.283); rgb(ctx, (0.85, 0.75, 0.55)); ctx.fill_preserve(); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 26 * s, 0, 6.283); rgb(ctx, (0.25, 0.22, 0.25)); ctx.fill()

def plastic_bag(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-80, -90); ctx.curve_to(-100, 0, -90, 80, -70, 100); ctx.line_to(70, 100); ctx.curve_to(90, 80, 100, 0, 80, -90); ctx.close_path()
    rgb(ctx, (0.85, 0.92, 0.98), 0.75); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke(); ctx.restore()

def hose(ctx, x, y, s, t):
    ctx.new_path(); ctx.move_to(x, y)
    for i in range(1, 12): ctx.line_to(x + i * 22 * s, y + 30 * s * math.sin(i * 0.8 + t))
    ctx.set_line_width(26 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, OUT); ctx.stroke_preserve()
    ctx.set_line_width(18 * s); rgb(ctx, (0.30, 0.45, 0.70)); ctx.stroke()

def cardboard(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    outline_box(ctx, -110 * s, -70 * s, 220 * s, 140 * s, (0.82, 0.66, 0.45), r=4, lw=5)
    draw_text(ctx, "PLAN DE VUELO", 0, 0, 24 * s, OUT, ARCHIVO); ctx.restore()

def adapter(ctx, x, y, s, t):
    filter_square(ctx, x - 40 * s, y, s, t)
    plastic_bag(ctx, x + 140 * s, y, 1.1 * s)
    for k in range(4):
        ctx.new_path(); ctx.rectangle(x + (30 + k * 50) * s, y - 110 * s, 34 * s, 220 * s); rgb(ctx, (0.62, 0.64, 0.66), 0.95); ctx.fill()
    hose(ctx, x + 230 * s, y + 20 * s, s, t)

def parachute(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 120, math.pi, 2 * math.pi); ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    for k in range(1, 4):
        ctx.new_path(); ctx.move_to(-120 + k * 60, 0); ctx.line_to(-120 + k * 60, -110 + abs(k - 2) * 25); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def capsule(ctx, x, y, s, rot=0.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if glow > 0:
        for k in range(3):
            ctx.new_path(); ctx.move_to(-80, 60 + k * 10); ctx.curve_to(-140, 200 + k * 60, 140, 200 + k * 60, 80, 60 + k * 10); ctx.close_path()
            rgb(ctx, (1.0, 0.45 + 0.15 * k, 0.1), glow * (0.6 - k * 0.15)); ctx.fill()
    ctx.new_path(); ctx.move_to(-25, -70); ctx.line_to(25, -70); ctx.line_to(80, 50); ctx.line_to(-80, 50); ctx.close_path()
    rgb(ctx, (0.85, 0.85, 0.88)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.save(); ctx.translate(0, 50); ctx.scale(1, 0.25); ctx.arc(0, 0, 82, 0, math.pi); ctx.restore(); rgb(ctx, (0.45, 0.32, 0.20)); ctx.fill()
    ctx.restore()

def cabin(ctx, t, cold=0.0, dark=0.0):
    rgb(ctx, lerp_c((0.40, 0.42, 0.46), (0.22, 0.26, 0.34), cold)); ctx.paint()
    for k in range(6):
        outline_box(ctx, 120 + k * 290, 60, 230, 160, (0.30, 0.32, 0.36), r=10, lw=4)
        for i in range(6):
            on = ((int(t * 2) + i + k) % 4) != 0 and dark < 0.5
            ctx.new_path(); ctx.arc(150 + k * 290 + i * 34, 110, 9, 0, 6.283); rgb(ctx, (0.95, 0.8, 0.3) if on else (0.2, 0.2, 0.22)); ctx.fill()
        ctx.new_path(); ctx.rectangle(150 + k * 290, 150, 170, 40); rgb(ctx, (0.15, 0.17, 0.2)); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 900, W, 180); rgb(ctx, (0.25, 0.27, 0.30)); ctx.fill()
    if dark > 0: rgb(ctx, (0.02, 0.03, 0.08), dark * 0.5); ctx.paint()

def window_frame(ctx, x, y, r):
    ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.arc_negative(x, y, r, 6.283, 0); rgb(ctx, (0.30, 0.32, 0.36)); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.set_line_width(26); rgb(ctx, OUT); ctx.stroke()
    for k in range(8):
        a = k * math.pi / 4
        ctx.new_path(); ctx.arc(x + (r + 40) * math.cos(a), y + (r + 40) * math.sin(a), 10, 0, 6.283); rgb(ctx, GRAY); ctx.fill()

def counter(ctx, x, y, value, label, size=150, color=PAPER):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    draw_text(ctx, label, x, y + size * 0.7, size * 0.3, color, RUBIK)

def card_box(ctx, x, y, w, h, title, col, t, t0, size=48):
    s = back(prog(t, t0, t0 + 0.45))
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 22); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -h / 2, w, h, col, r=22)
    lines = title.split("\n")
    for i, ln in enumerate(lines):
        draw_text(ctx, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.1 + 4, size, OUT, LILITA)
    ctx.restore()

def virus(ctx, x, y, r, t, col=(0.85, 0.35, 0.45)):
    ctx.new_path()
    for k in range(8):
        a = k * math.pi / 4 + t * 0.5
        ctx.move_to(x + r * math.cos(a), y + r * math.sin(a)); ctx.line_to(x + (r + 18) * math.cos(a), y + (r + 18) * math.sin(a))
    ctx.set_line_width(5); rgb(ctx, col); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, col); ctx.fill()

def people_row(ctx, x0, y, n, s, t, gap=150, cheer=False):
    cols = [(0.75, 0.85, 0.95), (0.95, 0.92, 0.80), WHITE, (0.85, 0.90, 0.78)]
    for k in range(n):
        ch = [ENG1, ENG2, KRANZ, ENG1][k % 4]
        arm = (-150 + 20 * math.sin(t * 6 + k)) if cheer else None
        ch.draw(ctx, x0 + k * gap, y + (abs(math.sin(t * 5 + k)) * -20 if cheer else 0), s, t + k, "happy" if cheer else "neutral",
                arm_l=(150 - 20 * math.sin(t * 6 + k)) if cheer else None, arm_r=arm)

def seconds_counter(ctx, x, y, secs, label):
    outline_box(ctx, x - 200, y - 70, 400, 140, (0.08, 0.10, 0.12), r=14)
    draw_text(ctx, f"{int(secs) // 60:02d}:{int(secs) % 60:02d}", x, y + 4, 90, (1.0, 0.35, 0.3), ARCHIVO)
    draw_text(ctx, label, x, y + 110, 36, PAPER, LILITA)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    ctx.save(); shake(ctx, t, 1.0, 1.4, 22)
    space_bg(ctx, t, t * 10)
    earth(ctx, 1650, 820, 150, t)
    spacecraft(ctx, 860, 500, 1.35, t, rot=0.06 * math.sin(t * 0.8))
    if t > 1.0:
        flash(ctx, 0.6 * (1 - prog(t, 1.0, 1.4)))
        gas_cloud(ctx, 1010, 430, t, amt=ease(prog(t, 1.0, 3.0)))
    ctx.restore()
    if t > 1.2: alarm(ctx, t)
    tag(ctx, "13 de abril de 1970", 330, 110, t, 0.3, size=42)
    sticker(ctx, "¡BANG!", 1250, 230, t, 1.05, style="orange", size=110, rot=0.08)
    sticker(ctx, "alarmas", 380, 900, t, T * 0.6, size=70, rot=-0.04)

def s02(ctx, t, T):
    space_bg(ctx, t, t * 6)
    spacecraft(ctx, 760, 560, 1.9, t, rot=0.03 * math.sin(t))
    gas_cloud(ctx, 1000, 460, t, amt=1.0, n=22)
    tag(ctx, "a más de 300.000 km de la Tierra", 960, 110, t, 0.3, size=40)
    sticker(ctx, "¡oxígeno!", 1450, 330, t, T * 0.35, style="orange", size=96, rot=0.05)
    sticker(ctx, "aire y electricidad", 1400, 900, t, T * 0.65, size=62, rot=-0.03)

def s03(ctx, t, T):
    control_room(ctx, t)
    console(ctx, 960, 860, 1500, t, seed=3)
    s = back(prog(t, 0.3, 0.8))
    if s > 0:
        ctx.save(); ctx.translate(960, 430); ctx.scale(s, s)
        outline_box(ctx, -520, -170, 1040, 340, PAPER, r=30)
        draw_text(ctx, "\"Houston, tenemos un...\"", 0, -20, 74, OUT, LILITA)
        draw_text(ctx, "?", 420, 90, 120, ORANGE, ARCHIVO)
        ctx.restore()
    for k, (qx, qy) in enumerate([(300, 220), (1650, 220), (260, 640), (1680, 640)]):
        if t > 0.8 + k * 0.2: draw_text(ctx, "?", qx, qy + 10 * math.sin(t * 3 + k), 110, ORANGE, ARCHIVO)
    sticker(ctx, "quédate hasta el final", 960, 760, t, T * 0.45, style="orange", size=66, rot=-0.03)

def s04(ctx, t, T):
    space_bg(ctx, t, t * 8)
    moon_disk(ctx, 1500, 380, 230)
    earth(ctx, 330, 820, 170, t)
    s = back(prog(t, 0.2, 0.7))
    ctx.save(); ctx.translate(900, 470); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 230, 0, 6.283); rgb(ctx, NAVY); ctx.fill_preserve(); ctx.set_line_width(14); rgb(ctx, GOLD); ctx.stroke()
    draw_text(ctx, "APOLO", 0, -50, 96, PAPER, ARCHIVO)
    draw_text(ctx, "13", 0, 70, 150, GOLD, ARCHIVO)
    ctx.restore()
    stamp(ctx, "HISTORIA REAL", 900, 860, t, T * 0.4, size=74, rot=-0.06)

def s05(ctx, t, T):
    bg_room(ctx, 0, floor_y=900)
    def scr(c):
        rgb(c, (0.55, 0.57, 0.58)); c.paint()
        if t < T * 0.5:
            c.new_path(); c.rectangle(-200, 60, 400, 120); rgb(c, (0.78, 0.78, 0.76)); c.fill()
            c.new_path(); c.arc(0, 30, 26, 0, 6.283); rgb(c, WHITE); c.fill()
            c.new_path(); c.rectangle(-12, 50, 24, 60); c.fill()
        else:
            rnd = random.Random(int(t * 12))
            for i in range(240):
                c.new_path(); c.rectangle(rnd.uniform(-200, 200), rnd.uniform(-160, 160), 6, 4); rgb(c, WHITE if rnd.random() > 0.5 else OUT); c.fill()
    tv_set(ctx, 760, 560, 1.2, scr, t)
    tag(ctx, "julio de 1969 · Apolo 11", 760, 160, t, 0.3, size=42)
    sticker(ctx, "ya era rutina", 1500, 420, t, T * 0.45, style="orange", size=72, rot=0.04)
    sticker(ctx, "sin transmisión", 1500, 640, t, T * 0.65, size=58, rot=-0.03)

def s06(ctx, t, T):
    bg_room(ctx, 0, floor_y=960)
    spotlight(ctx, 960, 0, width=1500, length=1000, alpha=0.15)
    for i, (ch, name, x) in enumerate(((HAISE, "Fred Haise", 480), (LOVELL, "Jim Lovell", 960), (MATT, "Ken Mattingly", 1440))):
        s = back(prog(t, 0.3 + i * 0.4, 0.8 + i * 0.4))
        if s <= 0: continue
        ch.draw(ctx, x, 690 + (1 - s) * 400, 1.05, t + i, "happy" if i == 1 else "neutral")
        tag(ctx, name, x, 300, t, 0.5 + i * 0.4, size=42)
    sticker(ctx, "comandante", 960, 170, t, T * 0.5, style="orange", size=60, rot=-0.03)

def s07(ctx, t, T):
    bg_room(ctx, 0, floor_y=960, wall=(0.30, 0.42, 0.50))
    MATT.draw(ctx, 620, 690, 1.05, t, "surprised" if t > T * 0.5 else "neutral", look=(1, 0))
    DOC.draw(ctx, 1220, 690, 1.0, t, "neutral", look=(-1, 0), arm_l=-70, flip=True)
    outline_box(ctx, 1000, 520, 120, 160, PAPER, r=8, lw=5)
    for k in range(5):
        virus(ctx, 900 + 70 * math.sin(k * 2 + t), 330 + k * 30 + 20 * math.cos(k + t * 1.5), 18, t + k)
    tag(ctx, "3 días antes del despegue", 960, 110, t, 0.3, size=40)
    sticker(ctx, "rubéola", 360, 260, t, T * 0.3, style="orange", size=86, rot=-0.05)
    sticker(ctx, "sin defensas", 1560, 260, t, T * 0.65, size=62, rot=0.04)

def s08(ctx, t, T):
    bg_room(ctx, 0, floor_y=960)
    a = 1 - 0.7 * ease(prog(t, 0.6, 1.6))
    MATT.draw(ctx, 560, 690, 1.0, t, "sad", alpha=a)
    p = ease(prog(t, 1.2, 2.2))
    SWIGERT.draw(ctx, lerp(2200, 1300, p), 690, 1.05, t, "determined", walk=t if p < 1 else 0)
    tag(ctx, "Jack Swigert", 1300, 300, t, 2.2, size=44)
    stamp(ctx, "REEMPLAZO", 960, 180, t, T * 0.4, size=80, rot=-0.08)
    sticker(ctx, "nunca se enfermó", 560, 1000, t, T * 0.7, style="orange", size=56, rot=0.03)

def s09(ctx, t, T):
    sky(ctx)
    p = ease_io(prog(t, 0.8, T))
    ctx.new_path(); ctx.rectangle(0, 900 + p * 300, W, 300); rgb(ctx, (0.45, 0.55, 0.40)); ctx.fill()
    smoke(ctx, 800, 960 + p * 300, t, amt=1.0)
    rocket(ctx, 800, 520 - p * 250, 1.05, t, flame=1.0 if t > 0.4 else 0)
    clock_face(ctx, 1450, 440, 170, 13, 13)
    draw_text(ctx, "13:13", 1450, 700, 90, OUT, ARCHIVO)
    tag(ctx, "11 de abril de 1970 · Florida", 800, 110, t, 0.2, size=40)
    sticker(ctx, "hora de Houston", 1450, 830, t, T * 0.4, style="orange", size=58, rot=0.03)
    sticker(ctx, "¿mal agüero?", 1500, 180, t, T * 0.7, size=60, rot=-0.04)

def s10(ctx, t, T):
    space_bg(ctx, t)
    p = ease_io(prog(t, 0.5, 2.0))
    ctx.save(); ctx.translate(960, 520); ctx.scale(1.6, 1.6)
    ctx.save(); ctx.translate(-120 * p, 0); spacecraft(ctx, 0, 0, 1, t, sm=False, cm=False); ctx.restore()
    spacecraft(ctx, 0, 0, 1, t, lm=False, sm=False)
    ctx.save(); ctx.translate(120 * p, 0); spacecraft(ctx, 0, 0, 1, t, lm=False, cm=False); ctx.restore()
    ctx.restore()
    callout(ctx, 960 - 120 * 1.6 - 215 * 1.6 * 1, 420, 330, 230, "Aquarius (módulo lunar)", t, T * 0.25, size=36, color=GOLD)
    callout(ctx, 960 - 120, 520, 900, 860, "Odyssey (módulo de mando)", t, T * 0.45, size=36, color=COLD)
    callout(ctx, 960 + 120 * 1.6 + 120, 470, 1550, 230, "módulo de servicio", t, T * 0.65, size=36)
    sticker(ctx, "oxígeno y energía", 1550, 900, t, T * 0.8, style="orange", size=56, rot=0.03)

def s11(ctx, t, T):
    cabin(ctx, t)
    LOVELL.draw(ctx, 620, 640 + 15 * math.sin(t * 1.3), 1.0, t, "happy", arm_r=-120, tilt=0.1 * math.sin(t))
    HAISE.draw(ctx, 1000, 610 + 15 * math.sin(t * 1.1 + 1), 0.95, t + 1, "happy", arm_l=110)
    outline_box(ctx, 1380, 520, 200, 130, (0.25, 0.27, 0.30), r=12)
    ctx.new_path(); ctx.arc(1380, 585, 40, 0, 6.283); rgb(ctx, (0.1, 0.1, 0.12)); ctx.fill()
    if (t % 1.0) < 0.6:
        ctx.new_path(); ctx.arc(1560, 545, 14, 0, 6.283); rgb(ctx, RED); ctx.fill()
    draw_text(ctx, "EN VIVO", 1480, 690, 40, PAPER, ARCHIVO)
    if t > T * 0.55: radio_waves(ctx, 1700, 380, t, ang=math.pi)
    sticker(ctx, "días tranquilos", 480, 320, t, T * 0.15, size=64, rot=-0.04)
    sticker(ctx, "agitar los tanques", 1450, 300, t, T * 0.6, style="orange", size=60, rot=0.04)

def s12(ctx, t, T):
    ctx.save(); shake(ctx, t, 1.4, 1.2, 20)
    cabin(ctx, t, dark=0.3 if t > 1.4 else 0)
    outline_box(ctx, 1150, 420, 420, 300, (0.30, 0.32, 0.36), r=14)
    on = t > 1.2
    ctx.new_path(); ctx.rectangle(1340, 520, 40, 100); rgb(ctx, OUT); ctx.fill()
    ctx.new_path(); ctx.move_to(1360, 570); ctx.line_to(1360 + (30 if on else -30), 500); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, GRAY); ctx.stroke()
    SWIGERT.draw(ctx, 820, 660, 1.05, t, "scared" if t > 1.5 else "neutral", look=(1, 0), arm_r=-80 if t < 1.5 else -40)
    ctx.restore()
    if 1.4 < t < 1.8: flash(ctx, 0.7 * (1 - prog(t, 1.4, 1.8)))
    if t > 1.6: alarm(ctx, t, 0.12)
    sticker(ctx, "un interruptor", 1360, 300, t, 0.4, size=60, rot=0.03)
    quote_card(ctx, "\"Houston, hemos tenido un problema aquí\"", 960, 960, t, T * 0.45, size=46)

def s13(ctx, t, T):
    rgb(ctx, (0.12, 0.13, 0.16)); ctx.paint()
    p = ease(prog(t, 0.8, T * 0.8))
    ctx.new_path()
    gauge(ctx, 520, 560, 220, 0.85 * (1 - p), "", color=COLD)
    draw_text(ctx, "OXÍGENO", 520, 640, 56, PAPER, LILITA)
    ctx.new_path(); gauge(ctx, 1400, 560, 220, 0.9 * (1 - p * 0.9), "", color=MUSTARD)
    draw_text(ctx, "ENERGÍA", 1400, 640, 56, PAPER, LILITA)
    alarm(ctx, t, 0.10)
    tag(ctx, "tanque de oxígeno 2: explotó", 960, 160, t, 0.4, size=42)
    sticker(ctx, "se quedaban sin todo", 960, 880, t, T * 0.55, style="orange", size=66, rot=-0.03)

def s14(ctx, t, T):
    control_room(ctx, t)
    def scr(c):
        rgb(c, (0.05, 0.12, 0.14)); c.paint()
        pts = trajectory_pts(560, 330, 1360, 320)
        draw_path(c, pts[:50], 1, (0.45, 0.9, 0.6), w=5)
    big_screen(ctx, 960, 290, 1100, 420, t, scr)
    console(ctx, 600, 860, 760, t, red=True, seed=1); console(ctx, 1400, 860, 760, t, red=True, seed=5)
    KRANZ.draw(ctx, 960, 760, 0.85, t, "determined", arm_r=-30, arm_l=20)
    tag(ctx, "Gene Kranz, director de vuelo", 420, 640, t, 0.4, size=34)
    stamp(ctx, "SIN ALUNIZAJE", 960, 300, t, T * 0.3, size=86, rot=-0.08)
    sticker(ctx, "traerlos con vida", 1560, 600, t, T * 0.6, style="orange", size=60, rot=0.04)

def s15(ctx, t, T):
    space_bg(ctx, t, t * 5)
    p = prog(t, T * 0.45, T * 0.65)
    spacecraft(ctx, 1060, 520, 2.0, t, dark=p > 0.5)
    for k in range(3):
        ph = clamp((t - 0.8 - k * 0.5) / 1.6)
        if 0 < ph < 1:
            x = lerp(1060 - 70 * 2, 1060 - 215 * 2, ease_io(ph))
            ctx.new_path(); ctx.arc(x, 500, 18, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(860, 330); ctx.line_to(700, 330); ctx.set_line_width(10); rgb(ctx, PAPER); ctx.stroke()
    ctx.new_path(); ctx.move_to(680, 330); ctx.line_to(710, 305); ctx.line_to(710, 355); ctx.close_path(); ctx.fill()
    tag(ctx, "Aquarius", 630, 760, t, 0.4, size=42)
    tag(ctx, "Odyssey: apagado", 1060, 760, t, T * 0.6, size=40)
    sticker(ctx, "bote salvavidas", 600, 180, t, T * 0.3, style="orange", size=84, rot=-0.04)

def s16(ctx, t, T):
    bg_plain(ctx, t * 3)
    card_box(ctx, 520, 400, 560, 300, "hecho para\n2 personas · 2 días", PAPER, t, 0.3, size=52)
    if t > T * 0.35:
        p = ease(prog(t, T * 0.35, T * 0.45))
        ctx.new_path(); ctx.move_to(270, 270); ctx.line_to(270 + 500 * p, 270 + 260 * p); ctx.set_line_width(14); rgb(ctx, RED); ctx.stroke()
    card_box(ctx, 1400, 400, 560, 300, "ahora:\n3 personas · casi 4 días", (0.99, 0.80, 0.45), t, T * 0.45, size=52)
    energy(ctx, 750, 820, lerp(1.0, 0.25, ease(prog(t, 1.0, T))))
    sticker(ctx, "cada gota cuenta", 960, 1000, t, T * 0.7, style="orange", size=56, rot=-0.02)

def s17(ctx, t, T):
    space_bg(ctx, t)
    earth(ctx, 330, 560, 110, t); moon_disk(ctx, 1520, 520, 90)
    pts = trajectory_pts()
    end = draw_path(ctx, pts, prog(t, 0.5, T - 0.5))
    spacecraft(ctx, end[0], end[1], 0.22, t)
    tag(ctx, "Tierra", 330, 740, t, 0.3, size=36); tag(ctx, "Luna", 1520, 680, t, 0.5, size=36)
    sticker(ctx, "como una honda", 960, 160, t, T * 0.4, style="orange", size=78, rot=-0.03)
    sticker(ctx, "rodear la Luna", 960, 950, t, T * 0.6, size=56, rot=0.03)

def s18(ctx, t, T):
    space_bg(ctx, t, t * 15)
    moon_disk(ctx, 700, 560, 420)
    p = ease_io(prog(t, 0.3, T * 0.7))
    spacecraft(ctx, lerp(1300, 600, p), lerp(250, 160, p), 0.45, t)
    earth(ctx, 1700, 900, 60, t)
    v = int(400000 * ease(prog(t, 1.0, T * 0.6)))
    counter(ctx, 1490, 480, f"{v:,}".replace(",", ".") + " km", "de la Tierra", size=110)
    tag(ctx, "15 de abril de 1970", 1450, 200, t, 0.3, size=40)
    stamp(ctx, "RÉCORD", 1450, 760, t, T * 0.65, size=90, rot=-0.08)

def s19(ctx, t, T):
    cabin(ctx, t, cold=0.4, dark=0.4)
    h = ease(prog(t, 0.5, T))
    rgb(ctx, (0.55, 0.60, 0.40), 0.25 * h); ctx.paint()
    LOVELL.draw(ctx, 500, 660, 0.95, t, "sad" if h > 0.4 else "neutral", tilt=-0.1)
    HAISE.draw(ctx, 820, 680, 0.9, t + 1, "hurt" if h > 0.5 else "neutral")
    SWIGERT.draw(ctx, 1120, 660, 0.95, t + 2, "sad" if h > 0.4 else "neutral", tilt=0.1)
    gauge(ctx, 1600, 560, 170, 0.15 + 0.75 * h, "CO2", color=RED)
    sticker(ctx, "dióxido de carbono", 960, 180, t, T * 0.3, style="orange", size=72, rot=-0.03)
    sticker(ctx, "invisible", 1600, 780, t, T * 0.6, size=58, rot=0.04)

def s20(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.20, 0.24, 0.36))
    round_hole(ctx, 1300, 540, 120)
    p = ease_io(prog(t, 0.6, 2.0))
    x = lerp(400, 1150, p) + (8 * math.sin(t * 30) if p >= 1 else 0)
    filter_square(ctx, x, 540, 1.3, t)
    tag(ctx, "módulo de mando: cuadrado", 520, 860, t, 0.4, size=36)
    tag(ctx, "módulo lunar: redondo", 1300, 860, t, 0.8, size=36)
    stamp(ctx, "NO ENCAJA", 960, 220, t, 2.2, size=96, rot=-0.08)

def s21(ctx, t, T):
    bg_plain(ctx, t * 2, color=(0.30, 0.34, 0.42))
    outline_box(ctx, 260, 470, 1400, 420, WOOD, r=20)
    items = [lambda: plastic_bag(ctx, 480, 640, 1.0, -0.1), lambda: cardboard(ctx, 800, 620, 1.1, 0.06),
             lambda: hose(ctx, 1010, 700, 1.0, t), lambda: tape_roll(ctx, 1480, 640, 1.2)]
    for i, f in enumerate(items):
        if t > 0.5 + i * 0.5: f()
    ENG1.draw(ctx, 520, 360, 0.6, t, "determined", arm_r=-60)
    ENG2.draw(ctx, 1400, 360, 0.6, t + 1, "neutral", arm_l=60)
    tag(ctx, "Houston", 960, 110, t, 0.3, size=40)
    sticker(ctx, "solo lo que había a bordo", 960, 980, t, T * 0.55, style="orange", size=60, rot=-0.02)

def s22(ctx, t, T):
    space_bg(ctx, t)
    spacecraft(ctx, 1500, 280, 0.6, t, dark=True)
    radio_waves(ctx, 1200, 380, t, ang=-0.4)
    adapter(ctx, 640, 560, 1.4, t)
    gauge(ctx, 1500, 760, 150, lerp(0.9, 0.2, ease(prog(t, T * 0.4, T))), "CO2", color=RED)
    sticker(ctx, "paso por paso", 500, 200, t, T * 0.2, size=62, rot=-0.04)
    sticker(ctx, "¡funcionó!", 640, 920, t, T * 0.65, style="orange", size=84, rot=0.03)

def s23(ctx, t, T):
    cabin(ctx, t, cold=1.0, dark=0.6)
    thermometer(ctx, 1640, 520, lerp(20, 3, ease(prog(t, 0.5, T * 0.7))), vmin=-10, vmax=30, h=420)
    for k in range(16):
        ph = (t * 0.2 + k * 0.13) % 1
        ctx.new_path(); ctx.arc(150 + k * 85, 300 + ph * 500, 6, 0, 6.283); rgb(ctx, (0.6, 0.8, 1.0), 0.8); ctx.fill()
    sh = 3 * math.sin(t * 40)
    LOVELL.draw(ctx, 600 + sh, 660, 0.95, t, "sad", arm_l=-40, arm_r=40)
    HAISE.draw(ctx, 980 - sh, 680, 0.9, t + 1, "hurt", arm_l=-40, arm_r=40)
    cold_flakes(ctx, 800, 300, t, n=10, spread=500)
    sticker(ctx, "casi congelados", 800, 170, t, T * 0.35, style="orange", size=70, rot=-0.03)

def s24(ctx, t, T):
    bg_room(ctx, 0, floor_y=960, wall=(0.25, 0.30, 0.42))
    gx, gy = 560, 600
    ctx.new_path(); ctx.move_to(gx - 120, gy - 200); ctx.line_to(gx - 95, gy + 200); ctx.line_to(gx + 95, gy + 200); ctx.line_to(gx + 120, gy - 200); ctx.close_path()
    rgb(ctx, (0.85, 0.93, 0.99), 0.85); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    lvl = lerp(150, 30, ease(prog(t, 0.4, T * 0.6)))
    ctx.new_path(); ctx.rectangle(gx - 95, gy + 200 - lvl, 190, lvl); rgb(ctx, (0.35, 0.65, 0.95)); ctx.fill()
    HAISE.draw(ctx, 1250, 690, 1.05, t, "hurt", tilt=-0.08)
    thermometer(ctx, 1600, 420, lerp(36.5, 39, ease(prog(t, T * 0.4, T))), vmin=34, vmax=41, h=300)
    tag(ctx, "Fred Haise", 1250, 280, t, 0.4, size=42)
    sticker(ctx, "agua racionada", 560, 200, t, T * 0.2, style="orange", size=72, rot=-0.04)
    sticker(ctx, "fiebre", 1250, 980, t, T * 0.6, size=62, rot=0.03)

def s25(ctx, t, T):
    cabin(ctx, t)
    rgb(ctx, (0.10, 0.20, 0.35), 0.35); ctx.paint()
    MATT.draw(ctx, 700, 680, 1.05, t, "determined", look=(1, -0.3), arm_r=-110)
    for k in range(3):
        card_box(ctx, 1200 + k * 40, 460 + k * 40, 380, 260, f"PASO {k + 1}", PAPER, t, 0.6 + k * 0.5, size=56)
    tag(ctx, "Ken Mattingly · Houston", 700, 300, t, 0.3, size=40)
    sticker(ctx, "desde tierra", 1300, 880, t, T * 0.4, style="orange", size=70, rot=0.03)
    sticker(ctx, "poca energía", 400, 980, t, T * 0.65, size=56, rot=-0.03)

def s26(ctx, t, T):
    space_bg(ctx, t)
    p = ease_io(prog(t, 0.5, T * 0.7))
    earth(ctx, 960 + lerp(220, 0, p), 540 + lerp(-120, 0, p), 260, t)
    ctx.new_path(); ctx.move_to(960, 140); ctx.line_to(960, 940); ctx.move_to(560, 540); ctx.line_to(1360, 540)
    ctx.set_line_width(3); rgb(ctx, (0.6, 1.0, 0.6), 0.9); ctx.stroke()
    window_frame(ctx, 960, 540, 420)
    tag(ctx, "Jim Lovell", 260, 160, t, 0.3, size=40)
    sticker(ctx, "a mano", 1650, 300, t, T * 0.35, style="orange", size=84, rot=0.05)
    sticker(ctx, "el borde de la Tierra", 1600, 900, t, T * 0.6, size=50, rot=-0.03)

def s27(ctx, t, T):
    space_bg(ctx, t, t * 6)
    p = ease(prog(t, 0.5, T))
    earth(ctx, 300, 880, 200, t)
    spacecraft(ctx, 760, 520, 1.3, t, sm=False)
    ctx.save(); ctx.translate(lerp(0, 600, p), lerp(0, -80, p)); ctx.rotate(0)
    spacecraft(ctx, 760, 520, 1.3, t, rot=0.3 * p, lm=False, cm=False, damaged=True)
    ctx.restore()
    tag(ctx, "17 de abril de 1970", 330, 110, t, 0.3, size=40)
    sticker(ctx, "¡le falta un lado!", 1450, 230, t, T * 0.5, style="orange", size=72, rot=0.04)

def s28(ctx, t, T):
    space_bg(ctx, t, t * 6)
    p = ease(prog(t, 0.8, T))
    earth(ctx, 1500, 1100, 420, t)
    spacecraft(ctx, 1000, 460, 1.3, t, lm=False, sm=False)
    ctx.save(); ctx.translate(-lerp(0, 450, p), lerp(0, 200, p))
    spacecraft(ctx, 1000, 460, 1.3, t, rot=-0.4 * p, cm=False, sm=False)
    ctx.restore()
    sticker(ctx, "adiós, Aquarius", 600, 200, t, T * 0.4, style="orange", size=80, rot=-0.04)

def s29(ctx, t, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.05, 0.15); g.add_color_stop_rgb(1, 0.45, 0.30, 0.40)
    ctx.set_source(g); ctx.paint()
    capsule(ctx, 620, 420 + 10 * math.sin(t * 20), 1.5, rot=0.3, glow=0.6 + 0.3 * math.sin(t * 9))
    seconds_counter(ctx, 1400, 420, t, "silencio de radio")
    sticker(ctx, "silencio", 1400, 760, t, T * 0.3, style="orange", size=84, rot=0.03)
    sticker(ctx, "más de lo normal", 600, 940, t, T * 0.6, size=58, rot=-0.03)

def s30(ctx, t, T):
    sky(ctx)
    sea(ctx, t, 820)
    p = ease_io(prog(t, 0.3, T * 0.6))
    y = lerp(320, 760, p)
    for k, dx in enumerate((-150, 0, 150)):
        parachute(ctx, 900 + dx, y - 330 - (40 if k == 1 else 0), 0.9, [RED, WHITE, RED][k])
        ctx.new_path(); ctx.move_to(900 + dx, y - 330); ctx.line_to(900, y - 70); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    capsule(ctx, 900, y, 0.9)
    if p >= 1:
        for k in range(8):
            ph = (t * 1.2 + k / 8) % 1
            ctx.new_path(); ctx.arc(900 + (k - 3.5) * 40, 800 - ph * 80, 10, 0, 6.283); rgb(ctx, WHITE, 1 - ph); ctx.fill()
    outline_box(ctx, 1400, 700, 420, 90, GRAY, r=6)
    tag(ctx, "océano Pacífico · cerca de Samoa", 960, 110, t, 0.3, size=40)
    tag(ctx, "portaaviones Iwo Jima", 1610, 640, t, T * 0.5, size=34)
    sticker(ctx, "¡a salvo!", 400, 400, t, T * 0.6, style="orange", size=96, rot=-0.05)

def s31(ctx, t, T):
    bg_plain(ctx, t * 2, color=(0.28, 0.24, 0.30))
    ctx.new_path(); ctx.move_to(200, 600); ctx.curve_to(600, 500, 1000, 700, 1700, 560); ctx.set_line_width(34); rgb(ctx, OUT); ctx.stroke_preserve()
    ctx.set_line_width(24); rgb(ctx, MUSTARD); ctx.stroke()
    burn = ease(prog(t, 1.2, 2.4))
    ctx.new_path(); ctx.arc(980, 615, 60 * burn, 0, 6.283); rgb(ctx, (0.15, 0.10, 0.08)); ctx.fill()
    if burn > 0.5: heat = None
    card_box(ctx, 520, 280, 360, 160, "hecho para\n28 voltios", PAPER, t, 0.5, size=46)
    card_box(ctx, 1400, 280, 360, 160, "prueba:\n65 voltios", (0.99, 0.70, 0.55), t, 1.0, size=46)
    magnifier().blit(ctx, 1060 + 20 * math.sin(t), 640, scale=1.3)
    sticker(ctx, "la causa", 520, 880, t, T * 0.4, style="orange", size=80, rot=-0.04)
    sticker(ctx, "cables dañados", 1400, 880, t, T * 0.65, size=60, rot=0.03)

def s32(ctx, t, T):
    control_room(ctx, t)
    console(ctx, 960, 880, 1600, t, seed=7)
    people_row(ctx, 420, 600, 5, 0.75, t, gap=270, cheer=True)
    stamp(ctx, "FRACASO EXITOSO", 960, 200, t, T * 0.25, size=92, rot=-0.06)
    sticker(ctx, "no rendirse", 1600, 420, t, T * 0.6, style="orange", size=66, rot=0.05)

def s33(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.16, 0.18, 0.26))
    card_box(ctx, 960, 300, 1100, 200, "\"Houston, tenemos un problema\"", PAPER, t, 0.3, size=62)
    tag(ctx, "película de 1995", 1400, 440, t, 0.8, size=36)
    stamp(ctx, "ASÍ NO", 1580, 170, t, T * 0.35, size=70, rot=-0.1)
    card_box(ctx, 960, 690, 1300, 220, "\"Houston, hemos tenido\nun problema aquí\"", (0.70, 0.90, 0.72), t, T * 0.45, size=62)
    tag(ctx, "Jack Swigert, 13 de abril de 1970", 960, 880, t, T * 0.55, size=38)
    sticker(ctx, "lo que se dijo de verdad", 960, 1010, t, T * 0.7, style="orange", size=52, rot=-0.02)

def s34(ctx, t, T):
    space_bg(ctx, t, t * 8)
    p = ease_io(prog(t, T * 0.4, T))
    earth(ctx, lerp(1650, 1300, p), lerp(820, 560, p), lerp(150, 460, p), t)
    spacecraft(ctx, 760, 480, lerp(1.35, 0.9, p), t, rot=0.06 * math.sin(t * 0.8))
    gas_cloud(ctx, 900, 430, t, amt=1 - p)
    tag(ctx, "13 de abril de 1970", 330, 110, t, 0.3, size=42)
    sticker(ctx, "y volvieron", 700, 900, t, T * 0.55, style="orange", size=90, rot=-0.04)

def s35(ctx, t, T):
    bg_plain(ctx, t * 3)
    card_box(ctx, 480, 430, 600, 360, "los 3\nastronautas", (0.99, 0.80, 0.45), t, 0.3, size=78)
    card_box(ctx, 1440, 430, 600, 360, "los ingenieros\nde Houston", (0.70, 0.84, 1.0), t, 0.7, size=70)
    s = back(prog(t, 1.1, 1.5))
    if s > 0:
        ctx.new_path(); ctx.arc(960, 430, 90 * s, 0, 6.283); rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "VS", 960, 435, 70 * s, WHITE, ARCHIVO)
    LOVELL.draw(ctx, 760, 760, 0.6, t, "neutral", look=(1, 0)); KRANZ.draw(ctx, 1160, 760, 0.6, t + 1, "neutral", look=(-1, 0))
    sticker(ctx, "¿quién fue el héroe?", 960, 120, t, T * 0.4, style="orange", size=72, rot=-0.03)

def s36(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    LOVELL.draw(ctx, 960, 740, 1.0, t, "happy", arm_r=-140 + 25 * math.sin(t * 6))
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártela", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 37)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
