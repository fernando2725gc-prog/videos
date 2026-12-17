# Cómo funciona el motor de un auto (formato explicativo, kit/explicar.py)
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74)
ALERT = (0.92, 0.22, 0.18); OKG = (0.15, 0.60, 0.30)
STEEL = (0.70, 0.73, 0.78); STEEL_D = (0.45, 0.48, 0.54); BLOCK = (0.56, 0.60, 0.66)
AIRC = (0.62, 0.84, 0.98); FUEL = (0.98, 0.78, 0.30); FLAME1 = (1.0, 0.92, 0.45); FLAME2 = (0.98, 0.50, 0.15)
SMOKE = (0.55, 0.55, 0.58); CARC = (0.86, 0.28, 0.24)
GUIA = Explicador(acc=ORANGE)
BERTHA = Char("bertha", outfit=(0.36, 0.30, 0.42), hair=HAIR_BROWN, style="bun", skirt=True, hat=(0.30, 0.24, 0.20))
KARL = Char("karl", outfit=(0.30, 0.32, 0.38), hair=HAIR_DARK, style="short", beard=HAIR_DARK, skirt=False)
STROKES = ["admisión", "compresión", "combustión", "escape"]
SCOL = [AIRC, (0.55, 0.72, 0.95), FLAME2, SMOKE]

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

# ------------------------------------------------------------ motor en corte
R_CR, L_ROD = 90, 260
def piston_y(phi):
    th = math.radians(phi)
    return -(R_CR * math.cos(th) + math.sqrt(L_ROD ** 2 - (R_CR * math.sin(th)) ** 2))

