# Los 33 de Atacama (mina San José, Chile, 2010): historia real. Sin dramatizar el sufrimiento; tono de esperanza.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from props import *
from explicar import outline_box, measure, thermometer, step_cards, human_silhouette, OUT, WHITE
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

YEL = (0.96, 0.80, 0.15); WHITE_H = (0.95, 0.95, 0.93)
SUIT_O = (0.93, 0.50, 0.15); SUIT_B = (0.25, 0.40, 0.65); SUIT_G = (0.45, 0.48, 0.52)
MSKIN = (0.82, 0.62, 0.46); MSKIN2 = (0.72, 0.52, 0.38)
ROCK = (0.42, 0.33, 0.27); ROCK_D = (0.28, 0.22, 0.18); ROCK_L = (0.58, 0.46, 0.36)
SAND = (0.86, 0.68, 0.46); SAND_D = (0.74, 0.55, 0.36)
CHILE_R = (0.84, 0.17, 0.18); CHILE_B = (0.10, 0.25, 0.60)

def miner(name, outfit, hair=HAIR_DARK, beard=None, helmet=YEL, skin=MSKIN):
    return Char(name, outfit=outfit, hair=hair, style="short", skirt=False, cap=helmet, beard=beard, skin=skin, shoes=(0.2, 0.17, 0.14))

MINERS = [miner("m0", SUIT_O), miner("m1", SUIT_B, beard=HAIR_DARK, skin=MSKIN2), miner("m2", SUIT_G, HAIR_BROWN),
          miner("m3", SUIT_O, beard=HAIR_BROWN, skin=MSKIN2), miner("m4", SUIT_B, HAIR_GRAY), miner("m5", SUIT_G, beard=HAIR_DARK)]
URZUA = miner("urzua", SUIT_O, HAIR_GRAY, beard=HAIR_GRAY, helmet=WHITE_H)
JIMMY = miner("jimmy", SUIT_B, HAIR_DARK)
GOMEZ = miner("gomez", SUIT_G, HAIR_GRAY, beard=HAIR_GRAY, skin=MSKIN2)
MAMANI = miner("mamani", SUIT_O, HAIR_DARK, skin=MSKIN2)
OJEDA = miner("ojeda", SUIT_B, HAIR_DARK, beard=HAIR_DARK)
EDISON = miner("edison", SUIT_G, HAIR_DARK)
MARIO = miner("mario", SUIT_O, HAIR_DARK, beard=HAIR_DARK, skin=MSKIN2)
FLORENCIO = miner("florencio", SUIT_B, HAIR_DARK, beard=HAIR_DARK)
ARIEL = miner("ariel", SUIT_G, HAIR_DARK, skin=MSKIN2)
RESCUER = Char("rescuer", outfit=(0.95, 0.55, 0.20), hair=HAIR_DARK, style="short", skirt=False, cap=WHITE_H, shoes=(0.2, 0.17, 0.14))
PINERA = Char("pinera", outfit=CHILE_R, hair=HAIR_GRAY, style="short", skirt=False, shoes=(0.15, 0.12, 0.1))
DOCTOR = Char("doctor", outfit=WHITE_H, hair=HAIR_BROWN, style="bun", skirt=True, glasses=True)
NASA_M = Char("nasa", outfit=(0.30, 0.45, 0.75), hair=HAIR_BLOND if False else HAIR_BROWN, style="short", skirt=False, glasses=True)
FAM = [Char("f0", outfit=(0.75, 0.40, 0.55), hair=HAIR_DARK, style="long", skirt=True, skin=MSKIN),
       Char("f1", outfit=(0.35, 0.55, 0.45), hair=HAIR_DARK, style="short", skirt=False, skin=MSKIN2, beard=HAIR_DARK),
       Char("f2", outfit=(0.95, 0.75, 0.30), hair=HAIR_BROWN, style="bun", skirt=True, skin=MSKIN),
       Char("f3", outfit=(0.40, 0.45, 0.70), hair=HAIR_GRAY, style="bun", skirt=True, skin=MSKIN2)]

# ------------------------------------------------------------ piezas
def desert(ctx, t, night=False, camx=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    if night: g.add_color_stop_rgb(0, 0.03, 0.04, 0.12); g.add_color_stop_rgb(1, 0.16, 0.18, 0.32)
    else: g.add_color_stop_rgb(0, 0.42, 0.66, 0.88); g.add_color_stop_rgb(1, 0.96, 0.88, 0.74)
    ctx.set_source(g); ctx.paint()
    if night:
        rnd = random.Random(4)
        for k in range(90):
            x, y = rnd.uniform(0, W), rnd.uniform(0, 520); a = 0.5 + 0.5 * math.sin(t * 2 + k)
            ctx.new_path(); ctx.arc(x, y, rnd.uniform(1.5, 3.2), 0, 6.283); rgb(ctx, PAPER, 0.4 + 0.5 * a); ctx.fill()
    for layer, (col, base, amp, seed) in enumerate(((SAND_D if not night else (0.25, 0.22, 0.30), 600, 160, 1), (SAND if not night else (0.33, 0.28, 0.34), 720, 90, 2))):
        rnd = random.Random(seed)
        pts = [(x, base - amp * (0.5 + 0.5 * math.sin(x / (260 + 90 * layer) + seed)) - rnd.uniform(0, 30)) for x in range(-200, W + 240, 120)]
        ctx.new_path(); ctx.move_to(-200 - camx * (0.3 + 0.3 * layer), H)
        for x, y in pts: ctx.line_to(x - camx * (0.3 + 0.3 * layer), y)
        ctx.line_to(W + 240, H); ctx.close_path(); rgb(ctx, col); ctx.fill()
    ctx.rectangle(0, 860, W, H - 860); rgb(ctx, SAND if not night else (0.30, 0.26, 0.30)); ctx.fill()

def mine_entrance(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-520, 0); ctx.line_to(-200, -380); ctx.line_to(60, -470); ctx.line_to(380, -300); ctx.line_to(560, 0); ctx.close_path()
    rgb(ctx, ROCK_L); ctx.fill()
    ctx.new_path(); ctx.move_to(-130, 0); ctx.curve_to(-120, -190, 120, -190, 130, 0); ctx.close_path(); rgb(ctx, (0.06, 0.05, 0.05)); ctx.fill()
    for xx in (-130, 118):
        ctx.rectangle(xx, -170, 14, 170); rgb(ctx, WOOD); ctx.fill()
    ctx.rectangle(-140, -184, 280, 18); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -110, -260, 220, 56, 6); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, "MINA SAN JOSÉ", 0, -232, 26, INK, ARCHIVO)
    ctx.restore()

