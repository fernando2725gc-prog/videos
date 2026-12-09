# Cómo funciona una central nuclear (formato explicativo, kit/explicar.py)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74)
CONCRETE = (0.84, 0.83, 0.80); CONC_D = (0.66, 0.65, 0.62); STEEL = (0.78, 0.80, 0.84)
URAN = (0.45, 0.75, 0.35); NEUT = (0.55, 0.58, 0.66); PROT = (0.92, 0.35, 0.30)
WATER = (0.45, 0.72, 0.95); HOTW = (0.95, 0.40, 0.25); STEAM = (0.96, 0.97, 1.0)
GLOW = (0.45, 0.85, 1.0); COAL = (0.18, 0.18, 0.20); BORON = (0.30, 0.32, 0.40)
GUIA = Explicador(acc=TEAL)
FERMI = Char("fermi", outfit=(0.30, 0.30, 0.34), hair=(0.20, 0.17, 0.15), style="short", skirt=False)

# ------------------------------------------------------------ utilidades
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

def arrow_line(ctx, x1, y1, x2, y2, col=OUT, lw=10, p=1.0):
    p = clamp(p)
    if p <= 0: return
    ex, ey = lerp(x1, x2, p), lerp(y1, y2, p)
    ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(ex, ey); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()
    a = math.atan2(y2 - y1, x2 - x1)
    ctx.new_path(); ctx.move_to(ex + 24 * math.cos(a), ey + 24 * math.sin(a))
    ctx.line_to(ex + 24 * math.cos(a + 2.5), ey + 24 * math.sin(a + 2.5)); ctx.line_to(ex + 24 * math.cos(a - 2.5), ey + 24 * math.sin(a - 2.5)); ctx.close_path()
    rgb(ctx, col); ctx.fill()

def counter(ctx, x, y, value, label, size=150, color=OUT):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    if label: draw_text(ctx, label, x, y + size * 0.72, size * 0.3, color, RUBIK)

def puff(ctx, x, y, r, a=1.0, col=STEAM):
    for dx, dy, k in ((0, 0, 1.0), (-0.7, 0.25, 0.75), (0.7, 0.2, 0.8), (-0.3, -0.5, 0.7), (0.4, -0.45, 0.65)):
        ctx.new_sub_path(); ctx.arc(x + dx * r, y + dy * r, r * k, 0, 6.283)
    rgb(ctx, col, a); ctx.fill()

def steam_column(ctx, x, y, w, t, h=420, a=1.0, n=7):
    for k in range(n):
        ph = (t * 0.18 + k / n) % 1
        r = w * (0.45 + 0.9 * ph)
        puff(ctx, x + 60 * math.sin(k * 2.1 + t * 0.4) * ph + 120 * ph, y - ph * h, r, a * (1 - ph) * 0.95)

# ------------------------------------------------------------ edificios
def cooling_tower(ctx, x, base, s, t, steam=1.0, col=CONCRETE):
    w0, w1, wm, h = 260 * s, 170 * s, 140 * s, 520 * s
    ctx.new_path(); ctx.move_to(x - w0, base)
    ctx.curve_to(x - wm, base - h * 0.55, x - wm, base - h * 0.7, x - w1, base - h)
    ctx.line_to(x + w1, base - h)
    ctx.curve_to(x + wm, base - h * 0.7, x + wm, base - h * 0.55, x + w0, base); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + 30 * s, base); ctx.curve_to(x + wm * 0.5, base - h * 0.55, x + wm * 0.5, base - h * 0.7, x + w1 * 0.55, base - h)
    ctx.line_to(x + w1, base - h); ctx.curve_to(x + wm, base - h * 0.7, x + wm, base - h * 0.55, x + w0, base); ctx.close_path()
    rgb(ctx, (0, 0, 0), 0.10); ctx.fill()
    for k in range(3):
        yy = base - 40 * s - k * 22 * s
        ctx.new_path(); ctx.move_to(x - w0 + 30 * s + k * 10 * s, yy); ctx.line_to(x + w0 - 30 * s - k * 10 * s, yy); ctx.set_line_width(3); rgb(ctx, OUT, 0.25); ctx.stroke()
    if steam > 0:
        steam_column(ctx, x, base - h - 40 * s, w1 * 0.9, t, h=440 * s, a=steam)

def dome(ctx, x, base, s, col=CONCRETE):
    w, h = 230 * s, 300 * s
    ctx.new_path(); ctx.move_to(x - w, base); ctx.line_to(x - w, base - h); ctx.arc(x, base - h, w, math.pi, 2 * math.pi); ctx.line_to(x + w, base); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x, base - h, w * 0.8, math.pi * 1.15, math.pi * 1.45); ctx.set_line_width(10 * s); rgb(ctx, WHITE, 0.5); ctx.stroke()

def turbine_hall(ctx, x, base, s):
    outline_box(ctx, x - 230 * s, base - 200 * s, 460 * s, 200 * s, (0.75, 0.80, 0.86), r=6, lw=6)
    for k in range(6):
        outline_box(ctx, x - 200 * s + k * 70 * s, base - 160 * s, 40 * s, 50 * s, SKYB, r=3, lw=3)

def pylon(ctx, x, base, s):
    ctx.new_path(); ctx.move_to(x - 50 * s, base); ctx.line_to(x, base - 300 * s); ctx.line_to(x + 50 * s, base)
    ctx.move_to(x - 70 * s, base - 220 * s); ctx.line_to(x + 70 * s, base - 220 * s)
    ctx.move_to(x - 55 * s, base - 260 * s); ctx.line_to(x + 55 * s, base - 260 * s)
    ctx.move_to(x - 30 * s, base - 120 * s); ctx.line_to(x + 30 * s, base - 60 * s); ctx.move_to(x + 30 * s, base - 120 * s); ctx.line_to(x - 30 * s, base - 60 * s)
    ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def landscape(ctx, t, sky=(0.66, 0.84, 0.96), ground=380):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *sky); g.add_color_stop_rgb(1, 0.95, 0.93, 0.85); ctx.set_source(g); ctx.paint()
    for k in range(3):
        cx = (300 + k * 700 + t * 12) % (W + 400) - 200
        puff(ctx, cx, 150 + k * 40, 50, 0.85, WHITE)
    ctx.new_path(); ctx.move_to(0, H - ground + 40); ctx.curve_to(500, H - ground - 30, 1300, H - ground + 60, W, H - ground)
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, (0.62, 0.78, 0.48)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def plant_view(ctx, t, steam=1.0, base=820):
    landscape(ctx, t)
    rgb(ctx, WATER); ctx.rectangle(0, base + 60, W, 200); ctx.fill()
    for k in range(9):
        xx = (k * 230 + t * 40) % (W + 100) - 50
        ctx.new_path(); ctx.move_to(xx, base + 110); ctx.line_to(xx + 70, base + 110); ctx.set_line_width(5); rgb(ctx, WHITE, 0.6); ctx.stroke()
    cooling_tower(ctx, 1350, base + 20, 0.95, t, steam)
    cooling_tower(ctx, 1720, base + 20, 0.80, t + 3, steam)
    turbine_hall(ctx, 760, base + 20, 1.0)
    dome(ctx, 360, base + 20, 0.95)
    pylon(ctx, 1040, base + 20, 0.9)

# ------------------------------------------------------------ átomos
def nucleus(ctx, x, y, r, t, n=26, col_mix=0.5, wobble=0.0):
    rnd = random.Random(7)
    pts = []
    for k in range(n):
        a = rnd.uniform(0, 6.283); d = r * math.sqrt(rnd.random()) * 0.82
        pts.append((x + d * math.cos(a) + wobble * math.sin(t * 30 + k), y + d * math.sin(a) + wobble * math.cos(t * 27 + k), rnd.random() < col_mix))
    pts.sort(key=lambda p: p[1])
    rb = r * 0.26
    for px, py, isp in pts:
        ctx.new_path(); ctx.arc(px, py, rb, 0, 6.283); rgb(ctx, PROT if isp else NEUT); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()

def neutron(ctx, x, y, r=18, trail=None):
    if trail:
        dx, dy = trail
        for i in range(1, 6):
            ctx.new_path(); ctx.arc(x - dx * i * 0.06, y - dy * i * 0.06, r * (1 - i * 0.13), 0, 6.283); rgb(ctx, NEUT, 0.5 - i * 0.08); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, NEUT); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.25, 0, 6.283); rgb(ctx, WHITE, 0.6); ctx.fill()

