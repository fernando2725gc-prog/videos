# Los niños de la cueva Tham Luang (Chiang Rai, Tailandia, 2018): historia real. Tono sobrio y esperanzador.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from props import *
from explicar import outline_box, gauge, OUT, WHITE
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

KSKIN = (0.86, 0.66, 0.48); KSKIN2 = (0.76, 0.56, 0.40)
JERSEY = (0.82, 0.18, 0.20); JERSEY2 = (0.95, 0.80, 0.20)
ROCK = (0.36, 0.33, 0.30); ROCK_D = (0.20, 0.18, 0.17); ROCK_L = (0.52, 0.48, 0.43)
MUD = (0.48, 0.38, 0.24); MUD_D = (0.32, 0.25, 0.16)
SUIT = (0.12, 0.13, 0.16); SUIT_Y = (0.95, 0.80, 0.15); SUIT_B = (0.20, 0.40, 0.70)
THAI_R = (0.78, 0.15, 0.20); THAI_B = (0.15, 0.20, 0.48)
JUNGLE = (0.16, 0.36, 0.22)

def kid(name, k):
    return Char(name, outfit=JERSEY if k % 3 else JERSEY2, hair=HAIR_DARK, style="short", skirt=False,
                skin=KSKIN if k % 2 else KSKIN2, shoes=(0.15, 0.13, 0.12))
BOYS = [kid(f"b{k}", k) for k in range(12)]
AKE = Char("ake", outfit=(0.25, 0.30, 0.42), hair=HAIR_DARK, style="short", skirt=False, skin=KSKIN2, shoes=(0.15, 0.13, 0.12))
ADUL = kid("adul", 1)
PARENTS = [Char("p0", outfit=(0.55, 0.35, 0.60), hair=HAIR_DARK, style="long", skirt=True, skin=KSKIN),
           Char("p1", outfit=(0.30, 0.50, 0.45), hair=HAIR_DARK, style="short", skirt=False, skin=KSKIN2),
           Char("p2", outfit=(0.90, 0.65, 0.30), hair=HAIR_DARK, style="bun", skirt=True, skin=KSKIN2),
           Char("p3", outfit=(0.35, 0.40, 0.65), hair=HAIR_GRAY, style="short", skirt=False, skin=KSKIN)]
SEAL = Char("seal", outfit=SUIT, hair=HAIR_DARK, style="short", skirt=False, skin=KSKIN2, shoes=SUIT)
DOC = Char("harris", outfit=SUIT_Y, hair=HAIR_GRAY, style="short", skirt=False, glasses=True, beard=HAIR_GRAY, shoes=SUIT)
VOL = Char("volanthen", outfit=SUIT_Y, hair=HAIR_BROWN, style="short", skirt=False, shoes=SUIT)

def day_label(d):
    return ("junio", 23 + d) if d <= 7 else ("julio", d - 7)

# ------------------------------------------------------------ piezas
def cave_bg(ctx, t, camx=0.0, dark=0.0, warm=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.09, 0.09); g.add_color_stop_rgb(1, 0.18, 0.16, 0.14)
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(11)
    # techo irregular con estalactitas
    ctx.new_path(); ctx.move_to(-50, 0)
    for x in range(-50, W + 120, 80):
        xx = x - (camx * 0.6) % 80
        ctx.line_to(xx, 150 + 50 * math.sin(x / 170.0) + rnd.uniform(-15, 15))
    ctx.line_to(W + 120, 0); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    for k in range(16):
        x = (k * 150 + 40 - camx * 0.6) % (W + 200) - 100; l = rnd.uniform(60, 170)
        ctx.new_path(); ctx.move_to(x - 22, 150); ctx.line_to(x + 22, 150); ctx.line_to(x, 150 + l); ctx.close_path(); rgb(ctx, ROCK); ctx.fill()
    for k in range(40):
        x = (rnd.uniform(0, W * 1.4) - camx * 0.8) % (W + 200) - 100; y = rnd.uniform(200, 820)
        ctx.new_path(); ctx.arc(x, y, rnd.uniform(10, 40), 0, 6.283); rgb(ctx, ROCK, 0.35); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 860)
    for x in range(0, W + 100, 100): ctx.line_to(x, 860 + 20 * math.sin(x / 140.0 + 1))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, (0.27, 0.24, 0.21)); ctx.fill()
    if warm:
        ctx.new_path(); ctx.arc(960, 600, 520, 0, 6.283); rgb(ctx, (1, 0.85, 0.5), 0.07); ctx.fill()
    if dark > 0: blackout(ctx, dark)

def water(ctx, t, y, col=MUD, a=0.88, speed=60):
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *MUD_D)
    ctx.new_path(); ctx.move_to(0, H); ctx.line_to(0, y)
    for x in range(0, W + 40, 40): ctx.line_to(x, y + 8 * math.sin(x / 90.0 + t * 2.0))
    ctx.line_to(W, H); ctx.close_path(); ctx.set_source(g); ctx.paint_with_alpha(a) if False else ctx.fill()
    for k in range(18):
        xx = (k * 130 + t * speed) % (W + 200) - 100; yy = y + 30 + (k * 53) % max(40, int(H - y - 40))
        ctx.new_path(); ctx.move_to(xx, yy); ctx.curve_to(xx + 20, yy - 6, xx + 40, yy + 6, xx + 64, yy); ctx.set_line_width(3); rgb(ctx, PAPER, 0.25); ctx.stroke()

def beam(ctx, x, y, ang, length=700, a=0.25, spread=0.25):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    g = cairo.LinearGradient(0, 0, length, 0); g.add_color_stop_rgba(0, 1, 0.96, 0.75, a); g.add_color_stop_rgba(1, 1, 0.96, 0.75, 0)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(length, -length * spread); ctx.line_to(length, length * spread); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

def ledge(ctx, x, y, w=1100):
    ctx.new_path(); ctx.move_to(x - w / 2, y + 160); ctx.line_to(x - w / 2 + 60, y); ctx.line_to(x + w / 2 - 40, y - 10); ctx.line_to(x + w / 2, y + 160); ctx.close_path()
    rgb(ctx, ROCK_L); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT, 0.6); ctx.stroke()

def boys_on_ledge(ctx, t, y=640, s=0.42, expr="neutral", n=12, x0=520, gap=78, coach=True, look=None):
    for k in range(n):
        ch = BOYS[k]
        x = x0 + k * gap; yy = y + (k % 3) * 14
        ch.draw(ctx, x, yy, s, t + k * 0.6, expr, look=look or (0.3 * math.sin(k + t * 0.3), 0.2), arm_l=40, arm_r=-40, flip=k % 2 == 1)
    if coach: AKE.draw(ctx, x0 - 110, y - 16, s * 1.18, t, "eyes_closed" if expr == "calm" else expr, arm_l=60, arm_r=-60)