def dust(ctx, t, x, y, n=26, spread=500, a=0.6, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        ang = rnd.uniform(-math.pi, 0); sp = rnd.uniform(0.4, 1.0)
        r = spread * sp * clamp(t / 2.5) ; rr = rnd.uniform(40, 110) * (0.6 + 0.6 * clamp(t / 2))
        ctx.new_path(); ctx.arc(x + math.cos(ang) * r, y + math.sin(ang) * r * 0.6, rr, 0, 6.283)
        rgb(ctx, (0.80, 0.72, 0.62), a * (1 - 0.5 * clamp(t / 6)) * rnd.uniform(0.5, 1)); ctx.fill()

SURF = 250; REF_X, REF_Y = 1180, 930
def mountain_section(ctx, t, block=True, refuge=True, ruler=True, glow=True):
    ctx.rectangle(0, 0, W, SURF); g = cairo.LinearGradient(0, 0, 0, SURF); g.add_color_stop_rgb(0, 0.42, 0.66, 0.88); g.add_color_stop_rgb(1, 0.96, 0.88, 0.74); ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.move_to(0, SURF + 20); ctx.line_to(300, SURF - 40); ctx.line_to(620, SURF - 120); ctx.line_to(900, SURF - 60); ctx.line_to(1300, SURF + 10); ctx.line_to(W, SURF - 20); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    rgb(ctx, ROCK); ctx.fill()
    rnd = random.Random(7)
    for k in range(5):
        y = SURF + 120 + k * 150
        ctx.new_path(); ctx.move_to(0, y)
        for x in range(0, W + 80, 80): ctx.line_to(x, y + 18 * math.sin(x / 210 + k))
        ctx.set_line_width(3); rgb(ctx, ROCK_D, 0.5); ctx.stroke()
    for k in range(40):
        ctx.new_path(); ctx.arc(rnd.uniform(0, W), rnd.uniform(SURF + 40, H), rnd.uniform(6, 18), 0, 6.283); rgb(ctx, ROCK_L, 0.35); ctx.fill()
    # rampa en espiral (vista esquematica)
    pts = [(560, SURF - 100)]
    y = SURF - 40; left = True
    while y < REF_Y - 40:
        pts.append((480 if left else 1020, y + 70)); y += 90; left = not left
    pts.append((REF_X - 80, REF_Y))
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.set_line_width(26); rgb(ctx, ROCK_D); ctx.stroke_preserve(); ctx.set_line_width(14); rgb(ctx, (0.12, 0.10, 0.09)); ctx.stroke()
    if block:
        ctx.new_path(); ctx.move_to(380, 560); ctx.line_to(1100, 520); ctx.line_to(1140, 650); ctx.line_to(420, 700); ctx.close_path()
        rgb(ctx, (0.30, 0.28, 0.27)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        for k in range(6):
            ctx.new_path(); ctx.move_to(460 + k * 110, 570 + (k % 2) * 30); ctx.line_to(500 + k * 110, 640); ctx.set_line_width(3); rgb(ctx, OUT, 0.6); ctx.stroke()
    if refuge:
        if glow:
            ctx.new_path(); ctx.arc(REF_X, REF_Y, 120 + 8 * math.sin(t * 3), 0, 6.283); rgb(ctx, (1, 0.85, 0.4), 0.18); ctx.fill()
        rrect(ctx, REF_X - 70, REF_Y - 40, 140, 80, 10); rgb(ctx, (1.0, 0.82, 0.35)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "REFUGIO", REF_X, REF_Y + 2, 26, INK, ARCHIVO)
    if ruler:
        x = 1700
        ctx.new_path(); ctx.move_to(x, SURF); ctx.line_to(x, REF_Y); ctx.set_line_width(5); rgb(ctx, PAPER); ctx.stroke()
        for yy in (SURF, REF_Y):
            ctx.new_path(); ctx.move_to(x - 20, yy); ctx.line_to(x + 20, yy); ctx.stroke()
        rrect(ctx, x - 90, (SURF + REF_Y) / 2 - 34, 180, 68, 12); rgb(ctx, PAPER); ctx.fill()
        draw_text(ctx, "≈ 700 m", x, (SURF + REF_Y) / 2, 38, INK, ARCHIVO)

def probe(ctx, x0, p, bend=0.0, col=MUSTARD, end_y=REF_Y - 60, width=6):
    if p <= 0: return
    n = 30; ctx.new_path(); ctx.move_to(x0, SURF)
    for i in range(1, int(n * p) + 1):
        f = i / n; ctx.line_to(x0 + bend * f * f, SURF + (end_y - SURF) * f)
    ctx.set_line_width(width); rgb(ctx, col); ctx.stroke()

def rig(ctx, x, y, s=1.0, col=(0.85, 0.30, 0.20), t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-60, 0); ctx.line_to(-12, -230); ctx.line_to(12, -230); ctx.line_to(60, 0); ctx.set_line_width(10); rgb(ctx, col); ctx.stroke()
    for k in range(4):
        yy = -50 - k * 50; w_ = 50 - k * 10
        ctx.new_path(); ctx.move_to(-w_, yy); ctx.line_to(w_, yy - 40); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, -110, -40, 220, 40, 8); rgb(ctx, (0.30, 0.32, 0.36)); ctx.fill()
    ctx.new_path(); ctx.arc(0, -236, 14, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.restore()

def tunnel_bg(ctx, t, camx=0.0, dim=0.0):
    rgb(ctx, (0.10, 0.08, 0.07)); ctx.paint()
    ctx.new_path(); ctx.move_to(0, 160); ctx.curve_to(W * 0.3, 60, W * 0.7, 60, W, 160); ctx.line_to(W, 0); ctx.line_to(0, 0); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    ctx.rectangle(0, 880, W, 200); rgb(ctx, (0.30, 0.24, 0.20)); ctx.fill()
    rnd = random.Random(3)
    for k in range(70):
        x = (rnd.uniform(0, W * 1.5) - camx) % (W + 200) - 100; y = rnd.choice([rnd.uniform(0, 260), rnd.uniform(860, H)])
        ctx.new_path(); ctx.arc(x, y, rnd.uniform(8, 30), 0, 6.283); rgb(ctx, ROCK if k % 2 else ROCK_L, 0.6); ctx.fill()
    for k in range(5):
        x = (k * 520 - camx) % (W + 520) - 260
        ctx.rectangle(x - 16, 150, 32, 740); rgb(ctx, WOOD_D); ctx.fill()
        ctx.rectangle(x - 120, 150, 240, 28); ctx.fill()
    if dim > 0: rgb(ctx, (0, 0, 0), dim); ctx.paint()

def helmet_light(ctx, x, y, s=1.0, ang=0.0, a=0.22, length=520):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    g = cairo.LinearGradient(0, 0, length * s, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.7, a); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(length * s, -110 * s); ctx.line_to(length * s, 110 * s); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

def miner_row(ctx, t, x0, y, n, s=0.55, gap=150, expr="neutral", seed=0, arms=None):
    for k in range(n):
        ch = MINERS[(k + seed) % len(MINERS)]
        a = arms(k) if arms else (None, None)
        ch.draw(ctx, x0 + k * gap, y + (k % 2) * 12, s, t + k * 0.7, expr, look=(0.3 * math.sin(k), 0), arm_l=a[0], arm_r=a[1], flip=k % 2 == 1)

def refuge_room(ctx, t):
    rgb(ctx, (0.14, 0.11, 0.09)); ctx.paint()
    ctx.rectangle(0, 0, W, 180); rgb(ctx, ROCK_D); ctx.fill()
    ctx.rectangle(0, 880, W, 200); rgb(ctx, (0.34, 0.27, 0.22)); ctx.fill()
    ctx.new_path(); ctx.arc(960, 200, 26, 0, 6.283); rgb(ctx, (1, 0.9, 0.6)); ctx.fill()
    ctx.new_path(); ctx.arc(960, 200, 260 + 10 * math.sin(t * 2), 0, 6.283); rgb(ctx, (1, 0.85, 0.5), 0.10); ctx.fill()
    ctx.new_path(); ctx.move_to(960, 0); ctx.line_to(960, 175); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()

def bench(ctx, x, y, w=700):
    rrect(ctx, x - w / 2, y - 26, w, 26, 6); rgb(ctx, WOOD); ctx.fill()
    for xx in (x - w / 2 + 30, x + w / 2 - 50): ctx.rectangle(xx, y, 20, 70); rgb(ctx, WOOD_D); ctx.fill()

def cabinet(ctx, x, y, label="BOTIQUÍN"):
    outline_box(ctx, x - 110, y - 160, 220, 160, PAPER, r=10)
    ctx.rectangle(x - 22, y - 120, 44, 80); ctx.rectangle(x - 60, y - 102, 120, 44); rgb(ctx, RED); ctx.fill()
    draw_text(ctx, label, x, y + 30, 30, PAPER, ARCHIVO)

def tuna_can(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.35); ctx.new_path(); ctx.arc(0, 140, 90, 0, 6.283); ctx.restore(); rgb(ctx, (0.70, 0.72, 0.76)); ctx.fill()
    ctx.rectangle(-90, 0, 180, 50); rgb(ctx, (0.30, 0.55, 0.75)); ctx.fill()
    draw_text(ctx, "ATÚN", 0, 26, 26, PAPER, ARCHIVO)
    ctx.save(); ctx.scale(1, 0.35); ctx.new_path(); ctx.arc(0, 0, 90, 0, 6.283); ctx.restore(); rgb(ctx, (0.82, 0.84, 0.88)); ctx.fill()
    ctx.restore()

def spoon(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.7); ctx.new_path(); ctx.arc(0, 0, 30, 0, 6.283); ctx.restore(); rgb(ctx, (0.80, 0.82, 0.86)); ctx.fill()
    rrect(ctx, 24, -6, 150, 12, 6); ctx.fill()
    ctx.restore()

def cup(ctx, x, y, s=1.0, fill=0.2):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-50, -90); ctx.line_to(50, -90); ctx.line_to(40, 0); ctx.line_to(-40, 0); ctx.close_path(); rgb(ctx, PAPER, 0.5); ctx.fill()
    ctx.new_path(); ctx.move_to(-40 - 10 * fill, -90 * fill); ctx.line_to(40 + 10 * fill, -90 * fill); ctx.line_to(40, 0); ctx.line_to(-40, 0); ctx.close_path(); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def cracker(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -40, 120, 80, 8); rgb(ctx, MUSTARD); ctx.fill()
    for i in range(3):
        for j in range(2):
            ctx.new_path(); ctx.arc(-30 + i * 30, -14 + j * 28, 5, 0, 6.283); rgb(ctx, WOOD_D); ctx.fill()
    ctx.restore()

def clock_face(ctx, x, y, r, t, label=None):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    for a_, l in ((t * 2.0, 0.75), (t * 0.3, 0.5)):
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + math.sin(a_) * r * l, y - math.cos(a_) * r * l); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    if label: draw_text(ctx, label, x, y + r + 50, 46, PAPER, LILITA)

