# José Salvador Alvarenga: 438 días a la deriva (historia real, estilo papel recortado)
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from comun import *
from props import *
from explicar import callout, heat_waves, measure
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

DSKIN = (0.78, 0.58, 0.42)
SEA = (0.16, 0.42, 0.62); SEA_D = (0.08, 0.22, 0.38); SEA_N = (0.05, 0.10, 0.22)
SKYD = (0.98, 0.78, 0.50); SKYB = (0.60, 0.80, 0.95); SAND = (0.94, 0.86, 0.66)
HULL = (0.95, 0.95, 0.92); HULL_B = (0.25, 0.55, 0.75); ICEBOX = (0.45, 0.72, 0.88)
YEL = (0.99, 0.83, 0.30); LEAF = (0.22, 0.55, 0.30); TRUNK = (0.55, 0.38, 0.22)

SALVA = Char("salva", outfit=(0.85, 0.35, 0.25), hair=HAIR_DARK, style="short", skin=DSKIN, skirt=False, cap=(0.20, 0.30, 0.55))
SALVA_L = Char("salva_l", outfit=(0.70, 0.38, 0.30), hair=HAIR_DARK, style="long", skin=DSKIN, skirt=False, beard=HAIR_DARK)
EZE = Char("eze", outfit=(0.95, 0.80, 0.30), hair=HAIR_DARK, style="short", skin=DSKIN, skirt=False)
EMI = Char("emi", outfit=(0.30, 0.60, 0.55), hair=HAIR_DARK, style="long", skin=(0.62, 0.44, 0.30))
RUSSEL = Char("russel", outfit=(0.85, 0.20, 0.20), hair=HAIR_DARK, style="short", skin=(0.62, 0.44, 0.30), skirt=False)
PAPA = Char("papa", outfit=(0.85, 0.85, 0.80), hair=HAIR_GRAY, style="short", skin=DSKIN, skirt=False, hat=(0.80, 0.72, 0.50))
MAMA = Char("mama", outfit=(0.55, 0.40, 0.65), hair=HAIR_GRAY, style="bun", skin=DSKIN)
HIJA = Char("hija", outfit=(0.95, 0.60, 0.70), hair=HAIR_DARK, style="long", skin=DSKIN)
MADRE_E = Char("madre_e", outfit=(0.30, 0.35, 0.50), hair=HAIR_GRAY, style="bun", skin=DSKIN)
SCI = Char("sci", outfit=(0.95, 0.95, 0.95), hair=HAIR_BROWN, style="short", skirt=False, glasses=True)
OFI = Char("ofi", outfit=(0.20, 0.25, 0.40), hair=HAIR_DARK, style="short", skin=DSKIN, skirt=False)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

# ------------------------------------------------------------ fondos
def sky(ctx, top, bot, hz=640):
    g = cairo.LinearGradient(0, 0, 0, hz); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()

def sun(ctx, x, y, r=90, col=(1.0, 0.92, 0.55), a=1.0):
    g = cairo.RadialGradient(x, y, r * 0.5, x, y, r * 3); g.add_color_stop_rgba(0, *col, 0.5 * a); g.add_color_stop_rgba(1, *col, 0); ctx.set_source(g); ctx.arc(x, y, r * 3, 0, 6.283); ctx.fill()
    ctx.arc(x, y, r, 0, 6.283); rgb(ctx, col, a); ctx.fill()

def stars(ctx, t, n=80, seed=2, ymax=600):
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(1, 3), 0, 6.283); rgb(ctx, PAPER, 0.4 + 0.4 * math.sin(t * 2 + k)); ctx.fill()

def moon_disc(ctx, x, y, r=60, phase=1.0):
    ctx.arc(x, y, r * 2.4, 0, 6.283); rgb(ctx, PAPER, 0.08); ctx.fill()
    ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (0.97, 0.95, 0.85)); ctx.fill()
    if phase < 1:
        ctx.arc(x + r * 2 * phase, y, r, 0, 6.283); rgb(ctx, SEA_N); ctx.fill()

def ocean(ctx, t, hz=640, col=SEA, col2=SEA_D, rough=1.0, light=0.35):
    g = cairo.LinearGradient(0, hz, 0, H); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *col2); ctx.set_source(g)
    ctx.rectangle(0, hz, W, H - hz); ctx.fill()
    for row in range(6):
        yy = hz + 20 + row * row * 14 + row * 30; ph = t * (0.9 + row * 0.25)
        amp = (4 + row * 3) * rough
        ctx.move_to(0, yy)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + amp * math.sin(x / (60 + row * 25) + ph + row))
        ctx.set_line_width(2 + row); rgb(ctx, PAPER, light * (0.5 + row * 0.1)); ctx.stroke()

def day_sea(ctx, t, hz=640, sunpos=(1500, 200)):
    sky(ctx, SKYB, (0.90, 0.95, 0.98), hz); sun(ctx, *sunpos); ocean(ctx, t, hz)

def hot_sea(ctx, t, hz=620):
    sky(ctx, (0.98, 0.66, 0.30), (1.0, 0.88, 0.60), hz); sun(ctx, 960, 180, 120, (1.0, 0.95, 0.70)); ocean(ctx, t, hz, (0.20, 0.48, 0.62), (0.08, 0.25, 0.38))

def night_sea(ctx, t, hz=640, moon=True, phase=1.0):
    sky(ctx, SEA_N, (0.12, 0.18, 0.34), hz); stars(ctx, t)
    if moon: moon_disc(ctx, 1500, 180, 60, phase)
    ocean(ctx, t, hz, (0.08, 0.16, 0.30), (0.02, 0.05, 0.12), light=0.2)

def storm_sea(ctx, t, hz=560):
    sky(ctx, (0.20, 0.23, 0.28), (0.40, 0.44, 0.50), hz)
    ocean(ctx, t * 2.2, hz, (0.18, 0.30, 0.38), (0.06, 0.12, 0.18), rough=3.5, light=0.45)

def rain(ctx, t, n=160, a=0.4, slant=14):
    rnd = random.Random(5)
    for k in range(n):
        x = (rnd.uniform(0, W) + t * 200) % W; y = (rnd.uniform(0, H) + t * 900 * rnd.uniform(0.8, 1.2)) % H
        ctx.move_to(x, y); ctx.line_to(x - slant, y + 40); ctx.set_line_width(3); rgb(ctx, PAPER, a); ctx.stroke()

# ------------------------------------------------------------ objetos
def boat_draw(ctx, x, y, s, t, rough=1.0, motor=True, name=None, rot_extra=0.0):
    """lancha de fibra de vidrio vista de costado (el casco tapa las piernas de quien va dentro)"""
    ctx.save(); ctx.translate(x, y + 8 * rough * math.sin(t * 1.7)); ctx.rotate(0.03 * rough * math.sin(t * 1.3) + rot_extra); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-330, -50); ctx.line_to(320, -60); ctx.curve_to(300, 10, 250, 60, 160, 70); ctx.line_to(-300, 70); ctx.curve_to(-330, 30, -335, -10, -330, -50); ctx.close_path()
    ctx.save(); ctx.translate(10, 14); rgb(ctx, (0, 0, 0), 0.25); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, HULL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-325, 8, 630, 18); rgb(ctx, HULL_B); ctx.fill()
    if name: draw_text(ctx, name, 20, -16, 34, HULL_B, ARCHIVO)
    if motor:
        rrect(ctx, -400, -110, 80, 90, 14); rgb(ctx, (0.25, 0.27, 0.32)); ctx.fill()
        ctx.rectangle(-372, -20, 22, 110); ctx.fill()
    ctx.restore()