def bike(ctx, x, y, s=1.0, col=RED, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for wx in (-70, 70):
        ctx.new_path(); ctx.arc(wx, 0, 48, 0, 6.283); ctx.set_line_width(9); rgb(ctx, INK); ctx.stroke()
        ctx.new_path(); ctx.arc(wx, 0, 6, 0, 6.283); rgb(ctx, GRAY); ctx.fill()
    ctx.new_path(); ctx.move_to(-70, 0); ctx.line_to(-10, -70); ctx.line_to(45, -70); ctx.line_to(70, 0); ctx.move_to(-10, -70); ctx.line_to(0, 0); ctx.line_to(45, -70)
    ctx.set_line_width(10); rgb(ctx, col); ctx.stroke()
    ctx.new_path(); ctx.move_to(-25, -82); ctx.line_to(10, -82); ctx.set_line_width(12); rgb(ctx, INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(45, -70); ctx.line_to(55, -100); ctx.line_to(80, -104); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def backpack(ctx, x, y, s=1.0, col=TEAL):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -90, 80, 90, 18); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT, 0.6); ctx.stroke()
    rrect(ctx, -28, -50, 56, 30, 8); rgb(ctx, tuple(c * 0.8 for c in col)); ctx.fill()
    ctx.restore()

def mountain(ctx, t, rain_on=False, flood=0.0, camx=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    if rain_on: g.add_color_stop_rgb(0, 0.30, 0.33, 0.38); g.add_color_stop_rgb(1, 0.52, 0.56, 0.58)
    else: g.add_color_stop_rgb(0, 0.50, 0.72, 0.85); g.add_color_stop_rgb(1, 0.90, 0.88, 0.76)
    ctx.set_source(g); ctx.paint()
    ctx.new_path(); ctx.move_to(-100, 900); ctx.curve_to(200, 300, 600, 120, 1000, 160); ctx.curve_to(1400, 200, 1700, 420, 2050, 900); ctx.close_path()
    rgb(ctx, (0.20, 0.38, 0.26)); ctx.fill()
    for i in range(14):
        x = (i * 160 - camx * 0.3) % (W + 300) - 150
        tree_paper(i % 2, (0.12, 0.32, 0.20)).blit(ctx, x, 760 + (i % 3) * 25, scale=0.9)
    # boca de la cueva
    ctx.new_path(); ctx.move_to(760, 860); ctx.curve_to(760, 560, 1160, 560, 1160, 860); ctx.close_path(); rgb(ctx, (0.05, 0.04, 0.04)); ctx.fill()
    ctx.new_path(); ctx.move_to(720, 870); ctx.curve_to(700, 520, 1220, 520, 1200, 870); ctx.set_line_width(26); rgb(ctx, ROCK_L); ctx.stroke()
    ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.45, 0.38, 0.26)); ctx.fill()
    if flood > 0:
        water(ctx, t, lerp(1090, 700, flood))
    if rain_on: rain(ctx, t, n=200, a=0.30)

def warn_sign(ctx, x, y, s, t, t0=0.0):
    sc = s * back(prog(t, t0, t0 + 0.4))
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(-0.04)
    ctx.rectangle(-8, 0, 16, 230); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -230, -170, 460, 200, 12); rgb(ctx, (0.98, 0.82, 0.20)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-170, -20); ctx.line_to(-120, -120); ctx.line_to(-70, -20); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    draw_text(ctx, "!", -120, -50, 54, (0.98, 0.82, 0.20), ARCHIVO)
    draw_text(ctx, "PELIGRO", 70, -110, 46, OUT, ARCHIVO)
    draw_text(ctx, "julio a", 70, -62, 34, OUT, LILITA)
    draw_text(ctx, "noviembre", 70, -24, 34, OUT, LILITA)
    ctx.restore()

def thai_map(ctx, x, y, s, t, p=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -300, -440, 600, 880, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -280, -420, 560, 840, 8); rgb(ctx, (0.62, 0.78, 0.86)); ctx.fill()
    ctx.rectangle(-280, -420, 560, 450); rgb(ctx, (0.80, 0.76, 0.62), 0.55); ctx.fill()
    pts = [(-60, -390), (40, -400), (90, -330), (170, -290), (220, -200), (200, -110), (150, -60), (120, 10), (60, 20), (40, -20),
           (10, 40), (-20, 120), (-10, 220), (30, 320), (10, 380), (-40, 300), (-60, 180), (-60, 60), (-110, -20), (-120, -150), (-100, -260)]
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.close_path(); rgb(ctx, (0.88, 0.80, 0.56)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, WOOD_D, 0.7); ctx.stroke()
    draw_text(ctx, "TAILANDIA", 40, -170, 30, WOOD_D, ARCHIVO)
    draw_text(ctx, "MYANMAR", -200, -260, 24, (0.35, 0.33, 0.30), RUBIK)
    draw_text(ctx, "LAOS", 200, -360, 24, (0.35, 0.33, 0.30), RUBIK)
    pin(ctx, -20, -370, RED); draw_text(ctx, "Chiang Rai", -20, -320, 30, INK, LILITA)
    pin(ctx, 40, -10, NAVY); draw_text(ctx, "Bangkok", 150, -10, 28, INK, LILITA)
    if p < 1:
        string(ctx, 40, -10, -20, -370, p)
    ctx.restore()

# corte transversal de la cueva: entrada a la izquierda, repisa a la derecha
ENT = (180, 520); CH3 = (820, 640); PAT = (1440, 660); LEDGE = (1610, 600)
PATH = [(180, 520), (360, 560), (520, 600), (680, 650), (820, 640), (980, 700), (1120, 720), (1280, 690), (1440, 660), (1610, 600)]
def cave_section(ctx, t, flooded=1.0, line=0.0, labels=True, found=False, ruler=True):
    rgb(ctx, (0.55, 0.74, 0.86)); ctx.paint()
    ctx.new_path(); ctx.move_to(0, 520); ctx.curve_to(400, 150, 900, 60, 1300, 140); ctx.curve_to(1600, 200, 1800, 320, W, 380); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    rgb(ctx, ROCK); ctx.fill()
    for k in range(4):
        y = 360 + k * 170
        ctx.new_path(); ctx.move_to(0, y)
        for x in range(0, W + 80, 80): ctx.line_to(x, y + 16 * math.sin(x / 200.0 + k))
        ctx.set_line_width(3); rgb(ctx, ROCK_D, 0.5); ctx.stroke()
    for i in range(10):
        tree_paper(i % 2, (0.15, 0.35, 0.22)).blit(ctx, 120 + i * 130, 300 - 120 * math.sin(i / 3.0) if i < 6 else 160, scale=0.5)
    # tunel
    ctx.new_path(); ctx.move_to(*PATH[0])
    for q in PATH[1:]: ctx.line_to(*q)
    ctx.set_line_width(56); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgb(ctx, (0.10, 0.08, 0.07)); ctx.stroke()
    # tramos inundados
    if flooded > 0:
        for a, b in ((1, 4), (5, 8)):
            ctx.new_path(); ctx.move_to(*PATH[a])
            for q in PATH[a + 1:b + 1]: ctx.line_to(*q)
            ctx.set_line_width(40 * flooded); rgb(ctx, (0.45, 0.55, 0.65), 0.9); ctx.stroke()
    if line > 0:
        n = len(PATH) - 1; L = line * n
        ctx.new_path(); ctx.move_to(*PATH[0])
        for i in range(1, n + 1):
            f = clamp(L - (i - 1))
            if f <= 0: break
            a, b = PATH[i - 1], PATH[i]; ctx.line_to(lerp(a[0], b[0], f), lerp(a[1], b[1], f))
        ctx.set_line_width(6); rgb(ctx, (0.98, 0.85, 0.20)); ctx.stroke()
    ctx.new_path(); ctx.arc(LEDGE[0] + 40, LEDGE[1], 34, 0, 6.283); rgb(ctx, ROCK_L); ctx.fill()
    if found:
        ctx.new_path(); ctx.arc(LEDGE[0] + 40, LEDGE[1], 60 + 8 * math.sin(t * 4), 0, 6.283); rgb(ctx, (1, 0.9, 0.4), 0.35); ctx.fill()
    if labels:
        for (px, py), name, dy in ((ENT, "entrada", -70), (CH3, "cámara 3", 80), (PAT, "Pattaya Beach", 80), (LEDGE, "la repisa", -80)):
            draw_text(ctx, name, px + (40 if name == "la repisa" else 0), py + dy, 32, PAPER, LILITA)
    if ruler:
        ctx.new_path(); ctx.move_to(180, 960); ctx.line_to(1650, 960); ctx.set_line_width(5); rgb(ctx, PAPER); ctx.stroke()
        for xx in (180, 1650): ctx.new_path(); ctx.move_to(xx, 940); ctx.line_to(xx, 980); ctx.stroke()
        rrect(ctx, 760, 925, 300, 70, 12); rgb(ctx, PAPER); ctx.fill()
        draw_text(ctx, "varios km", 910, 960, 40, INK, ARCHIVO)