def note_paper(ctx, x, y, s, rot, t, reveal=1.0, scribble=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -330 + 10, -170 + 14, 660, 340, 6); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    ctx.new_path(); ctx.move_to(-330, -170); ctx.line_to(320, -160); ctx.line_to(330, 165); ctx.line_to(-322, 170); ctx.close_path(); rgb(ctx, PAPER); ctx.fill()
    for i in range(6):
        ctx.new_path(); ctx.move_to(-300, -110 + i * 52); ctx.line_to(300, -110 + i * 52); ctx.set_line_width(2); rgb(ctx, SKY, 0.8); ctx.stroke()
    if scribble:
        rnd = random.Random(9)
        for line in range(3):
            ctx.new_path(); ctx.move_to(-260, -70 + line * 70)
            for k in range(14): ctx.line_to(-260 + k * 38, -70 + line * 70 + rnd.uniform(-18, 18))
            ctx.set_line_width(7); rgb(ctx, RED, 0.85); ctx.stroke()
    else:
        lines = ["ESTAMOS BIEN", "EN EL REFUGIO", "LOS 33"]
        for i, ln in enumerate(lines):
            p = clamp(reveal * 3 - i)
            if p <= 0: continue
            ctx.save(); ctx.rectangle(-320, -150 + i * 100, 640 * p, 100); ctx.clip()
            draw_text(ctx, ln, 0, -90 + i * 100, 74 if i < 2 else 92, RED, LILITA)
            ctx.restore()
    ctx.restore()

def drill_bit(ctx, x, y, s=1.0, spin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-26, -700, 52, 640); rgb(ctx, (0.55, 0.57, 0.62)); ctx.fill()
    ctx.new_path(); ctx.move_to(-46, -80); ctx.line_to(46, -80); ctx.line_to(0, 40); ctx.close_path(); rgb(ctx, (0.40, 0.42, 0.46)); ctx.fill()
    for k in range(4):
        yy = -680 + ((spin * 120 + k * 160) % 640)
        ctx.new_path(); ctx.move_to(-26, yy); ctx.line_to(26, yy + 30); ctx.set_line_width(4); rgb(ctx, OUT, 0.4); ctx.stroke()
    ctx.restore()

def paloma(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -30, -150, 60, 300, 30); rgb(ctx, (0.30, 0.55, 0.80)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "PALOMA", 0, 0, 22, PAPER, ARCHIVO) if False else None
    ctx.restore()

def capsule(ctx, x, y, s=1.0, door=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70 + 10, -300 + 14, 140, 600, 60); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -70, -300, 140, 600, 60); rgb(ctx, WHITE_H); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-70, -120, 140, 40); rgb(ctx, CHILE_R); ctx.fill()
    ctx.rectangle(-70, -80, 140, 40); rgb(ctx, CHILE_B); ctx.fill()
    draw_text(ctx, "FÉNIX 2", 0, 60, 30, INK, ARCHIVO)
    for yy in (-260, 260): ctx.new_path(); ctx.arc(0, yy, 18, 0, 6.283); rgb(ctx, (0.55, 0.57, 0.62)); ctx.fill()
    ctx.restore()

def flag(ctx, x, y, s, t, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-4, -220, 8, 220); rgb(ctx, WOOD_D); ctx.fill()
    wv = lambda xx: 8 * math.sin(t * 4 + xx / 40 + ph)
    def band(y0, y1, col, x0=0, x1=200):
        ctx.new_path(); ctx.move_to(x0, -220 + y0 + wv(x0))
        for xx in range(int(x0), int(x1) + 1, 20): ctx.line_to(xx, -220 + y0 + wv(xx))
        for xx in range(int(x1), int(x0) - 1, -20): ctx.line_to(xx, -220 + y1 + wv(xx))
        ctx.close_path(); rgb(ctx, col); ctx.fill()
    band(0, 60, PAPER, 70, 200); band(60, 120, CHILE_R); band(0, 60, CHILE_B, 0, 70)
    ctx.new_path(); ctx.arc(35, -190 + wv(35), 10, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def camp_tent(ctx, x, y, s=1.0, col=(0.85, 0.55, 0.25)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-160, 0); ctx.line_to(0, -170); ctx.line_to(160, 0); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-36, 0); ctx.line_to(0, -100); ctx.line_to(36, 0); ctx.close_path(); rgb(ctx, (0.2, 0.15, 0.1)); ctx.fill()
    ctx.restore()