def flash_burst(ctx, x, y, r, a):
    if a <= 0: return
    for k in range(10):
        ang = k * 0.628
        ctx.new_path(); ctx.move_to(x + r * 0.3 * math.cos(ang), y + r * 0.3 * math.sin(ang)); ctx.line_to(x + r * math.cos(ang), y + r * math.sin(ang))
        ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, (1.0, 0.85, 0.2), a); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r * 0.35, 0, 6.283); rgb(ctx, (1.0, 0.95, 0.6), a); ctx.fill()

def fission(ctx, x, y, r, t, t0, dur=1.6, n_out=3):
    """neutrón llega, núcleo tiembla y se parte en dos, salen neutrones"""
    p_in = prog(t, t0, t0 + dur * 0.35)
    if t < t0 + dur * 0.35:
        nucleus(ctx, x, y, r, t, wobble=4 * p_in)
        neutron(ctx, lerp(x - 420, x - r, ease(p_in)), y, trail=(300, 0))
        return
    p = ease(prog(t, t0 + dur * 0.35, t0 + dur))
    d = r * 0.4 + 260 * p
    flash_burst(ctx, x, y, r * 1.6, 1 - prog(t, t0 + dur * 0.35, t0 + dur * 0.7))
    nucleus(ctx, x - d * 0.8, y - d * 0.35, r * 0.72, t, n=14)
    nucleus(ctx, x + d * 0.8, y + d * 0.35, r * 0.68, t, n=13)
    for k in range(n_out):
        a = -0.9 + k * 0.9
        neutron(ctx, x + (60 + 420 * p) * math.cos(a), y + (60 + 420 * p) * math.sin(a), r=16, trail=(math.cos(a) * 300, math.sin(a) * 300))
    if p > 0.2:
        heat_waves(ctx, x - d * 0.8, y - d * 0.35 - r, t, n=3, h=110, alpha=p)
        heat_waves(ctx, x + d * 0.8, y + d * 0.35 - r, t + 0.4, n=3, h=110, alpha=p)

# ------------------------------------------------------------ combustible y reactor
def pellet(ctx, x, y, s, glow=0.0):
    w, h = 70 * s, 90 * s
    if glow:
        g = cairo.RadialGradient(x, y, 10, x, y, 160 * s); g.add_color_stop_rgba(0, 1, 0.9, 0.4, 0.5 * glow); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0); ctx.set_source(g); ctx.paint()
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.32, 0.30, 0.30), r=10 * s, lw=5)
    ctx.new_path(); ctx.save(); ctx.translate(x, y - h / 2); ctx.scale(w / 2, 10 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    rgb(ctx, (0.45, 0.43, 0.42)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - w / 2 + 10 * s, y - h / 2 + 18 * s); ctx.line_to(x - w / 2 + 10 * s, y + h / 2 - 12 * s); ctx.set_line_width(6 * s); rgb(ctx, WHITE, 0.25); ctx.stroke()

def fuel_rod(ctx, x, y1, y2, w=22, fill=1.0, col=STEEL):
    outline_box(ctx, x - w / 2, y1, w, y2 - y1, col, r=w / 2, lw=4)
    if fill > 0:
        n = int((y2 - y1 - 20) / (w * 1.25))
        for i in range(int(n * fill)):
            yy = y2 - 10 - (i + 1) * w * 1.25
            rrect(ctx, x - w / 2 + 5, yy, w - 10, w * 1.15, 3); rgb(ctx, (0.32, 0.30, 0.30)); ctx.fill()

def assembly(ctx, x, y, s, t, glow=0.0):
    w, h = 220 * s, 560 * s
    outline_box(ctx, x - w / 2 - 14 * s, y - h / 2 - 40 * s, w + 28 * s, 40 * s, (0.62, 0.64, 0.68), r=6, lw=5)
    outline_box(ctx, x - w / 2 - 14 * s, y + h / 2, w + 28 * s, 40 * s, (0.62, 0.64, 0.68), r=6, lw=5)
    for k in range(8):
        fuel_rod(ctx, x - w / 2 + 14 * s + k * (w - 28 * s) / 7, y - h / 2, y + h / 2, w=20 * s, fill=0)
    for k in range(4):
        yy = y - h / 2 + (k + 0.5) * h / 4
        outline_box(ctx, x - w / 2 - 6 * s, yy - 10 * s, w + 12 * s, 20 * s, (0.70, 0.72, 0.76), r=4, lw=3)
    if glow > 0:
        g = cairo.RadialGradient(x, y, 10, x, y, h * 0.7); g.add_color_stop_rgba(0, *GLOW, 0.45 * glow); g.add_color_stop_rgba(1, *GLOW, 0); ctx.set_source(g); ctx.paint()

def cherenkov(ctx, x0, y0, w, h, a):
    g = cairo.RadialGradient(x0 + w / 2, y0 + h * 0.6, 20, x0 + w / 2, y0 + h * 0.6, max(w, h) * 0.7)
    g.add_color_stop_rgba(0, 0.55, 0.85, 1.0, 0.8 * a); g.add_color_stop_rgba(1, 0.2, 0.5, 0.95, 0.1 * a); ctx.set_source(g)
    ctx.rectangle(x0, y0, w, h); ctx.fill()

def vessel(ctx, x, y, s, t, rods=0.0, power=1.0, hot=1.0, boil=False, labels=False):
    """vasija en corte: agua, combustible y barras de control (rods 0 = fuera, 1 = dentro)"""
    w, h = 300 * s, 520 * s
    x0, y0 = x - w / 2, y - h / 2
    ctx.new_path(); ctx.move_to(x0, y0 + 60 * s); ctx.arc(x, y0 + 60 * s, w / 2, math.pi, 2 * math.pi); ctx.line_to(x0 + w, y0 + h - 60 * s)
    ctx.arc(x, y0 + h - 60 * s, w / 2, 0, math.pi); ctx.close_path()
    rgb(ctx, (0.55, 0.57, 0.62)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    iw = w - 40 * s
    ctx.save(); rrect(ctx, x - iw / 2, y0 + 30 * s, iw, h - 60 * s, 60 * s); ctx.clip()
    rgb(ctx, lerp_c(WATER, HOTW, hot * 0.55)); ctx.paint()
    cherenkov(ctx, x - iw / 2, y0 + 30 * s, iw, h - 60 * s, power * (1 - rods * 0.9))
    for k in range(6):
        fx = x - iw / 2 + 28 * s + k * (iw - 56 * s) / 5
        fuel_rod(ctx, fx, y0 + 170 * s, y0 + h - 60 * s, w=20 * s, fill=1.0)
    for k in range(5):
        fx = x - iw / 2 + 28 * s + (k + 0.5) * (iw - 56 * s) / 5
        top = y0 - 140 * s + rods * 280 * s
        outline_box(ctx, fx - 8 * s, top, 16 * s, 300 * s, BORON, r=4, lw=3)
    if boil:
        for k in range(14):
            ph = (t * 0.9 + k / 14) % 1
            ctx.new_path(); ctx.arc(x - iw / 2 + 20 * s + (k * 37 * s) % (iw - 40 * s), y0 + h - 70 * s - ph * (h - 140 * s), (4 + 6 * ph) * s, 0, 6.283); rgb(ctx, WHITE, 0.8 * (1 - ph)); ctx.fill()
    ctx.restore()
    outline_box(ctx, x - w / 2 - 30 * s, y0 - 20 * s, w + 60 * s, 40 * s, (0.48, 0.50, 0.55), r=8, lw=6)
    if labels:
        callout(ctx, x - iw / 2 + 28 * s, y + 80 * s, x - w - 120 * s, y + 160 * s, "combustible", t, 0.6, size=34)
        callout(ctx, x + 20 * s, y0 + 40 * s, x + w + 140 * s, y0 - 30 * s, "barras de control", t, 1.0, size=34)
        callout(ctx, x + iw / 2 - 30 * s, y + 200 * s, x + w + 120 * s, y + 230 * s, "agua", t, 1.4, size=34)

def turbine(ctx, x, y, s, t, speed=1.0):
    ctx.new_path(); ctx.move_to(x - 160 * s, y - 70 * s); ctx.line_to(x + 160 * s, y - 130 * s); ctx.line_to(x + 160 * s, y + 130 * s); ctx.line_to(x - 160 * s, y + 70 * s); ctx.close_path()
    rgb(ctx, (0.70, 0.74, 0.80)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(5):
        xx = x - 120 * s + k * 62 * s
        hh = (70 + k * 13) * s
        ph = (t * speed * 3 + k * 0.3) % 1
        for j in range(4):
            yy = y - hh + ((j / 4 + ph) % 1) * 2 * hh
            ctx.new_path(); ctx.move_to(xx - 14 * s, yy - 8 * s); ctx.line_to(xx + 14 * s, yy + 8 * s); ctx.set_line_width(7 * s); rgb(ctx, OUT, 0.8); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - 200 * s, y); ctx.line_to(x + 210 * s, y); ctx.set_line_width(14 * s); rgb(ctx, OUT); ctx.stroke()

def rotor(ctx, x, y, r, t, speed=1.0, col=STEEL, n=6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * speed * 6)
    for k in range(n):
        ctx.save(); ctx.rotate(k * 6.283 / n)
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(r * 0.3, -r * 0.25, r * 0.8, -r * 0.25, r, 0); ctx.curve_to(r * 0.8, r * 0.12, r * 0.3, r * 0.12, 0, 0)
        rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y, r * 0.18, 0, 6.283); rgb(ctx, OUT); ctx.fill()

def generator(ctx, x, y, s, t, on=True):
    outline_box(ctx, x - 120 * s, y - 110 * s, 240 * s, 220 * s, (0.30, 0.55, 0.70), r=20 * s, lw=7)
    for k in range(4):
        ctx.new_path(); ctx.move_to(x - 90 * s + k * 60 * s, y - 110 * s); ctx.line_to(x - 90 * s + k * 60 * s, y + 110 * s); ctx.set_line_width(4); rgb(ctx, OUT, 0.4); ctx.stroke()
    if on:
        bolt(ctx, x, y, 70 * s, (1.0, 0.85, 0.2))

def bolt(ctx, x, y, s, col=(1.0, 0.85, 0.2)):
    ctx.new_path(); ctx.move_to(x + 0.2 * s, y - s); ctx.line_to(x - 0.5 * s, y + 0.15 * s); ctx.line_to(x - 0.05 * s, y + 0.15 * s)
    ctx.line_to(x - 0.25 * s, y + s); ctx.line_to(x + 0.5 * s, y - 0.2 * s); ctx.line_to(x + 0.05 * s, y - 0.2 * s); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()

def magnet_coil(ctx, x, y, s, t):
    for k in range(7):
        ctx.new_path(); ctx.save(); ctx.translate(x - 150 * s + k * 50 * s, y); ctx.scale(22 * s, 120 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        ctx.set_line_width(10 * s); rgb(ctx, (0.85, 0.50, 0.25)); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 4)
    outline_box(ctx, -130 * s, -30 * s, 130 * s, 60 * s, RED, r=8, lw=5); outline_box(ctx, 0, -30 * s, 130 * s, 60 * s, (0.25, 0.45, 0.85), r=8, lw=5)
    draw_text(ctx, "N", -65 * s, 2, 40 * s, WHITE, ARCHIVO); draw_text(ctx, "S", 65 * s, 2, 40 * s, WHITE, ARCHIVO)
    ctx.restore()

def bulb(ctx, x, y, s, on=1.0):
    if on > 0:
        g = cairo.RadialGradient(x, y, 10, x, y, 150 * s); g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.7 * on); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0); ctx.set_source(g); ctx.paint()
    ctx.new_path(); ctx.arc(x, y, 50 * s, 0, 6.283); rgb(ctx, lerp_c((0.85, 0.87, 0.90), (1.0, 0.92, 0.45), on)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, x - 24 * s, y + 42 * s, 48 * s, 40 * s, (0.6, 0.62, 0.66), r=5, lw=4)
    ctx.new_path(); ctx.move_to(x, y + 82 * s); ctx.line_to(x, y + 130 * s); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()