def diver(ctx, x, y, s, t, col=SUIT, ang=0.0, light=True, cargo=False, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if light: beam(ctx, 150, -10, 0.05, 600, 0.22, 0.22)
    kick = math.sin(t * 6 + ph) * 0.35
    for dy, a in ((-12, kick), (12, -kick)):
        ctx.save(); ctx.translate(-130, dy); ctx.rotate(a)
        ctx.new_path(); ctx.move_to(0, -10); ctx.line_to(-90, -26); ctx.line_to(-90, 26); ctx.line_to(0, 10); ctx.close_path(); rgb(ctx, (0.10, 0.10, 0.12)); ctx.fill()
        ctx.restore()
    rrect(ctx, -140, -26, 210, 52, 26); rgb(ctx, col); ctx.fill()
    rrect(ctx, -110, -62, 150, 40, 18); rgb(ctx, (0.75, 0.78, 0.82)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT, 0.6); ctx.stroke()
    ctx.new_path(); ctx.arc(100, -6, 38, 0, 6.283); rgb(ctx, KSKIN2); ctx.fill()
    rrect(ctx, 96, -30, 52, 34, 10); rgb(ctx, (0.55, 0.80, 0.95)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(100, -16, 40, math.pi, 2 * math.pi); rgb(ctx, (0.10, 0.10, 0.12)); ctx.fill()
    ctx.new_path(); ctx.arc(150, -48, 12, 0, 6.283); rgb(ctx, (1, 0.95, 0.6)); ctx.fill()
    for k in range(3):
        by = -60 - ((t * 80 + k * 50 + ph * 30) % 150)
        ctx.new_path(); ctx.arc(130 + 10 * math.sin(t * 3 + k), by, 7 + k * 2, 0, 6.283); ctx.set_line_width(3); rgb(ctx, PAPER, 0.6); ctx.stroke()
    if cargo:
        rrect(ctx, -80, 30, 260, 60, 20); rgb(ctx, (0.95, 0.50, 0.15)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        ctx.new_path(); ctx.arc(170, 60, 26, 0, 6.283); rgb(ctx, KSKIN); ctx.fill()
        rrect(ctx, 156, 44, 36, 30, 10); rgb(ctx, (0.55, 0.80, 0.95), 0.9); ctx.fill()
        for xx in (-30, 60): ctx.new_path(); ctx.move_to(xx, 30); ctx.line_to(xx, 90); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def underwater(ctx, t, camx=0.0, murk=0.55):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.32, 0.28, 0.18); g.add_color_stop_rgb(1, 0.16, 0.13, 0.08)
    ctx.set_source(g); ctx.paint()
    ctx.new_path(); ctx.move_to(0, 0)
    for x in range(0, W + 100, 100): ctx.line_to(x, 230 + 50 * math.sin((x + camx) / 160.0))
    ctx.line_to(W, 0); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    ctx.new_path(); ctx.move_to(0, H)
    for x in range(0, W + 100, 100): ctx.line_to(x, 850 + 50 * math.sin((x + camx) / 140.0 + 2))
    ctx.line_to(W, H); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    rnd = random.Random(5)
    for k in range(60):
        x = (rnd.uniform(0, W) - camx * 0.5 + t * 20) % W; y = rnd.uniform(220, 860)
        ctx.new_path(); ctx.arc(x, y, rnd.uniform(2, 6), 0, 6.283); rgb(ctx, (0.75, 0.65, 0.45), 0.4); ctx.fill()

def guide_line(ctx, t, y=560, camx=0.0):
    ctx.new_path(); ctx.move_to(0, y)
    for x in range(0, W + 60, 60): ctx.line_to(x, y + 10 * math.sin((x + camx) / 300.0))
    ctx.set_line_width(5); rgb(ctx, (0.98, 0.85, 0.20)); ctx.stroke()

def pump(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -120, -110, 240, 110, 14); rgb(ctx, (0.25, 0.45, 0.70)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(-40, -55, 34, 0, 6.283); rgb(ctx, (0.85, 0.87, 0.90)); ctx.fill()
    a = t * 8
    for k in range(4):
        ctx.new_path(); ctx.move_to(-40, -55); ctx.line_to(-40 + 28 * math.cos(a + k * 1.57), -55 + 28 * math.sin(a + k * 1.57)); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "BOMBA", 60, -55, 30, PAPER, ARCHIVO)
    ctx.restore()

def hose(ctx, pts, t, col=(0.20, 0.22, 0.26), w=22):
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.set_line_width(w); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgb(ctx, col); ctx.stroke()
    n = len(pts) - 1
    for k in range(12):
        f = ((t * 0.4 + k / 12.0) % 1.0) * n; i = min(int(f), n - 1); u = f - i
        a, b = pts[i], pts[i + 1]
        ctx.new_path(); ctx.arc(lerp(a[0], b[0], u), lerp(a[1], b[1], u), w * 0.3, 0, 6.283); rgb(ctx, (0.55, 0.70, 0.85)); ctx.fill()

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

def cal(ctx, d, x=1730, y=200, s=0.55, t=0, t0=0):
    m, dd = day_label(d)
    calendar(m, dd, 2018, RED).blit(ctx, x, y, rot=0.04, scale=s * back(prog(t, t0, t0 + 0.35)))
    tag(ctx, f"día {d + 1}", x, y + 150 * s + 46, t, t0 + 0.2, size=36)

def letter(ctx, x, y, s, rot, t, p=1.0, lines=5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -230 + 10, -300 + 14, 460, 600, 6); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -230, -300, 460, 600, 6); rgb(ctx, PAPER); ctx.fill()
    rnd = random.Random(int(x))
    for i in range(lines):
        f = clamp(p * lines - i)
        if f <= 0: break
        ctx.new_path(); ctx.move_to(-180, -220 + i * 90)
        for k in range(int(14 * f)): ctx.line_to(-180 + k * 26, -220 + i * 90 + rnd.uniform(-10, 10))
        ctx.set_line_width(5); rgb(ctx, NAVY, 0.85); ctx.stroke()
    ctx.restore()

def heart(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 30); ctx.curve_to(-60, -10, -40, -60, 0, -30); ctx.curve_to(40, -60, 60, -10, 0, 30); rgb(ctx, col); ctx.fill()
    ctx.restore()

def mask_full(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 1.25); ctx.new_path(); ctx.arc(0, 0, 120, 0, 6.283); ctx.restore(); rgb(ctx, (0.15, 0.15, 0.18)); ctx.fill()
    ctx.save(); ctx.scale(1, 1.15); ctx.new_path(); ctx.arc(0, -10, 96, 0, 6.283); ctx.restore(); rgb(ctx, (0.60, 0.82, 0.95), 0.85); ctx.fill()
    rrect(ctx, -30, 100, 60, 70, 14); rgb(ctx, (0.30, 0.30, 0.34)); ctx.fill()
    ctx.restore()

def ambulance(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, -170, 400, 170, 16); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, 120, -130, 70, 60, 8); rgb(ctx, (0.55, 0.80, 0.95)); ctx.fill()
    ctx.rectangle(-60, -125, 40, 100); ctx.rectangle(-90, -95, 100, 40); rgb(ctx, RED); ctx.fill()
    for wx in (-120, 120): ctx.new_path(); ctx.arc(wx, 0, 40, 0, 6.283); rgb(ctx, INK); ctx.fill()
    on = int(t * 4) % 2
    ctx.new_path(); ctx.arc(-150, -185, 18, 0, 6.283); rgb(ctx, RED if on else (0.3, 0.5, 0.95)); ctx.fill()
    ctx.restore()