def campfire(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for a in (-0.4, 0.4):
        ctx.save(); ctx.rotate(a); rrect(ctx, -60, -10, 120, 20, 8); rgb(ctx, WOOD_D); ctx.fill(); ctx.restore()
    for k, c in enumerate(((1.0, 0.45, 0.10), (1.0, 0.75, 0.20))):
        hh = (90 - k * 30) * (1 + 0.15 * math.sin(t * 12 + k))
        ctx.new_path(); ctx.move_to(-40 + k * 15, 0); ctx.curve_to(-40, -hh * 0.6, 0, -hh * 0.7, 0, -hh); ctx.curve_to(0, -hh * 0.7, 40, -hh * 0.6, 40 - k * 15, 0); ctx.close_path()
        rgb(ctx, c); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y - 40, 200 * s, 0, 6.283); rgb(ctx, (1, 0.7, 0.3), 0.10); ctx.fill()

def chile_map(ctx, x, y, s, t, p=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -260, -440, 520, 880, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -240, -420, 480, 840, 8); rgb(ctx, (0.62, 0.78, 0.86)); ctx.fill()
    pts = [(10, -400), (70, -400), (80, -250), (60, -100), (50, 60), (30, 220), (10, 380), (-30, 400), (-20, 250), (-10, 80), (0, -100), (-5, -260)]
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.close_path(); rgb(ctx, (0.86, 0.80, 0.62)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, WOOD_D, 0.6); ctx.stroke()
    ctx.new_path(); ctx.move_to(80, -400); ctx.line_to(230, -400); ctx.line_to(230, 420); ctx.line_to(20, 420); ctx.line_to(60, 60); ctx.line_to(80, -250); ctx.close_path(); rgb(ctx, (0.78, 0.74, 0.62), 0.6); ctx.fill()
    draw_text(ctx, "CHILE", -130, 0, 34, WOOD_D, ARCHIVO)
    draw_text(ctx, "Océano", -150, 200, 24, (0.25, 0.40, 0.55), RUBIK)
    draw_text(ctx, "Pacífico", -150, 230, 24, (0.25, 0.40, 0.55), RUBIK)
    for (px, py, name) in ((60, -200, "Copiapó"), (40, -40, "Santiago")):
        pin(ctx, px, py, RED if name == "Copiapó" else NAVY)
        draw_text(ctx, name, px + 100, py + 4, 28, INK, LILITA)
    ctx.restore()

def big_counter(ctx, x, y, value, label, size=170, color=PAPER):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    draw_text(ctx, label, x, y + size * 0.72, size * 0.30, color, RUBIK)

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

def tv(ctx, x, y, s, t, inner):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -120, 340, 230, 18); rgb(ctx, (0.20, 0.20, 0.24)); ctx.fill()
    ctx.rectangle(-150, -100, 300, 180); rgb(ctx, (0.15, 0.30, 0.45)); ctx.fill()
    ctx.save(); ctx.rectangle(-150, -100, 300, 180); ctx.clip(); inner(ctx); ctx.restore()
    ctx.rectangle(-40, 110, 80, 30); rgb(ctx, (0.20, 0.20, 0.24)); ctx.fill()
    ctx.restore()

def mini_capsule_scene(c):
    capsule(c, 0, 0, 0.25); draw_text(c, "EN VIVO", 80, -70, 24, RED, ARCHIVO)

def crib(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.55); ctx.new_path(); ctx.arc(0, 0, 160, 0, math.pi); ctx.restore(); rgb(ctx, (0.95, 0.75, 0.80)); ctx.fill()
    ctx.new_path(); ctx.arc(-60, -30, 50, 0, 6.283); rgb(ctx, MSKIN); ctx.fill()
    for sx in (-80, -42): ctx.new_path(); ctx.arc(sx, -36, 5, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.new_path(); ctx.move_to(-10, -10); ctx.curve_to(40, -40, 120, -30, 150, 0); ctx.line_to(-10, 20); ctx.close_path(); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def ladder(ctx, x, y0, y1, gap=(0.4, 0.75)):
    for xx in (x - 40, x + 40):
        ctx.new_path(); ctx.move_to(xx, y0); ctx.line_to(xx, y0 + (y1 - y0) * gap[0]); ctx.move_to(xx, y0 + (y1 - y0) * gap[1]); ctx.line_to(xx, y1)
        ctx.set_line_width(10); rgb(ctx, (0.65, 0.65, 0.70)); ctx.stroke()
    y = y0
    while y < y1:
        f = (y - y0) / (y1 - y0)
        if not (gap[0] < f < gap[1]):
            ctx.new_path(); ctx.move_to(x - 40, y); ctx.line_to(x + 40, y); ctx.set_line_width(8); ctx.stroke()
        y += 60

def letter(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-90, -120, 180, 240); rgb(ctx, PAPER); ctx.fill()
    for i in range(7): ctx.new_path(); ctx.move_to(-70, -90 + i * 30); ctx.line_to(60 - (i % 3) * 20, -90 + i * 30); ctx.set_line_width(4); rgb(ctx, INK, 0.5); ctx.stroke()
    ctx.restore()

def sound_rings(ctx, x, y, t, col=PAPER):
    for k in range(3):
        r = 40 + ((t * 80 + k * 60) % 180)
        ctx.new_path(); ctx.arc(x, y, r, -0.6, 0.6); ctx.set_line_width(6); rgb(ctx, col, 1 - r / 220); ctx.stroke()
        ctx.new_path(); ctx.arc(x, y, r, math.pi - 0.6, math.pi + 0.6); ctx.stroke()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    shake = 10 * math.sin(t * 40) * clamp(1 - abs(t - T * 0.35) / (T * 0.25)) if t > T * 0.2 else 0
    ctx.save(); ctx.translate(shake, shake * 0.4)
    desert(ctx, t)
    mine_entrance(ctx, 960, 870, 1.1)
    if t > T * 0.25: dust(ctx, t - T * 0.25, 960, 820, spread=700, a=0.7)
    ctx.restore()
    tag(ctx, "5 de agosto de 2010", 430, 110, t, 0.3, size=46)
    tag(ctx, "Desierto de Atacama, Chile", 1450, 110, t, 0.8, size=42)
    sticker(ctx, "derrumbe", 960, 980, t, T * 0.45, style="orange", size=80, rot=-0.03)

def s02(ctx, t, T):
    mountain_section(ctx, t)
    p = ease(prog(t, 0.6, 2.4))
    for k in range(33):
        if k / 33 > p: break
        col, row = k % 11, k // 11
        ctx.new_path(); ctx.arc(REF_X - 150 + col * 30, REF_Y + 70 + row * 28, 10, math.pi, 0); rgb(ctx, YEL); ctx.fill()
    big_counter(ctx, 300, 520, str(int(33 * p)), "mineros atrapados", size=150)
    sticker(ctx, "nadie sabe si viven", 560, 960, t, T * 0.55, style="orange", size=60, rot=-0.02)

def s03(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY_D)
    spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.18)
    drill_bit(ctx, 1450, 640 - 60 * ease(prog(t, 0.3, 1.5)), 0.9, t)
    note_paper(ctx, 800, 560 + 6 * math.sin(t * 2), 0.95 * back(prog(t, 0.6, 1.2)), -0.06, t, scribble=True)
    sticker(ctx, "un papel", 640, 900, t, T * 0.4, size=70, rot=-0.04)
    sticker(ctx, "7 palabras", 1300, 940, t, T * 0.65, style="orange", size=74, rot=0.03)