def icebox_draw(ctx, x, y, s, flipped=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170 + 8, -70 + 10, 340, 140, 16); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -170, -70, 340, 140, 16); rgb(ctx, ICEBOX); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-170, -70 if not flipped else 40, 340, 30); rgb(ctx, PAPER, 0.7); ctx.fill()
    ctx.restore()

def fish_draw(ctx, x, y, s, rot=0.0, col=(0.55, 0.62, 0.70)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-70, 0); ctx.curve_to(-40, -50, 50, -50, 70, 0); ctx.curve_to(50, 50, -40, 50, -70, 0); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(-66, 0); ctx.line_to(-110, -34); ctx.line_to(-110, 34); ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.stroke()
    ctx.arc(40, -8, 8, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.restore()

def turtle_draw(ctx, x, y, s, t, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ctx.save(); ctx.translate(sx * 70, sy * 50); ctx.rotate(sx * sy * (0.4 + 0.2 * math.sin(t * 3 + sx))); ctx.scale(1.6, 0.6); ctx.arc(0, 0, 30, 0, 6.283); ctx.restore()
        rgb(ctx, (0.50, 0.62, 0.40)); ctx.fill()
    ctx.arc(120, 0, 34, 0, 6.283); rgb(ctx, (0.50, 0.62, 0.40)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.scale(1.25, 0.95); ctx.arc(0, 0, 90, 0, 6.283); ctx.restore(); rgb(ctx, (0.40, 0.48, 0.25)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    for k in range(5):
        a = k * 1.256; ctx.move_to(0, 0); ctx.line_to(100 * math.cos(a), 75 * math.sin(a))
    ctx.set_line_width(3); rgb(ctx, (0.25, 0.30, 0.15)); ctx.stroke()
    ctx.restore()

def bird_draw(ctx, x, y, s, t, flap=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 0.5 * math.sin(t * 9) if flap else -0.2
    for sx in (-1, 1):
        ctx.move_to(0, 0); ctx.curve_to(sx * 40, -40 - 40 * w, sx * 80, -30 - 50 * w, sx * 120, -10 - 60 * w); ctx.curve_to(sx * 80, -5, sx * 40, 5, 0, 10)
        ctx.close_path(); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.scale(1.4, 0.8); ctx.arc(0, 0, 22, 0, 6.283); ctx.restore(); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(28, -4); ctx.line_to(52, 2); ctx.line_to(28, 6); ctx.close_path(); rgb(ctx, ORANGE); ctx.fill()
    ctx.restore()

def cargo_ship(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-420, -40); ctx.line_to(400, -40); ctx.line_to(360, 50); ctx.line_to(-400, 50); ctx.close_path(); rgb(ctx, (0.25, 0.28, 0.34)); ctx.fill()
    ctx.rectangle(-400, 30, 760, 20); rgb(ctx, RED); ctx.fill()
    cols = [RED, ORANGE, TEAL, MUSTARD, (0.30, 0.40, 0.65)]
    for r in range(3):
        for c in range(9):
            ctx.rectangle(-330 + c * 70, -90 - r * 50, 64, 46); rgb(ctx, cols[(r * 3 + c) % 5]); ctx.fill()
    ctx.rectangle(300, -200, 70, 160); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def palm(ctx, x, base, h, t, s=1.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    ctx.move_to(-10, 0); ctx.curve_to(-20, -h * 0.5, 20, -h * 0.8, 10, -h); ctx.set_line_width(22); rgb(ctx, TRUNK); ctx.stroke()
    for k in range(6):
        a = -math.pi / 2 + (k - 2.5) * 0.55 + 0.05 * math.sin(t * 1.5 + k)
        ctx.save(); ctx.translate(10, -h); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.curve_to(60, -30, 120, -10, 170, 40); ctx.curve_to(110, 10, 60, 10, 0, 0); rgb(ctx, LEAF); ctx.fill()
        ctx.restore()
    for k in range(3): ctx.arc(k * 18 - 8, -h + 18, 12, 0, 6.283); rgb(ctx, (0.45, 0.30, 0.15)); ctx.fill()
    ctx.restore()

def island(ctx, x, y, w, t, palms=4, s=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(1, 0.18); ctx.arc(0, 0, w / 2, math.pi, 2 * math.pi); ctx.restore(); rgb(ctx, SAND); ctx.fill()
    for k in range(palms):
        palm(ctx, -w * 0.3 + k * w * 0.6 / max(1, palms - 1), 0, 220 * s, t, s * 0.9)
    ctx.restore()

def pacific_map(ctx, t, p=1.0, pins=True, cx=960, cy=560, s=1.0):
    """mapa esquemático del Pacífico norte: México a la derecha, islas Marshall a la izquierda"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    rrect(ctx, -820, -440, 1640, 880, 18); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -795, -415, 1590, 830, 10); rgb(ctx, (0.60, 0.78, 0.90)); ctx.fill()
    ctx.save(); rrect(ctx, -795, -415, 1590, 830, 10); ctx.clip()
    mex = [(800, -420), (560, -380), (520, -250), (600, -80), (660, 20), (760, 110), (800, 140)]
    ctx.move_to(*mex[0])
    for q in mex[1:]: ctx.line_to(*q)
    ctx.close_path(); rgb(ctx, (0.88, 0.82, 0.64)); ctx.fill()
    draw_text(ctx, "MÉXICO", 700, -260, 34, (0.50, 0.44, 0.30), ARCHIVO)
    for k, (ix, iy) in enumerate(((-560, 120), (-610, 160), (-520, 170), (-580, 210), (-540, 60))):
        ctx.arc(ix, iy, 9, 0, 6.283); rgb(ctx, (0.88, 0.82, 0.64)); ctx.fill()
    ctx.arc(-560, -310, 14, 0, 6.283); rgb(ctx, (0.88, 0.82, 0.64)); ctx.fill()
    draw_text(ctx, "Hawái", -380, -310, 26, (0.30, 0.42, 0.55), RUBIK)
    for k in range(4):
        ctx.arc(-200 + k * 40, -330 + k * 12, 7, 0, 6.283); rgb(ctx, (0.88, 0.82, 0.64)); ctx.fill()
    draw_text(ctx, "islas Marshall", -560, 260, 28, INK, RUBIK)
    draw_text(ctx, "océano Pacífico", 0, -360, 34, (0.30, 0.42, 0.55), RUBIK)
    ctx.restore()
    route = [(640, 30), (420, 80), (150, 150), (-120, 160), (-330, 150), (-560, 130)]
    if p > 0:
        ctx.new_path(); n = 80
        for i in range(n + 1):
            f = p * i / n; k = f * (len(route) - 1); j = min(int(k), len(route) - 2); fr = k - j
            xx = lerp(route[j][0], route[j + 1][0], fr); yy = lerp(route[j][1], route[j + 1][1], fr) + 18 * math.sin(f * 14)
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.set_line_width(7); ctx.set_dash([18, 10]); rgb(ctx, RED); ctx.stroke(); ctx.set_dash([])
    if pins:
        pin(ctx, 640, 30)
        if p >= 0.99: pin(ctx, -560, 130)
    ctx.restore()
    k = p * (len(route) - 1); j = min(int(k), len(route) - 2); fr = k - j
    bx = cx + s * lerp(route[j][0], route[j + 1][0], fr); by = cy + s * (lerp(route[j][1], route[j + 1][1], fr) + 18 * math.sin(p * 14))
    return (cx + s * 640, cy + s * 30), (cx - s * 560, cy + s * 130), (bx, by)

def counter_box(ctx, x, y, value, label, t, t0, w=420, col=PAPER, size=90):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -80 + 10, w, 170, 18); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -w / 2, -80, w, 170, 18); rgb(ctx, col); ctx.fill()
    draw_text(ctx, value, 0, -16, size, INK, ARCHIVO)
    draw_text(ctx, label, 0, 52, 30, INK, RUBIK)
    ctx.restore()

def bubble(ctx, x, y, text, t, t0, w=760, size=40):
    s = pop(t, t0)
    if t < t0: return
    lines = text.split("\n")
    h = 60 + len(lines) * size * 1.25
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2, -h / 2, w, h, 30); rgb(ctx, PAPER); ctx.fill()
    ctx.move_to(-w / 4, h / 2 - 2); ctx.line_to(-w / 4 - 40, h / 2 + 60); ctx.line_to(-w / 4 + 40, h / 2 - 2); ctx.close_path(); ctx.fill()
    for i, ln in enumerate(lines): draw_text(ctx, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.25 + 4, size, INK, LILITA)
    ctx.restore()

def daycount(ctx, d, t, t0=0.0, x=1720, y=110):
    """contador de días a la deriva (esquina superior derecha)"""
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150 + 6, -62 + 8, 300, 124, 14); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -150, -62, 300, 124, 14); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, f"día {int(d)}", 0, -8, 56, INK, ARCHIVO)
    draw_text(ctx, "a la deriva", 0, 38, 24, INK, RUBIK)
    ctx.restore()

def in_boat(ctx, t, x, y, s, people, rough=1.0, name=None, motor=True):
    """personajes dentro de la lancha: (char, dx, expr, look, arm_l, arm_r)"""
    by = y + 8 * rough * math.sin(t * 1.7)
    ctx.save(); ctx.rectangle(0, 0, W, by - 15 * s); ctx.clip()
    for ch, dx, expr, look, al, ar in people:
        ch.draw(ctx, x + dx * s, by - 95 * s, 0.62 * s, t, expr, look=look, arm_l=al, arm_r=ar)
    ctx.restore()
    boat_draw(ctx, x, y, s, t, rough, motor=motor, name=name)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    sky(ctx, (0.55, 0.78, 0.95), (0.96, 0.93, 0.80), 560); sun(ctx, 300, 160, 80)
    ocean(ctx, t, 560)
    ctx.rectangle(0, 760, W, H - 760); rgb(ctx, SAND); ctx.fill()
    ctx.move_to(0, 760)
    for x in range(0, W + 40, 40): ctx.line_to(x, 760 + 10 * math.sin(x / 70 + t * 2))
    ctx.line_to(W, 740); ctx.line_to(0, 740); ctx.close_path(); rgb(ctx, PAPER, 0.7); ctx.fill()
    for k, px in enumerate((1250, 1450, 1650, 1820)): palm(ctx, px, 780, 300 + k * 20, t, 1.0)
    p = ease(prog(t, 0.2, T * 0.9))
    x = lerp(500, 820, p)
    SALVA_L.draw(ctx, x, 900, 0.75, t, "swollen", look=(1, 0.2), arm_l=70 + 15 * math.sin(t * 3), arm_r=-70 - 15 * math.sin(t * 3 + 1), tilt=0.5)
    tag(ctx, "30 de enero de 2014", 400, 110, t, 0.4, size=46)
    tag(ctx, "atolón de Ebon · islas Marshall", 470, 200, t, 0.8, size=38)
    sticker(ctx, "no puede caminar", 1450, 200, t, T * 0.55, style="orange", size=70, rot=0.03)

def s02(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    a, b, bp = pacific_map(ctx, t, p=ease(prog(t, 0.4, T * 0.8)))
    boat_draw(ctx, bp[0], bp[1] - 20, 0.09, t)
    tag(ctx, "Chiapas, México", a[0], a[1] + 70, t, 0.4, size=32)
    counter_box(ctx, 960, 900, "14 meses", "para una pesca de 30 horas", t, T * 0.35, w=600)
    sticker(ctx, "~10.000 km", 560, 330, t, T * 0.6, style="orange", size=72, rot=-0.04)

def s03(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=900, alpha=0.18)
    for i, (x, e) in enumerate(((420, "surprised"), (760, "neutral"), (1160, "surprised"), (1500, "neutral"))):
        ch = [OFI, PAPA, SCI, MAMA][i]
        ch.draw(ctx, x, 870, 0.7, t, e, look=(0.5 if x < 960 else -0.5, -0.2))
    for i, x in enumerate((420, 1160)):
        if t > 0.6 + i * 0.5: draw_text(ctx, "?", x, 450 + 10 * math.sin(t * 3 + i), 160, PAPER, LILITA)
    stamp(ctx, "¿IMPOSIBLE?", 960, 230, t, T * 0.3, size=90, rot=-0.06)
    sticker(ctx, "quédate hasta el final", 960, 1010, t, T * 0.6, style="orange", size=56)

def s04(ctx, t, T):
    bg_plain(ctx, t * 8, 0, NAVY); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    rrect(ctx, 610, 170, 700, 700, 20); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 640, 200, 640, 640, 10); rgb(ctx, SKYB); ctx.fill()
    ctx.save(); rrect(ctx, 640, 200, 640, 640, 10); ctx.clip()
    ocean(ctx, t, 640)
    SALVA.draw(ctx, 960, 760, 2.2, t, "neutral", look=(0.3, 0))
    ctx.restore()
    tag(ctx, "José Salvador Alvarenga", 960, 920, t, 0.4, size=56)
    sticker(ctx, "historia real", 1560, 260, t, 0.9, style="orange", size=70, rot=0.05)
    counter_box(ctx, 340, 540, "438", "días a la deriva", t, 1.4, w=380, size=110)

def s05(ctx, t, T):
    sky(ctx, SKYD, (1.0, 0.92, 0.72), 600); sun(ctx, 1500, 380, 100, (1.0, 0.75, 0.45))
    ocean(ctx, t, 600, (0.25, 0.52, 0.65), (0.12, 0.30, 0.42))
    ctx.rectangle(0, 820, W, 260); rgb(ctx, SAND); ctx.fill()
    for i, x in enumerate((200, 380)): hut_paper().blit(ctx, x, 760, scale=0.9)
    boat_draw(ctx, 1200, 760, 0.55, t, motor=False)
    p = ease(prog(t, 0.3, T * 0.7))
    Char("nino", outfit=(0.95, 0.85, 0.40), hair=HAIR_DARK, style="short", skin=DSKIN, skirt=False).draw(ctx, lerp(700, 1050, p), 900, 0.45, t, "happy", look=(1, 0), walk=t * 2 if p < 1 else 0)
    tag(ctx, "Garita Palmera, El Salvador", 560, 110, t, 0.4, size=44)
    sticker(ctx, "desde los 10 años", 1450, 200, t, T * 0.45, style="orange", size=64, rot=0.03)

def s06(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    ctx.save(); ctx.translate(960, 520); s = pop(t, 0.2)
    ctx.scale(s, s)
    rrect(ctx, -560, -330, 1120, 660, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -535, -305, 1070, 610, 8); rgb(ctx, (0.60, 0.78, 0.90)); ctx.fill()
    ctx.move_to(-535, -305); ctx.line_to(200, -305); ctx.line_to(160, -120); ctx.line_to(320, 60); ctx.line_to(535, 160); ctx.line_to(535, -305); ctx.close_path(); rgb(ctx, (0.88, 0.82, 0.64)); ctx.fill()
    draw_text(ctx, "MÉXICO", -120, -200, 40, (0.50, 0.44, 0.30), ARCHIVO)
    draw_text(ctx, "GUATEMALA", 420, -40, 26, (0.50, 0.44, 0.30), ARCHIVO)
    ctx.move_to(450, 120); ctx.line_to(535, 140); ctx.set_line_width(3); rgb(ctx, INK, 0.4); ctx.stroke()
    draw_text(ctx, "El Salvador", 420, 220, 26, INK, RUBIK)
    pin(ctx, 230, -40); string(ctx, 500, 200, 230, -40, ease(prog(t, 0.8, 1.8)))
    ctx.restore()
    tag(ctx, "Costa Azul · Pijijiapan, Chiapas", 1180, 520 - 40 - 60, t, 1.6, size=36)
    SALVA.draw(ctx, 1650, 1000, 0.6, t, "determined", look=(-1, 0))
    sticker(ctx, "tiburonero", 400, 960, t, T * 0.5, style="orange", size=74, rot=-0.04)

def s07(ctx, t, T):
    sky(ctx, (0.98, 0.70, 0.45), (1.0, 0.90, 0.70), 620); sun(ctx, 300, 520, 90, (1.0, 0.70, 0.40))
    ocean(ctx, t, 620)
    ctx.rectangle(0, 860, W, 220); rgb(ctx, SAND); ctx.fill()
    boat_draw(ctx, 1350, 800, 0.8, t, rough=0.4)
    SALVA.draw(ctx, 600, 960, 0.75, t, "neutral", look=(1, 0) if t > T * 0.5 else (-1, 0))
    if t > T * 0.5:
        p = ease(prog(t, T * 0.5, T * 0.8))
        EZE.draw(ctx, lerp(-100, 380, p), 960, 0.72, t, "neutral", look=(1, 0), walk=t * 2 if p < 1 else 0)
        tag(ctx, "Ezequiel Córdoba, 22 años", 380, 520, t, T * 0.8, size=38)
    tag(ctx, "17 de noviembre de 2012", 520, 110, t, 0.4, size=46)
    clock = int(9 + 2 * ease(prog(t, 0.6, T * 0.45)))
    counter_box(ctx, 1500, 260, f"{clock}:00", "esperando al compañero", t, 0.6, w=420)

def s08(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1100, alpha=0.18)
    boat_draw(ctx, 960, 620, 1.5, t, rough=0.2)
    icebox_draw(ctx, 1080, 520, 0.9)
    callout(ctx, 1080, 520, 1350, 300, "hielera", t, 1.0, size=40)
    callout(ctx, 960 - 1.5 * 360, 560, 360, 300, "un solo motor", t, 1.6, size=40)
    measure(ctx, 960 - 1.5 * 330, 780, 960 + 1.5 * 320, 780, "unos 7 metros", t, 0.5)
    items = ["radio", "GPS", "teléfono", "comida"]
    for i, it in enumerate(items):
        tag(ctx, it, 400 + i * 380, 960, t, T * 0.4 + i * 0.25, size=40)
    sticker(ctx, "se acerca un norte", 960, 120, t, T * 0.75, style="orange", size=64)

def s09(ctx, t, T):
    storm_sea(ctx, t); rain(ctx, t, 120, 0.35)
    dx, dy = 6 * math.sin(t * 13), 4 * math.cos(t * 11)
    in_boat(ctx, t, 960 + dx, 700 + dy, 1.1, [(SALVA, -80, "shout", (1, -0.3), 150, -40), (EZE, 140, "scared", (-1, 0.2), 40, -40)], rough=3.0)
    p = prog(t, T * 0.5, T * 0.95)
    for k in range(6):
        f = clamp(p * 1.5 - k * 0.1)
        if f <= 0: continue
        fish_draw(ctx, lerp(860, 520 - k * 30, f), lerp(560, 900, f) - 160 * math.sin(f * math.pi), 0.6, rot=f * 4 + k)
    counter_box(ctx, 1550, 220, "600 kg", "de pescado, al mar", t, T * 0.55, w=420)
    tag(ctx, "según su relato", 1550, 340, t, T * 0.6, size=30)

def s10(ctx, t, T):
    storm_sea(ctx, t)
    in_boat(ctx, t, 960, 720, 1.2, [(SALVA, -250, "determined", (-1, 0), 160 + 25 * math.sin(t * 8), 120)], rough=2.0)
    if t < T * 0.45:
        for k in range(3):
            ctx.arc(960 - 1.2 * 380 + 30 * k, 520 - k * 40 - (t * 60) % 80, 20 + k * 8, 0, 6.283); rgb(ctx, (0.3, 0.3, 0.3), 0.4); ctx.fill()
    if t > T * 0.5:
        ctx.save(); ctx.translate(1450, 380)
        rrect(ctx, -110, -160, 220, 320, 20); rgb(ctx, (0.18, 0.20, 0.24)); ctx.fill()
        rrect(ctx, -80, -120, 160, 70, 8); rgb(ctx, (0.40, 0.70, 0.45) if t < T * 0.8 else (0.15, 0.15, 0.15)); ctx.fill()
        draw_text(ctx, "📻" if False else "RADIO", 0, 60, 40, PAPER, ARCHIVO)
        ctx.restore()
        if t < T * 0.8: sound_bars(ctx, 1450, 250, t)
        else: stamp(ctx, "SIN BATERÍA", 1450, 600, t, T * 0.8, size=60, rot=-0.08)
    sticker(ctx, "el motor se apagó", 500, 140, t, 0.5, style="orange", size=66)

def s11(ctx, t, T):
    storm_sea(ctx, t); rain(ctx, t, 100, 0.3)
    in_boat(ctx, t, 960, 720, 1.1, [(SALVA, -60, "shout", (1, 0.3), 60, -150), (EZE, 120, "scared", (-1, -0.2), 160, 140)], rough=3.0)
    for i, it in enumerate(("cobijas", "comida", "herramientas")):
        f = prog(t, 0.4 + i * 0.5, 2.4 + i * 0.5)
        if f > 0: tag(ctx, it, lerp(1100, 1800, f), lerp(500, 900, f), t, 0.4 + i * 0.5, size=36, rot=f * 0.6)
    sticker(ctx, "lo agarró del pelo", 600, 150, t, T * 0.55, style="orange", size=64)

def s12(ctx, t, T):
    sky(ctx, (0.45, 0.50, 0.58), (0.70, 0.74, 0.78), 600); ocean(ctx, t, 600, (0.25, 0.40, 0.50), (0.12, 0.22, 0.30))
    for k in range(3):
        x = (300 + k * 600 + t * 120) % 2200 - 140
        boat_draw(ctx, x, 700 + k * 60, 0.35, t + k, motor=True)
    plane_paper().blit(ctx, (t * 220) % 2400 - 240, 200, scale=0.5)
    tag(ctx, "Costa Azul organiza la búsqueda", 960, 120, t, 0.4, size=42)
    stamp(ctx, "SIN RASTRO", 960, 460, t, T * 0.6, size=96, rot=-0.08)

def s13(ctx, t, T):
    day_sea(ctx, t, 640, (1500, 180))
    in_boat(ctx, t, 960, 760, 1.1, [(SALVA, -60, "happy", (1, -0.2), 160, -40), (EZE, 140, "neutral", (-1, 0), 30, -30)], rough=0.4, name="TITANIC" if t > T * 0.5 else None, motor=True)
    counter_box(ctx, 360, 220, "5 días", "de tormenta", t, 0.4, w=360)
    sticker(ctx, "«lo peor ya pasó»", 1400, 220, t, T * 0.25, style="paper", size=60)

def s14(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    a, b, bp = pacific_map(ctx, t, p=0.12 * ease(prog(t, 0.2, 1.6)), cx=960, cy=520, s=0.95)
    boat_draw(ctx, bp[0], bp[1] - 20, 0.1, t)
    for k in range(5):
        y = 380 + k * 60; x0 = 1300 - ((t * 120 + k * 90) % 500)
        ctx.move_to(x0, y); ctx.line_to(x0 - 120, y); ctx.set_line_width(6); rgb(ctx, PAPER, 0.6); ctx.stroke()
        ctx.move_to(x0 - 120, y); ctx.line_to(x0 - 100, y - 12); ctx.move_to(x0 - 120, y); ctx.line_to(x0 - 100, y + 12); ctx.stroke()
    counter_box(ctx, 1560, 930, "~450 km", "de la costa", t, 0.6, w=480, size=80)
    for i, it in enumerate(("sin velas", "sin remos", "sin ancla")):
        stamp(ctx, it, 330 + i * 0, 830 + i * 0, t, 9e9)
        tag(ctx, it, 300 + i * 330, 990, t, T * 0.45 + i * 0.3, size=40)

def s15(ctx, t, T):
    hot_sea(ctx, t)
    p = ease(prog(t, 0.5, 2.0))
    boat_draw(ctx, 960, 780, 1.2, t, rough=0.3)
    SALVA.draw(ctx, 860, 700, 0.55, t, "hurt", look=(0, 1), tilt=-0.4 * (1 - p))
    icebox_draw(ctx, 960, lerp(560, 640, p), 1.2, flipped=True)
    heat_waves(ctx, 700, 520, t, n=4, h=160)
    heat_waves(ctx, 1260, 520, t + 1, n=4, h=160)
    sticker(ctx, "ni una sombra", 960, 120, t, 0.5, style="orange", size=70)
    tag(ctx, "bajo la hielera, apenas cabían", 960, 980, t, T * 0.5, size=40)

def s16(ctx, t, T):
    # vista bajo el agua: manos y peces
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.30, 0.60, 0.78); g.add_color_stop_rgb(1, 0.05, 0.18, 0.32); ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 0, W, 180); rgb(ctx, (0.60, 0.80, 0.92)); ctx.fill()
    ctx.move_to(-20, 180); ctx.line_to(1100, 180); ctx.line_to(1020, 120); ctx.line_to(-20, 120); ctx.close_path(); rgb(ctx, HULL); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for sx in (760, 900):
        rrect(ctx, sx - 22, 120, 44, 330, 22); rgb(ctx, DSKIN); ctx.fill()
        ctx.arc(sx, 450 + 12 * math.sin(t * 2 + sx), 36, 0, 6.283); ctx.fill()
    for k in range(5):
        x = 1700 - ((t * 140 + k * 340) % 1900)
        fish_draw(ctx, x, 520 + 90 * math.sin(k * 1.7) + 20 * math.sin(t * 2 + k), 0.7, rot=math.pi)
    for k in range(18):
        x = (k * 113 + t * 30) % W; y = (H - (t * 80 + k * 70) % H)
        ctx.arc(x, y, 5, 0, 6.283); rgb(ctx, PAPER, 0.4); ctx.fill()
    sticker(ctx, "pescar con las manos", 1400, 300, t, 0.6, style="orange", size=66)
    tag(ctx, "«cuando se me iba uno, lloraba»", 1300, 920, t, T * 0.6, size=40)

def s17(ctx, t, T):
    rain_on = t > T * 0.45
    if rain_on:
        sky(ctx, (0.40, 0.46, 0.55), (0.65, 0.70, 0.76), 640); ocean(ctx, t, 640, (0.22, 0.40, 0.52), (0.10, 0.22, 0.32))
    else:
        hot_sea(ctx, t, 640)
    expr = "happy" if rain_on else "hurt"
    in_boat(ctx, t, 960, 760, 1.1, [(SALVA, -80, expr, (0, -1), 150, -150), (EZE, 150, expr, (0, -1), 140, -140)], rough=0.6)
    if rain_on: rain(ctx, t, 200, 0.5)
    else:
        for k in range(3): fish_draw(ctx, 1500 + k * 90, 300 + k * 30, 0.45, rot=0.3 * k)
    daycount(ctx, 14 if rain_on else 10, t, 0.2)
    sticker(ctx, "¡lluvia!" if rain_on else "peces crudos", 450, 150, t, 0.4 if not rain_on else T * 0.46, style="orange", size=80)
    if rain_on: tag(ctx, "unos 10 minutos", 450, 290, t, T * 0.55, size=40)

def s18(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    icebox_draw(ctx, 600, 640, 1.4)
    lvl = ease(prog(t, 0.3, T * 0.5))
    ctx.rectangle(600 - 220, 640 + 70 - 100 * lvl, 440, 100 * lvl); rgb(ctx, (0.55, 0.80, 0.95), 0.7); ctx.fill()
    for k in range(4):
        x = 1100 + k * 160; rrect(ctx, x - 40, 520, 80, 220, 20); rgb(ctx, PAPER, 0.6); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        f = ease(prog(t, 0.6 + k * 0.4, 1.4 + k * 0.4)); ctx.rectangle(x - 34, 734 - 200 * f, 68, 200 * f); rgb(ctx, (0.45, 0.75, 0.95)); ctx.fill()
    sticker(ctx, "como un tesoro", 960, 180, t, 0.8, style="orange", size=70)
    if t > T * 0.55: tag(ctx, "cuando no llovía: sangre de tortuga, de pájaro… y su orina", 960, 930, t, T * 0.55, size=34)

def s19(ctx, t, T):
    day_sea(ctx, t, 600)
    p = ease(prog(t, 0.2, T * 0.4))
    turtle_draw(ctx, lerp(1800, 1180, p), 830 if t < T * 0.5 else lerp(830, 640, ease(prog(t, T * 0.5, T * 0.6))), 0.8, t)
    in_boat(ctx, t, 820, 760, 1.0, [(SALVA, 60, "surprised" if t < T * 0.5 else "determined", (1, 0.4), 40, -130), (EZE, -150, "neutral", (1, 0), 20, -20)], rough=0.4)
    daycount(ctx, 10, t, 0.2)
    sticker(ctx, "una tortuga", 500, 150, t, T * 0.3, style="orange", size=76)
    tag(ctx, "un tubo del motor como popote", 1250, 260, t, T * 0.6, size=38)

def s20(ctx, t, T):
    night_sea(ctx, t, 640, phase=0.6)
    in_boat(ctx, t, 960, 780, 1.1, [(SALVA, -40, "determined", (1, -0.6), 30, -150 if (t % 3) < 1.5 else -60)], rough=0.4)
    for k in range(3):
        bx = 1300 + 200 * math.sin(t * 0.5 + k * 2); by = 260 + 60 * k + 30 * math.sin(t + k)
        bird_draw(ctx, bx, by, 0.6, t + k)
    bird_draw(ctx, 1180, 660, 0.55, t, flap=False)
    sticker(ctx, "aves marinas", 460, 150, t, 0.5, style="orange", size=72)
    if t > T * 0.5: tag(ctx, "aportan vitamina C: evitan el escorbuto", 700, 960, t, T * 0.5, size=36)

def s21(ctx, t, T):
    night_sea(ctx, t, 700, moon=False)
    rnd = random.Random(9)
    n = int(60 * ease(prog(t, 0.4, T * 0.8)))
    for k in range(n):
        x, y = rnd.uniform(80, 1840), rnd.uniform(60, 560)
        ctx.arc(x, y, 5, 0, 6.283); rgb(ctx, YEL); ctx.fill()
    in_boat(ctx, t, 960, 840, 1.0, [(SALVA, -80, "happy", (0, -1), 30, -140), (EZE, 140, "happy", (0, -1), 140, -30)], rough=0.3)
    counter_box(ctx, 380, 660, f"{int(400 * ease(prog(t, 0.4, T * 0.8)))}", "estrellas de Salvador", t, 0.4, w=380, size=80)
    counter_box(ctx, 1540, 660, f"{int(1000 * ease(prog(t, 0.4, T * 0.8)))}", "estrellas de Ezequiel", t, 0.7, w=380, size=80)

def s22(ctx, t, T):
    hot_sea(ctx, t)
    in_boat(ctx, t, 960, 780, 1.1, [(SALVA, -100, "sad", (1, 0.2), 30, -30), (EZE, 140, "hurt", (-1, 0.5), 20, -20)], rough=0.3)
    bubble(ctx, 1350, 260, "«yo creo que ya\nme voy a morir»", t, T * 0.3, w=620, size=44)
    if t > T * 0.65: sticker(ctx, "una promesa", 500, 200, t, T * 0.65, style="orange", size=72)

def s23(ctx, t, T):
    sky(ctx, (0.30, 0.32, 0.42), (0.60, 0.55, 0.55), 640); ocean(ctx, t * 0.5, 640, (0.18, 0.30, 0.42), (0.06, 0.12, 0.20), rough=0.3, light=0.2)
    boat_draw(ctx, 960, 780, 1.0, t, rough=0.2)
    daycount(ctx, 118, t, 0.3, 960, 220)
    tag(ctx, "marzo de 2013 · a ~4.600 km de México", 960, 380, t, 0.8, size=40)

def s24(ctx, t, T):
    sky(ctx, (0.85, 0.60, 0.45), (0.95, 0.80, 0.65), 640); sun(ctx, 960, 640, 110, (1.0, 0.62, 0.35), a=0.9)
    ocean(ctx, t * 0.6, 640, (0.30, 0.38, 0.50), (0.10, 0.16, 0.26), light=0.25)
    in_boat(ctx, t, 960, 790, 1.0, [(SALVA, 40, "sad", (1, 0.4), 20, -20)], rough=0.2)
    if t > T * 0.6:
        for k in range(5):
            f = (t * 0.2 + k / 5) % 1
            ctx.new_path(); ctx.arc(1400, 860, 20 + f * 180, math.pi, 2 * math.pi); ctx.set_line_width(4); rgb(ctx, PAPER, 0.5 * (1 - f)); ctx.stroke()
    sticker(ctx, "6 días", 500, 200, t, 0.6, style="paper", size=80)

def s25(ctx, t, T):
    night_sea(ctx, t, 660)
    in_boat(ctx, t, 960, 790, 1.0, [(SALVA, 0, "eyes_closed" if (t % 6) < 3 else "sad", (0, -1), 160, -160)], rough=0.2)
    sticker(ctx, "solo", 960, 160, t, 0.5, style="orange", size=110)
    if t > T * 0.5:
        for i, it in enumerate(("su fe", "su familia")):
            card_box_simple(ctx, 420 + i * 1080, 420, it, t, T * 0.5 + i * 0.4)

def card_box_simple(ctx, x, y, s, t, t0):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -190, -70, 380, 140, 20); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, s, 0, 4, 54, INK, LILITA)
    ctx.restore()

def s26(ctx, t, T):
    day_sea(ctx, t, 640, (400, 200))
    for k in range(3):
        cloud_paper((0.95, 0.95, 0.96)).blit(ctx, (300 + k * 600 + t * 25) % 2200 - 120, 160 + k * 60, scale=0.9)
    in_boat(ctx, t, 960, 790, 1.0, [(SALVA_L, -40, "happy", (0.5, -1), 150, -60)], rough=0.4)
    bubble(ctx, 1300, 380, "¡gracias, lancha!", t, T * 0.5, w=540, size=44)
    tag(ctx, "Jonathan Franklin, periodista", 480, 980, t, 0.6, size=36)
    sticker(ctx, "hablaba con el mar", 480, 150, t, 0.8, style="orange", size=64)

def s27(ctx, t, T):
    day_sea(ctx, t, 560, (1600, 160))
    p = ease(prog(t, 0.2, T * 0.95))
    cargo_ship(ctx, lerp(1500, 600, p), 560, 0.8)
    in_boat(ctx, t, 1500, 860, 0.55, [(SALVA_L, 0, "shout", (-1, -0.4), 170 + 20 * math.sin(t * 10), -170 - 20 * math.sin(t * 10))], rough=0.6)
    sticker(ctx, "nadie se detuvo", 500, 140, t, T * 0.55, style="orange", size=70)
    tag(ctx, "cargueros cruzando el Pacífico", 1300, 120, t, 0.6, size=36)

def s28(ctx, t, T):
    night_sea(ctx, t, 640, moon=False)
    n = int(1 + 14 * ease(prog(t, 0.3, T * 0.85)))
    for k in range(15):
        x = 180 + (k % 8) * 220; y = 140 + (k // 8) * 190
        ph = 1.0 if k < n else 0.0
        ctx.arc(x, y, 50, 0, 6.283); rgb(ctx, PAPER, 0.12); ctx.fill()
        if k < n: moon_disc(ctx, x, y, 50, 1.0)
    in_boat(ctx, t, 960, 820, 0.9, [(SALVA_L, 0, "neutral", (0, -1), 20, -20)], rough=0.3)
    tag(ctx, f"{n} lunas", 1700, 600, t, 0.3, size=48)
    sticker(ctx, "le quedaban ~300 días", 500, 560, t, T * 0.6, style="orange", size=56)

def s29(ctx, t, T):
    if t < T * 0.4:
        night_sea(ctx, t, 640, moon=False)
        for k in range(4):
            ctx.arc(700 + k * 120, 620, 6 + 2 * math.sin(t * 5 + k), 0, 6.283); rgb(ctx, YEL, 0.9); ctx.fill()
        tag(ctx, "mediados de enero de 2014", 960, 120, t, 0.3, size=44)
    else:
        sky(ctx, (0.98, 0.75, 0.55), (1.0, 0.92, 0.75), 640); sun(ctx, 400, 560, 90, (1.0, 0.75, 0.45)); ocean(ctx, t, 640)
        island(ctx, 1200, 640, 600, t, palms=4, s=0.5)
        for k in range(3): bird_draw(ctx, 900 + 160 * k + 40 * math.sin(t + k), 300 + 30 * k, 0.4, t + k)
        sticker(ctx, "«estoy alucinando»", 600, 160, t, T * 0.55, style="orange", size=66)
    in_boat(ctx, t, 600, 860, 0.8, [(SALVA_L, 0, "surprised", (1, -0.4), 20, -20)], rough=0.3)

def s30(ctx, t, T):
    sky(ctx, SKYB, (0.92, 0.96, 0.98), 520); sun(ctx, 300, 160, 80)
    ocean(ctx, t, 520)
    ctx.rectangle(0, 820, W, H - 820); rgb(ctx, SAND); ctx.fill()
    for k, px in enumerate((1100, 1350, 1600, 1800)): palm(ctx, px, 840, 320 + k * 20, t, 1.0)
    p = ease(prog(t, 0.3, T * 0.9))
    if p < 0.5:
        x = lerp(200, 700, p * 2); y = 760
        ctx.save(); ctx.rectangle(0, 0, W, 800); ctx.clip(); SALVA_L.draw(ctx, x, y + 120, 0.6, t, "determined", look=(1, 0), arm_l=150 + 30 * math.sin(t * 6), arm_r=-150 - 30 * math.sin(t * 6 + 2)); ctx.restore()
    else:
        SALVA_L.draw(ctx, lerp(700, 950, (p - 0.5) * 2), 960, 0.65, t, "swollen", look=(1, 0.3), arm_l=70 + 15 * math.sin(t * 3), arm_r=-70, tilt=0.5)
    tag(ctx, "atolón de Ebon · islas Marshall", 520, 110, t, 0.4, size=40)
    sticker(ctx, "a gatas", 1350, 200, t, T * 0.6, style="orange", size=80)

def s31(ctx, t, T):
    sky(ctx, SKYB, (0.92, 0.96, 0.98), 560); ocean(ctx, t, 560)
    ctx.rectangle(0, 780, W, H - 780); rgb(ctx, SAND); ctx.fill()
    for px in (200, 450): palm(ctx, px, 800, 320, t, 1.0)
    ctx.move_to(1150, 420); ctx.line_to(1700, 440); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.translate(1420, 430 + 4 * math.sin(t * 2)); ctx.rotate(0.05 * math.sin(t * 2))
    ctx.rectangle(-70, 0, 140, 130); rgb(ctx, RED); ctx.fill(); ctx.rectangle(-110, 0, 220, 45); ctx.fill(); ctx.restore()
    hut_paper().blit(ctx, 1650, 720, scale=1.0)
    SALVA_L.draw(ctx, 760, 960, 0.7, t, "surprised" if t < T * 0.7 else "shout", look=(1, -0.3), arm_r=-150 if t > T * 0.7 else -20)
    tag(ctx, "una camiseta roja", 1420, 650, t, T * 0.25, size=36)
    if t > T * 0.45: sticker(ctx, "¡quiquiriquí!", 1650, 260, t, T * 0.45, style="paper", size=54)
    if t > T * 0.7: sticker(ctx, "¡AUXILIO!", 760, 300, t, T * 0.7, style="orange", size=90)

def s32(ctx, t, T):
    sky(ctx, SKYB, (0.92, 0.96, 0.98), 560); ocean(ctx, t, 560)
    ctx.rectangle(0, 780, W, H - 780); rgb(ctx, SAND); ctx.fill()
    palm(ctx, 200, 800, 320, t)
    kneel = t > T * 0.5
    SALVA_L.draw(ctx, 760, 1000 if kneel else 960, 0.7, t, "eyes_closed" if kneel else "scared", look=(1, 0), arm_l=40 if kneel else 20, arm_r=-40 if kneel else -60)
    RUSSEL.draw(ctx, 1200, 960, 0.75, t, "surprised", look=(-1, 0), arm_l=60, arm_r=-20)
    EMI.draw(ctx, 1450, 960, 0.72, t, "surprised", look=(-1, 0))
    tag(ctx, "Russel Laikidrik", 1200, 380, t, 0.4, size=36)
    tag(ctx, "Emi Libokmeto", 1480, 470, t, 0.7, size=36)
    if t > T * 0.25 and not kneel: sticker(ctx, "drop the knife", 1000, 180, t, T * 0.25, style="paper", size=56)
    if t > T * 0.75: sticker(ctx, "«me abrazó y me dio una camisa»", 960, 170, t, T * 0.75, style="orange", size=52)

def s33(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    for i, w in enumerate(("amigo", "mamá", "papá")):
        card_box_simple(ctx, 480 + i * 480, 360, w, t, 0.5 + i * 0.6)
    a, b, bp = pacific_map(ctx, t, 0, pins=False, cx=960, cy=1500, s=0.6) if False else (None, None, None)
    tag(ctx, "a Majuro, la capital, por mar", 960, 640, t, T * 0.5, size=44)
    bubble(ctx, 960, 860, "«otra vez al mar…»", t, T * 0.7, w=620, size=48)

def s34(ctx, t, T):
    rgb(ctx, (0.88, 0.92, 0.94)); ctx.paint()
    ctx.rectangle(0, 760, W, H - 760); rgb(ctx, (0.75, 0.80, 0.84)); ctx.fill()
    rrect(ctx, 520, 640, 760, 130, 20); rgb(ctx, PAPER); ctx.fill()
    SALVA_L.draw(ctx, 760, 760, 0.55, t, "sad", look=(1, -0.3), tilt=-1.2) if False else None
    ctx.save(); ctx.translate(880, 650); ctx.rotate(-math.pi / 2 + 0.02 * math.sin(t))
    SALVA_L.draw(ctx, 0, 0, 0.55, t, "eyes_closed" if (t % 5) < 2 else "sad", look=(0, 0))
    ctx.restore()
    ctx.move_to(1400, 760); ctx.line_to(1400, 300); ctx.set_line_width(8); rgb(ctx, GRAY); ctx.stroke()
    rrect(ctx, 1350, 300, 100, 140, 20); rgb(ctx, (0.75, 0.88, 0.95)); ctx.fill()
    for i, it in enumerate(("tobillos hinchados", "anemia", "presión muy baja")):
        tag(ctx, it, 400 + i * 560, 180, t, 0.5 + i * 0.4, size=40)
    counter_box(ctx, 1600, 900, "11 días", "en Majuro", t, T * 0.5, w=360)
    for k in range(int(6 * ease(prog(t, T * 0.6, T * 0.9)))):
        ctx.arc(150 + k * 70, 950, 26, 0, 6.283); rgb(ctx, (0.25, 0.25, 0.30)); ctx.fill()
    if t > T * 0.6: tag(ctx, "prensa de todo el mundo", 360, 860, t, T * 0.6, size=34)

def s35(ctx, t, T):
    sky(ctx, (0.98, 0.78, 0.55), (1.0, 0.92, 0.78), 700); ctx.rectangle(0, 700, W, 380); rgb(ctx, (0.80, 0.70, 0.55)); ctx.fill()
    p = ease(prog(t, 0.2, 1.6))
    ctx.save(); ctx.translate(lerp(-200, 760, p), 0)
    SALVA_L.draw(ctx, 0, 900, 0.72, t, "sad" if t < T * 0.6 else "happy", look=(1, 0))
    ctx.arc(-40, 930, 50, 0, 6.283); ctx.set_line_width(10); rgb(ctx, INK); ctx.stroke()
    ctx.arc(60, 930, 50, 0, 6.283); ctx.stroke()
    ctx.restore()
    PAPA.draw(ctx, 1200, 900, 0.72, t, "sad" if t < T * 0.6 else "happy", look=(-1, 0), arm_l=120 if t > T * 0.6 else 10)
    MAMA.draw(ctx, 1420, 900, 0.70, t, "sad" if t < T * 0.6 else "happy", look=(-1, 0))
    HIJA.draw(ctx, 1620, 900, 0.62, t, "surprised" if t < T * 0.6 else "happy", look=(-1, 0))
    tag(ctx, "febrero de 2014 · El Salvador", 560, 110, t, 0.4, size=42)
    sticker(ctx, "«no hallo qué decir»", 1300, 260, t, T * 0.65, style="orange", size=60)

def s36(ctx, t, T):
    rgb(ctx, (0.93, 0.88, 0.80)); ctx.paint()
    ctx.rectangle(0, 820, W, 260); rgb(ctx, (0.70, 0.55, 0.40)); ctx.fill()
    door().blit(ctx, 1500, 620, scale=1.2)
    SALVA_L.draw(ctx, 760, 960, 0.75, t, "sad", look=(1, 0.2))
    MADRE_E.draw(ctx, 1180, 960, 0.72, t, "sad", look=(-1, 0.1))
    sticker(ctx, "cumplió su promesa", 960, 160, t, 0.6, style="orange", size=72)

def s37(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    for i in range(3):
        newspaper_like(ctx, 360 + i * 600, 520 + 20 * math.sin(t + i), ["¿14 MESES?", "¿IMPOSIBLE?", "¿MENTIRA?"][i], t, 0.3 + i * 0.4, -0.06 + 0.05 * i)
    if t > T * 0.55:
        stamp(ctx, "LANCHA DESAPARECIDA · 17/11/2012", 960, 900, t, T * 0.55, size=50, rot=-0.04, color=YEL)
    tag(ctx, "autoridades de Chiapas", 960, 1010, t, T * 0.6, size=36)

def newspaper_like(ctx, x, y, head, t, t0, rot):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-240 + 8, -300 + 10, 480, 600); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    ctx.rectangle(-240, -300, 480, 600); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, head, 0, -200, 58, INK, ARCHIVO)
    for k in range(9):
        ctx.rectangle(-200, -120 + k * 42, 400 if k % 3 else 260, 16); rgb(ctx, GRAY, 0.6); ctx.fill()
    ctx.restore()

def s38(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    a, b, bp = pacific_map(ctx, t, p=ease(prog(t, 0.5, T * 0.7)), cx=960, cy=520, s=0.95)
    for k in range(6):
        y = 400 + k * 45; x0 = 1400 - ((t * 140 + k * 90) % 900)
        ctx.move_to(x0, y); ctx.line_to(x0 - 90, y); ctx.set_line_width(4); rgb(ctx, PAPER, 0.4); ctx.stroke()
    if t > T * 0.6:
        ctx.arc(b[0], b[1], 90 + 6 * math.sin(t * 4), 0, 6.283); ctx.set_line_width(8); rgb(ctx, YEL); ctx.stroke()
        tag(ctx, "< 190 km de Ebon", b[0] + 40, b[1] + 140, t, T * 0.6, size=36)
    tag(ctx, "Universidad de Hawái · vientos y corrientes", 960, 990, t, 0.4, size=38)
    SCI.draw(ctx, 1720, 1000, 0.5, t, "think" if False else "surprised", look=(-1, -0.3))

def s39(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    SCI.draw(ctx, 360, 860, 0.7, t, "happy", look=(1, -0.2), arm_r=-130)
    tag(ctx, "Erik van Sebille, oceanógrafo", 400, 420, t, 0.4, size=34)
    stamp(ctx, "POLÍGRAFO", 960, 300, t, T * 0.4, size=70, rot=-0.08)
    tag(ctx, "según su abogado", 960, 400, t, T * 0.45, size=30)
    s = pop(t, T * 0.65)
    if t > T * 0.65:
        ctx.save(); ctx.translate(1450, 620); ctx.rotate(0.05); ctx.scale(s, s)
        rrect(ctx, -200 + 10, -280 + 12, 400, 560, 12); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
        rrect(ctx, -200, -280, 400, 560, 12); rgb(ctx, SEA_D); ctx.fill()
        draw_text(ctx, "438", 0, -90, 140, YEL, ARCHIVO); draw_text(ctx, "DÍAS", 0, 30, 70, PAPER, LILITA)
        draw_text(ctx, "Jonathan Franklin", 0, 200, 30, PAPER, RUBIK)
        ctx.restore()
        tag(ctx, "2015", 1450, 950, t, T * 0.7, size=40)

def s40(ctx, t, T):
    sky(ctx, (0.80, 0.86, 0.92), (0.95, 0.96, 0.98), 640); ocean(ctx, t, 640)
    ctx.rectangle(0, 860, W, 220); rgb(ctx, SAND); ctx.fill()
    SALVA.draw(ctx, 700, 840, 0.8, t, "scared", look=(1, 0.2), arm_l=30, arm_r=-30)
    for k in range(3):
        ctx.move_to(1000 + k * 40, 560 + k * 20); ctx.line_to(1100 + k * 40, 600 + k * 20)
    sticker(ctx, "miedo al mar", 1300, 220, t, T * 0.45, style="orange", size=80)
    for i, it in enumerate(("anemia", "insomnio", "temor al agua")):
        tag(ctx, it, 1300, 420 + i * 110, t, T * 0.6 + i * 0.3, size=38)

def s41(ctx, t, T):
    s01(ctx, t, T * 3)
    daycount(ctx, 438, t, 0.4)

def s42(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    SALVA_L.draw(ctx, 960, 830, 0.8, t, "determined", look=(0, -0.2))
    card_box_simple(ctx, 440, 420, "¿el cuerpo?", t, 0.5)
    card_box_simple(ctx, 1480, 420, "¿la mente?", t, 1.0)
    sticker(ctx, "te leo en los comentarios", 960, 140, t, T * 0.5, style="orange", size=56)

def s43(ctx, t, T):
    day_sea(ctx, t, 640, (960, 200))
    in_boat(ctx, t, 960, 780, 0.9, [(SALVA_L, 0, "happy", (0, 0), 150, -150)], rough=0.4)
    for i, (w, c) in enumerate((("like", YEL), ("suscríbete", RED), ("compártela", TEAL))):
        card_box_simple(ctx, 400 + i * 560, 300, w, t, 0.4 + i * 0.4)
    sticker(ctx, "nos vemos en la próxima historia", 960, 1000, t, T * 0.5, style="orange", size=54)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 44)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