def temple(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, -200, 600, 200); rgb(ctx, PAPER); ctx.fill()
    for k in range(3):
        w_ = 380 - k * 90; yy = -200 - k * 90
        ctx.new_path(); ctx.move_to(-w_, yy); ctx.line_to(0, yy - 120); ctx.line_to(w_, yy); ctx.close_path(); rgb(ctx, (0.80, 0.25, 0.18) if k % 2 == 0 else (0.15, 0.45, 0.35)); ctx.fill()
        ctx.new_path(); ctx.move_to(-w_, yy); ctx.line_to(0, yy - 120); ctx.line_to(w_, yy); ctx.set_line_width(8); rgb(ctx, (0.95, 0.75, 0.25)); ctx.stroke()
    rrect(ctx, -60, -150, 120, 150, 50); rgb(ctx, (0.55, 0.32, 0.16)); ctx.fill()
    ctx.restore()

def monk(ctx, x, y, s, t, kid_=True, k=0):
    ch = Char(f"monk{k}", outfit=(0.95, 0.55, 0.15), hair=KSKIN2, style="short", skirt=True, skin=KSKIN if k % 2 else KSKIN2, shoes=(0.5, 0.35, 0.2))
    ch.draw(ctx, x, y, s, t + k, "happy", arm_l=30, arm_r=-30)

def thai_flag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-4, -220, 8, 220); rgb(ctx, WOOD_D); ctx.fill()
    wv = lambda xx: 7 * math.sin(t * 4 + xx / 40.0)
    for y0, y1, col in ((0, 20, THAI_R), (20, 40, PAPER), (40, 80, THAI_B), (80, 100, PAPER), (100, 120, THAI_R)):
        ctx.new_path(); ctx.move_to(0, -220 + y0 + wv(0))
        for xx in range(0, 201, 20): ctx.line_to(xx, -220 + y0 + wv(xx))
        for xx in range(200, -1, -20): ctx.line_to(xx, -220 + y1 + wv(xx))
        ctx.close_path(); rgb(ctx, col); ctx.fill()
    ctx.restore()

def flags_row(ctx, t, y=330, s=0.8):
    cols = [(THAI_R, PAPER, THAI_B), ((0.10, 0.20, 0.50), PAPER, (0.80, 0.15, 0.20)), ((0.15, 0.25, 0.55), (0.80, 0.15, 0.20), PAPER),
            ((0.85, 0.15, 0.15), (0.98, 0.85, 0.20), (0.85, 0.15, 0.15)), (PAPER, (0.85, 0.15, 0.15), PAPER), ((0.20, 0.30, 0.65), (0.98, 0.85, 0.20), (0.20, 0.30, 0.65))]
    for i, (a, b, c) in enumerate(cols):
        x = 260 + i * 280; yy = y + 10 * math.sin(t * 2 + i)
        ctx.save(); ctx.translate(x, yy); ctx.scale(s, s)
        ctx.rectangle(-4, 0, 8, 240); rgb(ctx, WOOD_D); ctx.fill()
        for j, col in enumerate((a, b, c)):
            ctx.rectangle(4, j * 40, 180, 40); rgb(ctx, col); ctx.fill()
        ctx.restore()

def hospital(ctx, t):
    bg_room(ctx, 0, wall=(0.70, 0.84, 0.86))
    for k in range(3):
        x = 420 + k * 540
        rrect(ctx, x - 200, 640, 400, 80, 14); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        rrect(ctx, x - 190, 610, 110, 50, 20); rgb(ctx, PAPER); ctx.fill()
        ctx.rectangle(x - 180, 720, 16, 160); ctx.rectangle(x + 164, 720, 16, 160); rgb(ctx, GRAY); ctx.fill()
        BOYS[k].draw(ctx, x - 110, 590, 0.38, t + k, "happy", arm_l=50, arm_r=-50)
        rrect(ctx, x - 80, 600, 270, 60, 16); rgb(ctx, (0.65, 0.80, 0.95)); ctx.fill()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    mountain(ctx, t)
    for k in range(6):
        bike(ctx, 380 + k * 120, 935 + (k % 2) * 18, 0.7, [RED, TEAL, MUSTARD, NAVY, GREEN, ORANGE][k], rot=-0.08 + 0.03 * k)
    p = ease(prog(t, T * 0.15, T * 0.9))
    for k in range(5):
        BOYS[k].draw(ctx, lerp(560 + k * 70, 900 + k * 40, p), 760, 0.36, t + k, "happy", walk=t * 1.2 + k)
    AKE.draw(ctx, lerp(500, 840, p), 740, 0.42, t, "neutral", walk=t * 1.2)
    tag(ctx, "23 de junio de 2018", 420, 120, t, 0.3, size=44)
    tag(ctx, "Chiang Rai, Tailandia", 1500, 120, t, 0.8, size=40, rot=0.03)
    sticker(ctx, "12 chicos + su entrenador", 960, 1000, t, T * 0.4, style="orange", size=60, rot=-0.02)