def s04(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    p = ease(prog(t, 0.2, 2.2))
    for k in range(33):
        if k / 33 > p: break
        x = 260 + (k % 11) * 140; y = 640 + (k // 11) * 110
        ctx.new_path(); ctx.arc(x, y, 42, math.pi, 0); ctx.close_path(); rgb(ctx, YEL); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        ctx.new_path(); ctx.arc(x, y - 22, 9, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
    sticker(ctx, "LOS 33 DE ATACAMA", 960, 300, t, 0.3, size=110, rot=-0.02)
    tag(ctx, "historia real · Chile 2010", 960, 470, t, 0.9, size=46)

def s05(ctx, t, T):
    bg_room(ctx, t * 5)
    chile_map(ctx, 470, 560, 1.0, t)
    ctx.save(); ctx.translate(1050, 230); ctx.scale(0.42, 0.42)
    mountain_section(ctx, t, block=False, ruler=False)
    ctx.restore()
    string(ctx, 530, 360, 1050 + 0.42 * 560, 230 + 0.42 * 150, ease(prog(t, 0.8, 1.8)))
    tag(ctx, "cerca de Copiapó", 1450, 760, t, 1.2, size=44)
    sticker(ctx, "cobre y oro", 1350, 900, t, T * 0.45, style="orange", size=70, rot=-0.03)
    sticker(ctx, "rampa en espiral", 1650, 640, t, T * 0.7, size=50, rot=0.04)

def s06(ctx, t, T):
    tunnel_bg(ctx, t, camx=t * 20)
    for ch, x, name, d in ((JIMMY, 420, "Jimmy Sánchez · 19 años", 0.4), (GOMEZ, 960, "Mario Gómez · 63 años", 1.1), (MAMANI, 1500, "Carlos Mamani · Bolivia", 1.8)):
        sc = 0.85 * back(prog(t, d, d + 0.5))
        if sc > 0:
            helmet_light(ctx, x + 40, 520, 1.0, 0.3, a=0.15)
            ch.draw(ctx, x, 580, sc, t, "neutral", look=(0.3, 0))
        tag(ctx, name, x, 975 + (40 if x == 960 else 0), t, d + 0.3, size=32)
    sticker(ctx, "turno de la mañana", 960, 140, t, 0.2, style="orange", size=64, rot=-0.02)

def s07(ctx, t, T):
    tunnel_bg(ctx, t)
    fall = ease(prog(t, 0.6, 1.4))
    shake = 12 * math.sin(t * 45) * (1 - clamp((t - 1.4) / 1.5)) if t > 1.3 else 0
    ctx.save(); ctx.translate(shake, 0)
    ctx.new_path(); ctx.move_to(560, -500 + 1360 * fall); ctx.line_to(1420, -540 + 1360 * fall); ctx.line_to(1500, 380 + 500 * fall); ctx.line_to(480, 380 + 500 * fall); ctx.close_path()
    ctx.restore()
    if fall > 0:
        top = -500 + 1360 * fall
        ctx.new_path(); ctx.move_to(520, max(top, 120)); ctx.line_to(1440, max(top - 40, 100)); ctx.line_to(1480, 880); ctx.line_to(470, 880); ctx.close_path()
        rgb(ctx, (0.30, 0.28, 0.27)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    if t > 1.3: dust(ctx, t - 1.3, 960, 880, spread=900, a=0.35, seed=5)
    sticker(ctx, "rampa bloqueada", 960, 990, t, T * 0.5, style="orange", size=74, rot=-0.03)
    sticker(ctx, "una puerta de piedra", 960, 120, t, T * 0.7, size=58, rot=0.02)

def s08(ctx, t, T):
    rgb(ctx, (0.10, 0.08, 0.07)); ctx.paint()
    ctx.rectangle(760, 0, 400, H); rgb(ctx, (0.18, 0.15, 0.13)); ctx.fill()
    for xx in (760, 1160): ctx.rectangle(xx - 20, 0, 20 if xx == 760 else 20, H); rgb(ctx, ROCK); ctx.fill()
    ladder(ctx, 960, 0, 900, gap=(0.30, 0.62))
    URZUA.draw(ctx, 1380, 600, 0.75, t, "scared" if t > T * 0.5 else "neutral", look=(-0.6, -0.8), flip=True)
    MINERS[1].draw(ctx, 560, 610, 0.72, t, "sad", look=(0.6, -0.8))
    helmet_light(ctx, 600, 470, 1.0, -1.1, a=0.18, length=600)
    stamp(ctx, "SIN SALIDA", 960, 470, t, T * 0.45, size=80)
    sticker(ctx, "escaleras incompletas", 960, 990, t, T * 0.25, size=60, rot=-0.02)

def s09(ctx, t, T):
    refuge_room(ctx, t)
    bench(ctx, 700, 800, 760)
    cabinet(ctx, 1450, 660)
    rrect(ctx, 1300, 760, 300, 110, 10); rgb(ctx, WOOD); ctx.fill()
    draw_text(ctx, "comida de emergencia", 1450, 815, 26, PAPER, RUBIK)
    measure(ctx, 260, 960, 1660, 960, "≈ 50 m²", t, 0.6)
    miner_row(ctx, t, 420, 600, 4, s=0.5, gap=170, expr="sad")
    sticker(ctx, "para 2 días", 600, 160, t, T * 0.35, size=64, rot=-0.03)
    sticker(ctx, "para 33 hombres", 1300, 170, t, T * 0.6, style="orange", size=70, rot=0.03)

def s10(ctx, t, T):
    refuge_room(ctx, t)
    rrect(ctx, 1080, 300, 640, 420, 14); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 1100, 320, 600, 380, 8); rgb(ctx, CREAM); ctx.fill()
    p = ease(prog(t, 0.5, 2.5))
    ctx.new_path(); ctx.move_to(1150, 360)
    for k, (x, y) in enumerate(((1640, 400), (1180, 460), (1640, 520), (1200, 580), (1500, 650))):
        if k / 5 > p: break
        ctx.line_to(x, y)
    ctx.set_line_width(10); rgb(ctx, INK); ctx.stroke()
    URZUA.draw(ctx, 820, 560, 0.85, t, "determined", look=(1, 0), arm_r=-60 if int(t * 1.5) % 2 else -30)
    up = prog(t, T * 0.55, T * 0.65)
    miner_row(ctx, t, 200, 690, 3, s=0.5, gap=150, arms=lambda k: (-150 * up, None))
    tag(ctx, "Luis Urzúa · jefe de turno", 820, 1010, t, 0.3, size=42)
    sticker(ctx, "decidir votando", 1400, 860, t, T * 0.6, style="orange", size=70, rot=-0.03)

def s11(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY_D)
    tuna_can(ctx, 520, 560, 1.2 * back(prog(t, 0.2, 0.7)))
    spoon(ctx, 470, 690, 1.0, -0.2 + 0.1 * math.sin(t * 2))
    cup(ctx, 900, 680, 1.0 * back(prog(t, 0.7, 1.2)), fill=0.15)
    cracker(ctx, 1180, 640, 1.0 * back(prog(t, 1.2, 1.7)))
    clock_face(ctx, 1560, 520, 150, t, "cada 48 horas")
    tag(ctx, "según contaron", 960, 160, t, 0.3, size=44)
    sticker(ctx, "raciones mínimas", 760, 920, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s12(ctx, t, T):
    refuge_room(ctx, t)
    thermometer(ctx, 360, 540, 32 + 2 * math.sin(t), vmin=0, vmax=40, h=420, label="más de 30 °C")
    MINERS[2].draw(ctx, 860, 580, 0.8, t, "hurt", look=(0.4, 0))
    for k in range(5):
        y = 380 + ((t * 120 + k * 70) % 200)
        ctx.new_path(); ctx.arc(780 + k * 40, y, 8, 0, 6.283); rgb(ctx, SKY, 0.8); ctx.fill()
    outline_box(ctx, 1300, 420, 360, 380, (0.55, 0.57, 0.62), r=20)
    draw_text(ctx, "AGUA", 1480, 540, 44, OUT, ARCHIVO)
    draw_text(ctx, "industrial", 1480, 600, 34, OUT, RUBIK)
    ctx.rectangle(1460, 800, 40, 60); rgb(ctx, (0.40, 0.42, 0.46)); ctx.fill()
    for k in range(3):
        y = 870 + ((t * 200 + k * 40) % 120)
        ctx.new_path(); ctx.arc(1480, y, 9, 0, 6.283); rgb(ctx, (0.55, 0.50, 0.40)); ctx.fill()
    sticker(ctx, "calor y humedad", 960, 160, t, T * 0.3, style="orange", size=66, rot=-0.02)

def s13(ctx, t, T):
    day = (int(t / 2.2) % 2 == 0)
    tunnel_bg(ctx, t, dim=0.0 if day else 0.45)
    rrect(ctx, 1250, 560, 520, 300, 30); rgb(ctx, MUSTARD); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(1290, 700, 34, 0, 6.283); rgb(ctx, (1, 0.95, 0.7) if day else (0.4, 0.4, 0.35)); ctx.fill()
    if day: helmet_light(ctx, 1280, 700, 1.4, math.pi, a=0.25, length=700)
    miner_row(ctx, t, 220, 640, 4, s=0.55, gap=200, expr="eyes_closed" if not day else "neutral", seed=2)
    draw_text(ctx, "DÍA" if day else "NOCHE", 1510, 480, 60, PAPER, ARCHIVO)
    sticker(ctx, "una rutina", 520, 160, t, T * 0.3, style="orange", size=70, rot=-0.03)
    sticker(ctx, "rezar juntos", 1250, 160, t, T * 0.6, size=60, rot=0.03)

def s14(ctx, t, T):
    desert(ctx, t, night=True)
    for k, (x, c) in enumerate(((260, (0.85, 0.55, 0.25)), (620, TEAL), (1380, (0.80, 0.30, 0.30)), (1700, MUSTARD))):
        camp_tent(ctx, x, 880, 0.9 + 0.1 * (k % 2), c)
    for k, x in enumerate((430, 1530)): flag(ctx, x, 880, 1.0, t, k)
    campfire(ctx, 960, 930, t, 1.0)
    for k, (ch, x) in enumerate(zip(FAM, (760, 860, 1080, 1180))):
        ch.draw(ctx, x, 680, 0.55, t + k, "sad", look=(0.5 if x < 960 else -0.5, 0.2), flip=x > 960)
    sticker(ctx, "Campamento Esperanza", 960, 150, t, 0.4, style="orange", size=80, rot=-0.02)
    tag(ctx, "las familias no se fueron", 960, 300, t, T * 0.5, size=44)

def s15(ctx, t, T):
    mountain_section(ctx, t, block=True)
    for k, x in enumerate((700, 980, 1320)):
        rig(ctx, x, SURF + 10, 0.55, t=t)
        probe(ctx, x, ease(prog(t, 0.6 + k * 0.4, T * 0.8)), bend=(-120, 80, -160)[k])
    draw_text(ctx, "?", REF_X, REF_Y - 120 - 10 * abs(math.sin(t * 3)), 110, PAPER, LILITA)
    sticker(ctx, "sondas", 300, 520, t, T * 0.3, style="orange", size=80, rot=-0.04)
    tag(ctx, "finas como un brazo", 300, 650, t, T * 0.5, size=40)

def s16(ctx, t, T):
    mountain_section(ctx, t, block=True)
    for k, (x, b) in enumerate(((760, 380), (1500, -420), (1000, 330))):
        probe(ctx, x, ease(prog(t, 0.3 + k * 0.8, 2.0 + k * 0.8)), bend=b, col=MUSTARD)
    sound_rings(ctx, REF_X, REF_Y, t)
    sticker(ctx, "a ciegas", 360, 520, t, T * 0.3, style="orange", size=80, rot=-0.04)
    sticker(ctx, "pasan de largo", 360, 660, t, T * 0.6, size=58, rot=0.03)

def s17(ctx, t, T):
    refuge_room(ctx, t)
    OJEDA.draw(ctx, 520, 560, 0.85, t, "sad", look=(0.6, 0.6), arm_r=-20 + 10 * math.sin(t * 6))
    letter(ctx, 780, 840, 0.9, 0.1)
    d = 1 + int(16 * clamp(t / (T * 0.8)))
    calendar("ago", 5 + d - 1, 2010, RED).blit(ctx, 1350, 420, rot=0.04, scale=0.8)
    tag(ctx, f"día {d}", 1350, 620, t, 0.1, size=44)
    energy(ctx, 1140, 820, 1 - 0.8 * clamp(t / T))
    sticker(ctx, "cartas de despedida", 600, 160, t, T * 0.35, style="orange", size=62, rot=-0.03)

def s18(ctx, t, T):
    tunnel_bg(ctx, t)
    p = ease(prog(t, 0.4, 1.6))
    drill_bit(ctx, 960, -40 + 360 * p, 1.0, t * 3)
    if p > 0.95:
        for k in range(10):
            a = k * 0.63 + t; r = 60 + ((t * 120) % 80)
            ctx.new_path(); ctx.arc(960 + math.cos(a) * r, 320 + math.sin(a) * r * 0.5, 10, 0, 6.283); rgb(ctx, ROCK_L, 0.8); ctx.fill()
    hit = abs(math.sin(t * 8))
    MINERS[0].draw(ctx, 700, 600, 0.8, t, "surprised", look=(0.8, -0.6), arm_r=-110 - 30 * hit)
    MINERS[3].draw(ctx, 1240, 600, 0.8, t, "shout", look=(-0.8, -0.6), arm_l=-110 - 30 * hit, flip=True)
    if t > 1.7: sound_rings(ctx, 960, 300, t, YEL)
    tag(ctx, "22 de agosto de 2010", 460, 110, t, 0.3, size=44)
    day_tag = "día 17"
    tag(ctx, day_tag, 1500, 110, t, 0.7, size=44)
    sticker(ctx, "¡una sonda!", 960, 980, t, T * 0.45, style="orange", size=80, rot=-0.03)

def s19(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY_D)
    spotlight(ctx, 960, 0, width=1000, length=1000, alpha=0.2)
    note_paper(ctx, 960, 520 + 5 * math.sin(t * 2), 1.15 * back(prog(t, 0.2, 0.7)), -0.04, t, reveal=prog(t, T * 0.35, T * 0.8))
    tag(ctx, "letra de José Ojeda", 960, 900, t, T * 0.4, size=44)
    stamp(ctx, "¡VIVOS!", 1560, 260, t, T * 0.85, size=90)

def s20(ctx, t, T):
    desert(ctx, t)
    for k, x in enumerate((200, 1720)): flag(ctx, x, 900, 1.2, t, k)
    jump = abs(math.sin(t * 5)) * 30
    for k, (ch, x) in enumerate(zip(FAM, (380, 560, 1360, 1540))):
        ch.draw(ctx, x, 640 - jump * (k % 2), 0.6, t + k, "happy", arm_l=-150, arm_r=-140, flip=x > 960)
    PINERA.draw(ctx, 960, 560, 0.85, t, "happy", arm_r=-160)
    note_paper(ctx, 1080, 260, 0.32, -0.08, t)
    sticker(ctx, "¡están vivos!", 960, 990, t, T * 0.4, style="orange", size=84, rot=-0.03)
    tag(ctx, "Sebastián Piñera, presidente", 600, 120, t, 0.3, size=40)

def s21(ctx, t, T):
    bg_room(ctx, t * 4)
    ctx.new_path(); ctx.arc(560, 520, 18, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    measure(ctx, 520, 600, 600, 600, "unos cm", t, 0.5)
    human_silhouette(ctx, 1000, 880, 520)
    stamp(ctx, "NO CABE", 1000, 420, t, T * 0.35, size=80)
    calendar("dic", 25, 2010, RED).blit(ctx, 1520, 480, rot=0.05, scale=0.85 * back(prog(t, T * 0.55, T * 0.65)))
    sticker(ctx, "¿hasta Navidad?", 1520, 820, t, T * 0.7, style="orange", size=64, rot=-0.03)

def s22(ctx, t, T):
    mountain_section(ctx, t, block=True, ruler=False)
    probe(ctx, REF_X, 1.0, bend=0, col=PAPER, end_y=REF_Y - 40, width=8)
    y = SURF + ((t * 160) % (REF_Y - SURF - 80))
    paloma(ctx, REF_X, y, 0.5)
    ic = [("agua", ic_drop), ("cartas", None), ("medicinas", ic_heart)]
    for k, (lab, _) in enumerate(ic):
        card_box(ctx, 360, 380 + k * 190, 420, 150, lab, (PAPER, MUSTARD, TEAL)[k], t, 0.6 + k * 0.4, size=56)
    sticker(ctx, "palomas", 1500, 520, t, 0.4, style="orange", size=84, rot=-0.04)

def s23(ctx, t, T):
    bg_room(ctx, t * 4)
    DOCTOR.draw(ctx, 330, 560, 0.8, t, "neutral", look=(1, 0))
    NASA_M.draw(ctx, 620, 560, 0.8, t, "neutral", look=(1, 0), arm_r=-60)
    tag(ctx, "NASA + médicos chilenos", 480, 1000, t, 0.3, size=40)
    step_cards(ctx, [("Salud", ic_heart(TEAL)), ("Seguridad", ic_house(ORANGE)), ("Mensajes", ic_bulb(MUSTARD))] if False else ["Salud", "Seguridad", "Mensajes"], 1000, 560, t, 0.8, gap=320) if False else None
    for k, lab in enumerate(("Salud", "Seguridad", "Mensajes")):
        card_box(ctx, 1000 + k * 300, 540, 270, 170, lab, (TEAL, ORANGE, MUSTARD)[k], t, 0.8 + k * 0.35, size=46)
    sticker(ctx, "organizados", 1300, 820, t, T * 0.6, style="orange", size=72, rot=-0.03)

def s24(ctx, t, T):
    desert(ctx, t)
    for k, (x, col, lab, s) in enumerate(((420, (0.85, 0.30, 0.20), "PLAN A", 1.0), (960, (0.25, 0.45, 0.75), "PLAN B", 1.0), (1500, (0.30, 0.30, 0.34), "PLAN C", 1.4))):
        sc = s * back(prog(t, 0.4 + k * 0.6, 0.9 + k * 0.6))
        if sc > 0: rig(ctx, x, 880, sc, col, t)
        tag(ctx, lab, x, 960, t, 0.6 + k * 0.6, size=48)
    tag(ctx, "agrandar desde abajo", 420, 300, t, 1.0, size=34)
    tag(ctx, "perforadora de EE. UU.", 960, 300, t, 1.6, size=34)
    tag(ctx, "torre petrolera", 1500, 300, t, 2.2, size=34)
    sticker(ctx, "3 planes a la vez", 960, 140, t, 0.2, style="orange", size=72, rot=-0.02)

def s25(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    x0, x1, y = 260, 1660, 520
    rrect(ctx, x0, y - 40, x1 - x0, 80, 40); rgb(ctx, PAPER, 0.25); ctx.fill()
    p = clamp(t / T) * 0.85
    p = p - 0.06 * (1 if 0.4 < p < 0.5 else 0)
    rrect(ctx, x0, y - 40, (x1 - x0) * p, 80, 40); rgb(ctx, ORANGE); ctx.fill()
    draw_text(ctx, f"{int(620 * p)} m", x0 + (x1 - x0) * p, y - 90, 54, PAPER, ARCHIVO)
    if 0.35 < clamp(t / T) < 0.6: stamp(ctx, "BROCA ROTA", 960, 760, t, T * 0.35, size=70)
    sticker(ctx, "metro a metro", 960, 230, t, 0.3, style="orange", size=76, rot=-0.02)

def s26(ctx, t, T):
    tunnel_bg(ctx, t, camx=t * 240)
    EDISON.draw(ctx, 560, 560, 0.8, t, "determined", look=(1, 0), walk=t * 2.4)
    tag(ctx, "Edison Peña", 560, 990, t, 0.3, size=42)
    p = back(prog(t, T * 0.45, T * 0.6))
    if p > 0:
        ctx.save(); ctx.translate(1400, 520); ctx.scale(p, p)
        rrect(ctx, -330, -260, 660, 520, 20); rgb(ctx, CREAM); ctx.fill()
        crib(ctx, 0, 60, 1.2, t)
        draw_text(ctx, "Esperanza", 0, -170, 70, RED, LILITA)
        ctx.restore()
    tag(ctx, "14 de septiembre de 2010", 1400, 840, t, T * 0.6, size=40)
    sticker(ctx, "hija de Ariel Ticona", 1400, 960, t, T * 0.7, style="orange", size=54, rot=-0.02)

def s27(ctx, t, T):
    mountain_section(ctx, t, block=True)
    rig(ctx, 1260, SURF + 10, 0.6, (0.25, 0.45, 0.75), t)
    probe(ctx, 1260, ease(prog(t, 0.2, T * 0.45)), bend=-60, col=(0.25, 0.45, 0.75), end_y=REF_Y - 50, width=18)
    tag(ctx, "PLAN B", 1260, 90, t, 0.3, size=44)
    tag(ctx, "9 de octubre de 2010", 420, 110, t, 0.5, size=44)
    stamp(ctx, "¡LLEGÓ!", 1500, 760, t, T * 0.5, size=90)
    sticker(ctx, "un camino a la luz", 480, 980, t, T * 0.65, style="orange", size=62, rot=-0.02)

def s28(ctx, t, T):
    bg_room(ctx, t * 4)
    capsule(ctx, 760, 520 + 6 * math.sin(t * 2), 1.15 * back(prog(t, 0.2, 0.7)))
    measure(ctx, 680, 920, 840, 920, "≈ 54 cm", t, 0.9)
    human_silhouette(ctx, 1150, 880, 560)
    tag(ctx, "Armada de Chile + NASA", 1450, 300, t, 0.6, size=40)
    clock_face(ctx, 1500, 560, 110, t * 2, "≈ 15 min")
    sticker(ctx, "cápsula Fénix", 760, 120, t, 0.4, style="orange", size=74, rot=-0.03)

def s29(ctx, t, T):
    desert(ctx, t, night=True)
    ctx.new_path(); ctx.move_to(860, 160); ctx.line_to(760, 880); ctx.move_to(1060, 160); ctx.line_to(1160, 880); ctx.set_line_width(14); rgb(ctx, (0.85, 0.30, 0.20)); ctx.stroke()
    ctx.new_path(); ctx.arc(960, 170, 60, 0, 6.283); rgb(ctx, (0.55, 0.57, 0.62)); ctx.fill()
    ctx.save(); ctx.translate(960, 170); ctx.rotate(t * 3)
    for k in range(4): ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(50 * math.cos(k * 1.57), 50 * math.sin(k * 1.57)); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    rise = ease(prog(t, 0.3, T * 0.55))
    cy = lerp(1200, 620, rise)
    ctx.new_path(); ctx.move_to(960, 170); ctx.line_to(960, cy - 170); ctx.set_line_width(4); rgb(ctx, PAPER); ctx.stroke()
    capsule(ctx, 960, cy, 0.6)
    ctx.rectangle(0, 880, W, 200); rgb(ctx, (0.30, 0.26, 0.30)); ctx.fill()
    if t > T * 0.6:
        FLORENCIO.draw(ctx, 1380, 640, 0.65, t, "happy", arm_l=-150, arm_r=-150, flip=True)
    for k, x in enumerate((200, 1720)): flag(ctx, x, 900, 1.0, t, k)
    tag(ctx, "13 de octubre, pasada la medianoche", 520, 110, t, 0.3, size=40)
    sticker(ctx, "Florencio Ávalos: el primero", 1300, 990, t, T * 0.6, style="orange", size=54, rot=-0.02)

def s30(ctx, t, T):
    desert(ctx, t, night=True)
    jump = abs(math.sin(t * 6)) * 60
    MARIO.draw(ctx, 520, 560 - jump, 0.85, t, "shout", arm_l=-160, arm_r=-150)
    for k in range(3):
        ctx.new_path(); ctx.arc(700 + k * 60, 520 - jump + 20 * math.sin(t * 4 + k), 16, 0, 6.283); rgb(ctx, ROCK_L); ctx.fill()
    tag(ctx, "Mario Sepúlveda", 520, 1000, t, 0.3, size=42)
    for k, (x, y) in enumerate(((1150, 320), (1530, 320), (1150, 640), (1530, 640))):
        sc = 0.9 * back(prog(t, 0.6 + k * 0.3, 1.1 + k * 0.3))
        if sc > 0: tv(ctx, x, y, sc, t, mini_capsule_scene)
    sticker(ctx, "en vivo en todo el mundo", 1340, 900, t, T * 0.55, style="orange", size=58, rot=-0.02)

def s31(ctx, t, T):
    desert(ctx, t, night=True)
    capsule(ctx, 700, 560, 0.75)
    URZUA.draw(ctx, 1120, 600, 0.85, t, "happy", look=(-0.5, 0), arm_r=-150, flip=True)
    big_counter(ctx, 1560, 360, f"{min(33, 30 + int(4 * clamp(t / (T * 0.5))))}/33", "a salvo", size=140)
    tag(ctx, "Luis Urzúa · el último", 1120, 1000, t, 0.4, size=44)
    sticker(ctx, "casi 22 horas", 520, 150, t, T * 0.5, style="orange", size=66, rot=-0.03)

def s32(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    d = int(69 * ease(prog(t, 0.2, 2.2)))
    big_counter(ctx, 600, 460, str(d), "días bajo tierra", size=220)
    big_counter(ctx, 1320, 460, "33", "vivos", size=220, color=YEL)
    stamp(ctx, "33 DE 33", 960, 860, t, T * 0.55, size=96)

def s33(ctx, t, T):
    desert(ctx, t, night=True)
    rgb(ctx, (0.05, 0.05, 0.10), 0.35); ctx.paint()
    MINERS[4].draw(ctx, 620, 600, 0.8, t, "sad", look=(0.4, 0.5))
    p = back(prog(t, T * 0.55, T * 0.7))
    if p > 0:
        clapper().blit(ctx, 1380, 520, rot=-0.05, scale=1.1 * p)
        tag(ctx, "Los 33 · película, 2015", 1380, 760, t, T * 0.65, size=42)
    sticker(ctx, "secuelas", 620, 160, t, T * 0.25, style="orange", size=72, rot=-0.03)

def s34(ctx, t, T):
    refuge_room(ctx, t)
    cx, cy = 960, 760
    for k in range(6):
        a = math.pi + k * math.pi / 5
        x = cx + math.cos(a) * 560; ch = MINERS[k % 6]
        ch.draw(ctx, x, 560 + 30 * abs(math.sin(a)), 0.55, t + k, "neutral", look=(0.6 if x < cx else -0.6, 0.3), flip=x > cx)
    tuna_can(ctx, cx, cy, 0.8)
    sticker(ctx, "repartir entre todos", 960, 150, t, T * 0.3, style="orange", size=66, rot=-0.02)
    sticker(ctx, "decidir juntos", 960, 980, t, T * 0.6, size=62, rot=0.02)

def s35(ctx, t, T):
    mountain_section(ctx, t, block=True)
    probe(ctx, 1260, 1.0, bend=-60, col=(0.25, 0.45, 0.75), end_y=REF_Y - 50, width=18)
    p = ease(prog(t, T * 0.35, T * 0.9))
    for k in range(6):
        y = lerp(REF_Y - 60, SURF - 40, clamp(p * 1.5 - k * 0.1))
        ctx.new_path(); ctx.arc(1260 - 60 * ((y - SURF) / (REF_Y - SURF)) ** 2, y, 16, math.pi, 0); rgb(ctx, YEL); ctx.fill()
    tag(ctx, "5 de agosto de 2010", 420, 110, t, 0.3, size=44)
    sticker(ctx, "uno por uno, a la luz", 520, 980, t, T * 0.6, style="orange", size=62, rot=-0.02)

def s36(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    card_box(ctx, 560, 460, 560, 300, "¿Repartir\nentre todos?", MUSTARD, t, 0.3, size=64)
    card_box(ctx, 1360, 460, 560, 300, "¿Salvarte\npor tu cuenta?", PAPER, t, 1.0, size=64)
    sticker(ctx, "te leo en los comentarios", 960, 860, t, T * 0.5, style="orange", size=62, rot=0.02)

def s37(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    tag(ctx, "Los 33 de Atacama · 2010", 960, 640, t, 0.2, size=52)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártela", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 38)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
