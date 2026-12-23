# Cómo funciona un pago con tarjeta (cómo funciona, acabado cinemático: kit/cine.py)
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *

GREEN = (0.30, 0.95, 0.55); MAG = (0.95, 0.35, 0.85); BLUE = (0.25, 0.45, 1.0)
CARD_A = (0.10, 0.22, 0.55); CARD_B = (0.30, 0.10, 0.50)
INKD = (0.02, 0.03, 0.06)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))
def on(t, t0): return prog(t, t0, t0 + 0.05) > 0

def dark(ctx, t, glow_at=(960, 540), col=CYAN, a=0.12):
    vgrad(ctx, BP_T, BP_B); glow(ctx, glow_at[0], glow_at[1], 900, col, a)

def floor_grid(ctx, t, y=820, col=CYAN):
    for i in range(-14, 15):
        ctx.move_to(960 + i * 40, y); ctx.line_to(960 + i * 260, 1080); ctx.set_line_width(1.5); ctx.set_source_rgba(col[0], col[1], col[2], 0.18); ctx.stroke()
    for k in range(7):
        yy = y + (1080 - y) * ((k + (t * 0.3) % 1) / 7) ** 1.7
        ctx.move_to(0, yy); ctx.line_to(1920, yy); ctx.set_source_rgba(col[0], col[1], col[2], 0.14); ctx.stroke()

# ------------------------------------------------------------------ objetos
def chip(ctx, x, y, s, lit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lit > 0: glow(ctx, 0, 0, 90, GOLD, 0.5 * lit)
    rrect(ctx, -34, -26, 68, 52, 9); g = cairo.LinearGradient(-34, -26, 34, 26)
    g.add_color_stop_rgb(0, 1.0, 0.88, 0.55); g.add_color_stop_rgb(1, 0.78, 0.58, 0.25); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(0.45, 0.32, 0.12, 0.8); ctx.set_line_width(2)
    for yy in (-9, 9): ctx.move_to(-34, yy); ctx.line_to(-12, yy); ctx.move_to(12, yy); ctx.line_to(34, yy)
    ctx.move_to(0, -26); ctx.line_to(0, -10); ctx.move_to(0, 10); ctx.line_to(0, 26); ctx.stroke()
    rrect(ctx, -12, -10, 24, 20, 4); ctx.stroke()
    ctx.restore()

def card(ctx, x, y, w, t, rot=0.0, back_side=False, num="4000 1234 5678 9017", col=(CARD_A, CARD_B), chip_lit=0.0,
         antenna=0.0, stripe_hi=0.0, flip=1.0, shadow=True, name=True):
    h = w * 53.98 / 85.6
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(flip if abs(flip) > 0.02 else 0.02, 1)
    if shadow: glow(ctx, 0, h * 0.15, w * 0.8, col[0], 0.35)
    rrect(ctx, -w / 2, -h / 2, w, h, w * 0.045)
    g = cairo.LinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.add_color_stop_rgb(0, *col[0]); g.add_color_stop_rgb(1, *col[1]); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_line_width(2.5); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.stroke()
    # brillo
    ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.045); ctx.clip()
    sx = -w + ((t * 0.25) % 1) * 3 * w
    g2 = cairo.LinearGradient(sx - w * 0.3, 0, sx + w * 0.3, 0); g2.add_color_stop_rgba(0, 1, 1, 1, 0); g2.add_color_stop_rgba(0.5, 1, 1, 1, 0.12); g2.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g2); ctx.paint()
    if antenna > 0:
        for k in range(3):
            m = w * (0.06 + k * 0.022)
            rrect(ctx, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, w * 0.03); ctx.set_line_width(w * 0.008)
            ctx.set_source_rgba(1.0, 0.62, 0.30, antenna); ctx.stroke()
    ctx.restore()
    k = w / 600.0
    if back_side:
        ctx.rectangle(-w / 2, -h / 2 + h * 0.12, w, h * 0.2); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
        if stripe_hi > 0:
            for i in range(3):
                ctx.move_to(-w / 2, -h / 2 + h * (0.16 + i * 0.06)); ctx.line_to(w / 2, -h / 2 + h * (0.16 + i * 0.06))
                ctx.set_line_width(2 * k); ctx.set_source_rgba(CYAN[0], CYAN[1], CYAN[2], stripe_hi); ctx.stroke()
        rrect(ctx, -w * 0.42, -h * 0.02, w * 0.6, h * 0.14, 4 * k); ctx.set_source_rgb(0.92, 0.92, 0.90); ctx.fill()
        rrect(ctx, w * 0.22, -h * 0.02, w * 0.16, h * 0.14, 4 * k); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        draw_text(ctx, "123", w * 0.30, h * 0.05, 30 * k, INKD, RUBIK)
    else:
        chip(ctx, -w * 0.30, -h * 0.06, 1.25 * k, chip_lit)
        for i in range(4):  # ondas sin contacto
            ctx.arc(-w * 0.12, -h * 0.06, (10 + i * 9) * k, -0.7, 0.7); ctx.set_line_width(3 * k); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.stroke()
        if num: draw_text(ctx, num, 0, h * 0.20, 40 * k, (0.95, 0.95, 1.0), RUBIK)
        if name: draw_text(ctx, "TITULAR  ·  12/29", -w * 0.18, h * 0.36, 24 * k, (0.85, 0.88, 1.0), RUBIK)
        for i, c in enumerate(((0.95, 0.30, 0.20), (1.0, 0.70, 0.15))):
            ctx.arc(w * 0.30 + i * 34 * k, h * 0.33, 26 * k, 0, 2 * math.pi); ctx.set_source_rgba(c[0], c[1], c[2], 0.85); ctx.fill()
    ctx.restore()