def kettle(ctx, x, y, s, t, boil=1.0, flame_col=(1.0, 0.55, 0.15)):
    for k in range(5):
        fx = x - 80 * s + k * 40 * s
        hh = (50 + 18 * math.sin(t * 9 + k)) * s
        ctx.new_path(); ctx.move_to(fx - 16 * s, y + 140 * s); ctx.curve_to(fx - 14 * s, y + 140 * s - hh * 0.6, fx, y + 140 * s - hh, fx, y + 140 * s - hh)
        ctx.curve_to(fx, y + 140 * s - hh, fx + 14 * s, y + 140 * s - hh * 0.6, fx + 16 * s, y + 140 * s); ctx.close_path(); rgb(ctx, flame_col); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 140 * s, y + 110 * s); ctx.curve_to(x - 170 * s, y - 40 * s, x - 100 * s, y - 100 * s, x, y - 100 * s)
    ctx.curve_to(x + 100 * s, y - 100 * s, x + 170 * s, y - 40 * s, x + 140 * s, y + 110 * s); ctx.close_path()
    rgb(ctx, (0.90, 0.35, 0.30)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + 130 * s, y); ctx.line_to(x + 230 * s, y - 80 * s); ctx.set_line_width(26 * s); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + 130 * s, y); ctx.line_to(x + 230 * s, y - 80 * s); ctx.set_line_width(14 * s); rgb(ctx, (0.90, 0.35, 0.30)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y - 120 * s, 70 * s, math.pi, 2 * math.pi); ctx.set_line_width(10 * s); rgb(ctx, OUT); ctx.stroke()
    if boil > 0:
        for k in range(5):
            ph = (t * 0.6 + k / 5) % 1
            puff(ctx, x + 240 * s + ph * 120 * s, y - 100 * s - ph * 200 * s, (14 + 40 * ph) * s, boil * (1 - ph))

def coal_pile(ctx, x, y, s):
    rnd = random.Random(5)
    for k in range(26):
        cx = x + rnd.uniform(-1, 1) * 130 * s * (1 - k / 40); cy = y - rnd.random() * 80 * s * (k / 26) - 10 * s
        ctx.new_path(); ctx.arc(cx, cy, rnd.uniform(16, 26) * s, 0, 6.283); rgb(ctx, COAL); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, (0.4, 0.4, 0.42)); ctx.stroke()

def gas_flame(ctx, x, y, s, t):
    for k in range(7):
        fx = x - 90 * s + k * 30 * s
        hh = (60 + 15 * math.sin(t * 11 + k)) * s
        ctx.new_path(); ctx.move_to(fx - 10 * s, y); ctx.curve_to(fx - 8 * s, y - hh * 0.6, fx, y - hh, fx, y - hh); ctx.curve_to(fx, y - hh, fx + 8 * s, y - hh * 0.6, fx + 10 * s, y); ctx.close_path()
        rgb(ctx, (0.30, 0.55, 1.0)); ctx.fill()
    outline_box(ctx, x - 110 * s, y, 220 * s, 24 * s, (0.4, 0.4, 0.45), r=6, lw=4)