def engine(ctx, cx, cy, s, phi, t, diesel=False, labels=None, t0=0.0, dim=None, gas=True):
    """corte de un cilindro de cuatro tiempos; phi = angulo del cigueñal en grados (0-720 = un ciclo).
    origen en el centro del cigueñal. labels: lista de piezas a señalar."""
    phi %= 720; st = int(phi // 180); th = math.radians(phi)
    py = piston_y(phi); top = py - 80
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # bloque y camisas
    rrect(ctx, -250, -640, 500, 560, 26); rgb(ctx, BLOCK); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-150, -480, 300, 400); rgb(ctx, (0.20, 0.22, 0.27)); ctx.fill()
    # gas en la cámara
    if gas:
        ctx.save(); ctx.rectangle(-150, -480, 300, top + 480); ctx.clip()
        if st == 0:
            rgb(ctx, AIRC, 0.35 + 0.4 * (phi / 180)); ctx.paint()
            rnd = random.Random(int(phi // 9))
            for k in range(18):
                ctx.arc(rnd.uniform(-130, 130), rnd.uniform(-470, top), 5, 0, 6.283); rgb(ctx, FUEL); ctx.fill()
        elif st == 1:
            f = (phi - 180) / 180
            rgb(ctx, lerp_c(AIRC, (0.98, 0.70, 0.55), f * 0.6), 0.85); ctx.paint()
            rnd = random.Random(5)
            for k in range(18):
                ctx.arc(rnd.uniform(-130, 130), lerp(-470, top, rnd.random()), 5, 0, 6.283); rgb(ctx, FUEL); ctx.fill()
        elif st == 2:
            f = (phi - 360) / 180
            rr = 60 + 900 * ease(clamp(f * 5))
            g = cairo.RadialGradient(0, -470, 10, 0, -470, rr)
            g.add_color_stop_rgba(0, *FLAME1, 1); g.add_color_stop_rgba(0.6, *FLAME2, 1); g.add_color_stop_rgba(1, *FLAME2, 0.0)
            ctx.set_source(g); ctx.paint()
            rgb(ctx, (0.55, 0.25, 0.12), 0.6 * f); ctx.paint()
        else:
            f = (phi - 540) / 180
            rgb(ctx, SMOKE, 0.8 * (1 - f) + 0.1); ctx.paint()
        ctx.restore()
    # pistón
    rrect(ctx, -142, top, 284, 130, 14); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(3):
        ctx.move_to(-142, top + 22 + k * 16); ctx.line_to(142, top + 22 + k * 16); ctx.set_line_width(4); rgb(ctx, STEEL_D); ctx.stroke()
    # paredes del cilindro
    for xx in (-150, 150):
        ctx.move_to(xx, -480); ctx.line_to(xx, -80); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    # cárter y cigüeñal
    ctx.arc(0, 0, 175, 0, 6.283); rgb(ctx, (0.40, 0.43, 0.50)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-150, -100, 300, 40); rgb(ctx, (0.40, 0.43, 0.50)); ctx.fill()
    cpx, cpy = R_CR * math.sin(th), -R_CR * math.cos(th)
    ctx.save(); ctx.rotate(th)
    ctx.arc(0, 0, 135, math.radians(45), math.radians(135)); ctx.line_to(0, 0); ctx.close_path(); rgb(ctx, STEEL_D); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -34, -R_CR - 34, 68, R_CR + 68, 30); rgb(ctx, STEEL); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    ctx.arc(0, 0, 26, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    # biela
    ctx.move_to(cpx, cpy); ctx.line_to(0, py); ctx.set_line_width(46); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(32); rgb(ctx, STEEL); ctx.stroke()
    for (bx, by) in ((cpx, cpy), (0, py)):
        ctx.arc(bx, by, 20, 0, 6.283); rgb(ctx, STEEL_D); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # culata: conductos
    ctx.move_to(-80, -520); ctx.line_to(-240, -620); ctx.set_line_width(70); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(56); rgb(ctx, (0.25, 0.28, 0.34)); ctx.stroke()
    ctx.move_to(80, -520); ctx.line_to(240, -620); ctx.set_line_width(70); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(56); rgb(ctx, (0.25, 0.28, 0.34)); ctx.stroke()
    lift_i = 34 * math.sin(math.pi * phi / 180) if st == 0 else 0
    lift_e = 34 * math.sin(math.pi * (phi - 540) / 180) if st == 3 else 0
    if st == 0:
        flow(ctx, [(-250, -625), (-90, -525), (-60, -440)], t, color=AIRC, n=7, speed=0.9, r=8, tube=False)
    if st == 3:
        flow(ctx, [(60, -440), (90, -525), (250, -625)], t, color=(0.80, 0.80, 0.82), n=7, speed=0.9, r=9, tube=False)
    for vx, lift, col in ((-80, lift_i, (0.35, 0.60, 0.95)), (80, lift_e, (0.90, 0.35, 0.25))):
        ctx.move_to(vx, -660); ctx.line_to(vx, -486 + lift); ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke()
        ctx.move_to(vx - 46, -476 + lift); ctx.line_to(vx + 46, -476 + lift); ctx.line_to(vx + 12, -500 + lift); ctx.line_to(vx - 12, -500 + lift); ctx.close_path()
        rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # bujía o inyector
    if not diesel:
        rrect(ctx, -18, -700, 36, 90, 8); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        rrect(ctx, -12, -610, 24, 120, 4); rgb(ctx, STEEL_D); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
        if 345 <= phi <= 372:
            ctx.move_to(0, -488); ctx.line_to(-14, -465); ctx.line_to(8, -458); ctx.line_to(-6, -432); ctx.set_line_width(6); rgb(ctx, FLAME1); ctx.stroke()
            ctx.arc(0, -470, 26, 0, 6.283); rgb(ctx, FLAME1, 0.5); ctx.fill()
    else:
        rrect(ctx, -16, -700, 32, 200, 8); rgb(ctx, (0.30, 0.32, 0.38)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        if 350 <= phi <= 380:
            for k in range(8):
                a = math.radians(60 + k * 8); d = 30 + 90 * ((phi - 350) / 30)
                ctx.arc(d * math.cos(a) * (1 if k % 2 else -1) * 0.6, -480 + d * math.sin(a) * 0.5, 5, 0, 6.283); rgb(ctx, FUEL); ctx.fill()
    ctx.restore()
    if labels:
        pos = {"cilindro": ((cx - 150 * s, cy - 300 * s), (cx - 520 * s, cy - 240 * s)),
               "pistón": ((cx, cy + (top + 60) * s), (cx + 520 * s, cy + (top + 40) * s)),
               "biela": ((cx + cpx * 0.5 * s, cy + (cpy + py) * 0.5 * s), (cx - 520 * s, cy - 120 * s)),
               "cigüeñal": ((cx, cy), (cx + 500 * s, cy + 60 * s)),
               "válvula de entrada": ((cx - 80 * s, cy - 480 * s), (cx - 560 * s, cy - 720 * s)),
               "válvula de escape": ((cx + 80 * s, cy - 480 * s), (cx + 560 * s, cy - 720 * s)),
               "bujía": ((cx, cy - 690 * s), (cx + 330 * s, cy - 820 * s))}
        for i, k in enumerate(labels):
            (tx, ty), (lx, ly) = pos[k]
            callout(ctx, tx, ty, lx, ly, k, t, t0 + i * 0.5, size=36)
    return st

def stroke_badge(ctx, x, y, st, t, size=60):
    ctx.save(); ctx.translate(x, y)
    w = 520; rrect(ctx, -w / 2 + 8, -60 + 10, w, 120, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -60, w, 120, SCOL[st] if st != 3 else (0.80, 0.80, 0.82), r=20)
    ctx.arc(-w / 2 + 60, 0, 38, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    draw_text(ctx, str(st + 1), -w / 2 + 60, 4, 46, WHITE, ARCHIVO)
    draw_text(ctx, STROKES[st], 40, 6, size, OUT, LILITA)
    ctx.restore()

def four_strip(ctx, y, active, t, t0=0.0, x0=330, gap=420, w=360, size=44):
    for i, n in enumerate(STROKES):
        s = pop(t, t0 + i * 0.2)
        if t < t0 + i * 0.2: continue
        x = x0 + i * gap
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        on = active is None or active == i
        rrect(ctx, -w / 2 + 6, -50 + 8, w, 100, 18); rgb(ctx, (0, 0, 0), 0.22); ctx.fill()
        outline_box(ctx, -w / 2, -50, w, 100, (SCOL[i] if i != 3 else (0.82, 0.82, 0.84)) if on else (0.86, 0.86, 0.88), r=18, lw=6)
        draw_text(ctx, f"{i + 1}. {n}", 0, 6, size, OUT if on else GRAY, LILITA)
        ctx.restore()

def counter_box(ctx, x, y, value, label, t, t0, w=440, col=PAPER, size=96):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -84 + 10, w, 180, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -84, w, 180, col, r=20)
    draw_text(ctx, value, 0, -14, size, OUT, ARCHIVO)
    draw_text(ctx, label, 0, 58, 32, OUT, RUBIK)
    ctx.restore()

def card(ctx, x, y, w, h, title, col, t, t0, size=52):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -h / 2, w, h, col, r=20)
    lines = title.split("\n")
    for i, ln in enumerate(lines):
        draw_text(ctx, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.1 + 4, size, OUT, LILITA)
    ctx.restore()

# ------------------------------------------------------------ objetos
def car(ctx, x, y, s, t, col=CARC, speed=1.0, flip=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (-1 if flip else 1), s)
    ctx.move_to(-300, 0); ctx.line_to(-300, -90); ctx.curve_to(-280, -120, -220, -120, -180, -125); ctx.line_to(-110, -200)
    ctx.line_to(110, -200); ctx.line_to(190, -125); ctx.curve_to(260, -120, 300, -110, 310, -60); ctx.line_to(310, 0); ctx.close_path()
    ctx.save(); ctx.translate(8, 12); rgb(ctx, (0, 0, 0), 0.25); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    for (a, b, c2, d) in ((-170, -120, -10, -185), (10, -120, 170, -185)):
        ctx.move_to(a, b); ctx.line_to(a + 50, d); ctx.line_to(c2 - (40 if c2 > 0 else 0), d); ctx.line_to(c2 + (20 if c2 > 0 else 0), b); ctx.close_path()
        rgb(ctx, (0.75, 0.88, 0.96)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, 270, -90, 40, 24, 8); rgb(ctx, YEL); ctx.fill()
    for wx in (-190, 200):
        ctx.arc(wx, 0, 62, 0, 6.283); rgb(ctx, (0.18, 0.18, 0.20)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        ctx.arc(wx, 0, 30, 0, 6.283); rgb(ctx, STEEL); ctx.fill()
        a = t * 8 * speed
        for k in range(3):
            ctx.move_to(wx, 0); ctx.line_to(wx + 28 * math.cos(a + k * 2.09), 28 * math.sin(a + k * 2.09)); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def motorwagen(ctx, x, y, s, t, speed=1.0, smoke=True):
    """vehiculo de tres ruedas de 1886 (dibujo simplificado)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    a = t * 4 * speed
    def wheel(wx, wy, r):
        ctx.arc(wx, wy, r, 0, 6.283); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
        for k in range(12):
            an = a + k * math.pi / 6
            ctx.move_to(wx, wy); ctx.line_to(wx + r * math.cos(an), wy + r * math.sin(an)); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
        ctx.arc(wx, wy, 12, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    wheel(-170, -150, 150); wheel(250, -90, 90)
    ctx.move_to(-300, -250); ctx.line_to(260, -230); ctx.set_line_width(14); rgb(ctx, WOOD_D); ctx.stroke()
    rrect(ctx, -260, -330, 220, 70, 10); rgb(ctx, (0.30, 0.25, 0.22)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -250, -420, 30, 100, 8); rgb(ctx, (0.30, 0.25, 0.22)); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -330, -310, 70, 70, 8); rgb(ctx, MUSTARD); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(60, -240); ctx.line_to(140, -420); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(110, -420); ctx.line_to(170, -420); ctx.set_line_width(10); ctx.stroke()
    if smoke:
        for k in range(4):
            f = (t * 0.7 + k / 4) % 1
            ctx.arc(-360 - f * 160, -280 - f * 60, 14 + f * 26, 0, 6.283); rgb(ctx, SMOKE, 0.5 * (1 - f)); ctx.fill()
    ctx.restore()

def pump(ctx, x, y, s, label, col, price=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110 + 8, -420 + 10, 220, 420, 22); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -110, -420, 220, 420, col, r=22)
    outline_box(ctx, -80, -380, 160, 110, (0.15, 0.18, 0.22), r=10, lw=5)
    if price: draw_text(ctx, price, 0, -322, 44, (0.50, 0.95, 0.60), ARCHIVO)
    draw_text(ctx, label, 0, -200, 40, OUT, LILITA)
    ctx.move_to(110, -260); ctx.curve_to(190, -240, 190, -60, 150, -40); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, 125, -70, 50, 40, 8); rgb(ctx, OUT); ctx.fill()
    ctx.restore()

def pharmacy(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-300, 0); ctx.line_to(-300, -420); ctx.line_to(0, -600); ctx.line_to(300, -420); ctx.line_to(300, 0); ctx.close_path()
    ctx.save(); ctx.translate(10, 12); rgb(ctx, (0, 0, 0), 0.25); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, (0.96, 0.90, 0.78)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(-330, -410); ctx.line_to(0, -620); ctx.line_to(330, -410); ctx.set_line_width(26); rgb(ctx, (0.62, 0.25, 0.20)); ctx.stroke()
    for wx in (-180, 180):
        outline_box(ctx, wx - 60, -340, 120, 140, (0.70, 0.85, 0.95), r=6, lw=6)
        ctx.move_to(wx, -340); ctx.line_to(wx, -200); ctx.move_to(wx - 60, -270); ctx.line_to(wx + 60, -270); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, -60, -190, 120, 190, (0.50, 0.32, 0.20), r=6, lw=6)
    outline_box(ctx, -170, -470, 340, 80, PAPER, r=8, lw=5)
    draw_text(ctx, "Stadt-Apotheke", 0, -425, 40, OUT, LILITA)
    for k, (bx, by, bc) in enumerate(((-230, -40, (0.55, 0.30, 0.65)), (230, -40, (0.30, 0.55, 0.65)))):
        rrect(ctx, bx - 30, by - 90, 60, 90, 12); rgb(ctx, bc, 0.9); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def syringe(ctx, x, y, s, p):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -260, 120, 360, 14); rgb(ctx, (0.85, 0.94, 1.0), 0.9); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    py = lerp(-200, 40, p)
    ctx.rectangle(-54, py + 20, 108, 80 - (py + 20) + 20); rgb(ctx, AIRC, 0.6); ctx.fill()
    rrect(ctx, -54, py, 108, 30, 6); rgb(ctx, STEEL_D); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(0, py); ctx.line_to(0, -380); ctx.set_line_width(16); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(-60, -380); ctx.line_to(60, -380); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(0, 100); ctx.line_to(0, 200); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def bike_crank(ctx, x, y, s, t):
    """piernas que suben y bajan + pedal que gira"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    a = t * 3.0
    ctx.arc(0, 0, 120, 0, 6.283); ctx.set_line_width(6); rgb(ctx, OUT, 0.3); ctx.set_dash([14, 12]); ctx.stroke(); ctx.set_dash([])
    for k, col in ((0, (0.30, 0.45, 0.80)), (math.pi, (0.22, 0.34, 0.62))):
        px, py = 120 * math.cos(a + k), 120 * math.sin(a + k)
        hip = (-60, -420)
        kx, ky = 110, -250 + 0.6 * py
        ctx.move_to(*hip); ctx.line_to(kx, ky); ctx.line_to(px, py); ctx.set_line_width(46); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(32); rgb(ctx, col); ctx.stroke()
        rrect(ctx, px - 50, py - 14, 100, 28, 8); rgb(ctx, OUT); ctx.fill()
    ctx.move_to(0, 0); ctx.line_to(120 * math.cos(a), 120 * math.sin(a)); ctx.set_line_width(16); rgb(ctx, STEEL_D); ctx.stroke()
    ctx.arc(0, 0, 40, 0, 6.283); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def bolt(ctx, x, y, s, t, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -120); ctx.line_to(-50, 10); ctx.line_to(0, 10); ctx.line_to(-30, 130); ctx.line_to(60, -30); ctx.line_to(10, -30); ctx.line_to(40, -120); ctx.close_path()
    rgb(ctx, FLAME1, a); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT, a); ctx.stroke()
    ctx.restore()

def battery(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -130, -90, 260, 180, (0.25, 0.27, 0.32), r=14)
    for bx, sg in ((-70, "–"), (70, "+")):
        outline_box(ctx, bx - 22, -120, 44, 30, STEEL, r=6, lw=5)
    draw_text(ctx, "12 V", 0, 10, 64, WHITE, ARCHIVO)
    ctx.restore()

def coil(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -70, -160, 140, 320, (0.20, 0.22, 0.28), r=20)
    for k in range(9):
        ctx.move_to(-70, -130 + k * 32); ctx.line_to(70, -114 + k * 32); ctx.set_line_width(8); rgb(ctx, (0.80, 0.50, 0.22)); ctx.stroke()
    ctx.restore()

def burst(ctx, x, y, r, t, col=FLAME2, n=12):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.3)
    ctx.new_path()
    for k in range(n * 2):
        a = k * math.pi / n; rr = r if k % 2 == 0 else r * 0.55
        (ctx.move_to if k == 0 else ctx.line_to)(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def manual_book(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.06)
    rrect(ctx, -160 + 8, -210 + 10, 320, 420, 16); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -160, -210, 320, 420, (0.25, 0.40, 0.65), r=16)
    draw_text(ctx, "MANUAL", 0, -120, 56, WHITE, ARCHIVO)
    car(ctx, 0, 20, 0.38, t, col=PAPER)
    outline_box(ctx, -120, 90, 240, 70, PAPER, r=8, lw=5)
    draw_text(ctx, "regular", 0, 128, 40, OUT, LILITA)
    ctx.restore()

def radiator(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -170, -230, 340, 460, (0.30, 0.33, 0.40), r=16)
    for k in range(13):
        xx = -140 + k * 23.3
        ctx.move_to(xx, -200); ctx.line_to(xx, 200); ctx.set_line_width(6); rgb(ctx, STEEL); ctx.stroke()
    ctx.restore()

def mic(ctx, x, y, s, t, on=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -40, -50, 80, 100, (0.20, 0.22, 0.28), r=16)
    ctx.arc(0, -10, 18, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
    if on:
        for k in range(3):
            f = (t * 1.5 + k / 3) % 1
            ctx.new_path(); ctx.arc(0, -10, 60 + f * 120, -2.2, -0.9); ctx.set_line_width(6); rgb(ctx, OUT, 1 - f); ctx.stroke()
    ctx.restore()

def paper_doc(ctx, x, y, w, h, lines, t, t0, rot=-0.05, title=None):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 6); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 6); rgb(ctx, (0.96, 0.93, 0.84)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    if title: draw_text(ctx, title, 0, -h / 2 + 60, 46, OUT, LILITA)
    for i, ln in enumerate(lines):
        draw_text(ctx, ln, 0, -h / 2 + 140 + i * 56, 34, INK, RUBIK)
    for k in range(4):
        yy = h / 2 - 150 + k * 28; ctx.move_to(-w / 2 + 50, yy); ctx.line_to(w / 2 - 50, yy); ctx.set_line_width(3); rgb(ctx, OUT, 0.25); ctx.stroke()
    ctx.restore()

def road(ctx, t, y=880, speed=1.0, col=(0.30, 0.31, 0.34)):
    ctx.rectangle(0, y, W, H - y); rgb(ctx, col); ctx.fill()
    off = (t * 600 * speed) % 240
    for k in range(10):
        ctx.rectangle(-240 + k * 240 - off, y + 90, 130, 16); rgb(ctx, YEL); ctx.fill()

def hills(ctx, y=700, col=(0.55, 0.78, 0.55)):
    ctx.move_to(0, H); ctx.line_to(0, y)
    for k in range(9): ctx.curve_to(k * 240 + 80, y - 120, k * 240 + 160, y - 120, (k + 1) * 240, y)
    ctx.line_to(W, H); ctx.close_path(); rgb(ctx, col); ctx.fill()

def sky_bg(ctx, top=(0.55, 0.78, 0.95), bot=(0.92, 0.95, 0.98)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()

def rpm_needle(t, base=0.5): return base + 0.03 * math.sin(t * 6)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    sky_bg(ctx); hills(ctx, 760); road(ctx, t, 880, 1.6)
    car(ctx, 820, 900 + 3 * math.sin(t * 20), 1.15, t, speed=2.0)
    for k in range(5):
        f = (t * 1.2 + k / 5) % 1
        ctx.arc(420 - f * 260, 860 - f * 40, 10 + f * 22, 0, 6.283); rgb(ctx, SMOKE, 0.45 * (1 - f)); ctx.fill()
    tag(ctx, "motor de 4 cilindros", 400, 140, t, 0.4, size=44)
    if t > T * 0.35:
        n = int(6000 * ease(prog(t, T * 0.35, T * 0.75)))
        counter_box(ctx, 1500, 340, f"{n:,}".replace(",", "."), "encendidos por minuto", t, T * 0.35, w=520)
    if t > T * 0.8: sticker(ctx, "100 por segundo", 1500, 560, t, T * 0.8, style="orange", size=64)

def s02(ctx, t, T):
    bg_warm(ctx, PEACH)
    burst(ctx, 560, 520, 230 + 15 * math.sin(t * 9), t)
    draw_text(ctx, "¡BUM!", 560, 540, 110, OUT, LILITA)
    if t > T * 0.35: stamp(ctx, "FALLA", 560, 860, t, T * 0.35, size=90, rot=-0.08, color=ALERT)
    GUIA.draw(ctx, 1380, 700, 0.85, t, mood="surprised" if t < T * 0.6 else "think", look=(-1, -0.2), arm_r=-140)
    sticker(ctx, "¿explosiones?", 1380, 170, t, 0.4, style="orange", size=72)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC)
    pump(ctx, 460, 860, 0.95, "premium", (0.95, 0.80, 0.30), price="$$$")
    draw_text(ctx, "?", 650, 470 + 10 * math.sin(t * 3), 120, ORANGE, ARCHIVO)
    pharmacy(ctx, 1380, 900, 0.75, t)
    draw_text(ctx, "?", 1720, 420 + 10 * math.sin(t * 3 + 1), 120, ORANGE, ARCHIVO)
    sticker(ctx, "quédate hasta el final", 960, 120, t, 0.4, style="orange", size=70)

def s04(ctx, t, T):
    bg_dark(ctx, t)
    p = ease(prog(t, 0.3, 1.6))
    car(ctx, lerp(-400, 520, p), 860, 0.9, t, speed=1.2)
    if t > 1.2:
        s = ease(prog(t, 1.2, 2.2))
        ctx.save(); ctx.translate(1300, 560); ctx.scale(s, s); ctx.translate(-1300, -560)
        engine(ctx, 1300, 860, 0.85, t * 160, t)
        ctx.restore()
    sticker(ctx, "por dentro", 960, 120, t, 0.4, style="orange", size=80)

def s05(ctx, t, T):
    bg_warm(ctx, YEL)
    # gota -> llama -> calor -> giro
    items = [("gasolina", 0), ("calor", 1), ("empujón", 2), ("giro", 3)]
    for i, (lab, k) in enumerate(items):
        t0 = 0.3 + i * T * 0.18; x = 300 + i * 440; y = 500
        if t < t0: continue
        s = pop(t, t0)
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        ctx.arc(0, 0, 150, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        if k == 0:
            ctx.move_to(0, -90); ctx.curve_to(60, -10, 70, 70, 0, 80); ctx.curve_to(-70, 70, -60, -10, 0, -90); rgb(ctx, FUEL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        elif k == 1:
            heat_waves(ctx, 0, 60, t, n=3, h=140)
        elif k == 2:
            for a in range(8):
                an = a * math.pi / 4; r0 = 30 + 40 * ((t * 1.5) % 1)
                ctx.move_to(r0 * math.cos(an), r0 * math.sin(an)); ctx.line_to((r0 + 50) * math.cos(an), (r0 + 50) * math.sin(an)); ctx.set_line_width(10); rgb(ctx, FLAME2); ctx.stroke()
        else:
            ctx.save(); ctx.rotate(t * 4)
            for a in range(6):
                ctx.move_to(0, 0); ctx.line_to(100 * math.cos(a * 1.047), 100 * math.sin(a * 1.047)); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
            ctx.restore(); ctx.arc(0, 0, 100, 0, 6.283); ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
        tag(ctx, lab, x, y + 230, t, t0 + 0.2, size=44)
        if i < 3 and t > t0 + 0.5:
            ctx.move_to(x + 165, y); ctx.line_to(x + 275, y); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
            ctx.move_to(x + 275, y); ctx.line_to(x + 250, y - 20); ctx.line_to(x + 250, y + 20); ctx.close_path(); ctx.fill()
    sticker(ctx, "de calor a movimiento", 960, 120, t, T * 0.6, style="orange", size=70)

def s06(ctx, t, T):
    bg_warm(ctx, SKYB)
    p = 0.5 + 0.5 * math.sin(t * 1.6)
    syringe(ctx, 460, 600, 1.2, p)
    tag(ctx, "como una jeringa", 460, 1000, t, 0.5, size=42)
    engine(ctx, 1320, 930, 0.95, 180 + 180 * math.cos(t * 1.6) + 0.0, t, labels=["cilindro", "pistón"], t0=T * 0.3, gas=False)

def s07(ctx, t, T):
    bg_warm(ctx, MINT)
    bike_crank(ctx, 480, 760, 0.95, t)
    tag(ctx, "suben y bajan…", 480, 160, t, 0.4, size=42)
    tag(ctx, "…y el pedal gira", 480, 940, t, 0.9, size=42)
    engine(ctx, 1340, 930, 0.95, t * 172 % 360, t, labels=["biela", "cigüeñal"], t0=T * 0.35, gas=False)

def s08(ctx, t, T):
    bg_dark(ctx, t)
    engine(ctx, 960, 1000, 1.0, 20 + 10 * math.sin(t), t, labels=["válvula de entrada", "válvula de escape", "bujía"], t0=0.5, gas=False)

def s09(ctx, t, T):
    bg_warm(ctx, SAND)
    paper_doc(ctx, 470, 520, 520, 620, ["Nikolaus Otto", "Deutz, Alemania"], t, 0.3, title="1876")
    four_strip(ctx, 960, None, t, T * 0.45)
    st = engine(ctx, 1350, 760, 0.7, t * 150, t)
    sticker(ctx, "los cuatro tiempos", 1320, 110, t, T * 0.3, style="orange", size=64)

def stroke_scene(ctx, t, T, k, extra=None):
    bg_dark(ctx, t)
    phi = k * 180 + 180 * (0.5 - 0.5 * math.cos(math.pi * ((t / 3.2) % 1)))
    if k == 2: phi = 360 + 180 * clamp(((t - 0.8) % 3.4) / 2.6) - (16 if ((t - 0.8) % 3.4) < 0.15 else 0)
    engine(ctx, 700, 900, 0.88, phi, t)
    stroke_badge(ctx, 1380, 150, k, t)
    four_strip(ctx, 280, k, t, 0.2, x0=1035, gap=230, w=215, size=27)
    if extra: extra()

def s10(ctx, t, T):
    def ex():
        callout(ctx, 700 - 80 * 0.88, 900 - 480 * 0.88, 1350, 420, "se abre la entrada", t, T * 0.2, size=40)
        callout(ctx, 700, 900 - 380 * 0.88, 1350, 560, "aire + gotitas de gasolina", t, T * 0.45, size=40)
        sticker(ctx, "como un spray", 1420, 760, t, T * 0.65, style="orange", size=60)
    stroke_scene(ctx, t, T, 0, ex)

def s11(ctx, t, T):
    def ex():
        callout(ctx, 700, 900 - 440 * 0.88, 1350, 430, "válvulas cerradas", t, T * 0.2, size=40)
        counter_box(ctx, 1390, 640, "≈ 1/10", "del espacio inicial", t, T * 0.45, w=440)
        sticker(ctx, "se calienta", 1400, 860, t, T * 0.7, style="orange", size=56)
    stroke_scene(ctx, t, T, 1, ex)

def s12(ctx, t, T):
    bg_dark(ctx, t)
    battery(ctx, 330, 560, 1.0)
    p = ease(prog(t, T * 0.25, T * 0.5))
    flow(ctx, [(460, 560), (640, 560)], t, color=YEL, n=4, speed=0.8, r=8, width=10, alpha=p)
    coil(ctx, 780, 560, 1.0, t)
    flow(ctx, [(860, 560), (1180, 560)], t, color=FLAME1, n=6, speed=1.4, r=9, width=10, alpha=p)
    ctx.save(); ctx.translate(1340, 560); ctx.rotate(0.0)
    rrect(ctx, -30, -160, 60, 160, 10); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -20, 0, 40, 130, 6); rgb(ctx, STEEL_D); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    if t > T * 0.5 and (t * 4) % 1 < 0.6: bolt(ctx, 1340, 760, 0.7, t)
    tag(ctx, "batería", 330, 760, t, 0.4, size=40)
    tag(ctx, "bobina", 780, 800, t, T * 0.25, size=40)
    tag(ctx, "bujía", 1340, 330, t, T * 0.4, size=40)
    if t > T * 0.5: counter_box(ctx, 1000, 220, "+20.000 V", "para que salte la chispa", t, T * 0.5, w=560)
    sticker(ctx, "un pequeño rayo", 1560, 950, t, T * 0.7, style="orange", size=60)

def s13(ctx, t, T):
    def ex():
        if t > T * 0.3:
            thermometer(ctx, 1260, 600, lerp(20, 2000, ease(prog(t, T * 0.3, T * 0.6))), vmin=0, vmax=2200, h=300)
            counter_box(ctx, 1600, 620, "+2.000 °C", "dentro de la llama", t, T * 0.4, w=420, size=80)
        callout(ctx, 700, 900 - 300 * 0.88, 1500, 420, "empuja el pistón", t, T * 0.55, size=40)
        sticker(ctx, "el único que hace fuerza", 1440, 900, t, T * 0.75, style="orange", size=52)
    stroke_scene(ctx, t, T, 2, ex)

def s14(ctx, t, T):
    def ex():
        callout(ctx, 700 + 80 * 0.88, 900 - 480 * 0.88, 1350, 450, "se abre la salida", t, T * 0.2, size=40)
        tag(ctx, "al tubo de escape", 1380, 620, t, T * 0.45, size=40)
        sticker(ctx, "y vuelve a empezar", 1400, 800, t, T * 0.65, style="orange", size=60)
    stroke_scene(ctx, t, T, 3, ex)

def camshaft(ctx, x, y, s, a, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-300, 0); ctx.line_to(300, 0); ctx.set_line_width(30); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(18); rgb(ctx, STEEL); ctx.stroke()
    for k, cx in enumerate((-150, 150)):
        ctx.save(); ctx.translate(cx, 0); ctx.rotate(a + k * math.pi)
        ctx.move_to(-60, 0); ctx.arc(0, 0, 60, math.pi, 2 * math.pi + 0.001); ctx.curve_to(60, 40, 20, 110, 0, 110); ctx.curve_to(-20, 110, -60, 40, -60, 0)
        rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
        lift = max(0, -math.cos(a + k * math.pi)) * 50
        ctx.move_to(cx, 70 + lift); ctx.line_to(cx, 230 + lift); ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke()
        ctx.move_to(cx - 50, 240 + lift); ctx.line_to(cx + 50, 240 + lift); ctx.set_line_width(16); ctx.stroke()
    ctx.restore()

def s15(ctx, t, T):
    bg_warm(ctx, SKYB)
    a = t * 2.2
    camshaft(ctx, 760, 300, 0.9, a / 2, t)
    # correa: dos poleas
    ctx.arc(560, 700, 70, 0, 6.283); ctx.arc(560, 980 - 0, 0, 0, 0)
    ctx.new_path()
    for (px, py, r) in ((300, 300, 110), (300, 860, 55)):
        ctx.arc(px, py, r, 0, 6.283); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(190, 300); ctx.line_to(245, 860); ctx.move_to(410, 300); ctx.line_to(355, 860); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
    for (px, py, r, sp) in ((300, 300, 110, 0.5), (300, 860, 55, 1.0)):
        ctx.move_to(px, py); ctx.line_to(px + r * 0.8 * math.cos(a * sp), py + r * 0.8 * math.sin(a * sp)); ctx.set_line_width(8); rgb(ctx, ALERT); ctx.stroke()
    tag(ctx, "árbol de levas", 820, 120, t, 0.4, size=40)
    tag(ctx, "correa de distribución", 300, 1010, t, T * 0.4, size=36)
    counter_box(ctx, 1420, 300, "2 vueltas", "del cigüeñal = 1 ciclo", t, 0.3, w=520)
    counter_box(ctx, 1420, 620, "la mitad", "de rápido gira el árbol de levas", t, T * 0.45, w=560)
    GUIA.draw(ctx, 1420, 860, 0.45, t, mood="think", look=(-1, -0.4), arm_r=-130)

def s16(ctx, t, T):
    bg_dark(ctx, t)
    for i in range(4):
        engine(ctx, 280 + i * 450, 930, 0.55, t * 170 + [0, 180, 540, 360][i], t)
    tag(ctx, "4 cilindros que se turnan", 960, 110, t, 0.4, size=46)
    sticker(ctx, "siempre uno empujando", 960, 230, t, T * 0.5, style="orange", size=56)

def s17(ctx, t, T):
    bg_warm(ctx, YEL)
    gauge(ctx, 400, 600, 260, rpm_needle(t, 0.42), "3.000 rpm", color=ORANGE)
    steps = [("1 cilindro", "1.500 / min"), ("× 4 cilindros", "6.000 / min"), ("÷ 60 segundos", "100 / s")]
    for i, (a, b) in enumerate(steps):
        t0 = T * (0.2 + i * 0.22)
        counter_box(ctx, 1270, 230 + i * 280, b, a, t, t0, w=640, col=(PAPER if i < 2 else PEACH))
    sticker(ctx, "la famosa frase", 400, 940, t, T * 0.85, style="orange", size=60)

def s18(ctx, t, T):
    bg_dark(ctx, t)
    engine(ctx, 640, 960, 0.95, t * 900, t, gas=False)
    gauge(ctx, 1380, 360, 200, rpm_needle(t, 0.85), "", color=ALERT); tag(ctx, "6.000 rpm", 1380, 430, t, 0.3, size=40)
    counter_box(ctx, 1380, 680, "200 / s", "frena y cambia de sentido", t, T * 0.3, w=560)
    sticker(ctx, "el aceite es clave", 1380, 940, t, T * 0.65, style="orange", size=58)

def s19(ctx, t, T):
    bg_warm(ctx, PEACH)
    # izquierda: explosion (todo a la vez); derecha: frente de llama
    outline_box(ctx, 120, 260, 780, 600, WHITE, r=24)
    outline_box(ctx, 1020, 260, 780, 600, WHITE, r=24)
    f = (t * 0.6) % 1
    ctx.save(); rrect(ctx, 130, 270, 760, 580, 20); ctx.clip()
    if f < 0.5: rgb(ctx, FLAME2, 1 - f * 2); ctx.paint()
    ctx.restore()
    if f < 0.5: burst(ctx, 510, 560, 120 + 200 * f, t)
    else: draw_text(ctx, "¡todo de golpe!", 510, 570, 60, OUT, LILITA)
    ctx.save(); rrect(ctx, 1030, 270, 760, 580, 20); ctx.clip()
    rr = 40 + 760 * ease(f)
    g = cairo.RadialGradient(1410, 300, 10, 1410, 300, rr); g.add_color_stop_rgba(0, *FLAME1, 0.9); g.add_color_stop_rgba(0.85, *FLAME2, 0.9); g.add_color_stop_rgba(1, *FLAME2, 0)
    ctx.set_source(g); ctx.paint(); ctx.restore()
    ctx.arc(1410, 290, 14, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    tag(ctx, "explosión: todo a la vez", 510, 200, t, 0.3, size=40)
    tag(ctx, "motor: una ola de llama", 1410, 200, t, T * 0.35, size=40)
    sticker(ctx, "empujón, no martillazo", 960, 970, t, T * 0.65, style="orange", size=60)

def s20(ctx, t, T):
    bg_dark(ctx, t)
    phi = 400 + 60 * ((t * 0.5) % 1)
    engine(ctx, 640, 960, 0.95, phi, t)
    # bolsa de autoignición
    for k in range(3):
        f = (t * 2 + k / 3) % 1
        ctx.new_path(); ctx.arc(640 + 110, 960 - 420 * 0.95, 20 + f * 120, 0, 6.283); ctx.set_line_width(7); rgb(ctx, ALERT, 1 - f); ctx.stroke()
    burst(ctx, 640 + 110, 960 - 420 * 0.95, 40 + 6 * math.sin(t * 20), t, col=ALERT, n=8)
    stamp(ctx, "DETONACIÓN", 1400, 300, t, T * 0.3, size=72, rot=-0.08, color=ALERT)
    draw_text(ctx, "tin tin tin", 1400 + 8 * math.sin(t * 30), 520, 70, YEL, LILITA)
    sticker(ctx, "cascabeleo", 1400, 760, t, T * 0.55, style="orange", size=70)

def s21(ctx, t, T):
    bg_dark(ctx, t)
    engine(ctx, 640, 960, 0.95, t * 220, t)
    mic(ctx, 640 + 230 * 0.95, 960 - 260 * 0.95, 1.0, t)
    callout(ctx, 640 + 230 * 0.95, 960 - 260 * 0.95, 1360, 300, "sensor de detonación", t, T * 0.2, size=42)
    card(ctx, 1380, 600, 600, 160, "retrasa la chispa", MINT, t, T * 0.55, size=54)
    sticker(ctx, "un oído en el motor", 1380, 900, t, T * 0.7, style="orange", size=56)

def s22(ctx, t, T):
    bg_warm(ctx, SAND)
    pump(ctx, 440, 900, 0.9, "87", (0.40, 0.75, 0.45))
    pump(ctx, 820, 900, 0.9, "93", (0.95, 0.80, 0.30))
    card(ctx, 1420, 330, 700, 170, "NO es más energía", PEACH, t, T * 0.3, size=58)
    card(ctx, 1420, 600, 700, 200, "resistencia a\nencenderse sola", MINT, t, T * 0.55, size=52)
    sticker(ctx, "octanaje", 620, 160, t, 0.4, style="orange", size=80)

def s23(ctx, t, T):
    bg_warm(ctx, LILAC)
    pump(ctx, 420, 920, 1.0, "premium", (0.95, 0.80, 0.30), price="$$$")
    manual_book(ctx, 1000, 560, 1.0, t)
    if t > T * 0.45: stamp(ctx, "SIN BENEFICIO", 1500, 360, t, T * 0.45, size=64, rot=-0.07, color=ALERT)
    tag(ctx, "FTC · Estados Unidos", 1500, 600, t, T * 0.3, size=40)
    sticker(ctx, "el error más común", 960, 110, t, 0.4, style="orange", size=72)
    GUIA.draw(ctx, 1560, 820, 0.55, t, mood="angry" if t < T * 0.6 else "neutral", look=(-1, 0), arm_l=-140)

def s24(ctx, t, T):
    bg_warm(ctx, MINT)
    card(ctx, 520, 330, 680, 150, "alta compresión", WHITE, t, 0.3)
    card(ctx, 520, 540, 680, 150, "turbo", WHITE, t, 0.7)
    pump(ctx, 520, 1020, 0.55, "premium", (0.95, 0.80, 0.30))
    manual_book(ctx, 1380, 560, 1.15, t)
    sticker(ctx, "usa la que dice el manual", 1380, 1000, t, T * 0.55, style="orange", size=58)

def s25(ctx, t, T):
    bg_warm(ctx, YEL)
    # 4 bloques de energía: 1 movimiento, 3 calor
    for i in range(4):
        t0 = 0.3 + i * 0.3
        s = pop(t, t0)
        if t < t0: continue
        x = 300 + i * 260
        ctx.save(); ctx.translate(x, 520); ctx.scale(s, s)
        outline_box(ctx, -110, -160, 220, 320, OKG if i == 0 else (0.95, 0.45, 0.25), r=18)
        if i: heat_waves(ctx, 0, 60, t, n=2, h=120, color=WHITE)
        else: draw_text(ctx, "→", 0, 10, 120, WHITE, ARCHIVO)
        ctx.restore()
    tag(ctx, "mueve el auto", 300, 760, t, 0.8, size=36)
    tag(ctx, "se va en calor", 820, 760, t, 1.3, size=36)
    counter_box(ctx, 1500, 330, "≈ 25 %", "motor de gasolina común", t, T * 0.35, w=540)
    counter_box(ctx, 1500, 640, "40 %", "Toyota, 2016 (máximo)", t, T * 0.6, w=540, col=MINT)

def s26(ctx, t, T):
    bg_dark(ctx, t)
    engine(ctx, 560, 960, 0.85, t * 200, t)
    radiator(ctx, 1460, 520, 0.9, t)
    flow(ctx, [(560 + 210, 960 - 420), (1300, 360), (1300, 300)], t, color=(0.95, 0.45, 0.25), n=8, speed=0.4, r=10)
    flow(ctx, [(1300, 740), (1300, 800), (560 + 210, 960 - 200)], t, color=(0.40, 0.70, 0.95), n=8, speed=0.4, r=10)
    for k in range(4):
        f = (t * 1.2 + k / 4) % 1
        ctx.move_to(1820 - f * 200, 300 + k * 140); ctx.line_to(1760 - f * 200, 300 + k * 140); ctx.set_line_width(8); rgb(ctx, WHITE, 1 - f); ctx.stroke()
    tag(ctx, "radiador", 1460, 860, t, 0.5, size=40)
    counter_box(ctx, 1000, 150, "≈ 90 °C", "temperatura del motor", t, T * 0.45, w=480)

def s27(ctx, t, T):
    bg_dark(ctx, t)
    phi = (t * 140) % 720
    engine(ctx, 640, 960, 0.95, phi, t, diesel=True)
    stamp(ctx, "SIN BUJÍA", 1400, 230, t, 0.5, size=70, rot=-0.07, color=ALERT)
    counter_box(ctx, 1400, 500, "15 a 20 veces", "comprime solo aire", t, T * 0.3, w=640, size=78)
    tag(ctx, "Rudolf Diesel · década de 1890", 1400, 760, t, T * 0.6, size=40)
    sticker(ctx, "se enciende solo", 1400, 940, t, T * 0.45, style="orange", size=60)

def s28(ctx, t, T):
    bg_warm(ctx, SAND)
    paper_doc(ctx, 500, 520, 560, 700, ["Patente n.º 37435", "Karl Benz", "Mannheim"], t, 0.3, title="29 · I · 1886")
    motorwagen(ctx, 1360, 880, 0.95, t, speed=0.5)
    KARL.draw(ctx, 1720, 760, 0.62, t, expr="happy", look=(-1, 0))
    tag(ctx, "3 ruedas · 1 cilindro", 1300, 200, t, T * 0.4, size=44)

def s29(ctx, t, T):
    sky_bg(ctx, (0.70, 0.84, 0.95), (0.97, 0.94, 0.86)); hills(ctx, 720, (0.62, 0.78, 0.50))
    road(ctx, t, 900, 0.5, col=(0.72, 0.62, 0.48))
    motorwagen(ctx, 820, 980, 0.75, t, speed=1.2)
    BERTHA.draw(ctx, 700, 680, 0.42, t, expr="determined", look=(1, 0))
    tag(ctx, "agosto de 1888", 360, 120, t, 0.3, size=46)
    tag(ctx, "Mannheim → Pforzheim", 420, 210, t, 0.7, size=40)
    counter_box(ctx, 1500, 260, "≈ 106 km", "el primer viaje largo", t, T * 0.45, w=500)
    sticker(ctx, "sin avisarle", 1480, 520, t, T * 0.65, style="orange", size=60)

def route_map(ctx, t, t0, hi=None):
    outline_box(ctx, 1080, 140, 720, 840, (0.93, 0.90, 0.80), r=20)
    pts = [("Mannheim", 1300, 240), ("Heidelberg", 1500, 340), ("Wiesloch", 1490, 470), ("Bruchsal", 1420, 620), ("Pforzheim", 1560, 880)]
    p = ease(prog(t, t0, t0 + 2.5))
    draw_poly_pts = [(x, y) for _, x, y in pts]
    n = len(draw_poly_pts) - 1; tot = p * n
    ctx.move_to(*draw_poly_pts[0])
    for i in range(1, len(draw_poly_pts)):
        if tot <= 0: break
        a = draw_poly_pts[i - 1]; b = draw_poly_pts[i]; f = min(1, tot)
        ctx.line_to(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); tot -= 1
    ctx.set_line_width(7); rgb(ctx, ALERT); ctx.stroke()
    for name, x, y in pts:
        pin(ctx, x, y) if 'pin' in globals() else None
        ctx.arc(x, y, 14, 0, 6.283); rgb(ctx, ALERT if name == hi else OUT); ctx.fill()
        draw_text(ctx, name, x - 30, y + 6, 36 if name != hi else 42, OUT, LILITA, align="r")

def s30(ctx, t, T):
    bg_warm(ctx, MINT)
    pharmacy(ctx, 560, 960, 0.85, t)
    BERTHA.draw(ctx, 200, 760, 0.5, t, expr="happy", look=(1, 0))
    route_map(ctx, t, 0.4, hi="Wiesloch")
    paper_doc(ctx, 860, 300, 300, 200, ["ligroína"], t, T * 0.3, rot=0.06)
    sticker(ctx, "¿la primera gasolinera?", 760, 110, t, T * 0.55, style="orange", size=60)

def s31(ctx, t, T):
    bg_warm(ctx, PEACH)
    BERTHA.draw(ctx, 460, 780, 0.75, t, expr="determined", look=(1, 0.2), arm_r=-100)
    for i, (lab, x) in enumerate((("alfiler del sombrero", 1180), ("una liga", 1580))):
        t0 = 0.4 + i * T * 0.25
        s = pop(t, t0)
        if t < t0: continue
        ctx.save(); ctx.translate(x, 470); ctx.scale(s, s)
        outline_box(ctx, -170, -170, 340, 340, WHITE, r=24)
        if i == 0:
            ctx.move_to(-110, 110); ctx.line_to(100, -100); ctx.set_line_width(8); rgb(ctx, STEEL_D); ctx.stroke()
            ctx.arc(110, -110, 24, 0, 6.283); rgb(ctx, ALERT); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        else:
            ctx.save(); ctx.scale(1, 0.5); ctx.arc(0, 0, 110, 0, 6.283); ctx.restore(); ctx.set_line_width(22); rgb(ctx, (0.85, 0.40, 0.55)); ctx.stroke()
        ctx.restore()
        tag(ctx, lab, x, 700, t, t0 + 0.2, size=38)
    paper_doc(ctx, 1380, 900, 600, 200, ["Llegamos a Pforzheim."], t, T * 0.65, rot=0.03)
    sticker(ctx, "según se cuenta", 460, 140, t, 0.3, style="orange", size=60)

def s32(ctx, t, T):
    bg_dark(ctx, t)
    phi = (t * 130) % 720
    st = engine(ctx, 560, 960, 0.9, phi, t)
    words = ["chupa", "aprieta", "quema", "expulsa"]
    for i, w in enumerate(words):
        t0 = 0.4 + i * 0.5
        s = pop(t, t0)
        if t < t0: continue
        ctx.save(); ctx.translate(1380, 230 + i * 190); ctx.scale(s, s)
        outline_box(ctx, -300, -70, 600, 140, (SCOL[i] if i != 3 else (0.82, 0.82, 0.84)) if st == i else WHITE, r=20)
        draw_text(ctx, w, -60, 8, 60, OUT, LILITA)
        draw_text(ctx, STROKES[i], 170, 10, 32, OUT, RUBIK)
        ctx.restore()
    sticker(ctx, "100 veces por segundo", 560, 110, t, T * 0.6, style="orange", size=60)

def s33(ctx, t, T):
    bg_warm(ctx, LILAC)
    pump(ctx, 560, 900, 0.95, "regular", (0.40, 0.75, 0.45))
    pump(ctx, 1360, 900, 0.95, "premium", (0.95, 0.80, 0.30))
    draw_text(ctx, "¿o?", 960, 560 + 8 * math.sin(t * 3), 120, OUT, LILITA)
    sticker(ctx, "te leo en los comentarios", 960, 130, t, T * 0.4, style="orange", size=60)

def s34(ctx, t, T):
    bg_warm(ctx, YEL)
    GUIA.draw(ctx, 960, 600, 0.85, t, mood="happy", look=(0, 0), arm_l=-150, arm_r=150)
    for i, (w, c) in enumerate((("like", PEACH), ("suscríbete", MINT), ("compártelo", SKYB))):
        card(ctx, 420 + i * 540, 220, 400, 140, w, c, t, 0.4 + i * 0.4, size=56)
    sticker(ctx, "nos vemos en el próximo video", 960, 1000, t, T * 0.5, style="orange", size=54)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 35)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