def terminal(ctx, x, y, s, t, screen="", scol=CYAN, ok=0.0, beep=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    glow(ctx, 0, -60, 260, scol, 0.18)
    rrect(ctx, -120, -230, 240, 420, 34); ctx.set_source_rgb(0.08, 0.09, 0.12); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.stroke()
    rrect(ctx, -95, -205, 190, 130, 12); ctx.set_source_rgb(0.02, 0.06, 0.10); ctx.fill()
    if ok > 0:
        glow(ctx, 0, -140, 110, GREEN, 0.5 * ok)
        ctx.move_to(-40, -142); ctx.line_to(-10, -112); ctx.line_to(45, -172); ctx.set_line_width(12); ctx.set_source_rgba(GREEN[0], GREEN[1], GREEN[2], ok); ctx.stroke()
    elif screen: draw_text(ctx, screen, 0, -140, 34, scol, LILITA)
    for r in range(4):
        for c in range(3):
            rrect(ctx, -82 + c * 60, -50 + r * 50, 44, 36, 8); ctx.set_source_rgb(0.18, 0.20, 0.26); ctx.fill()
    if beep:
        for i in range(3):
            ph = (t * 1.5 + i / 3) % 1
            ctx.arc(0, -240, 40 + ph * 120, math.pi * 1.15, math.pi * 1.85); ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ctx.stroke()
    ctx.restore()

def phone(ctx, x, y, s, t, scr=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -180, 180, 360, 30); ctx.set_source_rgb(0.06, 0.07, 0.09); ctx.fill()
    rrect(ctx, -80, -168, 160, 336, 22); g = cairo.LinearGradient(0, -168, 0, 168); g.add_color_stop_rgb(0, 0.10, 0.20, 0.40); g.add_color_stop_rgb(1, 0.05, 0.08, 0.18); ctx.set_source(g); ctx.fill()
    if scr: scr(ctx)
    ctx.restore()

def hand(ctx, x, y, s, col=(0.85, 0.66, 0.52)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rgb(ctx, col)
    rrect(ctx, -70, -10, 150, 120, 50); ctx.fill()
    for i in range(4): rrect(ctx, -60 + i * 34, -70 + abs(i - 1.5) * 10, 28, 90, 14); ctx.fill()
    ctx.save(); ctx.translate(80, 40); ctx.rotate(-0.8); rrect(ctx, -14, -60, 28, 80, 14); ctx.fill(); ctx.restore()
    ctx.restore()

def node(ctx, x, y, title, sub, col, t, t0, icon=None, active=False, w=300, h=190):
    p = pop(t, t0)
    if not on(t, t0): return
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    if active: glow(ctx, 0, 0, 260, col, 0.30 + 0.10 * math.sin(t * 6))
    rrect(ctx, -w / 2, -h / 2, w, h, 24); ctx.set_source_rgba(0.03, 0.07, 0.13, 0.92); ctx.fill()
    neon_rect(ctx, -w / 2, -h / 2, w, h, col, 3)
    if icon: icon(ctx, 0, -h * 0.13, col)
    label(ctx, title, 0, h * 0.20, 36, WHITE, font=LILITA)
    if sub: label(ctx, sub, 0, h * 0.38, 24, (0.75, 0.85, 0.95))
    ctx.restore()

def ic_person(ctx, x, y, col):
    rgb(ctx, col); ctx.arc(x, y - 22, 18, 0, 2 * math.pi); ctx.fill(); rrect(ctx, x - 26, y, 52, 34, 14); ctx.fill()
def ic_shop(ctx, x, y, col):
    rgb(ctx, col); ctx.rectangle(x - 40, y - 10, 80, 46); ctx.fill()
    for i in range(4): ctx.move_to(x - 48 + i * 24, y - 10); ctx.line_to(x - 36 + i * 24, y - 40); ctx.line_to(x - 24 + i * 24, y - 10); ctx.fill()
    ctx.rectangle(x - 10, y + 10, 20, 26); ctx.set_source_rgb(0.03, 0.07, 0.13); ctx.fill()
def ic_bank(ctx, x, y, col):
    rgb(ctx, col); ctx.move_to(x - 48, y - 18); ctx.line_to(x, y - 48); ctx.line_to(x + 48, y - 18); ctx.close_path(); ctx.fill()
    for i in range(4): ctx.rectangle(x - 38 + i * 24, y - 14, 10, 40); ctx.fill()
    ctx.rectangle(x - 50, y + 28, 100, 8); ctx.fill()
def ic_globe(ctx, x, y, col):
    ctx.arc(x, y, 38, 0, 2 * math.pi); ctx.set_line_width(4); rgb(ctx, col); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.scale(0.45, 1); ctx.arc(0, 0, 38, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    ctx.move_to(x - 38, y); ctx.line_to(x + 38, y); ctx.stroke()
def ic_card(ctx, x, y, col):
    rrect(ctx, x - 44, y - 28, 88, 56, 8); ctx.set_line_width(4); rgb(ctx, col); ctx.stroke(); ctx.rectangle(x - 30, y - 12, 20, 16); ctx.fill()

def packet(ctx, pts, t, t0, dur, col=GOLD, r=14, label_txt=None):
    p = prog(t, t0, t0 + dur)
    if p <= 0 or p >= 1: return None
    L = [0];
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    d = ease_io(p) * L[-1]
    for i in range(len(pts) - 1):
        if d <= L[i + 1]:
            u = (d - L[i]) / max(1e-6, L[i + 1] - L[i]); x = pts[i][0] + u * (pts[i + 1][0] - pts[i][0]); y = pts[i][1] + u * (pts[i + 1][1] - pts[i][1]); break
    glow(ctx, x, y, r * 5, col, 0.6); rrect(ctx, x - r * 1.4, y - r, r * 2.8, r * 2, 5); rgb(ctx, col); ctx.fill()
    ctx.move_to(x - r * 1.4, y - r); ctx.line_to(x, y); ctx.line_to(x + r * 1.4, y - r); ctx.set_line_width(2.5); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.stroke()
    if label_txt: label(ctx, label_txt, x, y - r * 2.6, 26, col, font=LILITA)
    return x, y

def coins(ctx, x, y, n, t, col=GOLD, s=1.0):
    for i in range(n):
        yy = y - i * 14 * s
        ctx.save(); ctx.translate(x, yy); ctx.scale(1, 0.38)
        ctx.arc(0, 0, 50 * s, 0, 2 * math.pi); rgb(ctx, (col[0] * 0.75, col[1] * 0.7, col[2] * 0.5)); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(x, yy - 6 * s); ctx.scale(1, 0.38); ctx.arc(0, 0, 50 * s, 0, 2 * math.pi); rgb(ctx, col); ctx.fill(); ctx.restore()

def binary_rain(ctx, t, col=CYAN, a=0.25, seed=3):
    rnd = random.Random(seed)
    for i in range(40):
        x = rnd.uniform(0, 1920); sp = rnd.uniform(60, 160); y = (rnd.uniform(0, 1200) + t * sp) % 1200 - 60
        label(ctx, rnd.choice("01"), x, y, 26, (col[0], col[1], col[2]), shadow=False) if a else None

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    dark(ctx, t, (1150, 520), CYAN, 0.16); floor_grid(ctx, t)
    terminal(ctx, 1250, 640, 1.25, t, "$ 250", CYAN, ok=ease(prog(t, T * 0.25, T * 0.32)), beep=t > T * 0.18)
    k = ease(prog(t, 0, T * 0.2)); card(ctx, 600 + 380 * k, 420 - 60 * k, 420, t, rot=-0.25 + 0.15 * k, chip_lit=k)
    hand(ctx, 600 + 380 * k - 40, 520 - 60 * k, 1.0)
    for i, n in enumerate(("TIENDA", "BANCO", "RED", "TU BANCO")):
        p = prog(t, T * 0.35 + i * 0.5, T)
        if p > 0: node(ctx, 260 + i * 0, 140 + i * 150, n, None, GOLD if i == 3 else CYAN, t, T * 0.35 + i * 0.5, w=300, h=110)
    big_number(ctx, "2 s", 1660, 300, t, 0.5, 150, GOLD)
    sticker(ctx, "PIP · APROBADO", 1250, 1000, t, T * 0.3, style="orange", size=60)

def s02(ctx, t, T):
    dark(ctx, t, (960, 520), WARN, 0.12)
    terminal(ctx, 560, 600, 1.1, t, ok=1.0)
    label(ctx, "APROBADO", 560, 860, 56, GREEN, font=LILITA)
    neon_arrow(ctx, 760, 520, 1150, 520, GOLD, 6, ease(prog(t, 0.4, 1.2)))
    coins(ctx, 1400, 620, 5, t)
    a = ease(prog(t, T * 0.3, T * 0.45))
    if a > 0:
        ctx.move_to(1260, 400); ctx.line_to(1540, 680); ctx.move_to(1540, 400); ctx.line_to(1260, 680); ctx.set_line_width(18); ctx.set_source_rgba(WARN[0], WARN[1], WARN[2], a); ctx.stroke()
        glow(ctx, 1400, 540, 220, WARN, 0.3 * a)
    sticker(ctx, "AÚN NO HAY DINERO", 1400, 220, t, T * 0.35, style="orange", size=66)
    tag(ctx, "es una promesa", 1400, 850, t, T * 0.6, size=40)

def s03(ctx, t, T):
    dark(ctx, t, (960, 540), GOLD, 0.12)
    card(ctx, 560, 520, 520, t, rot=-0.12, chip_lit=0.6 + 0.4 * math.sin(t * 4))
    label(ctx, "?", 960, 560, 300, GOLD, font=LILITA)
    # plancha
    ctx.save(); ctx.translate(1420, 560 + 10 * math.sin(t * 2)); ctx.scale(1.3, 1.3)
    ctx.move_to(-150, 60); ctx.curve_to(-150, -10, -60, -70, 150, -60); ctx.line_to(150, 60); ctx.close_path()
    g = cairo.LinearGradient(0, -70, 0, 60); g.add_color_stop_rgb(0, 0.85, 0.88, 0.95); g.add_color_stop_rgb(1, 0.45, 0.50, 0.60); ctx.set_source(g); ctx.fill()
    ctx.move_to(-40, -50); ctx.curve_to(-30, -120, 110, -120, 120, -60); ctx.set_line_width(22); ctx.set_source_rgb(0.20, 0.22, 0.30); ctx.stroke()
    glow(ctx, 0, 70, 180, AMBER, 0.4)
    ctx.restore()
    for i in range(5):
        ph = (t * 0.5 + i / 5) % 1; ctx.arc(1360 + i * 30, 430 - ph * 200, 10 + ph * 16, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.25 * (1 - ph)); ctx.fill()
    sticker(ctx, "QUÉDATE AL FINAL", 960, 160, t, 0.6, style="orange", size=70)

def s04(ctx, t, T):
    dark(ctx, t, (960, 520), CYAN, 0.15); binary_rain(ctx, t)
    label(ctx, "¿QUÉ PASA EN UN PAGO?", 960, 170, 96, WHITE, font=LILITA)
    parts = (("tarjeta", ic_card), ("tienda", ic_shop), ("red", ic_globe), ("banco", ic_bank))
    for i, (n, ic) in enumerate(parts):
        node(ctx, 330 + i * 420, 560, n.upper(), None, CYAN if i < 3 else GOLD, t, 0.5 + i * 0.35, icon=ic, w=320, h=220)
        if i < 3: neon_arrow(ctx, 500 + i * 420, 560, 570 + i * 420, 560, GOLD, 5, ease(prog(t, 0.8 + i * 0.35, 1.2 + i * 0.35)), head=18)
    sticker(ctx, "PIEZA POR PIEZA", 960, 880, t, T * 0.5, style="orange", size=66)

def s05(ctx, t, T):
    dark(ctx, t); blueprint(ctx, t)
    W = 900; H = W * 53.98 / 85.6
    card(ctx, 900, 520, W, t, num=None, name=False)
    measure(ctx, 450, 860, 1350, 860, "85,6 mm", t, 0.6, GOLD)
    measure(ctx, 1420, 520 - H / 2, 1420, 520 + H / 2, "53,98 mm", t, 1.2, GOLD)
    tag(ctx, "norma ISO/IEC 7810", 1620, 160, t, T * 0.4, size=40)
    sticker(ctx, "MISMA MEDIDA EN TODO EL MUNDO", 700, 140, t, T * 0.55, style="orange", size=52)

def s06(ctx, t, T):
    dark(ctx, t)
    p = ease(prog(t, 0.3, T * 0.5))
    W = 640
    card(ctx, 960 - 300 * p, 520 - 120 * p, W, t, rot=-0.08, antenna=p, num=None, name=False)
    card(ctx, 960 + 300 * p, 520 + 140 * p, W, t, rot=0.06, back_side=True, stripe_hi=p)
    if p > 0.6:
        callout(ctx, 960 - 300 - 190, 520 - 120 - 20, 280, 250, "chip", t, T * 0.5, color=GOLD)
        callout(ctx, 960 - 300 + 250, 520 - 120 - 170, 1100, 140, "antena de cobre", t, T * 0.6, color=AMBER)
        callout(ctx, 960 + 300, 520 + 140 - 140, 1600, 420, "banda magnética", t, T * 0.7, color=CYAN)
    sticker(ctx, "LO QUE NO SE VE", 420, 940, t, T * 0.3, style="orange", size=62)

def s07(ctx, t, T):
    dark(ctx, t)
    digits = "4000123456789017"
    x0 = 240
    for i, d in enumerate(digits):
        x = x0 + i * 92 + (i // 4) * 30
        p = pop(t, 0.3 + i * 0.06)
        if not on(t, 0.3 + i * 0.06): continue
        col = GOLD if i == 0 else (CYAN if i < 8 else (GREEN if i == 15 else WHITE))
        ctx.save(); ctx.translate(x, 470); ctx.scale(p, p)
        rrect(ctx, -38, -60, 76, 120, 12); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.9); ctx.fill(); neon_rect(ctx, -38, -60, 76, 120, col, 2)
        draw_text(ctx, d, 0, 0, 80, col, LILITA); ctx.restore()
    if t > T * 0.3:
        neon_line(ctx, [(200, 580), (1010, 580)], CYAN, 4, ease(prog(t, T * 0.3, T * 0.45)))
        label(ctx, "banco emisor (6 a 8 dígitos)", 600, 640, 38, CYAN, font=LILITA)
    for i, (d, n, c) in enumerate((("4", "Visa", GOLD), ("5 · 2", "Mastercard", AMBER), ("3", "American Express", CYAN))):
        if t > T * 0.45 + i * 0.6:
            rrect(ctx, 260 + i * 480, 760, 420, 120, 24); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.9); ctx.fill(); neon_rect(ctx, 260 + i * 480, 760, 420, 120, c, 3)
            draw_text(ctx, d, 330 + i * 480, 820, 64, c, LILITA); label(ctx, n, 520 + i * 480, 822, 36, WHITE, font=LILITA)
    sticker(ctx, "NO SON AL AZAR", 960, 200, t, 0.6, style="orange", size=72)

def s08(ctx, t, T):
    dark(ctx, t, (1400, 540), GREEN, 0.10)
    digits = "400012345678901"
    for i, d in enumerate(digits):
        x = 200 + i * 80 + (i // 4) * 24
        draw_text(ctx, d, x, 400, 76, WHITE, LILITA)
    x = 200 + 15 * 80 + 3 * 24
    p = pop(t, T * 0.2)
    if on(t, T * 0.2):
        ctx.save(); ctx.translate(x, 400); ctx.scale(p, p); glow(ctx, 0, 0, 120, GREEN, 0.6); draw_text(ctx, "7", 0, 0, 96, GREEN, LILITA); ctx.restore()
        label(ctx, "dígito de control", x, 520, 36, GREEN, font=LILITA)
    tag(ctx, "Hans Peter Luhn · IBM", 560, 690, t, T * 0.35, size=42); tag(ctx, "patente: 1954 → 1960", 560, 780, t, T * 0.45, size=38)
    if t > T * 0.6:
        draw_text(ctx, "4000 1234 5678 9011", 1400, 880, 54, WARN, RUBIK)
        stamp(ctx, "ERROR", 1400, 770, t, T * 0.65, size=70, color=RED)
    sticker(ctx, "UN TRUCO MATEMÁTICO", 960, 160, t, 0.5, style="orange", size=66)

def s09(ctx, t, T):
    dark(ctx, t); blueprint(ctx, t)
    ds = [int(c) for c in "4000123456789017"]
    k = prog(t, 0.5, T * 0.6)
    tot = 0
    for i, d in enumerate(ds):
        pos = 15 - i
        dbl = pos % 2 == 1
        v = d * 2 if dbl else d
        if v > 9: v -= 9
        x = 170 + i * 104; show = k * 16 > (15 - i)
        draw_text(ctx, str(d), x, 360, 70, GOLD if dbl else WHITE, LILITA)
        if dbl: label(ctx, "×2", x, 290, 30, GOLD, font=LILITA)
        if show:
            draw_text(ctx, str(v), x, 520, 64, CYAN, LILITA); tot += v
            ctx.move_to(x, 410); ctx.line_to(x, 470); ctx.set_line_width(3); rgb(ctx, CYAN); ctx.stroke()
    if k >= 1:
        big_number(ctx, f"SUMA = {tot}", 960, 720, t, T * 0.62, 110, GREEN if tot % 10 == 0 else WARN)
        label(ctx, "termina en 0: número bien escrito", 960, 880, 44, WHITE, font=LILITA)
    sticker(ctx, "SOLO ATRAPA ERRORES", 1500, 160, t, T * 0.8, style="orange", size=56)

def s10(ctx, t, T):
    dark(ctx, t)
    card(ctx, 960, 260, 700, t, back_side=True, stripe_hi=0.8, shadow=False)
    # zoom de la banda
    rrect(ctx, 120, 520, 1680, 360, 20); ctx.set_source_rgb(0.04, 0.04, 0.05); ctx.fill(); neon_rect(ctx, 120, 520, 1680, 360, CYAN, 3)
    ctx.move_to(600, 330); ctx.line_to(120, 520); ctx.move_to(1320, 330); ctx.line_to(1800, 520); ctx.set_line_width(2); ctx.set_source_rgba(CYAN[0], CYAN[1], CYAN[2], 0.5); ctx.stroke()
    rnd = random.Random(4)
    for tr in range(3):
        y = 590 + tr * 110; bits = [rnd.random() > 0.5 for _ in range(26)]
        for i, b in enumerate(bits):
            x = 170 + i * 62 - (t * 40) % 62
            col = GOLD if b else MAG
            if b: neon_arrow(ctx, x - 22, y, x + 22, y, col, 4, 1, head=12)
            else: neon_arrow(ctx, x + 22, y, x - 22, y, col, 4, 1, head=12)
        label(ctx, f"pista {tr + 1}", 1900 - 60, y - 40, 24, (0.7, 0.8, 0.9), align="r")
    sticker(ctx, "IMANES DIMINUTOS", 480, 960, t, T * 0.35, style="orange", size=62)
    tag(ctx, "número · vencimiento · códigos", 1350, 980, t, T * 0.5, size=36)

def s11(ctx, t, T):
    dark(ctx, t)
    x = 300 + 1300 * ease_io(prog(t, 0.4, T * 0.7))
    card(ctx, x, 420, 560, t, back_side=True, stripe_hi=0.5)
    # cabezal
    rrect(ctx, 920, 250, 90, 110, 12); ctx.set_source_rgb(0.55, 0.58, 0.64); ctx.fill(); ctx.rectangle(955, 340, 20, 40); ctx.fill()
    label(ctx, "cabezal lector", 965, 210, 34, WHITE, font=LILITA)
    # señal
    pts = []
    for i in range(160):
        xx = 200 + i * 10; on_ = abs(x - 965) < 280
        pts.append((xx, 800 + (60 * math.sin(i * 0.5 + t * 8) * (1 if on_ else 0.05))))
    neon_line(ctx, pts, GREEN, 3, 1)
    label(ctx, "de corriente eléctrica a números", 960, 940, 40, GREEN, font=LILITA)
    sticker(ctx, "COMO UNA GRABADORA", 1500, 160, t, T * 0.3, style="orange", size=58)

def s12(ctx, t, T):
    dark(ctx, t, (960, 540), WARN, 0.14)
    # cajero
    rrect(ctx, 260, 160, 520, 820, 30); ctx.set_source_rgb(0.12, 0.13, 0.17); ctx.fill()
    rrect(ctx, 320, 230, 400, 260, 12); ctx.set_source_rgb(0.05, 0.15, 0.25); ctx.fill(); label(ctx, "CAJERO", 520, 360, 50, CYAN, font=LILITA)
    rrect(ctx, 400, 560, 240, 50, 10); ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.fill()
    a = 0.6 + 0.4 * math.sin(t * 5)
    rrect(ctx, 380, 545, 280, 80, 12); ctx.set_source_rgba(WARN[0], WARN[1], WARN[2], 0.35 * a); ctx.fill(); neon_rect(ctx, 380, 545, 280, 80, WARN, 3)
    label(ctx, "skimmer", 520, 670, 40, WARN, font=LILITA)
    card(ctx, 1200, 400, 480, t, back_side=True, stripe_hi=0.6)
    k = ease(prog(t, T * 0.35, T * 0.6))
    card(ctx, 1200 + 300 * k, 400 + 300 * k, 480, t, back_side=True, stripe_hi=0.6, col=((0.35, 0.06, 0.08), (0.20, 0.04, 0.10)))
    if k > 0.9: label(ctx, "COPIA IDÉNTICA", 1500, 980, 50, WARN, font=LILITA)
    sticker(ctx, "SIEMPRE DICE LO MISMO", 1300, 140, t, 0.6, style="orange", size=60)

def s13(ctx, t, T):
    dark(ctx, t, (960, 540), GOLD, 0.15)
    k = ease(prog(t, 0, T * 0.35)); z = 1 + 2.0 * k
    cx = 960 + (768 - 960) * k; cy = 540 + (516 - 540) * k
    ctx.save(); ctx.translate(960 - 360 * k, 540); ctx.scale(z, z); ctx.translate(-cx, -cy)
    card(ctx, 960, 540, 640, t, chip_lit=1.0, num=None, name=False); ctx.restore()
    if t > T * 0.4:
        a = ease(prog(t, T * 0.4, T * 0.55))
        neon_rect(ctx, 1220, 300, 560, 480, CYAN, 3, a)
        for i, (n, c) in enumerate((("procesador", CYAN), ("memoria", CYAN), ("CLAVE SECRETA", GOLD))):
            if t > T * 0.45 + i * 0.5:
                label(ctx, n, 1500, 390 + i * 130, 48 if i < 2 else 56, c, font=LILITA)
        if t > T * 0.7:
            ctx.save(); ctx.translate(1500, 720); rgb(ctx, GOLD); ctx.arc(-40, 0, 26, 0, 2 * math.pi); ctx.set_line_width(10); ctx.stroke(); ctx.rectangle(-14, -6, 90, 12); ctx.fill(); ctx.rectangle(50, 6, 10, 22); ctx.fill(); ctx.restore()
    sticker(ctx, "UNA COMPUTADORA", 440, 160, t, T * 0.3, style="orange", size=66)

def s14(ctx, t, T):
    dark(ctx, t); blueprint(ctx, t)
    ins = (("$ 250", WHITE), ("23/12 14:05", WHITE), ("azar: 7F3A", MAG), ("contador: 128", CYAN))
    for i, (s, c) in enumerate(ins):
        p = prog(t, 0.4 + i * 0.5, 1.0 + i * 0.5)
        if p <= 0: continue
        y = 260 + i * 160
        rrect(ctx, 140, y - 50, 400, 100, 20); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.9); ctx.fill(); neon_rect(ctx, 140, y - 50, 400, 100, c, 3)
        label(ctx, s, 340, y + 4, 42, c, font=LILITA)
        neon_line(ctx, [(540, y), (740, y), (860, 540)], c, 3, ease(p), glow_w=8)
    chip(ctx, 960, 540, 3.2, 0.8 + 0.2 * math.sin(t * 6))
    rgb(ctx, GOLD); label(ctx, "+ clave secreta", 960, 720, 38, GOLD, font=LILITA)
    if t > T * 0.55:
        neon_arrow(ctx, 1100, 540, 1300, 540, GOLD, 6, ease(prog(t, T * 0.55, T * 0.65)))
        p = pop(t, T * 0.65)
        if on(t, T * 0.65):
            ctx.save(); ctx.translate(1580, 540); ctx.scale(p, p)
            rrect(ctx, -260, -90, 520, 180, 24); ctx.set_source_rgba(0.10, 0.08, 0.02, 0.9); ctx.fill(); neon_rect(ctx, -260, -90, 520, 180, GOLD, 4)
            draw_text(ctx, "9C 4E A1 07 3B D2 58 F6", 0, -10, 40, GOLD, RUBIK); label(ctx, "criptograma", 0, 60, 34, WHITE, font=LILITA)
            ctx.restore()
    sticker(ctx, "FIRMA ÚNICA", 1580, 840, t, T * 0.8, style="orange", size=66)

def s15(ctx, t, T):
    dark(ctx, t, (960, 540), GREEN, 0.08)
    for i, (cnt, code) in enumerate(((128, "9C 4E A1 07"), (129, "21 F0 6B DE"), (130, "C7 33 9A 05"))):
        if t > 0.4 + i * 0.6:
            y = 260 + i * 200
            label(ctx, f"compra {cnt}", 420, y, 46, CYAN, font=LILITA); draw_text(ctx, code, 1000, y, 62, GOLD, RUBIK)
    if t > T * 0.45:
        draw_text(ctx, "9C 4E A1 07", 1000, 880, 62, WARN, RUBIK); label(ctx, "copia reusada", 420, 880, 46, WARN, font=LILITA)
        stamp(ctx, "RECHAZADO", 1550, 860, t, T * 0.5, size=66, color=RED)
    sticker(ctx, "NUNCA SE REPITE", 1500, 120, t, T * 0.25, style="orange", size=62)

def s16(ctx, t, T):
    dark(ctx, t)
    for i, (n, c) in enumerate((("E", "Europay"), ("M", "Mastercard"), ("V", "Visa"))):
        p = pop(t, 0.4 + i * 0.35)
        if not on(t, 0.4 + i * 0.35): continue
        ctx.save(); ctx.translate(520 + i * 440, 360); ctx.scale(p, p)
        draw_text(ctx, n, 0, 0, 230, GOLD, LILITA); label(ctx, c, 0, 160, 40, WHITE, font=LILITA); ctx.restore()
    tag(ctx, "años noventa", 960, 120, t, 1.6, size=40)
    # barras: fraude en tiendas baja, internet sube
    k = ease(prog(t, T * 0.45, T * 0.8))
    for i, (n, h0, h1, c) in enumerate((("en tiendas", 280, 80, CYAN), ("por internet", 90, 260, WARN))):
        x = 760 + i * 400; h = h0 + (h1 - h0) * k
        ctx.rectangle(x - 80, 1000 - h, 160, h); rgb(ctx, c); ctx.fill(); label(ctx, n, x, 1040, 32, WHITE, font=LILITA)
    label(ctx, "fraude (ilustrativo)", 1500, 900, 28, (0.7, 0.8, 0.9))

def s17(ctx, t, T):
    dark(ctx, t, (1300, 540), AMBER, 0.12)
    terminal(ctx, 1450, 640, 1.1, t, "ACERCA", CYAN)
    for i in range(6):
        ph = (t * 1.2 + i / 6) % 1
        ctx.arc(1450, 400, 60 + ph * 520, math.pi * 0.75, math.pi * 1.25); ctx.set_line_width(5); ctx.set_source_rgba(CYAN[0], CYAN[1], CYAN[2], 0.5 * (1 - ph)); ctx.stroke()
    card(ctx, 650, 460, 620, t, rot=-0.05, antenna=1.0, num=None, name=False)
    label(ctx, "13,56 MHz", 1450, 180, 70, CYAN, font=LILITA)
    big_number(ctx, "SIN BATERÍA", 650, 820, t, T * 0.45, 80, GOLD)
    sticker(ctx, "ANTENA DE COBRE", 650, 140, t, 0.6, style="orange", size=62)

def s18(ctx, t, T):
    dark(ctx, t, (960, 540), AMBER, 0.10)
    d = 700 - 520 * ease_io(prog(t, 0.3, T * 0.5))
    terminal(ctx, 1500, 620, 1.0, t, ok=ease(prog(t, T * 0.62, T * 0.7)), beep=d < 250)
    card(ctx, 1500 - 220 - d, 420, 480, t, rot=-0.1, antenna=1.0 if d < 250 else 0.25, chip_lit=1.0 if d < 250 else 0.0, num=None, name=False)
    measure(ctx, 1500 - 220 - d + 240, 760, 1380, 760, f"{max(1, int(d / 18))} cm", t, 0.3, GOLD)
    if d < 250:
        for i in range(8):
            ph = (t * 2 + i / 8) % 1; x = 1500 - 220 - d + 240 + ph * (d + 0); ctx.arc(x, 420, 6, 0, 2 * math.pi); rgb(ctx, GOLD); ctx.fill()
    sticker(ctx, "UNOS POCOS CENTÍMETROS", 760, 140, t, T * 0.4, style="orange", size=58)

def s19(ctx, t, T):
    dark(ctx, t, (960, 540), GOLD, 0.10)
    label(ctx, "¿TE HAN CLONADO UNA TARJETA?", 960, 200, 86, WHITE, font=LILITA)
    for i, (n, ic) in enumerate((("en una tienda", ic_shop), ("en un cajero", ic_bank), ("por internet", ic_globe))):
        node(ctx, 480 + i * 480, 560, n.upper(), None, (CYAN, GOLD, WARN)[i], t, 0.6 + i * 0.35, icon=ic, w=380, h=240)
    sticker(ctx, "CUÉNTALO EN LOS COMENTARIOS", 960, 900, t, T * 0.5, style="orange", size=58)

def s20(ctx, t, T):
    dark(ctx, t, (700, 540), GREEN, 0.12)
    def scr(c):
        draw_text(c, "4000 •••• •••• 9017", 0, -80, 20, (0.6, 0.7, 0.8), RUBIK)
        rrect(c, -60, -30, 120, 76, 10); c.set_source_rgb(0.20, 0.35, 0.80); c.fill(); draw_text(c, "PAY", 0, 8, 26, WHITE, LILITA)
    phone(ctx, 560, 540, 1.7, t, scr)
    k = ease(prog(t, T * 0.25, T * 0.5))
    draw_text(ctx, "4000 1234 5678 9017", 1350, 330, 52, WHITE, RUBIK)
    label(ctx, "número real", 1350, 260, 34, (0.7, 0.8, 0.9), font=LILITA)
    if k > 0:
        ctx.move_to(1050, 330); ctx.line_to(1050 + 600 * k, 330); ctx.set_line_width(6); rgb(ctx, WARN); ctx.stroke()
        neon_arrow(ctx, 1350, 400, 1350, 520, GOLD, 5, k)
        draw_text(ctx, "4895 7730 1146 0082", 1350, 600, 52, GREEN, RUBIK); label(ctx, "TOKEN: solo vale en este aparato", 1350, 680, 38, GREEN, font=LILITA)
    sticker(ctx, "UN NÚMERO SUSTITUTO", 1350, 900, t, T * 0.6, style="orange", size=60)

def s21(ctx, t, T):
    dark(ctx, t)
    terminal(ctx, 520, 600, 1.2, t, "PIN: " + "•" * min(4, int(max(0, t - 0.6) * 3)), CYAN)
    for i, (n, c) in enumerate((("lo comprueba el chip", GOLD), ("viaja cifrado al banco", CYAN), ("compra pequeña: a veces sin PIN", GREEN))):
        if t > T * 0.25 + i * T * 0.2:
            rrect(ctx, 980, 260 + i * 210, 760, 150, 24); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.9); ctx.fill(); neon_rect(ctx, 980, 260 + i * 210, 760, 150, c, 3)
            label(ctx, n, 1360, 345 + i * 210, 44, c, font=LILITA)
    sticker(ctx, "PIN o NIP", 520, 150, t, 0.5, style="orange", size=66)

NODES = [(250, 540), (720, 540), (1200, 540), (1670, 540)]
def route(ctx, t, T, active=None, back_=False, t0=0.3):
    names = (("TÚ", "pagas", ic_person, CYAN), ("TIENDA", "y su banco", ic_shop, CYAN), ("RED", "Visa, Mastercard…", ic_globe, MAG), ("TU BANCO", "el emisor", ic_bank, GOLD))
    for i, (n, s, ic, c) in enumerate(names):
        node(ctx, NODES[i][0], NODES[i][1], n, s, c, t, t0 + i * 0.25, icon=ic, active=(active == i), w=330, h=230)
    for i in range(3):
        neon_line(ctx, [(NODES[i][0] + 170, 540), (NODES[i + 1][0] - 170, 540)], (0.5, 0.6, 0.8), 3, ease(prog(t, t0 + 0.3 + i * 0.25, t0 + 0.6 + i * 0.25)), glow_w=6)

def s22(ctx, t, T):
    dark(ctx, t); floor_grid(ctx, t, 860)
    route(ctx, t, T, active=int(prog(t, T * 0.3, T) * 4) if t > T * 0.3 else None)
    label(ctx, "adquirente", 720, 720, 32, (0.7, 0.8, 0.9)); label(ctx, "emisor", 1670, 720, 32, (0.7, 0.8, 0.9))
    sticker(ctx, "4 ACTORES", 960, 180, t, 0.4, style="orange", size=80)

def s23(ctx, t, T):
    dark(ctx, t); route(ctx, t, T, active=1, t0=0)
    rrect(ctx, 320, 760, 1280, 220, 22); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.92); ctx.fill(); neon_rect(ctx, 320, 760, 1280, 220, GOLD, 3)
    fields = ("tarjeta: 4000…9017", "monto: $250", "moneda: MXN", "tienda: 0428", "hora: 14:05", "criptograma: 9C4E…")
    for i, f in enumerate(fields):
        if t > 0.6 + i * 0.35: label(ctx, f, 540 + (i % 3) * 430, 830 + (i // 3) * 80, 34, GOLD if i == 5 else WHITE, font=LILITA)
    packet(ctx, [NODES[0], NODES[1]], t, T * 0.55, T * 0.35, GOLD, label_txt="cifrado")
    sticker(ctx, "PASO 1", 250, 200, t, 0.3, style="orange", size=80)

def s24(ctx, t, T):
    dark(ctx, t); route(ctx, t, T, active=2, t0=0)
    draw_text(ctx, "4000 12", 720, 260, 64, CYAN, RUBIK); label(ctx, "es de la red Visa", 720, 340, 40, MAG, font=LILITA)
    packet(ctx, [NODES[1], NODES[2]], t, T * 0.3, T * 0.5, GOLD)
    for i in range(10):
        a = 2 * math.pi * i / 10 + t * 0.4; x = 1200 + 140 * math.cos(a); y = 540 + 140 * math.sin(a) * 0.5
        ctx.arc(x, y, 5, 0, 2 * math.pi); rgb(ctx, MAG); ctx.fill()
    sticker(ctx, "PASO 2", 250, 200, t, 0.3, style="orange", size=80)
    tag(ctx, "una central de correo mundial", 1200, 840, t, T * 0.5, size=38)

def s25(ctx, t, T):
    vgrad(ctx, (0.02, 0.03, 0.07), (0.05, 0.08, 0.16))
    for r in range(4):
        for c in range(7):
            x = 160 + c * 240; y = 380 + r * 30; h = 560
            rrect(ctx, x, 300, 180, h, 10); ctx.set_source_rgb(0.07, 0.08, 0.12); ctx.fill()
            for k in range(14):
                on_ = (int(t * 8) + c * 7 + k * 3) % 5 != 0
                ctx.rectangle(x + 20, 330 + k * 36, 8, 8); ctx.set_source_rgba(GREEN[0], GREEN[1], GREEN[2], 0.9 if on_ else 0.15); ctx.fill()
                ctx.rectangle(x + 40, 333 + k * 36, 110, 3); ctx.set_source_rgba(0.3, 0.5, 0.8, 0.4); ctx.fill()
        break
    ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    n = int(65000 * ease(prog(t, 0.4, T * 0.55)))
    big_number(ctx, f"{n:,}".replace(",", ".") + "+", 960, 430, t, 0.4, 190, GOLD, sub="mensajes por segundo (capacidad)", sub_size=46)
    tag(ctx, "VisaNet, según Visa", 960, 760, t, T * 0.5, size=44)
    sticker(ctx, "CENTROS DE DATOS", 960, 140, t, T * 0.3, style="orange", size=62)

def s26(ctx, t, T):
    dark(ctx, t); route(ctx, t, T, active=3, t0=0)
    packet(ctx, [NODES[2], NODES[3]], t, 0.2, 0.9, GOLD)
    for i, q in enumerate(("¿tarjeta activa?", "¿criptograma correcto?", "¿saldo o crédito?")):
        tt = T * 0.3 + i * T * 0.18
        if t > tt:
            label(ctx, q, 1200, 800 + i * 80, 44, WHITE, align="c", font=LILITA)
            if t > tt + 0.6:
                ctx.move_to(1520, 795 + i * 80); ctx.line_to(1540, 815 + i * 80); ctx.line_to(1580, 775 + i * 80); ctx.set_line_width(8); rgb(ctx, GREEN); ctx.stroke()
    sticker(ctx, "PASO 3", 250, 200, t, 0.3, style="orange", size=80)

def s27(ctx, t, T):
    dark(ctx, t, (960, 540), WARN, 0.10)
    # mapa simplificado con puntos
    for i in range(140):
        rnd = random.Random(i); x = rnd.uniform(150, 1770); y = rnd.uniform(220, 820)
        ctx.arc(x, y, 3, 0, 2 * math.pi); ctx.set_source_rgba(0.4, 0.6, 0.8, 0.25); ctx.fill()
    a = (520, 600); b = (1500, 380)
    glow(ctx, a[0], a[1], 80, CYAN, 0.6); ctx.arc(a[0], a[1], 14, 0, 2 * math.pi); rgb(ctx, CYAN); ctx.fill(); label(ctx, "tu ciudad · 14:05", a[0], a[1] + 60, 36, CYAN, font=LILITA)
    if t > T * 0.35:
        p = ease(prog(t, T * 0.35, T * 0.55))
        neon_line(ctx, [a, ((a[0] + b[0]) / 2, 200), b], WARN, 4, p)
        if p >= 1:
            glow(ctx, b[0], b[1], 120, WARN, 0.6 + 0.3 * math.sin(t * 10)); ctx.arc(b[0], b[1], 16, 0, 2 * math.pi); rgb(ctx, WARN); ctx.fill()
            label(ctx, "otro país · 14:10", b[0], b[1] + 60, 36, WARN, font=LILITA)
            stamp(ctx, "ALERTA", 1500, 620, t, T * 0.6, size=70, color=RED)
    sticker(ctx, "¿ESTA COMPRA SE PARECE A TI?", 960, 140, t, 0.5, style="orange", size=58)

def s28(ctx, t, T):
    dark(ctx, t); route(ctx, t, T, active=0, t0=0)
    packet(ctx, [NODES[3], NODES[2], NODES[1], NODES[0]], t, 0.4, T * 0.5, GREEN, label_txt="APROBADO")
    if t > T * 0.6:
        terminal(ctx, 250, 900, 0.5, t, ok=1.0, beep=True)
        big_number(ctx, "1-2 segundos", 1200, 860, t, T * 0.62, 90, GOLD)
    sticker(ctx, "PASO 4", 250, 200, t, 0.3, style="orange", size=80)

def s29(ctx, t, T):
    dark(ctx, t)
    phone(ctx, 600, 560, 1.9, t, lambda c: (draw_text(c, "Movimientos", 0, -130, 24, WHITE, LILITA), rrect(c, -70, -90, 140, 70, 10), c.set_source_rgba(1, 0.75, 0.2, 0.25), c.fill(), draw_text(c, "Tienda  -$250", 0, -66, 17, WHITE, RUBIK), draw_text(c, "PENDIENTE", 0, -42, 15, GOLD, LILITA)))
    coins(ctx, 1350, 640, 4, t)
    a = ease(prog(t, T * 0.3, T * 0.5))
    if a > 0:
        ctx.save(); ctx.set_dash([18, 12]); neon_rect(ctx, 1220, 380, 260, 330, GOLD, 4, a); ctx.restore()
        label(ctx, "APARTADO", 1350, 340, 54, GOLD, font=LILITA)
    sticker(ctx, "EN ESPERA", 1350, 900, t, T * 0.55, style="orange", size=70)

def s30(ctx, t, T):
    night_sky(ctx, t, moon=(1700, 150))
    skyline(ctx, t, 1080, seed=9)
    for i in range(12):
        tt = 0.5 + i * 0.25; p = prog(t, tt, tt + 1.4)
        if 0 < p < 1:
            x = 300 + 1300 * ease_io(p); y = 700 - 300 * math.sin(p * math.pi)
            rrect(ctx, x - 20, y - 14, 40, 28, 5); rgb(ctx, GOLD); ctx.fill()
    node(ctx, 960, 420, "COMPENSACIÓN", "todas las ventas del día", MAG, t, 0.3, icon=ic_globe, w=460, h=260, active=True)
    sticker(ctx, "DE NOCHE, EN LOTES", 960, 140, t, T * 0.4, style="orange", size=62)

def s31(ctx, t, T):
    dark(ctx, t, (960, 540), GOLD, 0.12)
    for i, d in enumerate(("Día 0", "Día 1", "Día 2", "Día 3")):
        x = 360 + i * 400; p = pop(t, 0.3 + i * 0.4)
        if not on(t, 0.3 + i * 0.4): continue
        ctx.save(); ctx.translate(x, 380); ctx.scale(p, p)
        rrect(ctx, -140, -140, 280, 280, 22); ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill(); ctx.rectangle(-140, -140, 280, 70); rgb(ctx, RED); ctx.fill()
        draw_text(ctx, d, 0, -104, 40, WHITE, LILITA); draw_text(ctx, "💳" if False else ("pip" if i == 0 else "$"), 0, 30, 90, INKD if i else CYAN, LILITA)
        ctx.restore()
    k = ease(prog(t, T * 0.45, T * 0.85))
    coins(ctx, 360 + 1200 * k, 820, 3, t, s=0.8)
    label(ctx, "el dinero llega a la tienda en 1 a 3 días (menos comisión)", 960, 980, 40, WHITE, font=LILITA)
    sticker(ctx, "LIQUIDACIÓN", 960, 120, t, 0.4, style="orange", size=70)

def s32(ctx, t, T):
    dark(ctx, t)
    cx, cy, R = 700, 560, 300
    parts = ((0.0, 0.86, CYAN, "la tienda"), (0.86, 0.91, GOLD, "tu banco"), (0.91, 0.955, MAG, "red"), (0.955, 1.0, AMBER, "banco de la tienda"))
    k = ease(prog(t, 0.3, 1.5))
    for a0, a1, c, n in parts:
        ctx.move_to(cx, cy); ctx.arc(cx, cy, R, -math.pi / 2 + 2 * math.pi * a0 * k, -math.pi / 2 + 2 * math.pi * a1 * k); ctx.close_path(); rgb(ctx, c); ctx.fill()
    label(ctx, "LA TIENDA", cx - 40, cy + 60, 56, INKD, font=LILITA, shadow=False)
    label(ctx, "comisión exagerada para que se vea: varía por país y tarjeta", cx, cy + R + 60, 30, (0.7, 0.8, 0.9))
    for i, (_, _, c, n) in enumerate(parts[1:]):
        if t > T * 0.3 + i * 0.4: tag(ctx, n, 1450, 330 + i * 120, t, T * 0.3 + i * 0.4, size=42)
    sticker(ctx, "UNA PEQUEÑA COMISIÓN", 1450, 780, t, T * 0.55, style="orange", size=58)

def s33(ctx, t, T):
    dark(ctx, t, (960, 540), MAG, 0.10)
    rrect(ctx, 200, 200, 900, 640, 24); ctx.set_source_rgb(0.92, 0.93, 0.95); ctx.fill()
    ctx.rectangle(200, 200, 900, 60); ctx.set_source_rgb(0.75, 0.78, 0.82); ctx.fill()
    for i, (n, v) in enumerate((("Número", "4000 1234 5678 9017"), ("Vence", "12/29"), ("CVV", "•••"))):
        label(ctx, n, 300, 340 + i * 140, 32, INKD, align="l", font=LILITA, shadow=False)
        rrect(ctx, 300, 360 + i * 140, 700, 70, 10); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(2); ctx.set_source_rgb(0.6, 0.6, 0.65); ctx.stroke()
        draw_text(ctx, v, 650, 395 + i * 140, 34, INKD, RUBIK)
    if t > T * 0.25:
        ring(ctx, 650, 675, 380, 70) if False else neon_rect(ctx, 290, 630, 720, 90, GOLD, 4)
    def scr(c):
        draw_text(c, "Tu código:", 0, -60, 22, WHITE, LILITA); draw_text(c, "482 913", 0, -10, 34, GOLD, LILITA)
    if t > T * 0.55: phone(ctx, 1450, 560, 1.6, t, scr)
    sticker(ctx, "SIN CHIP NI TERMINAL", 1450, 140, t, 0.5, style="orange", size=58)

def s34(ctx, t, T):
    dark(ctx, t, (960, 540), WARN, 0.10)
    card(ctx, 760, 480, 640, t, back_side=True, stripe_hi=0.3 if t < T * 0.4 else 0.0)
    # imán
    mx = 1350 - 200 * ease(prog(t, 0.3, T * 0.35))
    ctx.save(); ctx.translate(mx, 420); ctx.set_line_width(70)
    ctx.arc(0, 0, 110, math.pi * 0.5, math.pi * 1.5); ctx.set_source_rgb(0.85, 0.15, 0.15); ctx.stroke()
    ctx.rectangle(0, -145, 80, 70); ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.fill(); ctx.rectangle(0, 75, 80, 70); ctx.fill()
    ctx.restore()
    if t > T * 0.45:
        label(ctx, "banda: SÍ se puede dañar", 760, 860, 48, WARN, font=LILITA)
    if t > T * 0.65:
        label(ctx, "chip: NO usa magnetismo", 760, 950, 48, GREEN, font=LILITA)
    sticker(ctx, "ERROR COMÚN", 760, 140, t, 0.4, style="orange", size=72)

def s35(ctx, t, T):
    vgrad(ctx, (0.10, 0.07, 0.05), (0.25, 0.16, 0.10)); glow(ctx, 960, 540, 900, AMBER, 0.25)
    # mesa de restaurante
    ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgb(0.20, 0.10, 0.06); ctx.fill()
    for x in (420, 1500):
        ctx.save(); ctx.translate(x, 720); ctx.scale(1, 0.3); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill()
    k = ease(prog(t, 0.4, 1.4))
    ctx.save(); ctx.translate(960, 560 - 40 * k); ctx.rotate(-0.05)
    glow(ctx, 0, 0, 380, GOLD, 0.2)
    rrect(ctx, -300, -180, 600, 360, 16); ctx.set_source_rgb(0.92, 0.86, 0.72); ctx.fill()
    draw_text(ctx, "DINERS' CLUB", 0, -90, 66, (0.20, 0.25, 0.45), LILITA); draw_text(ctx, "cartón · 1950", 0, 10, 40, (0.35, 0.30, 0.25), RUBIK)
    ctx.restore()
    tag(ctx, "Nueva York, 1950", 400, 140, t, 0.8, size=44)
    sticker(ctx, "¿LA CARTERA OLVIDADA? LEYENDA", 1350, 160, t, T * 0.6, style="orange", size=50)

def s36(ctx, t, T):
    sky_t = (0.35, 0.55, 0.75); vgrad(ctx, sky_t, (0.95, 0.85, 0.65)); glow(ctx, 1600, 200, 400, (1, 0.95, 0.8), 0.6)
    ctx.rectangle(0, 800, 1920, 280); ctx.set_source_rgb(0.40, 0.35, 0.25); ctx.fill()
    rnd = random.Random(2)
    for i in range(9):
        x = 100 + i * 210; ctx.rectangle(x, 640, 170, 160); ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill()
        ctx.move_to(x - 15, 640); ctx.line_to(x + 85, 570); ctx.line_to(x + 185, 640); ctx.close_path(); ctx.set_source_rgb(0.55, 0.25, 0.20); ctx.fill()
        ctx.rectangle(x + 120, 740, 22, 34); ctx.set_source_rgb(0.25, 0.35, 0.55); ctx.fill()
    for i in range(18):
        p = prog(t, 0.3 + i * 0.12, 1.3 + i * 0.12)
        if p <= 0: continue
        x0 = 960; x1 = 200 + (i % 9) * 210; y = 200 + 560 * ease(p); x = x0 + (x1 - x0) * ease(p)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(i + t) * 0.5); rrect(ctx, -40, -25, 80, 50, 6); ctx.set_source_rgb(0.20, 0.30, 0.65); ctx.fill(); ctx.rectangle(-40, -8, 80, 10); ctx.set_source_rgb(1, 0.75, 0.2); ctx.fill(); ctx.restore()
    big_number(ctx, "60.000", 960, 260, t, T * 0.35, 150, GOLD, sub="tarjetas sin pedirlas", sub_size=44)
    tag(ctx, "Fresno, California · 1958", 420, 120, t, 0.6, size=40)
    sticker(ctx, "LUEGO: VISA (1976)", 1500, 960, t, T * 0.7, style="orange", size=56)

def s37(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.07), (0.28, 0.22, 0.18)); glow(ctx, 760, 500, 800, AMBER, 0.25)
    ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgb(0.30, 0.22, 0.16); ctx.fill()
    # tarjeta con cinta arrugada
    ctx.save(); ctx.translate(760, 560); rrect(ctx, -300, -180, 600, 360, 20); ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill()
    ctx.move_to(-300, -100)
    for i in range(31): ctx.line_to(-300 + i * 20, -100 + 14 * math.sin(i * 1.7 + t * 2))
    ctx.line_to(300, -40)
    for i in range(30, -1, -1): ctx.line_to(-300 + i * 20, -40 + 14 * math.sin(i * 1.7 + t * 2))
    ctx.close_path(); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill(); ctx.restore()
    label(ctx, "pegamento: la cinta se arruga", 760, 820, 44, WARN, font=LILITA)
    tag(ctx, "Forrest Parry · IBM", 1450, 300, t, 0.6, size=44); tag(ctx, "hacia 1960", 1450, 390, t, 1.0, size=40)
    tag(ctx, "Dorothea, su esposa", 1450, 600, t, T * 0.65, size=40)
    sticker(ctx, "EL PROBLEMA", 760, 160, t, 0.4, style="orange", size=70)