def atom_icon(ctx, x, y, s, t):
    for k in range(3):
        ctx.save(); ctx.translate(x, y); ctx.rotate(k * 1.047 + t * 0.3); ctx.scale(1, 0.38)
        ctx.new_path(); ctx.arc(0, 0, 90 * s, 0, 6.283); ctx.restore(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        a = t * 2 + k * 2
        ctx.save(); ctx.translate(x, y); ctx.rotate(k * 1.047 + t * 0.3)
        ctx.new_path(); ctx.arc(90 * s * math.cos(a), 34 * s * math.sin(a), 10 * s, 0, 6.283); ctx.restore(); rgb(ctx, SKYB); ctx.fill()
    nucleus(ctx, x, y, 30 * s, t, n=10)

def pressure_cooker(ctx, x, y, s, t, hiss=True):
    outline_box(ctx, x - 200 * s, y - 100 * s, 400 * s, 220 * s, STEEL, r=26 * s)
    ctx.new_path(); ctx.save(); ctx.translate(x, y - 100 * s); ctx.scale(210 * s, 40 * s); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore(); ctx.close_path()
    rgb(ctx, (0.65, 0.67, 0.72)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, x - 20 * s, y - 175 * s, 40 * s, 40 * s, OUT, r=6, lw=3)
    for side in (-1, 1):
        outline_box(ctx, x + side * 200 * s - (60 * s if side > 0 else 0) + (0 if side > 0 else -60 * s) + (60 * s if side < 0 else 0) - 30 * s, y - 40 * s, 90 * s, 30 * s, OUT, r=10, lw=3)
    if hiss:
        for k in range(4):
            ph = (t * 1.3 + k / 4) % 1
            puff(ctx, x + 20 * ph * s * 5, y - 190 * s - ph * 160 * s, (10 + 26 * ph) * s, 1 - ph)

def train_coal(ctx, x, y, s, t, n=6):
    for i in range(n):
        cx = x + i * 270 * s
        outline_box(ctx, cx, y - 110 * s, 240 * s, 110 * s, (0.45, 0.30, 0.22), r=8, lw=5)
        for k in range(6):
            ctx.new_path(); ctx.arc(cx + 30 * s + k * 36 * s, y - 112 * s, 22 * s, math.pi, 2 * math.pi); rgb(ctx, COAL); ctx.fill()
        for wx in (cx + 50 * s, cx + 190 * s):
            ctx.new_path(); ctx.arc(wx, y + 8 * s, 22 * s, 0, 6.283); rgb(ctx, OUT); ctx.fill()

def truck(ctx, x, y, s):
    outline_box(ctx, x - 160 * s, y - 120 * s, 230 * s, 120 * s, WHITE, r=8, lw=5)
    outline_box(ctx, x + 70 * s, y - 90 * s, 90 * s, 90 * s, (0.30, 0.55, 0.70), r=10, lw=5)
    for wx in (x - 110 * s, x + 110 * s):
        ctx.new_path(); ctx.arc(wx, y + 6 * s, 24 * s, 0, 6.283); rgb(ctx, OUT); ctx.fill()

def bars_compare(ctx, x, y, t, t0):
    """barra de enriquecimiento: reactor 3-5 % vs bomba ~90 %"""
    for i, (lab, v, col) in enumerate((("reactor", 0.05, URAN), ("bomba", 0.90, RED))):
        bx = x + i * 440
        outline_box(ctx, bx - 90, y - 500, 180, 500, WHITE, r=14, lw=6)
        p = ease(prog(t, t0 + i * 0.6, t0 + i * 0.6 + 0.9))
        hh = 500 * v * p
        if hh > 2:
            rrect(ctx, bx - 82, y - hh - 8 + 8, 164, max(4, hh - 8), 10); rgb(ctx, col); ctx.fill()
        draw_text(ctx, lab, bx, y + 60, 50, OUT, LILITA)
        if p > 0.3:
            draw_text(ctx, "3-5 %" if i == 0 else "~90 %", bx, y - 540, 60, col if i else GREEN_D, ARCHIVO)

def world_dots(ctx, x, y, t):
    """mapa muy simple con puntos de centrales encendiéndose"""
    rnd = random.Random(11)
    blobs = [(0.18, 0.32, 0.17, 0.12), (0.27, 0.66, 0.07, 0.15), (0.50, 0.30, 0.07, 0.07), (0.53, 0.58, 0.09, 0.16), (0.70, 0.33, 0.20, 0.13), (0.84, 0.72, 0.07, 0.06)]
    for bx, by, bw, bh in blobs:
        ctx.new_path(); ctx.save(); ctx.translate(x + (bx - 0.5) * 1500, y + (by - 0.5) * 780); ctx.scale(bw * 1500 * 0.6, bh * 780 * 0.6); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        rgb(ctx, (0.62, 0.78, 0.48)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k in range(60):
        bx, by, bw, bh = blobs[rnd.choice([0, 0, 0, 2, 2, 4, 4, 4, 1, 3])]
        px = x + (bx - 0.5 + rnd.uniform(-0.5, 0.5) * bw) * 1500; py = y + (by - 0.5 + rnd.uniform(-0.5, 0.5) * bh) * 780
        if t > 0.3 + k * 0.04:
            ctx.new_path(); ctx.arc(px, py, 9, 0, 6.283); rgb(ctx, (1.0, 0.85, 0.2)); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, OUT); ctx.stroke()

def rock_layers(ctx, t, water=0.0, glow=0.0):
    rgb(ctx, (0.62, 0.48, 0.36)); ctx.paint()
    cols = [(0.70, 0.56, 0.42), (0.55, 0.42, 0.32), (0.66, 0.52, 0.38), (0.48, 0.36, 0.28)]
    for i in range(4):
        y = 180 + i * 230
        ctx.new_path(); ctx.move_to(0, y)
        for x in range(0, W + 80, 80): ctx.line_to(x, y + 30 * math.sin(x * 0.006 + i))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, cols[i]); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT, 0.6); ctx.stroke()
    # veta de uranio
    ctx.new_path(); ctx.move_to(260, 640); ctx.curve_to(700, 560, 1200, 720, 1660, 610); ctx.line_to(1660, 720); ctx.curve_to(1200, 830, 700, 670, 260, 760); ctx.close_path()
    rgb(ctx, (0.30, 0.42, 0.22)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    if glow > 0:
        g = cairo.RadialGradient(960, 680, 40, 960, 680, 700); g.add_color_stop_rgba(0, 1.0, 0.75, 0.3, 0.55 * glow); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0); ctx.set_source(g); ctx.paint()
    if water > 0:
        for k in range(18):
            ph = (t * 0.35 + k / 18) % 1
            wx = 300 + (k * 83) % 1350
            ctx.new_path(); ctx.save(); ctx.translate(wx, 120 + ph * 560); ctx.scale(10, 15); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); rgb(ctx, WATER, water * (1 - ph * 0.5)); ctx.fill()

def gabon_map(ctx, x, y, s, t, t0):
    p = ease(prog(t, t0, t0 + 0.6))
    ctx.new_path(); ctx.move_to(x - 260 * s, y - 380 * s); ctx.curve_to(x + 100 * s, y - 460 * s, x + 320 * s, y - 300 * s, x + 340 * s, y - 120 * s)
    ctx.curve_to(x + 360 * s, y + 80 * s, x + 200 * s, y + 200 * s, x + 120 * s, y + 420 * s); ctx.curve_to(x + 40 * s, y + 470 * s, x - 40 * s, y + 380 * s, x - 70 * s, y + 200 * s)
    ctx.curve_to(x - 120 * s, y + 20 * s, x - 330 * s, y - 40 * s, x - 360 * s, y - 180 * s); ctx.curve_to(x - 380 * s, y - 300 * s, x - 330 * s, y - 360 * s, x - 260 * s, y - 380 * s); ctx.close_path()
    rgb(ctx, (0.85, 0.75, 0.50)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    if p > 0:
        px, py = x - 30 * s, y + 70 * s
        pin(ctx, px, py)
        ctx.new_path(); ctx.arc(px, py, (30 + 30 * math.sin(t * 4)) * s, 0, 6.283); ctx.set_line_width(5); rgb(ctx, RED, p * 0.7); ctx.stroke()

def squash_pile(ctx, x, base, s, t, on=0.0):
    """Chicago Pile-1: montón de bloques de grafito en una cancha de squash"""
    for row in range(9):
        w = (520 - row * 40) * s
        for k in range(int(w / (60 * s))):
            bx = x - w / 2 + k * 60 * s
            outline_box(ctx, bx, base - (row + 1) * 46 * s, 58 * s, 44 * s, (0.20, 0.20, 0.22), r=3, lw=2)
    if on > 0:
        g = cairo.RadialGradient(x, base - 220 * s, 20, x, base - 220 * s, 420 * s); g.add_color_stop_rgba(0, 1.0, 0.75, 0.3, 0.35 * on); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0); ctx.set_source(g); ctx.paint()
    outline_box(ctx, x + 300 * s, base - 520 * s, 18 * s, 520 * s, BORON, r=4, lw=3)