def s02(ctx, t, T):
    cave_bg(ctx, t, camx=t * 30)
    lvl = lerp(1080, 760, ease(prog(t, T * 0.3, T * 0.95)))
    for k in range(4):
        BOYS[k].draw(ctx, 620 + k * 160, 620, 0.42, t + k, "surprised" if t > T * 0.5 else "neutral", look=(-0.8, 0), flip=True)
        beam(ctx, 600 + k * 160, 600, math.pi + 0.2, 500, 0.12)
    water(ctx, t, lvl, speed=140)
    rain(ctx, t, n=60, a=0.12)
    sticker(ctx, "el agua entra", 1500, 200, t, T * 0.35, style="orange", size=70, rot=0.03)

def s03(ctx, t, T):
    underwater(ctx, t, camx=t * 80)
    guide_line(ctx, t, 560, camx=t * 80)
    diver(ctx, 900 + 30 * math.sin(t), 540, 1.0, t, SUIT_Y, ang=0.02, cargo=True)
    sticker(ctx, "¿dormirlos?", 960, 160, t, T * 0.25, style="orange", size=90, rot=-0.04)
    stamp(ctx, "¿UNA LOCURA?", 1500, 880, t, T * 0.6, size=70)

def s04(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    boys_on_ledge(ctx, t, y=640, s=0.36, x0=560, gap=70, expr="neutral")
    draw_text(ctx, "LOS NIÑOS DE LA CUEVA", 960, 200, 92, PAPER, ARCHIVO)
    tag(ctx, "Tham Luang · 2018", 960, 330, t, 0.4, size=46)
    sticker(ctx, "18 días", 1560, 960, t, T * 0.5, style="orange", size=80, rot=0.04)

def s05(ctx, t, T):
    bg_room(ctx, t * 5, wall=(0.30, 0.55, 0.36))
    ctx.rectangle(0, 860, W, 220); rgb(ctx, (0.35, 0.65, 0.35)); ctx.fill()
    for k in range(12):
        x = 330 + (k % 6) * 210; y = 520 + (k // 6) * 200
        BOYS[k].draw(ctx, x, y, 0.40, t + k * 0.5, "happy", arm_l=20 + 10 * math.sin(t * 3 + k), arm_r=-20)
    AKE.draw(ctx, 1640, 600, 0.55, t, "happy", arm_l=120, arm_r=-20)
    tag(ctx, "Ekkapol «Ake», 25 años", 1640, 900, t, 0.8, size=36)
    sticker(ctx, "Mu Pa: Jabalíes Salvajes", 700, 140, t, 0.3, style="orange", size=64, rot=-0.03)
    sticker(ctx, "11 a 16 años", 1500, 160, t, T * 0.45, size=58, rot=0.04)

def s06(ctx, t, T):
    thai_map(ctx, 480, 540, 1.0, t, p=ease(prog(t, 0.5, 2.5)))
    cave_section(ctx, t, flooded=0, labels=False, ruler=False) if False else None
    rrect(ctx, 900, 230, 900, 600, 20); rgb(ctx, (0.10, 0.08, 0.07)); ctx.fill()
    ctx.save(); ctx.rectangle(900, 230, 900, 600); ctx.clip()
    ctx.translate(900, 230); ctx.scale(0.47, 0.56); cave_section(ctx, t, flooded=0, labels=False, ruler=False)
    ctx.restore()
    warn_sign(ctx, 1600, 880, 0.75, t, T * 0.55)
    tag(ctx, "≈ 10 km de túneles", 1250, 200, t, 1.0, size=44)
    sticker(ctx, "Tham Luang", 1150, 960, t, T * 0.3, style="orange", size=70, rot=-0.03)

def s07(ctx, t, T):
    cave_bg(ctx, t, camx=t * 40, warm=True)
    for k in range(6):
        BOYS[k].draw(ctx, 520 + k * 170, 620, 0.42, t + k, "happy", walk=t * 1.1 + k)
        if k % 2 == 0: beam(ctx, 540 + k * 170, 600, 0.1, 500, 0.15)
    calendar("junio", 23, 2018, RED).blit(ctx, 1700, 230, rot=0.05, scale=0.55)
    sticker(ctx, "un cumpleaños", 700, 160, t, T * 0.4, style="orange", size=68, rot=-0.03)
    sticker(ctx, "volver antes de la cena", 1100, 980, t, T * 0.7, size=56, rot=0.02)

def s08(ctx, t, T):
    mountain(ctx, t, rain_on=True, flood=0.7)
    for k in range(5):
        bike(ctx, 300 + k * 110, 930 + (k % 2) * 10, 0.6, [RED, TEAL, MUSTARD, NAVY, GREEN][k], rot=-0.5 + 0.2 * k)
        backpack(ctx, 1350 + k * 90, 950, 0.7, [TEAL, ORANGE, NAVY, RED, GREEN][k])
    for k in range(3):
        PARENTS[k].draw(ctx, 1500 + k * 140, 700, 0.5, t + k, "scared", look=(-1, 0), flip=True)
    tag(ctx, "noche del 23 de junio", 420, 110, t, 0.3, size=42)
    sticker(ctx, "la entrada, inundada", 960, 200, t, T * 0.45, style="orange", size=66, rot=0.02)

def s09(ctx, t, T):
    underwater(ctx, t, camx=t * 40, murk=0.8)
    diver(ctx, 700, 560, 0.9, t, SUIT, ang=0.04)
    rgb(ctx, MUD, 0.55); ctx.paint()
    ctx.new_path(); ctx.arc(860, 520, 140, 0, 6.283); rgb(ctx, (1, 0.95, 0.75), 0.10); ctx.fill()
    tag(ctx, "24 de junio · Navy SEAL", 420, 110, t, 0.3, size=40)
    sticker(ctx, "visibilidad: cero", 1350, 900, t, T * 0.4, style="orange", size=66, rot=-0.03)
    thai_flag(ctx, 1700, 420, 0.8, t)

def s10(ctx, t, T):
    cave_section(ctx, t, flooded=0.6 + 0.4 * math.sin(t * 0.8) ** 2, labels=True, ruler=False)
    rain(ctx, t, n=120, a=0.25)
    for k in range(3):
        x = lerp(200, 700, (t * 0.12 + k * 0.1) % 1)
        ctx.new_path(); ctx.arc(x, lerp(520, 640, (x - 200) / 500.0), 14, 0, 6.283); rgb(ctx, SUIT_Y); ctx.fill()
    sticker(ctx, "otra tormenta", 1500, 200, t, T * 0.3, style="orange", size=66, rot=0.03)
    sticker(ctx, "un laberinto", 600, 980, t, T * 0.6, size=60, rot=-0.02)

def s11(ctx, t, T):
    cave_bg(ctx, t, dark=0.25)
    water(ctx, t, 820, speed=30)
    ledge(ctx, 960, 700)
    boys_on_ledge(ctx, t, y=560, s=0.46, x0=480, gap=90, expr="sad")
    beam(ctx, 400, 560, -0.1, 500, 0.08)
    sticker(ctx, "una repisa de roca", 960, 170, t, T * 0.3, style="orange", size=68, rot=-0.02)
    sticker(ctx, "oscuridad total", 1520, 980, t, T * 0.6, size=58, rot=0.03)

def s12(ctx, t, T):
    cave_bg(ctx, t, dark=0.2)
    water(ctx, t, 840, speed=20)
    ledge(ctx, 960, 720)
    for k in range(8):
        BOYS[k].draw(ctx, 700 + k * 110, 590 + (k % 2) * 10, 0.46, t + k, "eyes_closed", arm_l=60, arm_r=-60)
    AKE.draw(ctx, 520, 560, 0.48, t, "eyes_closed", arm_l=60, arm_r=-60)
    for k in range(5):
        y = 160 + ((t * 120 + k * 90) % 420)
        ctx.new_path(); ctx.arc(1600 + k * 18, y, 8, 0, 6.283); rgb(ctx, (0.65, 0.80, 0.95), 0.9); ctx.fill()
    tag(ctx, "Ake fue monje budista", 520, 900, t, 0.6, size=36)
    sticker(ctx, "meditar", 960, 160, t, T * 0.35, style="orange", size=80, rot=-0.03)
    sticker(ctx, "agua de las paredes", 1500, 980, t, T * 0.6, size=54, rot=0.02)

def s13(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    flags_row(ctx, t, y=200, s=0.75)
    p = ease(prog(t, T * 0.3, T * 0.85))
    big_counter(ctx, 960, 650, f"{int(10000 * p):,}".replace(",", "."), "personas", size=180)
    sticker(ctx, "hasta 10.000", 1560, 940, t, T * 0.7, style="orange", size=62, rot=0.03)
    tag(ctx, "Reino Unido · EE. UU. · Australia · China · Japón", 960, 980, t, 0.8, size=34)

def s14(ctx, t, T):
    mountain(ctx, t, rain_on=True)
    pump(ctx, 560, 960, 1.0, t)
    pump(ctx, 1380, 960, 1.0, t + 0.5)
    hose(ctx, [(960, 830), (760, 860), (440, 860)], t)
    hose(ctx, [(960, 830), (1180, 860), (1500, 860)], t + 0.3)
    p = ease(prog(t, T * 0.3, T * 0.9))
    rrect(ctx, 660, 200, 600, 190, 20); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, f"{int(1000 * p)} millones", 960, 270, 72, INK, ARCHIVO)
    draw_text(ctx, "de litros", 960, 345, 44, INK, RUBIK)
    sticker(ctx, "más de", 600, 190, t, T * 0.25, style="orange", size=50, rot=-0.06)

def s15(ctx, t, T):
    underwater(ctx, t, camx=t * 60)
    guide_line(ctx, t, 620, camx=t * 60)
    diver(ctx, 620, 600, 0.75, t, SUIT_Y, ph=1.0)
    diver(ctx, 1080, 560, 0.75, t, SUIT_Y, ph=2.0)
    d = min(9, 6 + int(t / (T / 4)))
    cal(ctx, d, 1700, 260, 0.5, t, 0.2)
    tag(ctx, "John Volanthen · Rick Stanton", 760, 120, t, 0.4, size=40)
    sticker(ctx, "metro a metro", 900, 960, t, T * 0.5, style="orange", size=64, rot=-0.02)

def s16(ctx, t, T):
    cave_section(ctx, t, flooded=1.0, line=ease(prog(t, 0.2, T * 0.6)), found=t > T * 0.6)
    tag(ctx, "2 de julio · 22:00", 400, 110, t, 0.3, size=42)
    if t > T * 0.6:
        sticker(ctx, "¡aquí están!", 1580, 420, t, T * 0.6, style="orange", size=70, rot=0.04)
    sticker(ctx, "400 m después", 1340, 860, t, T * 0.4, size=50, rot=-0.02)

def s17(ctx, t, T):
    cave_bg(ctx, t, dark=0.1)
    water(ctx, t, 840, speed=20)
    ledge(ctx, 820, 700, 1300)
    boys_on_ledge(ctx, t, y=560, s=0.44, x0=380, gap=84, expr="happy", coach=False, look=(1, 0))
    AKE.draw(ctx, 300, 560, 0.46, t, "happy", look=(1, 0))
    diver(ctx, 1640, 840, 0.7, t, SUIT_Y, ang=math.pi * 0.02, light=False)
    beam(ctx, 1580, 820, math.pi + 0.15, 700, 0.30, 0.3)
    bubble = bubble_sprite("¿Cuántos son?", 44); bubble.blit(ctx, 1550, 600, scale=back(prog(t, 0.6, 1.0)))
    if t > T * 0.35:
        bubble_sprite("¡Trece!", 50).blit(ctx, 760, 380, scale=back(prog(t, T * 0.35, T * 0.35 + 0.4)))
    tag(ctx, "Adul, 14 años, habló en inglés", 760, 960, t, T * 0.55, size=34)
    sticker(ctx, "9 días a oscuras", 1560, 200, t, T * 0.7, style="orange", size=56, rot=0.03)

def s18(ctx, t, T):
    cave_section(ctx, t, flooded=1.0, line=1.0, found=True)
    p = ease(prog(t, T * 0.3, T * 0.9))
    ctx.new_path(); ctx.move_to(*PATH[-1])
    for q in reversed(PATH[:-1]):
        pass
    for k, (a, b) in enumerate(((1, 4), (5, 8))):
        if p > 0.2 + 0.3 * k:
            mx = (PATH[a][0] + PATH[b][0]) / 2; my = (PATH[a][1] + PATH[b][1]) / 2
            draw_text(ctx, "bajo el agua", mx, my - 70, 34, (0.98, 0.85, 0.20), LILITA)
    stamp(ctx, "NO SABEN BUCEAR", 960, 160, t, T * 0.55, size=68)

def s19(ctx, t, T):
    cave_bg(ctx, t, warm=True)
    water(ctx, t, 850, speed=20)
    ledge(ctx, 960, 720)
    boys_on_ledge(ctx, t, y=580, s=0.44, x0=600, gap=82, expr="happy", coach=False)
    for k in range(3):
        SEAL.draw(ctx, 380 + k * 120, 560, 0.48, t + k, "happy", arm_l=30, arm_r=-30)
    DOC.draw(ctx, 1640, 560, 0.48, t, "neutral") if False else Char("medico", outfit=(0.30, 0.45, 0.30), hair=HAIR_DARK, style="short", skirt=False, skin=KSKIN2).draw(ctx, 1640, 560, 0.48, t, "happy")
    for k in range(3):
        rrect(ctx, 820 + k * 120, 930, 90, 60, 8); rgb(ctx, (0.85, 0.75, 0.30)); ctx.fill()
    tag(ctx, "3 de julio", 400, 110, t, 0.3, size=42)
    sticker(ctx, "se quedaron con ellos", 1200, 170, t, T * 0.5, style="orange", size=60, rot=0.02)

def s20(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY_D)
    card_box(ctx, 400, 480, 480, 300, "Esperar\nmeses", MUSTARD, t, 0.4, size=58)
    card_box(ctx, 960, 480, 480, 300, "Perforar\nla montaña", PAPER, t, 1.4, size=58)
    card_box(ctx, 1520, 480, 480, 300, "Bucear\nla salida", (0.65, 0.80, 0.95), t, 2.4, size=58)
    if t > T * 0.7: stamp(ctx, "¿Y EL AIRE?", 960, 860, t, T * 0.7, size=80)

def s21(ctx, t, T):
    cave_bg(ctx, t, dark=0.2)
    p = ease(prog(t, T * 0.3, T * 0.85))
    v = lerp(21, 15, p)
    gauge(ctx, 960, 560, 260, (v - 10) / 15.0, label="oxígeno", color=RED if v < 17 else ORANGE)
    draw_text(ctx, f"{v:.0f} %", 960, 720, 90, PAPER, ARCHIVO)
    tag(ctx, "aire normal: 21 %", 420, 200, t, 0.4, size=42)
    sticker(ctx, "cerca de 15 %", 1520, 900, t, T * 0.7, style="orange", size=64, rot=0.03)
    rain(ctx, t, n=50, a=0.10)

def s22(ctx, t, T):
    rgb(ctx, (0.08, 0.08, 0.10)); ctx.paint()
    spotlight(ctx, 960, 0, width=700, length=1000, alpha=0.12)
    p = max(0.001, back(prog(t, 0.4, 1.0)))
    ctx.save(); ctx.translate(960, 520); ctx.scale(p, p)
    for k in range(3):
        rrect(ctx, -170 + k * 120, -150, 90, 300, 40); rgb(ctx, (0.75, 0.78, 0.82)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT, 0.6); ctx.stroke()
    ctx.restore()
    tag(ctx, "Saman Kunan · 37 años", 960, 860, t, 0.8, size=48)
    tag(ctx, "noche del 5 al 6 de julio", 960, 160, t, 0.3, size=40)
    for k in range(5):
        x = 760 + k * 100 + 6 * math.sin(t + k)
        ctx.new_path(); ctx.arc(x, 980, 10, 0, 6.283); rgb(ctx, (1, 0.85, 0.5), 0.6 + 0.3 * math.sin(t * 3 + k)); ctx.fill()

def s23(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    letter(ctx, 560, 560, 0.9, -0.06, t, p=prog(t, 0.4, T * 0.5))
    letter(ctx, 1360, 560, 0.9, 0.05, t, p=prog(t, T * 0.5, T * 0.9))
    if t > T * 0.85: heart(ctx, 1360, 300, 1.4)
    tag(ctx, "Ake a los padres", 560, 920, t, 0.6, size=40)
    tag(ctx, "los padres a Ake", 1360, 920, t, T * 0.5, size=40)
    sticker(ctx, "«no te culpamos»", 960, 150, t, T * 0.75, style="orange", size=64, rot=-0.02)

def s24(ctx, t, T):
    cave_bg(ctx, t, warm=True)
    water(ctx, t, 860, speed=20)
    DOC.draw(ctx, 700, 600, 0.6, t, "neutral", look=(1, 0))
    Char("challen", outfit=SUIT_Y, hair=HAIR_GRAY, style="short", skirt=False, shoes=SUIT).draw(ctx, 980, 610, 0.58, t + 1, "neutral", look=(1, 0))
    tag(ctx, "Richard Harris · anestesista", 700, 960, t, 0.5, size=36)
    tag(ctx, "Craig Challen · veterinario", 1100, 120, t, 1.0, size=36, rot=0.03)
    for k in range(4):
        BOYS[k].draw(ctx, 1350 + k * 110, 620, 0.36, t + k, "neutral", look=(-1, 0), flip=True)
    sticker(ctx, "una conclusión difícil", 1450, 960, t, T * 0.6, style="orange", size=56, rot=0.02)

def s25(ctx, t, T):
    underwater(ctx, t, camx=t * 30)
    ctx.save(); ctx.translate(0, 0)
    ctx.new_path(); ctx.move_to(0, 380); ctx.line_to(W, 400); ctx.line_to(W, 0); ctx.line_to(0, 0); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    ctx.new_path(); ctx.move_to(0, 720); ctx.line_to(W, 700); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, ROCK_D); ctx.fill()
    ctx.restore()
    diver(ctx, 820, 560, 0.8, t, SUIT_Y, cargo=True)
    measure_y = 380
    sticker(ctx, "pánico = peligro", 520, 200, t, T * 0.3, style="orange", size=66, rot=-0.03)
    stamp(ctx, "SEDARLOS", 1450, 880, t, T * 0.7, size=86)

def s26(ctx, t, T):
    bg_plain(ctx, t * 3, 0, (0.20, 0.35, 0.42))
    mask_full(ctx, 420, 520, max(0.001, 1.3 * back(prog(t, 0.3, 0.8))))
    tag(ctx, "máscara de cara completa", 420, 880, t, 0.6, size=36)
    diver(ctx, 1200, 470, 0.9, t, SUIT_Y, cargo=True, light=False)
    tag(ctx, "camilla flotante", 1280, 700, t, T * 0.35, size=36)
    for k in range(4):
        x = 1000 + k * 170
        Char(f"r{k}", outfit=(0.95, 0.55, 0.20), hair=HAIR_DARK, style="short", skirt=False, skin=KSKIN2).draw(ctx, x, 880, 0.34, t + k, "neutral", arm_l=120, arm_r=-120)
    sticker(ctx, "de mano en mano", 1340, 1010, t, T * 0.65, style="orange", size=52, rot=0.02)

def s27(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    DOC.draw(ctx, 520, 560, 0.75, t, "neutral", look=(0.6, 0))
    clock_v = 10
    ctx.new_path(); ctx.arc(1360, 480, 200, 0, 6.283); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    for a_, l in ((math.radians(300), 0.5), (0, 0.8)):
        ctx.new_path(); ctx.move_to(1360, 480); ctx.line_to(1360 + math.sin(a_) * 200 * l, 480 - math.cos(a_) * 200 * l); ctx.set_line_width(12); rgb(ctx, INK); ctx.stroke()
    tag(ctx, "8 de julio · 10:00", 1360, 780, t, 0.6, size=46)
    stamp(ctx, "APROBADO", 1360, 960, t, T * 0.6, size=70, color=GREEN)
    sticker(ctx, "¿y si no todos sobreviven?", 640, 140, t, 0.3, style="orange", size=56, rot=-0.02)

def s28(ctx, t, T):
    underwater(ctx, t, camx=t * 120)
    guide_line(ctx, t, 600, camx=t * 120)
    diver(ctx, 860, 560, 0.9, t, SUIT_Y, cargo=True)
    for k in range(4):
        x = 1500 + k * 80; on = k < 1 + int(t / (T / 4))
        ctx.new_path(); ctx.arc(x, 150, 28, 0, 6.283); rgb(ctx, GREEN if on else GRAY); ctx.fill()
    tag(ctx, "día 1: cuatro chicos", 1620, 230, t, 0.3, size=36)
    sticker(ctx, "horas bajo el agua", 640, 960, t, T * 0.5, style="orange", size=60, rot=-0.02)

def s29(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY_D)
    days = (("8 de julio", 4), ("9 de julio", 4), ("10 de julio", 5))
    for i, (d, n) in enumerate(days):
        x = 400 + i * 560; s = back(prog(t, 0.4 + i * T * 0.22, 0.8 + i * T * 0.22))
        if s <= 0: continue
        ctx.save(); ctx.translate(x, 520); ctx.scale(s, s)
        outline_box(ctx, -230, -260, 460, 520, PAPER, r=22)
        draw_text(ctx, d, 0, -200, 46, INK, LILITA)
        for k in range(n):
            BOYS[(i * 4 + k) % 12].draw(ctx, -150 + (k % 3) * 150, -40 + (k // 3) * 170, 0.26, t + k, "happy") if not (i == 2 and k == 4) else AKE.draw(ctx, 0, 140, 0.30, t, "happy")
        ctx.restore()
    sticker(ctx, "4 + 4 + 5", 960, 960, t, T * 0.75, style="orange", size=80, rot=-0.02)

def s30(ctx, t, T):
    mountain(ctx, t)
    for k in range(13):
        x = 200 + k * 125
        (AKE if k == 12 else BOYS[k]).draw(ctx, x, 760, 0.36, t + k, "happy", arm_l=150, arm_r=-150)
    big_counter(ctx, 960, 220, "13 / 13", "todos fuera", size=150)
    sticker(ctx, "¿milagro, ciencia o qué?", 960, 1000, t, T * 0.5, style="orange", size=60, rot=0.02)

def s31(ctx, t, T):
    if t < T * 0.45:
        hospital(ctx, t)
        sticker(ctx, "recuperación", 960, 160, t, 0.3, style="orange", size=66, rot=-0.02)
    else:
        mountain(ctx, t)
        temple(ctx, 960, 760, 1.0)
        for k in range(6): monk(ctx, 300 + k * 110 + (k >= 3) * 820, 760, 0.38, t, k=k)
        sticker(ctx, "en homenaje a Saman", 960, 1000, t, T * 0.5, style="orange", size=60, rot=0.02)

def s32(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    s = max(0.001, back(prog(t, 0.4, 1.0)))
    ctx.save(); ctx.translate(960, 520); ctx.scale(s, s); ctx.rotate(-0.03)
    rrect(ctx, -380, -240, 760, 480, 20); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-380, -240, 760, 90); rgb(ctx, THAI_B); ctx.fill()
    draw_text(ctx, "CIUDADANÍA", 0, -195, 50, PAPER, ARCHIVO)
    ADUL.draw(ctx, -220, 60, 0.42, t, "happy")
    for i in range(4):
        ctx.rectangle(-60, -80 + i * 60, 360, 14); rgb(ctx, GRAY, 0.6); ctx.fill()
    ctx.restore()
    tag(ctx, "septiembre de 2018", 960, 900, t, 0.8, size=42)
    if t > T * 0.6: stamp(ctx, "TAILANDIA", 1350, 700, t, T * 0.6, size=60, color=THAI_R)
    sticker(ctx, "sin nacionalidad", 480, 160, t, 0.3, style="orange", size=60, rot=-0.04)

def s33(ctx, t, T):
    rgb(ctx, (0.08, 0.08, 0.10)); ctx.paint()
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.12)
    for i, name in enumerate(("Saman Kunan", "Beirut Pakbara")):
        x = 620 + i * 680
        rrect(ctx, x - 260, 380, 520, 260, 18); rgb(ctx, PAPER, 0.92); ctx.fill()
        draw_text(ctx, name, x, 470, 56, INK, LILITA)
        draw_text(ctx, "2018" if i == 0 else "2019", x, 560, 40, GRAY, RUBIK)
        for k in range(3):
            fx = x - 60 + k * 60
            ctx.new_path(); ctx.arc(fx, 720, 10, 0, 6.283); rgb(ctx, (1, 0.85, 0.5), 0.6 + 0.3 * math.sin(t * 3 + k + i)); ctx.fill()
    sticker(ctx, "en su memoria", 960, 900, t, T * 0.5, style="paper", size=58, rot=-0.01)

def s34(ctx, t, T):
    bg_plain(ctx, t * 3, 0, NAVY)
    flags_row(ctx, t, y=180, s=0.6)
    for k in range(10):
        a = math.pi + k * math.pi / 9
        x = 960 + math.cos(a) * 640; y = 820 + math.sin(a) * 260
        [SEAL, VOL, DOC, PARENTS[0], PARENTS[1]][k % 5].draw(ctx, x, y, 0.38, t + k, "happy", arm_l=60, arm_r=-60)
    sticker(ctx, "miles de manos", 960, 600, t, T * 0.3, style="orange", size=72, rot=-0.02)
    sticker(ctx, "lo más arriesgado fue lo más seguro", 960, 1000, t, T * 0.6, size=50, rot=0.01)

def s35(ctx, t, T):
    mountain(ctx, t, rain_on=t < T * 0.5)
    for k in range(6):
        bike(ctx, 380 + k * 120, 935 + (k % 2) * 18, 0.7, [RED, TEAL, MUSTARD, NAVY, GREEN, ORANGE][k], rot=-0.08 + 0.03 * k)
    if t > T * 0.5:
        p = ease(prog(t, T * 0.5, T * 0.95))
        ctx.new_path(); ctx.arc(1700, 180, 90, 0, 6.283); rgb(ctx, (1, 0.85, 0.3), p); ctx.fill()
        for k in range(5):
            BOYS[k].draw(ctx, 1000 + k * 120, 780, 0.36, t + k, "happy", arm_l=150, arm_r=-150, alpha=p)
    tag(ctx, "23 de junio de 2018", 420, 110, t, 0.3, size=44)
    sticker(ctx, "18 días después", 960, 1000, t, T * 0.55, style="orange", size=62, rot=-0.02)

def s36(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    card_box(ctx, 560, 460, 600, 320, "¿Sedarlo y sacarlo\nbajo el agua?", MUSTARD, t, 0.3, size=54)
    card_box(ctx, 1360, 460, 600, 320, "¿Esperar meses\na que baje el agua?", PAPER, t, 1.0, size=54)
    sticker(ctx, "te leo en los comentarios", 960, 860, t, T * 0.5, style="orange", size=62, rot=0.02)

def s37(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    tag(ctx, "Los niños de Tham Luang · 2018", 960, 640, t, 0.2, size=50)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártela", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 38)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