def s38(ctx, t, T):
    vgrad(ctx, (0.10, 0.08, 0.07), (0.28, 0.22, 0.18)); glow(ctx, 960, 540, 800, AMBER, 0.3)
    ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgb(0.30, 0.22, 0.16); ctx.fill()
    k = ease_io(prog(t, 0.5, T * 0.55))
    ctx.save(); ctx.translate(960, 560); rrect(ctx, -300, -180, 600, 360, 20); ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill()
    xm = -300 + 600 * k
    ctx.rectangle(-300, -100, 600, 60); ctx.set_source_rgb(0.08, 0.07, 0.07); ctx.fill()
    ctx.restore()
    ix = 660 + 600 * k
    ctx.save(); ctx.translate(ix, 420 + 6 * math.sin(t * 6))
    ctx.move_to(-150, 60); ctx.curve_to(-150, -10, -60, -70, 150, -60); ctx.line_to(150, 60); ctx.close_path()
    g = cairo.LinearGradient(0, -70, 0, 60); g.add_color_stop_rgb(0, 0.85, 0.88, 0.95); g.add_color_stop_rgb(1, 0.45, 0.50, 0.60); ctx.set_source(g); ctx.fill()
    ctx.move_to(-40, -50); ctx.curve_to(-30, -120, 110, -120, 120, -60); ctx.set_line_width(22); ctx.set_source_rgb(0.20, 0.22, 0.30); ctx.stroke()
    glow(ctx, 0, 70, 160, AMBER, 0.5); ctx.restore()
    if k >= 1: glow(ctx, 960, 490, 300, CYAN, 0.2 * (0.5 + 0.5 * math.sin(t * 3)))
    sticker(ctx, "¡CON LA PLANCHA!", 960, 160, t, 0.4, style="orange", size=76)
    tag(ctx, "según la historia de IBM", 960, 900, t, T * 0.6, size=40)