def full_schematic(ctx, t, hi=None, p=1.0, labels=True, t0=0.3):
    """esquema completo de una central de agua a presión; hi resalta una pieza"""
    rgb(ctx, (0.96, 0.92, 0.82)); ctx.paint()
    # contención
    ctx.new_path(); ctx.move_to(130, 960); ctx.line_to(130, 420); ctx.arc(445, 420, 315, math.pi, 2 * math.pi); ctx.line_to(760, 960); ctx.close_path()
    rgb(ctx, (0.88, 0.87, 0.84)); ctx.fill_preserve(); ctx.set_line_width(14); rgb(ctx, CONC_D if hi != "cont" else ORANGE); ctx.stroke()
    ctx.new_path(); ctx.move_to(130, 960); ctx.line_to(130, 420); ctx.arc(445, 420, 315, math.pi, 2 * math.pi); ctx.line_to(760, 960); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    # circuito primario (rojo)
    flow(ctx, [(320, 470), (320, 380), (590, 380), (590, 430)], t, color=HOTW, n=8, speed=0.35, width=16)
    flow(ctx, [(590, 820), (590, 870), (320, 870), (320, 820)], t, color=lerp_c(HOTW, WATER, 0.4), n=8, speed=0.35, width=16)
    vessel(ctx, 320, 640, 0.62, t, rods=0.35, power=0.9, hot=0.9)
    # generador de vapor
    outline_box(ctx, 540, 420, 100, 420, (0.80, 0.82, 0.86) if hi != "sg" else (1.0, 0.85, 0.55), r=40)
    for k in range(6):
        ctx.new_path(); ctx.move_to(560 + k * 12, 820); ctx.line_to(560 + k * 12, 520)
        ctx.set_line_width(4); rgb(ctx, HOTW); ctx.stroke()
    # vapor a la turbina (blanco)
    flow(ctx, [(590, 420), (590, 300), (950, 300), (950, 380)], t, color=STEAM, n=10, speed=0.4, width=18)
    turbine(ctx, 1060, 440, 0.6, t, speed=1.0)
    ctx.save()
    if hi == "turb":
        ctx.new_path(); ctx.arc(1060, 440, 150, 0, 6.283); rgb(ctx, (1.0, 0.85, 0.3), 0.3); ctx.fill()
    ctx.restore()
    generator(ctx, 1320, 440, 0.55, t)
    flow(ctx, [(1390, 440), (1560, 440), (1560, 250), (1820, 250)], t, color=(1.0, 0.85, 0.2), n=8, speed=0.6, width=6, tube=True)
    pylon(ctx, 1700, 330, 0.5)
    # condensador
    outline_box(ctx, 960, 640, 260, 140, (0.70, 0.86, 0.95) if hi != "cond" else (1.0, 0.85, 0.55), r=20)
    flow(ctx, [(1060, 520), (1060, 640)], t, color=STEAM, n=4, speed=0.5, width=14)
    flow(ctx, [(980, 780), (980, 900), (660, 900), (660, 760), (640, 760)], t, color=WATER, n=10, speed=0.35, width=16)
    # enfriamiento
    flow(ctx, [(1220, 680), (1500, 680), (1500, 900), (1220, 900), (1220, 740)], t, color=(0.35, 0.80, 0.80), n=12, speed=0.3, width=12, tube=True)
    cooling_tower(ctx, 1680, 960, 0.55, t, steam=1.0, col=CONCRETE if hi != "tower" else (1.0, 0.85, 0.55))
    if labels:
        items = [("reactor", 320, 980, "vessel"), ("generador de vapor", 590, 220, "sg"), ("turbina", 1060, 240, "turb"), ("generador", 1320, 330, "gen"),
                 ("condensador", 1090, 570, "cond"), ("torre", 1680, 1000, "tower")]
        for i, (lab, lx, ly, key) in enumerate(items):
            if hi is None or hi == key or key in (hi or ""):
                tag(ctx, lab, lx, ly, t, t0 + i * 0.2 * (hi is None), size=32 if hi is None else 40, rot=0.0)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    plant_view(ctx, t, steam=1.0)
    GUIA.draw(ctx, 300, 560, 0.75, t, mood="scared" if t > T * 0.5 else "neutral", look=(1, -0.5), arm_r=60)
    tag(ctx, "torres de enfriamiento", 1500, 560, t, 0.6, size=38)
    sticker(ctx, "¿humo? ¿radiación?", 1000, 160, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s02(ctx, t, T):
    plant_view(ctx, t, steam=1.0)
    stamp(ctx, "VAPOR DE AGUA", 1500, 190, t, 0.6, size=70, rot=-0.06, color=TEAL)
    s = back(prog(t, T * 0.55, T * 0.55 + 0.5))
    if s > 0:
        ctx.save(); ctx.translate(560, 330); ctx.scale(s, s)
        outline_box(ctx, -300, -200, 600, 400, PAPER, r=30)
        kettle(ctx, -30, 20, 0.9, t)
        ctx.restore()
    sticker(ctx, "una tetera gigante", 560, 620, t, T * 0.7, style="orange", size=64, rot=0.03)

def s03(ctx, t, T):
    bg_warm(ctx, (0.85, 0.70, 0.50), floor=None)
    gabon_map(ctx, 620, 560, 0.95, t, 0.6)
    tag(ctx, "África", 620, 120, t, 0.3, size=48)
    s = back(prog(t, 1.2, 1.7))
    if s > 0:
        ctx.save(); ctx.translate(1340, 470); ctx.scale(s, s)
        outline_box(ctx, -300, -250, 600, 500, (0.20, 0.18, 0.20), r=30)
        nucleus(ctx, 0, -20, 90, t, wobble=2); heat_waves(ctx, 0, -130, t, n=3, h=90)
        draw_text(ctx, "?", 220, -180, 90, ORANGE, ARCHIVO)
        ctx.restore()
    sticker(ctx, "un reactor natural", 1340, 850, t, 2.0, style="orange", size=66, rot=-0.03)
    tag(ctx, "hace ~2.000 millones de años", 960, 990, t, T * 0.55, size=40)

def s04(ctx, t, T):
    full_schematic(ctx, t, hi=None, labels=True, t0=0.6)
    sticker(ctx, "pieza por pieza", 960, 120, t, 0.3, style="orange", size=76, rot=-0.02)

def s05(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    magnet_coil(ctx, 760, 520, 1.6, t)
    bulb(ctx, 1500, 420, 1.6, on=ease(prog(t, 1.0, 1.6)) * (0.85 + 0.15 * math.sin(t * 20)))
    flow(ctx, [(1000, 520), (1300, 520), (1300, 640), (1500, 640), (1500, 630)], t, color=(1.0, 0.85, 0.2), n=8, speed=0.6, width=8)
    tag(ctx, "imán que gira", 760, 820, t, 0.5, size=42)
    tag(ctx, "bobina de cobre", 760, 250, t, 0.8, size=40)
    sticker(ctx, "corriente", 1500, 820, t, 1.4, style="orange", size=70, rot=0.03)

def s06(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    cols = [(320, "carbón"), (960, "gas"), (1600, "nuclear")]
    for i, (cx, lab) in enumerate(cols):
        s = back(prog(t, 0.3 + i * 0.5, 0.8 + i * 0.5))
        if s <= 0: continue
        ctx.save(); ctx.translate(cx, 470); ctx.scale(s, s)
        outline_box(ctx, -260, -330, 520, 660, PAPER, r=30)
        if i == 0: coal_pile(ctx, 0, 80, 1.2)
        elif i == 1: gas_flame(ctx, 0, 80, 1.2, t)
        else: atom_icon(ctx, 0, 0, 1.2, t)
        rotor(ctx, 0, -200, 70, t, speed=1.0)
        draw_text(ctx, lab, 0, 250, 56, OUT, LILITA)
        ctx.restore()
    sticker(ctx, "cambia solo el calor", 960, 990, t, T * 0.6, style="orange", size=68, rot=-0.02)

def s07(ctx, t, T):
    bg_dark(ctx, t)
    z = lerp(0.6, 1.0, ease(prog(t, 0, T * 0.7)))
    atom_icon(ctx, 960, 520, 2.6 * z, t)
    tag(ctx, "núcleo", 960, 160, t, 0.6, size=44)
    sticker(ctx, "uranio-235", 1500, 860, t, T * 0.45, style="orange", size=78, rot=0.03)

def s08(ctx, t, T):
    bg_dark(ctx, t)
    fission(ctx, 960, 540, 130, t, 0.6, dur=max(2.4, T * 0.55))
    sticker(ctx, "fisión", 960, 130, t, T * 0.45, style="orange", size=90, rot=-0.03)
    tag(ctx, "neutrón", 420, 760, t, 0.4, size=40)
    tag(ctx, "movimiento → calor", 1500, 960, t, T * 0.7, size=40)

def s09(ctx, t, T):
    bg_dark(ctx, t)
    gens = [[(260, 540)]]
    spread = [0, 440, 220, 110]
    for g in range(1, 4):
        gens.append([(260 + g * 480, y + d * spread[g]) for (x, y) in gens[-1] for d in (-0.5, 0.5)])
    for g, layer in enumerate(gens):
        tg = 0.5 + g * T * 0.18
        r = [70, 60, 48, 36][g]
        for i, (x, y) in enumerate(layer):
            if t < tg: continue
            pp = ease(prog(t, tg, tg + 0.5))
            if g > 0:
                px, py = gens[g - 1][i // 2]
                ctx.new_path(); ctx.move_to(px, py); ctx.line_to(lerp(px, x, pp), lerp(py, y, pp)); ctx.set_line_width(5); rgb(ctx, NEUT, 0.8); ctx.stroke()
                if pp < 1: neutron(ctx, lerp(px, x, pp), lerp(py, y, pp), r=14)
            if t > tg + 0.5:
                flash_burst(ctx, x, y, r * 1.8, 1 - prog(t, tg + 0.5, tg + 1.0))
                nucleus(ctx, x - r * 0.45, y - r * 0.2, r * 0.6, t, n=10); nucleus(ctx, x + r * 0.45, y + r * 0.2, r * 0.55, t, n=10)
                heat_waves(ctx, x, y - r, t + i, n=2, h=r * 1.4, alpha=0.7)
            else:
                nucleus(ctx, x, y, r, t, n=16)
    sticker(ctx, "reacción en cadena", 960, 110, t, T * 0.5, style="orange", size=78, rot=-0.02)
    tag(ctx, "2 o 3 neutrones nuevos", 960, 1010, t, 1.2, size=40)

def s10(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    pellet(ctx, 620, 540, 3.0, glow=0.4 + 0.2 * math.sin(t * 2))
    tag(ctx, "pastilla de uranio", 620, 880, t, 0.5, size=42)
    s = back(prog(t, T * 0.45, T * 0.45 + 0.5))
    if s > 0:
        draw_text(ctx, "=", 1000, 540, int(160 * s), OUT, ARCHIVO)
        ctx.save(); ctx.translate(1440, 600); ctx.scale(s, s); coal_pile(ctx, 0, 100, 2.4); ctx.restore()
        tag(ctx, "1 tonelada de carbón", 1440, 880, t, T * 0.5, size=42)
    tag(ctx, "según el DOE (EE. UU.)", 1440, 170, t, T * 0.6, size=34)

def s11(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    p = ease(prog(t, 0.3, 1.6))
    for i in range(12):
        if p * 12 > i:
            pellet(ctx, 260, 860 - i * 50, 0.5)
    fuel_rod(ctx, 520, 160, 960, w=46, fill=ease(prog(t, 0.6, 2.0)))
    measure(ctx, 600, 160, 600, 960, "~4 m", t, 1.4)
    assembly(ctx, 1300, 560, 1.15, t, glow=0.3)
    tag(ctx, "barra de combustible", 520, 110, t, 0.8, size=36)
    tag(ctx, "haz de barras", 1300, 990, t, T * 0.5, size=40)
    sticker(ctx, "cientos de barras", 1600, 150, t, T * 0.6, style="orange", size=56, rot=0.03)

def s12(ctx, t, T):
    bg_dark(ctx, t)
    for k in range(4):
        ph = (t * 1.6 + k / 4) % 1
        x = 200 + ph * 1500
        neutron(ctx, x, 360 + k * 110, r=18, trail=(900, 0))
    nucleus(ctx, 1500, 540, 90, t)
    if (t * 1.6) % 1 > 0.85:
        draw_text(ctx, "¡muy rápido!", 1500, 380, 50, ORANGE, LILITA)
    tag(ctx, "pasa de largo", 1500, 700, t, 0.8, size=40)
    sticker(ctx, "hay que frenarlos", 760, 930, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s13(ctx, t, T):
    bg_warm(ctx, (0.80, 0.90, 0.98), floor=None)
    rnd = random.Random(4)
    for k in range(18):
        mx, my = 200 + (k % 6) * 300 + rnd.uniform(-40, 40), 280 + (k // 6) * 230 + rnd.uniform(-30, 30)
        ctx.new_path(); ctx.arc(mx, my, 34, 0, 6.283); rgb(ctx, (0.88, 0.25, 0.22)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        for a in (-0.9, 0.9):
            ctx.new_path(); ctx.arc(mx + 40 * math.cos(a + k), my + 40 * math.sin(a + k), 18, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    # neutrón zigzag que se frena
    pts = [(80, 200), (420, 360), (700, 260), (900, 520), (1150, 470), (1330, 650), (1500, 620), (1700, 760)]
    pp = prog(t, 0.3, T * 0.8) ** 0.6
    L = len(pts) - 1
    seg = min(L - 1, int(pp * L)); f = pp * L - seg
    x = lerp(pts[seg][0], pts[seg + 1][0], f); y = lerp(pts[seg][1], pts[seg + 1][1], f)
    for i in range(seg + 1):
        ctx.new_path(); ctx.move_to(*pts[i]); ctx.line_to(*(pts[i + 1] if i < seg else (x, y))); ctx.set_line_width(5); ctx.set_dash([14, 10]); rgb(ctx, OUT, 0.6); ctx.stroke(); ctx.set_dash([])
    neutron(ctx, x, y, r=22)
    gauge(ctx, 1640, 250, 130, 1 - pp * 0.85, label="velocidad")
    sticker(ctx, "agua = freno", 600, 990, t, T * 0.4, style="orange", size=68, rot=-0.02)
    tag(ctx, "como bolas de billar", 1300, 990, t, T * 0.6, size=40)

def s14(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    rods = 0.5 + 0.5 * math.sin(t * 0.9 - 1.6)
    vessel(ctx, 700, 590, 1.25, t, rods=rods, power=1.0)
    gauge(ctx, 1450, 520, 170, 1 - rods * 0.9, label="potencia")
    tag(ctx, "boro · cadmio", 1450, 760, t, 0.6, size=40)
    sticker(ctx, "esponjas de neutrones", 1450, 920, t, T * 0.45, style="orange", size=56, rot=0.03)
    callout(ctx, 760, 260, 1100, 170, "barras de control", t, 0.4, size=38)

def s15(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    drop = ease(prog(t, T * 0.45, T * 0.45 + 0.35))
    vessel(ctx, 620, 590, 1.25, t, rods=lerp(0.2, 1.0, drop), power=1.0)
    s = 1 - drop
    gauge(ctx, 1400, 420, 170, 0.8 * s + 0.02, label="potencia", color=ORANGE if drop < 0.5 else GRAY)
    if drop > 0.5:
        stamp(ctx, "PARADA", 1400, 700, t, T * 0.5, size=90, rot=-0.08)
    tag(ctx, "como un acelerador", 1400, 160, t, 0.4, size=40)
    sticker(ctx, "en segundos", 1400, 930, t, T * 0.6, style="orange", size=64, rot=0.03)

def s16(ctx, t, T):
    bg_warm(ctx, SAND, floor=None)
    vessel(ctx, 640, 580, 1.3, t, rods=0.35, power=0.9, hot=1.0, labels=False)
    callout(ctx, 640 - 195, 580, 220, 900, "acero grueso", t, 0.5, size=36)
    thermometer(ctx, 1350, 500, lerp(20, 300, ease(prog(t, 0.6, T * 0.5))), vmin=0, vmax=350, h=520)
    if t > T * 0.6:
        stamp(ctx, "¡NO HIERVE!", 1500, 900, t, T * 0.6, size=70, rot=-0.06)
    tag(ctx, "vasija del reactor", 640, 140, t, 0.3, size=44)

def s17(ctx, t, T):
    bg_warm(ctx, (0.85, 0.92, 0.98), floor=None)
    pressure_cooker(ctx, 600, 560, 1.4, t)
    gauge(ctx, 1320, 480, 200, 0.92, label="")
    counter(ctx, 1320, 620, "~150×", "la presión del aire", 120)
    tag(ctx, "olla exprés gigante", 600, 900, t, 0.5, size=44)
    sticker(ctx, "agua a presión", 1320, 180, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s18(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    x0, y0, w, h = 640, 180, 640, 760
    outline_box(ctx, x0, y0, w, h, (0.82, 0.86, 0.90), r=60)
    for k in range(7):
        xx = x0 + 110 + k * 70
        ctx.new_path(); ctx.move_to(xx - 20, y0 + h - 60); ctx.line_to(xx - 20, y0 + 320); ctx.arc(xx + 15, y0 + 320, 35, math.pi, 2 * math.pi); ctx.line_to(xx + 50, y0 + h - 60)
        ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(8); rgb(ctx, HOTW); ctx.stroke()
    for k in range(18):
        ph = (t * 0.5 + k / 18) % 1
        bx = x0 + 70 + (k * 67) % (w - 140)
        ctx.new_path(); ctx.arc(bx, y0 + h - 100 - ph * (h - 300), 6 + 10 * ph, 0, 6.283); rgb(ctx, WHITE, 0.9 * (1 - ph * 0.5)); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, OUT, 0.5); ctx.stroke()
    flow(ctx, [(200, 900), (x0 + 90, 900)], t, color=HOTW, n=5, speed=0.4, width=22)
    flow(ctx, [(x0 + w / 2, y0), (x0 + w / 2, 70), (1750, 70)], t, color=STEAM, n=8, speed=0.4, width=22)
    tag(ctx, "agua del reactor (caliente)", 330, 820, t, 0.5, size=32)
    tag(ctx, "vapor → turbina", 1500, 150, t, 1.0, size=36)
    sticker(ctx, "miles de tubos", 1580, 700, t, T * 0.5, style="orange", size=60, rot=0.03)

def s19(ctx, t, T):
    full_schematic(ctx, t, hi="cont", labels=False)
    ctx.new_path(); ctx.arc(445, 640, 330, 0, 6.283); rgb(ctx, HOTW, 0.08); ctx.fill()
    tag(ctx, "circuito 1: toca el combustible", 445, 160, t, 0.5, size=34)
    tag(ctx, "circuito 2: vapor limpio", 1150, 160, t, 1.2, size=34)
    sticker(ctx, "nunca se mezclan", 1300, 990, t, T * 0.45, style="orange", size=70, rot=-0.02)

def s20(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    turbine(ctx, 760, 520, 1.7, t, speed=1.4)
    flow(ctx, [(80, 420), (430, 420)], t, color=STEAM, n=6, speed=0.6, width=30)
    generator(ctx, 1450, 520, 1.1, t)
    ctx.new_path(); ctx.move_to(1110, 520); ctx.line_to(1320, 520); ctx.set_line_width(24); rgb(ctx, OUT); ctx.stroke()
    rotor(ctx, 1215, 520, 50, t, speed=2.5)
    tag(ctx, "turbina", 760, 210, t, 0.4, size=46)
    tag(ctx, "generador", 1450, 300, t, 0.8, size=44)
    sticker(ctx, "miles de vueltas por minuto", 960, 960, t, T * 0.5, style="orange", size=56, rot=-0.02)

def s21(ctx, t, T):
    full_schematic(ctx, t, hi="cond", labels=True)
    sticker(ctx, "río · lago · mar · torre", 960, 120, t, T * 0.45, style="orange", size=60, rot=-0.02)

def s22(ctx, t, T):
    bg_warm(ctx, (0.75, 0.88, 0.98), floor=None)
    # corte de la torre
    x, base = 820, 980
    cooling_tower(ctx, x, base, 1.35, t, steam=1.0)
    ctx.save()
    ctx.new_path(); ctx.rectangle(x - 160, base - 520, 320, 470); ctx.clip()
    rgb(ctx, (0.92, 0.95, 0.98), 0.9); ctx.paint()
    for k in range(30):
        ph = (t * 0.9 + k / 30) % 1
        ctx.new_path(); ctx.move_to(x - 140 + (k * 47) % 280, base - 420 + ph * 330); ctx.line_to(x - 140 + (k * 47) % 280, base - 400 + ph * 330); ctx.set_line_width(5); rgb(ctx, WATER); ctx.stroke()
    for k in range(5):
        ph = (t * 0.6 + k / 5) % 1
        arrow_line(ctx, x - 120 + k * 60, base - 60 - ph * 200, x - 120 + k * 60, base - 120 - ph * 200, col=SKYB, lw=6)
    ctx.restore()
    tag(ctx, "agua tibia que cae", 1400, 640, t, 0.6, size=38)
    tag(ctx, "aire que sube", 1400, 760, t, 1.0, size=38)
    stamp(ctx, "VAPOR DE AGUA", 1420, 260, t, T * 0.45, size=64, rot=-0.06, color=TEAL)
    sticker(ctx, "no es humo", 1420, 930, t, T * 0.6, style="orange", size=66, rot=0.03)

def s23(ctx, t, T):
    bg_warm(ctx, SAND, floor=None)
    s = back(prog(t, 0.3, 0.8))
    if s > 0:
        ctx.save(); ctx.translate(520, 560); ctx.scale(s, s)
        outline_box(ctx, -380, -380, 760, 760, PAPER, r=30)
        rgb(ctx, WATER); ctx.rectangle(-360, 220, 720, 140); ctx.fill()
        dome(ctx, -120, 220, 0.75); turbine_hall(ctx, 200, 220, 0.6)
        draw_text(ctx, "nuclear sin torres", 0, -320, 46, OUT, LILITA)
        ctx.restore()
    s = back(prog(t, 1.0, 1.5))
    if s > 0:
        ctx.save(); ctx.translate(1400, 560); ctx.scale(s, s)
        outline_box(ctx, -380, -380, 760, 760, PAPER, r=30)
        cooling_tower(ctx, 120, 300, 0.6, t, steam=1.0)
        coal_pile(ctx, -200, 300, 1.0)
        draw_text(ctx, "carbón con torres", 0, -320, 46, OUT, LILITA)
        ctx.restore()
    sticker(ctx, "un enfriador gigante", 960, 990, t, T * 0.5, style="orange", size=64, rot=-0.02)

def s24(ctx, t, T):
    bg_warm(ctx, (0.88, 0.86, 0.82), floor=None)
    dome(ctx, 760, 960, 2.2)
    p = ease(prog(t, 0.6, 1.6))
    ctx.save(); ctx.new_path(); ctx.rectangle(760 - 60, 100, 600 * p + 60, 900); ctx.clip()
    dome(ctx, 760, 960, 1.95, col=(0.92, 0.90, 0.86))
    for k in range(10):
        ctx.new_path(); ctx.move_to(760 - 500, 960 - k * 70); ctx.line_to(760 + 500, 960 - k * 70); ctx.set_line_width(3); rgb(ctx, OUT, 0.25); ctx.stroke()
    vessel(ctx, 760, 700, 0.75, t, rods=0.3)
    ctx.restore()
    measure(ctx, 1270, 600, 1270 - 60, 600, "~1 m", t, 1.4)
    human_silhouette(ctx, 1500, 960, 180)
    tag(ctx, "hormigón y acero", 1560, 450, t, 1.0, size=40)
    sticker(ctx, "edificio de contención", 760, 140, t, 0.3, style="orange", size=64, rot=-0.02)

def s25(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    cx, cy, r = 720, 560, 300
    p = ease(prog(t, 0.4, 1.6))
    ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 * p); ctx.close_path(); rgb(ctx, HEAT); ctx.fill()
    if p > 0.99:
        ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 / 3); ctx.close_path(); rgb(ctx, (1.0, 0.85, 0.2)); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    if t > 1.8:
        bolt(ctx, cx + 120, cy - 120, 60)
        tag(ctx, "1/3 electricidad", 1380, 420, t, 1.8, size=48)
        tag(ctx, "2/3 calor que se tira", 1380, 600, t, 2.3, size=48)
    heat_waves(ctx, cx - 120, cy + 60, t, n=3, h=140, color=WHITE, alpha=0.8)
    sticker(ctx, "igual en el carbón", 1380, 860, t, T * 0.6, style="orange", size=60, rot=0.03)

def s26(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    ctx.new_path(); ctx.move_to(0, 520); ctx.line_to(W, 520); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    off = (t * 220) % 270
    train_coal(ctx, -270 + off - 270 * 2, 500, 1.0, t, n=10)
    tag(ctx, "carbón: trenes cada día", 960, 140, t, 0.4, size=46)
    ctx.new_path(); ctx.move_to(0, 960); ctx.line_to(W, 960); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    tx = lerp(-200, 900, ease(prog(t, 1.2, 3.0)))
    truck(ctx, tx, 940, 1.1)
    tag(ctx, "nuclear: cada 1 o 2 años", 1450, 720, t, 1.6, size=46)
    sticker(ctx, "solo una parte de los haces", 1400, 840, t, T * 0.6, style="orange", size=48, rot=0.02)

def s27(ctx, t, T):
    bg_warm(ctx, (0.98, 0.88, 0.70), floor=None)
    bars_compare(ctx, 760, 900, t, 0.6)
    GUIA.draw(ctx, 1550, 600, 0.95, t, mood="think", look=(-1, 0), arm_r=-140, flip=True)
    stamp(ctx, "MITO", 1500, 220, t, 0.3, size=110, rot=-0.1)
    sticker(ctx, "no puede explotar como una bomba", 960, 1010, t, T * 0.55, style="orange", size=50, rot=-0.01)

def s28(ctx, t, T):
    bg_warm(ctx, (0.84, 0.84, 0.86), floor=None)
    card_box(ctx, 540, 470, 640, 380, "explosión de\nvapor e incendio", PAPER, t, 0.5, size=60)
    card_box(ctx, 1380, 470, 640, 380, "explosión\nnuclear", (0.88, 0.88, 0.90), t, 1.0, size=64)
    s = back(prog(t, 1.6, 2.0))
    if s > 0:
        ctx.save(); ctx.translate(1380, 470); ctx.scale(s, s)
        ctx.new_path(); ctx.move_to(-260, -150); ctx.line_to(260, 150); ctx.move_to(260, -150); ctx.line_to(-260, 150); ctx.set_line_width(18); rgb(ctx, RED); ctx.stroke(); ctx.restore()
    tag(ctx, "Chernóbil · 1986", 960, 150, t, 0.3, size=48)
    sticker(ctx, "por eso, reglas estrictas", 960, 900, t, T * 0.6, style="orange", size=60, rot=-0.02)

def s29(ctx, t, T):
    bg_room(ctx, 0, floor_y=900, wall=(0.36, 0.34, 0.32))
    spotlight(ctx, 960, 0, width=900, length=950, alpha=0.18)
    squash_pile(ctx, 900, 900, 1.0, t, on=ease(prog(t, T * 0.5, T * 0.7)))
    FERMI.draw(ctx, 1450, 640, 0.78, t, "happy" if t > T * 0.6 else "neutral", look=(-1, 0))
    tag(ctx, "Chicago · 2 dic. 1942", 480, 160, t, 0.4, size=44)
    tag(ctx, "cancha de squash", 480, 250, t, 0.9, size=36)
    s = back(prog(t, T * 0.6, T * 0.6 + 0.4))
    if s > 0: counter(ctx, 1450, 210, "28 min", "", int(110 * s), ORANGE)
    sticker(ctx, "primera reacción en cadena", 960, 1000, t, T * 0.45, style="orange", size=54, rot=-0.02)

def s30(ctx, t, T):
    bg_warm(ctx, (0.30, 0.32, 0.40), floor=None)
    for k in range(4):
        bulb(ctx, 420 + k * 260, 380, 1.1, on=ease(prog(t, 0.8 + k * 0.35, 1.1 + k * 0.35)))
    ctx.new_path(); ctx.move_to(320, 250); ctx.curve_to(700, 300, 1000, 300, 1300, 250); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    tag(ctx, "Idaho · 20 dic. 1951", 1500, 160, t, 0.4, size=42)
    s = back(prog(t, T * 0.5, T * 0.5 + 0.5))
    if s > 0:
        ctx.save(); ctx.translate(1450, 720); ctx.scale(s, s)
        outline_box(ctx, -380, -230, 760, 460, PAPER, r=24)
        counter(ctx, 0, -40, "+400", "reactores en el mundo", 150)
        ctx.restore()
    sticker(ctx, "4 bombillas", 680, 760, t, 2.2, style="orange", size=72, rot=0.03)

def s31(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    items = [("España", "7 reactores · ~20 % de su electricidad", 0.3), ("México", "Laguna Verde (Veracruz)", 0.9), ("Argentina", "Atucha y Embalse", 1.5)]
    for i, (pais, txt, t0) in enumerate(items):
        s = back(prog(t, t0, t0 + 0.45))
        if s <= 0: continue
        ctx.save(); ctx.translate(960, 260 + i * 250); ctx.scale(s, s)
        outline_box(ctx, -760, -95, 1520, 190, PAPER, r=24)
        draw_text(ctx, pais, -480, 4, 72, ORANGE, ARCHIVO)
        draw_text(ctx, txt, 260, 4, 46, OUT, LILITA)
        ctx.restore()
    tag(ctx, "datos 2024: Red Eléctrica", 960, 1010, t, 2.2, size=32)

def s32(ctx, t, T):
    bg_warm(ctx, (0.90, 0.92, 0.95), floor=None)
    outline_box(ctx, 260, 640, 1400, 60, WOOD, r=6)
    s = back(prog(t, 0.4, 0.9))
    if s > 0:
        ctx.save(); ctx.translate(700, 520); ctx.scale(s, s)
        ctx.new_path(); ctx.move_to(-180, 120); ctx.curve_to(-200, -40, -60, -120, 40, -100); ctx.curve_to(180, -80, 220, 60, 160, 120); ctx.close_path()
        rgb(ctx, (0.35, 0.40, 0.25)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
    gauge(ctx, 1320, 520, 180, 0.62 + 0.03 * math.sin(t * 3), label="uranio-235")
    if t > T * 0.45:
        draw_text(ctx, "normal: 0,72 %", 1320, 220, 46, OUT, ARCHIVO)
        draw_text(ctx, "Oklo: menos", 1320, 290, 52, RED, ARCHIVO)
    tag(ctx, "Francia · 1972", 520, 160, t, 0.3, size=44)
    tag(ctx, "mineral de Oklo (Gabón)", 700, 760, t, 0.9, size=38)
    sticker(ctx, "¿alguien ya lo usó?", 1320, 860, t, T * 0.65, style="orange", size=60, rot=0.03)

def s33(ctx, t, T):
    on = 0.5 + 0.5 * math.sin(t * 1.2)
    rock_layers(ctx, t, water=1 - on * 0.8, glow=on)
    tag(ctx, "agua subterránea", 400, 140, t, 0.5, size=40)
    tag(ctx, "veta de uranio", 960, 880, t, 1.0, size=40)
    stamp(ctx, "ENCENDIDO" if on > 0.5 else "APAGADO", 1550, 200, t, 0.3, size=64, rot=-0.06, color=ORANGE if on > 0.5 else TEAL)
    sticker(ctx, "se encendía y se apagaba", 960, 1000, t, T * 0.5, style="orange", size=56, rot=-0.02)

def s34(ctx, t, T):
    bg_warm(ctx, (0.85, 0.70, 0.50), floor=None)
    gabon_map(ctx, 560, 560, 0.9, t, 0.2)
    s = back(prog(t, 0.6, 1.1))
    if s > 0:
        ctx.save(); ctx.translate(1350, 470); ctx.scale(s, s)
        outline_box(ctx, -360, -260, 720, 520, PAPER, r=30)
        pellet(ctx, -150, 0, 1.6); draw_text(ctx, "+", 0, 10, 110, OUT, ARCHIVO)
        ctx.new_path(); ctx.move_to(150, -90); ctx.curve_to(230, 20, 230, 80, 150, 100); ctx.curve_to(70, 80, 70, 20, 150, -90); rgb(ctx, WATER); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "uranio + agua", 0, 190, 54, OUT, LILITA)
        ctx.restore()
    tag(ctx, "más de una docena de reactores naturales", 960, 990, t, 1.4, size=38)
    sticker(ctx, "la naturaleza llegó primero", 1350, 120, t, T * 0.55, style="orange", size=56, rot=0.03)

def s35(ctx, t, T):
    plant_view(ctx, t, steam=1.0)
    s = back(prog(t, T * 0.4, T * 0.4 + 0.5))
    if s > 0:
        ctx.save(); ctx.translate(520, 300); ctx.scale(s, s)
        outline_box(ctx, -320, -190, 640, 380, PAPER, r=30)
        atom_icon(ctx, -180, 0, 0.8, t); draw_text(ctx, "→", -40, 0, 80, OUT, ARCHIVO)
        kettle(ctx, 110, 30, 0.55, t); draw_text(ctx, "→", 230, 0, 80, OUT, ARCHIVO)
        ctx.restore()
    sticker(ctx, "todo para hervir agua", 1000, 160, t, T * 0.6, style="orange", size=70, rot=-0.02)

def s36(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    card_box(ctx, 480, 450, 580, 380, "sí, viviría\ncerca", (0.70, 0.90, 0.72), t, 0.3, size=78)
    card_box(ctx, 1440, 450, 580, 380, "no, prefiero\nlejos", (0.70, 0.84, 1.0), t, 0.7, size=78)
    s = back(prog(t, 1.1, 1.5))
    if s > 0:
        ctx.new_path(); ctx.arc(960, 450, 90 * s, 0, 6.283); rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "VS", 960, 455, 70 * s, WHITE, ARCHIVO)
    GUIA.draw(ctx, 960, 790, 0.7, t, mood="think", look=(math.sin(t * 1.5), -0.5), arm_r=-150)
    sticker(ctx, "¿tú qué opinas?", 960, 140, t, T * 0.4, style="orange", size=76, rot=-0.03)

def s37(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    GUIA.draw(ctx, 960, 700, 1.1, t, mood="happy", arm_r=-140 + 25 * math.sin(t * 6), arm_l=20)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártelo", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 38)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