def s39(ctx, t, T):
    dark(ctx, t, (960, 540), GOLD, 0.14); floor_grid(ctx, t)
    items = (("medida ISO", ic_card), ("Luhn", ic_card), ("la plancha", ic_shop), ("el chip", ic_card), ("la red", ic_globe))
    for i, (n, ic) in enumerate(items):
        node(ctx, 260 + i * 350, 460, n.upper(), None, (CYAN, GREEN, AMBER, GOLD, MAG)[i], t, 0.4 + i * 0.4, icon=ic, w=300, h=200)
    big_number(ctx, "2 SEGUNDOS", 960, 780, t, T * 0.6, 130, GOLD)

def s40(ctx, t, T):
    dark(ctx, t)
    label(ctx, "¿Qué prefieres?", 960, 150, 80, WHITE, font=LILITA)
    for i, (L, txt, col) in enumerate((("A", "efectivo", GOLD), ("B", "tarjeta o celular", CYAN))):
        p = prog(t, 0.8 + i * 0.5, 1.3 + i * 0.5)
        if p <= 0: continue
        x = 560 + i * 800; s = 0.7 + 0.3 * back(p)
        ctx.save(); ctx.translate(x, 560); ctx.scale(s, s)
        glow(ctx, 0, 0, 330, col, 0.15)
        rrect(ctx, -300, -230, 600, 460, 30); ctx.set_source_rgba(0.04, 0.08, 0.14, 0.92); ctx.fill()
        neon_rect(ctx, -300, -230, 600, 460, col, 4)
        draw_text(ctx, L, 0, -100, 150, col, LILITA); label(ctx, txt, 0, 40, 48, WHITE, font=LILITA)
        if i == 0: coins(ctx, 0, 170, 3, t, s=0.7)
        else: card(ctx, 0, 150, 180, t, shadow=False, num=None, name=False)
        ctx.restore()
    sticker(ctx, "COMENTA A O B", 960, 950, t, T * 0.5, style="orange", size=66)

def s41(ctx, t, T):
    dark(ctx, t, (960, 540), CYAN, 0.15); floor_grid(ctx, t)
    card(ctx, 960, 450, 600, t, rot=-0.08 + 0.04 * math.sin(t), chip_lit=0.5 + 0.5 * math.sin(t * 3))
    sticker(ctx, "SUSCRÍBETE", 480, 300, t, 0.8, style="orange", size=80)
    sticker(ctx, "COMPARTE", 1450, 360, t, 1.6, style="paper", size=70)

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
