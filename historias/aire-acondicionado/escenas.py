# Cómo funciona el aire acondicionado (formato explicativo, kit/explicar.py)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char, HAIR_DARK

YEL = (0.99, 0.83, 0.42); TEALBG = (0.55, 0.82, 0.84); PEACH = (0.98, 0.72, 0.58)
MINT = (0.70, 0.88, 0.74); LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96)
ROOM = (0.93, 0.88, 0.78); COPPER = (0.80, 0.50, 0.28)
GUIA = Explicador(acc=ORANGE)
CARRIER = Char("carrier", outfit=(0.25, 0.27, 0.33), hair=HAIR_DARK, style="short", glasses=True, skirt=False, scarf=RED)

# ------------------------------------------------------------ piezas
def coils(ctx, x, y, w, h, hot, t, n=9):
    col = lerp_c((0.55, 0.58, 0.65), HEAT, hot) if hot >= 0 else lerp_c((0.55, 0.58, 0.65), COLD, -hot)
    ctx.new_path()
    for k in range(n):
        yy = y - h / 2 + k * h / (n - 1)
        ctx.move_to(x - w / 2, yy); ctx.line_to(x + w / 2, yy)
    ctx.move_to(x - w / 2, y - h / 2); ctx.line_to(x - w / 2, y + h / 2); ctx.move_to(x + w / 2, y - h / 2); ctx.line_to(x + w / 2, y + h / 2)
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()

def compressor(ctx, x, y, t, buzz=0.0, s=1.0):
    sh = math.sin(t * 60) * 4 * buzz
    outline_box(ctx, x - 90 * s + sh, y - 70 * s, 180 * s, 140 * s, (0.45, 0.48, 0.55), r=40 * s)
    ctx.new_path()
    for k in range(3):
        ctx.move_to(x - 50 * s + sh, y + (-30 + k * 30) * s); ctx.line_to(x + 50 * s + sh, y + (-30 + k * 30) * s)
    ctx.set_line_width(5); rgb(ctx, (0.3, 0.32, 0.38)); ctx.stroke()

def indoor(ctx, x, y, s, t, blow=0.0, warm=False):
    """unidad interior (minisplit) centrada en x,y; blow 0..1 sopla aire"""
    w, h = 560 * s, 180 * s
    outline_box(ctx, x - w / 2, y - h / 2, w, h, WHITE, r=40 * s)
    ctx.new_path(); ctx.move_to(x - w / 2 + 30 * s, y + h / 2 - 40 * s); ctx.line_to(x + w / 2 - 30 * s, y + h / 2 - 40 * s)
    ctx.set_line_width(5); rgb(ctx, OUT, 0.6); ctx.stroke()
    ctx.new_path(); ctx.arc(x + w / 2 - 60 * s, y - h / 2 + 50 * s, 9 * s, 0, 6.283)
    rgb(ctx, (0.3, 0.9, 0.5) if (t % 1.6) < 1.2 else (0.2, 0.5, 0.3)); ctx.fill()
    if blow > 0:
        col = HEAT if warm else COLD
        for k in range(5):
            ph = (t * 0.7 + k / 5) % 1
            xx = x - w / 2 + 70 * s + k * (w - 140 * s) / 4
            ctx.new_path(); ctx.move_to(xx, y + h / 2 + 10 * s)
            for i in range(1, 10):
                ctx.line_to(xx + i * 9 * s + 10 * s * math.sin(i * 0.9 + t * 5 + k), y + h / 2 + 10 * s + i * 22 * s * (0.4 + ph))
            ctx.set_line_width(7 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col, blow * (1 - ph * 0.7)); ctx.stroke()

def outdoor(ctx, x, y, s, t, hot=0.0, spin=1.0):
    """unidad exterior: caja con rejilla y ventilador girando"""
    w, h = 480 * s, 360 * s
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.90, 0.91, 0.93), r=22 * s)
    fx, fy, r = x - 60 * s, y, 130 * s
    ctx.new_path(); ctx.arc(fx, fy, r, 0, 6.283); rgb(ctx, (0.25, 0.27, 0.32)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    a0 = t * 14 * spin
    for k in range(3):
        a = a0 + k * 2.094
        ctx.new_path(); ctx.move_to(fx, fy)
        ctx.curve_to(fx + r * 0.9 * math.cos(a - 0.3), fy + r * 0.9 * math.sin(a - 0.3), fx + r * 0.9 * math.cos(a + 0.4), fy + r * 0.9 * math.sin(a + 0.4), fx, fy)
        rgb(ctx, (0.70, 0.72, 0.78)); ctx.fill()
    ctx.new_path()
    for k in range(-4, 5):
        ctx.move_to(fx - r, fy + k * r / 4.5); ctx.line_to(fx + r, fy + k * r / 4.5)
    ctx.set_line_width(2.5); rgb(ctx, OUT, 0.5); ctx.stroke()
    ctx.new_path(); ctx.arc(fx, fy, 16 * s, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.new_path()
    for k in range(6):
        ctx.move_to(x + 120 * s, y - 120 * s + k * 48 * s); ctx.line_to(x + 200 * s, y - 120 * s + k * 48 * s)
    ctx.set_line_width(6 * s); rgb(ctx, OUT, 0.5); ctx.stroke()
    for (px, py) in ((x - w / 2 + 40 * s, y + h / 2), (x + w / 2 - 70 * s, y + h / 2)):
        ctx.new_path(); ctx.rectangle(px, py, 30 * s, 26 * s); rgb(ctx, OUT); ctx.fill()
    if hot > 0:
        for k in range(3):
            heat_waves(ctx, x - 140 * s + k * 120 * s, y - h / 2 - 20 * s, t + k * 0.37, n=2, h=170 * s, alpha=hot)

def sun(ctx, x, y, r, t):
    ctx.new_path()
    for k in range(12):
        a = k * math.pi / 6 + t * 0.4
        ctx.move_to(x + (r + 20) * math.cos(a), y + (r + 20) * math.sin(a)); ctx.line_to(x + (r + 60) * math.cos(a), y + (r + 60) * math.sin(a))
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, (0.99, 0.70, 0.20)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (1.0, 0.82, 0.25)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()

def wall_scene(ctx, t, wall_x=1000, sky=SKYB, room=ROOM, floor=930):
    """corte de casa: cuarto a la izquierda, calle a la derecha"""
    rgb(ctx, room); ctx.rectangle(0, 0, wall_x, H); ctx.fill()
    rgb(ctx, sky); ctx.rectangle(wall_x, 0, W - wall_x, H); ctx.fill()
    rgb(ctx, tuple(c * 0.85 for c in room)); ctx.rectangle(0, floor, wall_x, H - floor); ctx.fill()
    rgb(ctx, (0.62, 0.66, 0.62)); ctx.rectangle(wall_x, floor, W - wall_x, H - floor); ctx.fill()
    outline_box(ctx, wall_x - 30, -20, 60, H + 40, (0.80, 0.55, 0.42), r=0, lw=6)
    ctx.new_path(); ctx.move_to(0, floor); ctx.line_to(W, floor); ctx.set_line_width(6); rgb(ctx, OUT, 0.85); ctx.stroke()

IN_XY, OUT_XY = (520, 230), (1460, 760)
def pipe_pts():
    return [(IN_XY[0] + 250, IN_XY[1]), (1000, IN_XY[1]), (1000, 520), (1180, 520), (1180, OUT_XY[1] - 120), (OUT_XY[0] - 240, OUT_XY[1] - 120)]

def house(ctx, t, blow=1.0, hot=1.0, flow_p=1.0, warm_in=False, color=None):
    wall_scene(ctx, t)
    sun(ctx, 1720, 150, 70, t)
    pts = pipe_pts()
    if flow_p > 0:
        flow(ctx, pts, t, color or (lambda u: lerp_c(COLD, HEAT, u)), n=12, speed=0.25, r=9, width=12, alpha=flow_p)
    indoor(ctx, IN_XY[0], IN_XY[1], 0.9, t, blow=blow, warm=warm_in)
    outdoor(ctx, OUT_XY[0], OUT_XY[1], 0.85, t, hot=hot)

def phase_color(u):
    if u < 0.25: return COLD
    if u < 0.45: return lerp_c(COLD, HEAT, (u - 0.25) / 0.20)
    if u < 0.75: return HEAT
    return lerp_c(HEAT, COLD, (u - 0.75) / 0.25)

CYCLE = [(560, 300), (1360, 300), (1360, 780), (560, 780)]
CYCLE_LAB = [("evaporador", 0), ("compresor", 1), ("condensador", 2), ("válvula", 3)]
def cycle(ctx, t, T, active=None, t0=0.2, sp=0.35, pts=CYCLE):
    flow(ctx, pts, t, phase_color, n=30, speed=0.15, r=12, width=16, closed=True)
    for i, (lab, _) in enumerate(CYCLE_LAB):
        x, y = pts[i]
        s = back(prog(t, t0 + i * sp, t0 + 0.4 + i * sp))
        if s <= 0: continue
        big = 1.25 if active == i else 1.0
        ctx.new_path(); ctx.arc(x, y, 46 * s * big, 0, 6.283); rgb(ctx, ORANGE if i in (1, 2) else COLD); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, str(i + 1), x, y + 2, 44 * s * big, WHITE, ARCHIVO)
        tag(ctx, lab, x + (-180 if x < 960 else 180), y + (-85 if y < 540 else 85), t, t0 + 0.2 + i * sp, size=38)

def bulb(ctx, x, y, s, glow_a=1.0):
    ctx.new_path(); ctx.arc(x, y, 150 * s, 0, 6.283); rgb(ctx, (1, 0.9, 0.4), 0.25 * glow_a); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, 80 * s, 0, 6.283); rgb(ctx, (1.0, 0.88, 0.40)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, x - 40 * s, y + 70 * s, 80 * s, 70 * s, GRAY, r=10 * s, lw=5)
    ctx.new_path(); ctx.move_to(x - 25 * s, y + 10 * s); ctx.line_to(x - 10 * s, y - 20 * s); ctx.line_to(x + 10 * s, y + 10 * s); ctx.line_to(x + 25 * s, y - 20 * s)
    ctx.set_line_width(5); rgb(ctx, ORANGE); ctx.stroke()

def bolt(ctx, x, y, s, col=MUSTARD):
    ctx.new_path(); ctx.move_to(x + 10 * s, y - 70 * s); ctx.line_to(x - 35 * s, y + 8 * s); ctx.line_to(x - 2 * s, y + 8 * s)
    ctx.line_to(x - 14 * s, y + 70 * s); ctx.line_to(x + 36 * s, y - 14 * s); ctx.line_to(x + 4 * s, y - 14 * s); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()

def heat_ball(ctx, x, y, r, t, ph=0.0):
    rr = r * (1 + 0.06 * math.sin(t * 6 + ph))
    ctx.new_path(); ctx.arc(x, y, rr * 1.5, 0, 6.283); rgb(ctx, HEAT, 0.22); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, rr, 0, 6.283); rgb(ctx, HEAT); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()

def remote(ctx, x, y, s, txt, t, blink=False):
    outline_box(ctx, x - 90 * s, y - 200 * s, 180 * s, 400 * s, (0.95, 0.95, 0.96), r=40 * s)
    outline_box(ctx, x - 65 * s, y - 165 * s, 130 * s, 100 * s, (0.55, 0.78, 0.70), r=12 * s, lw=5)
    if not blink or (t % 0.8) < 0.55:
        draw_text(ctx, txt, x, y - 112 * s, 62 * s, OUT, ARCHIVO)
    for i in range(3):
        for j in range(2):
            ctx.new_path(); ctx.arc(x - 35 * s + j * 70 * s, y - 10 * s + i * 60 * s, 20 * s, 0, 6.283); rgb(ctx, GRAY); ctx.fill()
    ctx.new_path(); ctx.arc(x, y + 160 * s, 24 * s, 0, 6.283); rgb(ctx, RED); ctx.fill()

def globe(ctx, x, y, r, t):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (0.35, 0.62, 0.88)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); ctx.arc(x, y, r, 0, 6.283); ctx.clip()
    off = (t * 30) % (2 * r)
    for k, (dx, dy, rw, rh) in enumerate([(-0.4, -0.3, 0.35, 0.25), (0.3, -0.1, 0.3, 0.45), (-0.2, 0.4, 0.25, 0.2), (0.7, 0.5, 0.2, 0.15)]):
        for sh in (0, -2 * r):
            ctx.save(); ctx.translate(x + dx * r + off + sh, y + dy * r); ctx.scale(rw * r, rh * r); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
            rgb(ctx, GREEN); ctx.fill()
    ctx.restore()

def mini_ac(ctx, x, y, s):
    outline_box(ctx, x - 50 * s, y - 18 * s, 100 * s, 36 * s, WHITE, r=10 * s, lw=4)
    ctx.new_path(); ctx.move_to(x - 36 * s, y + 6 * s); ctx.line_to(x + 36 * s, y + 6 * s); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()

def counter(ctx, x, y, value, label, size=150, color=OUT):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    draw_text(ctx, label, x, y + size * 0.72, size * 0.3, color, RUBIK)

def qmark(ctx, x, y, size, t, ph=0):
    draw_text(ctx, "?", x, y + 8 * math.sin(t * 3 + ph), size, ORANGE, ARCHIVO)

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

def paper_sheet(ctx, x, y, s, wavy, misalign, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-110, -150)
    for i in range(11): ctx.line_to(-110 + i * 22, -150 + wavy * 14 * math.sin(i * 1.3 + t * 3))
    for i in range(15): ctx.line_to(110 + wavy * 14 * math.sin(i * 1.1 + t * 3), -150 + i * 300 / 14)
    for i in range(11): ctx.line_to(110 - i * 22, 150 + wavy * 14 * math.sin(i * 1.4 + t * 3))
    ctx.close_path(); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k, (col, dx, dy) in enumerate([((0.2, 0.75, 0.85), -1, 0), ((0.9, 0.25, 0.55), 1, 0.5), ((0.98, 0.85, 0.2), 0, -1)]):
        ctx.new_path(); ctx.arc(dx * 26 * misalign, -20 + dy * 26 * misalign, 60, 0, 6.283); rgb(ctx, col, 0.65); ctx.fill()
    ctx.restore()

def person(ctx, x, y, s, col):
    human_silhouette(ctx, x, y, 180 * s, col)

def droplet(ctx, x, y, r, col=COLD):
    ctx.new_path(); ctx.move_to(x, y - r * 1.8); ctx.curve_to(x + r * 1.1, y - r * 0.4, x + r, y + r, x, y + r)
    ctx.curve_to(x - r, y + r, x - r * 1.1, y - r * 0.4, x, y - r * 1.8); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    wall_scene(ctx, t, wall_x=360, sky=(0.99, 0.80, 0.50))
    sun(ctx, 1720, 160, 80, t)
    outdoor(ctx, 1000, 640, 1.15, t, hot=ease(prog(t, 0.6, 2.0)))
    p = ease(prog(t, 1.0, 2.4))
    GUIA.draw(ctx, 1560, 690, 1.0, t, mood="surprised" if t > 2.6 else "neutral", look=(-1, 0), arm_l=lerp(20, 95, p), sweat=t > 2.6, flip=True)
    tag(ctx, "pleno verano", 1660, 360, t, 0.3, size=40)
    sticker(ctx, "¡aire caliente!", 1000, 250, t, T * 0.25, style="orange", size=80, rot=-0.04)
    sticker(ctx, "no es una falla", 640, 960, t, T * 0.6, size=62, rot=0.03)

def s02(ctx, t, T):
    house(ctx, t, blow=1.0, hot=1.0, flow_p=ease(prog(t, 0.5, 1.5)))
    cold_flakes(ctx, 520, 520, t, n=8, spread=200)
    stamp(ctx, "NO FABRICA FRÍO", 520, 700, t, T * 0.15, size=74, rot=-0.08)
    sticker(ctx, "mueve el calor", 1500, 400, t, T * 0.55, style="orange", size=76, rot=0.04)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC, floor=940)
    card_box(ctx, 1150, 470, 560, 380, "¿Para qué\nse inventó?", PAPER, t, 0.3, size=78)
    for k, (qx, qy) in enumerate([(820, 250), (1500, 230), (1560, 700), (800, 720)]):
        if t > 0.6 + k * 0.2: qmark(ctx, qx, qy, 110, t, k)
    GUIA.draw(ctx, 380, 700, 1.05, t, mood="think", look=(1, -0.4), arm_r=-140)
    sticker(ctx, "quédate hasta el final", 1150, 850, t, T * 0.4, style="orange", size=66, rot=-0.03)

def s04(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    draw_text(ctx, "¿CÓMO FUNCIONA?", 960, 230 + (1 - back(prog(t, 0.1, 0.6))) * -300, 120, OUT, ARCHIVO)
    step_cards(ctx, ["evaporador", "compresor", "condensador", "válvula"], 465, 560, t, 0.6, gap=330, w=300)
    active = int((t * 1.2) % 4) if t > 2.0 else None
    for i in range(4):
        if active == i:
            ctx.new_path(); ctx.arc(465 + i * 330, 690, 14, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
    sticker(ctx, "pieza por pieza", 960, 870, t, T * 0.45, style="orange", size=78, rot=0.03)

def s05(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    outline_box(ctx, 260, 360, 420, 360, HEAT, r=30)
    outline_box(ctx, 1240, 360, 420, 360, COLD, r=30)
    draw_text(ctx, "CALIENTE", 470, 790, 56, OUT, LILITA); draw_text(ctx, "FRÍO", 1450, 790, 56, OUT, LILITA)
    flow(ctx, [(690, 540), (1230, 540)], t, lambda u: lerp_c(HEAT, COLD, u), n=8, speed=0.35, r=16, width=0, tube=False, alpha=ease(prog(t, 0.6, 1.2)))
    p = ease(prog(t, 0.5, 1.2))
    ctx.new_path(); ctx.move_to(720, 450); ctx.line_to(720 + 470 * p, 450); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
    if p > 0.95:
        ctx.new_path(); ctx.move_to(1190, 450); ctx.line_to(1160, 425); ctx.line_to(1160, 475); ctx.close_path(); ctx.fill()
    if t > T * 0.6:
        tag(ctx, "nunca al revés (solo)", 960, 680, t, T * 0.6, size=40)
    sticker(ctx, "el frío no existe", 960, 180, t, T * 0.15, style="orange", size=80, rot=-0.03)

def s06(ctx, t, T):
    bg_warm(ctx, PEACH, floor=900)
    # rampa: cuarto fresco (abajo) -> calle caliente (arriba)
    ctx.new_path(); ctx.move_to(500, 900); ctx.line_to(1600, 420); ctx.line_to(1600, 900); ctx.close_path()
    rgb(ctx, (0.92, 0.62, 0.48)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    tag(ctx, "cuarto fresco", 430, 980, t, 0.3, size=36)
    tag(ctx, "calle caliente", 1650, 360, t, 0.5, size=36)
    p = ease_io(prog(t, 1.0, T - 1.0)) * 0.75
    bx = lerp(600, 1500, p)
    by = 900 - (bx - 500) * (480 / 1100) - 70
    heat_ball(ctx, bx, by, 60, t)
    GUIA.draw(ctx, bx - 150, by - 40, 0.75, t, mood="angry", look=(1, -0.3), arm_r=-95, arm_l=-60, walk=t, sweat=True)
    sticker(ctx, "hay que empujarlo", 760, 230, t, T * 0.4, size=70, rot=-0.03)
    sticker(ctx, "cuesta energía", 1250, 1000, t, T * 0.65, style="orange", size=64, rot=0.03)
    bolt(ctx, 1150, 560 + bob(t), 0.9)

def s07(ctx, t, T):
    house(ctx, t, blow=0.6, hot=0.0, flow_p=ease(prog(t, T * 0.55, T * 0.7)), color=COPPER)
    callout(ctx, IN_XY[0], IN_XY[1] + 80, 520, 560, "unidad interior", t, T * 0.15, size=40, color=COLD)
    callout(ctx, OUT_XY[0] + 100, OUT_XY[1] - 140, 1600, 440, "unidad exterior", t, T * 0.35, size=40)
    callout(ctx, 1180, 600, 1180, 300, "tubos de cobre", t, T * 0.6, size=36, color=COPPER)
    sticker(ctx, "minisplit", 300, 780, t, T * 0.25, style="orange", size=76, rot=-0.04)

def s08(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    pts = [(480, 300), (1440, 300), (1440, 800), (480, 800)]
    flow(ctx, pts, t, COLD, n=26, speed=0.12, r=12, width=22, closed=True)
    s = back(prog(t, 0.8, 1.3))
    if s > 0:
        ctx.save(); ctx.translate(960, 550); ctx.scale(s, s)
        ctx.new_path(); ctx.arc(0, 0, 170, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
        droplet(ctx, 0, 20 + bob(t, a=6), 60)
        ctx.new_path(); ctx.move_to(120, 120); ctx.line_to(220, 220); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, WOOD_D); ctx.stroke()
        ctx.restore()
    tag(ctx, "refrigerante", 960, 860, t, T * 0.3, size=46)
    sticker(ctx, "circuito cerrado", 960, 170, t, T * 0.5, style="orange", size=74)
    sticker(ctx, "un superpoder", 1580, 960, t, T * 0.7, size=56, rot=0.04)

def s09(ctx, t, T):
    bg_warm(ctx, (0.80, 0.90, 0.98), floor=None)
    thermometer(ctx, 360, 500, lerp(22, -50, ease(prog(t, 0.4, 2.2))), vmin=-60, vmax=40, h=520)
    # olla burbujeando
    outline_box(ctx, 800, 520, 420, 300, GRAY, r=30)
    ctx.new_path(); ctx.rectangle(820, 540, 380, 90); rgb(ctx, (0.6, 0.85, 0.98)); ctx.fill()
    for k in range(8):
        ph = (t * 0.9 + k / 8) % 1
        ctx.new_path(); ctx.arc(840 + k * 48, 620 - ph * 260, 12 + 8 * ph, 0, 6.283); rgb(ctx, (0.7, 0.9, 1.0), 1 - ph); ctx.fill()
    cold_flakes(ctx, 1010, 380, t, n=6, spread=160)
    tag(ctx, "hierve a unos -50 °C", 1010, 880, t, T * 0.25, size=44)
    GUIA.draw(ctx, 1560, 680, 0.95, t, mood="surprised", look=(-1, 0), arm_l=40, flip=True)
    sticker(ctx, "tu cuarto = un horno", 1500, 250, t, T * 0.55, style="orange", size=62, rot=0.04)

def s10(ctx, t, T):
    bg_warm(ctx, SKYB, floor=900)
    ctx.new_path(); ctx.rectangle(0, 900, 900, 180); rgb(ctx, (0.30, 0.65, 0.90)); ctx.fill()
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        x = 470 + (k - 2.5) * 50
        ctx.new_path(); ctx.move_to(x, 560 - ph * 220)
        for i in range(1, 6): ctx.line_to(x + 12 * math.sin(i + t * 4 + k), 560 - ph * 220 - i * 16)
        ctx.set_line_width(5); rgb(ctx, WHITE, 1 - ph); ctx.stroke()
    GUIA.draw(ctx, 470, 640, 1.0, t, mood="scared" if t > T * 0.35 else "neutral", arm_l=40, arm_r=40)
    cold_flakes(ctx, 470, 700, t, n=5, spread=150, alpha=prog(t, T * 0.3, T * 0.4))
    # gota -> vapor
    droplet(ctx, 1150, 560, 46)
    ctx.new_path(); ctx.move_to(1240, 540); ctx.line_to(1380, 540); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(1400, 540); ctx.line_to(1370, 515); ctx.line_to(1370, 565); ctx.close_path(); ctx.fill()
    for k in range(3):
        ctx.new_path(); ctx.arc(1480 + k * 40, 540 - 20 * math.sin(t * 3 + k), 20, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    heat_ball(ctx, 1300, 720, 30, t)
    tag(ctx, "roba calor", 1300, 820, t, T * 0.25, size=40)
    sticker(ctx, "evaporar enfría", 1300, 230, t, T * 0.5, style="orange", size=72, rot=-0.03)

def s11(ctx, t, T):
    bg_warm(ctx, ROOM, floor=None)
    indoor(ctx, 960, 420, 2.0, t)
    def inner(c):
        rgb(c, (0.85, 0.94, 0.99)); c.paint()
        coils(c, 960, 420, 900, 230, -ease(prog(t, 1.2, 2.2)), t, n=12)
    reveal(ctx, 960, 420, 1000, 300, prog(t, 0.5, 1.4), inner)
    callout(ctx, 1300, 420, 1500, 750, "evaporador", t, T * 0.3, size=48, color=COLD)
    tag(ctx, "pieza 1", 420, 750, t, T * 0.15, size=48)
    sticker(ctx, "frío y a baja presión", 760, 900, t, T * 0.55, style="orange", size=62, rot=-0.03)

def s12(ctx, t, T):
    bg_warm(ctx, ROOM, floor=950)
    indoor(ctx, 760, 260, 1.3, t, blow=1.0)
    flow(ctx, [(160, 160), (380, 160)], t, HEAT, n=4, speed=0.5, r=14, width=0, tube=False)
    tag(ctx, "aire tibio", 270, 100, t, 0.4, size=34)
    GUIA.draw(ctx, 1000, 700, 1.0, t, mood="happy" if t > T * 0.4 else "neutral", look=(-0.5, -1), arm_l=-140, arm_r=30)
    cold_flakes(ctx, 900, 520, t, n=6, spread=140)
    sticker(ctx, "se roba el calor", 1550, 300, t, T * 0.25, size=66, rot=0.04)
    sticker(ctx, "aire fresco", 1550, 560, t, T * 0.55, style="orange", size=72, rot=-0.03)

def s13(ctx, t, T):
    wall_scene(ctx, t, wall_x=980)
    pts = [(200, 540), (1700, 540)]
    flow(ctx, pts, t, HEAT, n=10, speed=0.18, r=16, width=40)
    indoor(ctx, 320, 260, 0.7, t, blow=0.5)
    tag(ctx, "gas con el calor", 600, 460, t, T * 0.2, size=40)
    stamp(ctx, "NO DESAPARECE", 960, 790, t, T * 0.35, size=80, rot=-0.06)
    sticker(ctx, "rumbo a la calle", 1450, 330, t, T * 0.6, style="orange", size=66, rot=0.04)

def s14(ctx, t, T):
    bg_warm(ctx, PEACH, floor=950)
    outdoor(ctx, 960, 560, 1.6, t)
    def inner(c):
        rgb(c, (0.88, 0.89, 0.92)); c.paint()
        compressor(c, 960, 600, t, buzz=1.0, s=1.6)
        for k in range(3):
            a = (t * 1.5 + k / 3) % 1
            c.new_path(); c.arc(960, 600, 170 + a * 120, -0.7, 0.7); c.set_line_width(6); rgb(c, OUT, 0.6 * (1 - a)); c.stroke()
            c.new_path(); c.arc(960, 600, 170 + a * 120, math.pi - 0.7, math.pi + 0.7); c.stroke()
    reveal(ctx, 960, 560, 700, 520, prog(t, 0.5, 1.3), inner)
    callout(ctx, 1060, 520, 1550, 260, "compresor", t, T * 0.25, size=50)
    tag(ctx, "pieza 2", 380, 260, t, T * 0.1, size=48)
    sticker(ctx, "el corazón", 400, 860, t, T * 0.45, style="orange", size=76, rot=-0.04)
    sticker(ctx, "zumbido", 1560, 860, t, T * 0.7, size=60, rot=0.05)

def s15(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    cx, top, bot = 760, 220, 860
    p = 0.5 + 0.5 * math.sin(t * 1.4 - 1.5) if t > 0.6 else 0
    py = lerp(top + 40, 600, p)
    outline_box(ctx, cx - 220, top, 440, bot - top, (0.90, 0.92, 0.95), r=24)
    rnd = random.Random(5)
    for k in range(26):
        sp = 1 + 3 * p
        bx = cx - 190 + (rnd.random() * 380 + t * 60 * sp * (1 if k % 2 else -1)) % 380
        by = py + 40 + (rnd.random() * (bot - py - 80) + t * 50 * sp) % max(10, bot - py - 80)
        ctx.new_path(); ctx.arc(bx, by, 14, 0, 6.283); rgb(ctx, lerp_c(COLD, HEAT, p)); ctx.fill()
    outline_box(ctx, cx - 210, py - 40, 420, 40, GRAY, r=8)
    outline_box(ctx, cx - 25, py - 300, 50, 260, (0.70, 0.72, 0.78), r=10, lw=5)
    gauge(ctx, 1450, 520, 150, p, "presión", color=HEAT)
    tag(ctx, "más apretado = más caliente", 1450, 760, t, T * 0.4, size=38)
    sticker(ctx, "aprieta el gas", 1450, 200, t, T * 0.15, style="orange", size=76, rot=0.03)

def s16(ctx, t, T):
    bg_warm(ctx, YEL, floor=880)
    def column(x, hgt, col, lab):
        outline_box(ctx, x - 90, 880 - hgt, 180, hgt, col, r=14)
        draw_text(ctx, lab, x, 940, 52, OUT, LILITA)
    column(620, 380, (0.98, 0.62, 0.40), "calle")
    g = lerp(150, 620, ease(prog(t, 0.4, 2.0)))
    column(1300, g, HEAT, "gas")
    if g > 400:
        flow(ctx, [(1210, 880 - g + 60), (720, 880 - 380 - 60)], t, HEAT, n=5, speed=0.45, r=14, width=0, tube=False, alpha=prog(g, 400, 500))
        tag(ctx, "el calor sale solo", 960, 220, t, 2.0, size=42)
    sticker(ctx, "el truco", 300, 200, t, T * 0.1, style="orange", size=80, rot=-0.05)
    sticker(ctx, "le da la vuelta", 1600, 180, t, T * 0.6, size=62, rot=0.04)

def s17(ctx, t, T):
    bg_warm(ctx, (0.99, 0.80, 0.50), floor=950)
    outdoor(ctx, 960, 560, 1.6, t, hot=ease(prog(t, 1.0, 2.0)))
    def inner(c):
        rgb(c, (0.88, 0.89, 0.92)); c.paint()
        coils(c, 960, 560, 560, 400, ease(prog(t, 0.5, 1.5)), t, n=10)
        for k in range(8):
            ph = (t * 0.4 + k / 8) % 1
            c.new_path(); c.arc(lerp(700, 1220, ph), 380 + k * 50, 13, 0, 6.283); rgb(c, lerp_c(HEAT, COLD, ph)); c.fill()
    reveal(ctx, 960, 560, 700, 520, prog(t, 0.4, 1.2), inner)
    callout(ctx, 1200, 400, 1580, 230, "condensador", t, T * 0.2, size=48, color=HEAT)
    tag(ctx, "pieza 3", 380, 230, t, T * 0.1, size=48)
    sticker(ctx, "suelta el calor", 380, 860, t, T * 0.45, style="orange", size=66, rot=-0.04)
    sticker(ctx, "vuelve a ser líquido", 1540, 880, t, T * 0.7, size=56, rot=0.04)

def s18(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    card_box(ctx, 380, 470, 440, 300, "calor de\ntu cuarto", (0.98, 0.70, 0.55), t, 0.3, size=56)
    if t > 0.9: draw_text(ctx, "+", 700, 480, 140, OUT, ARCHIVO)
    card_box(ctx, 1020, 470, 440, 300, "energía del\ncompresor", (0.99, 0.85, 0.45), t, 1.0, size=56)
    if t > 1.6: draw_text(ctx, "=", 1340, 480, 140, OUT, ARCHIVO)
    s = back(prog(t, 1.8, 2.3))
    if s > 0:
        ctx.save(); ctx.translate(1640, 480); ctx.scale(s, s)
        outdoor(ctx, 0, 0, 0.55, t, hot=1.0); ctx.restore()
    bolt(ctx, 1020, 290, 0.6)
    sticker(ctx, "¡esa es la respuesta!", 960, 860, t, T * 0.55, style="orange", size=76, rot=-0.03)

def s19(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    y = 560
    ctx.new_path(); ctx.move_to(100, y - 70); ctx.line_to(860, y - 70); ctx.line_to(940, y - 12); ctx.line_to(980, y - 12); ctx.line_to(1060, y - 70)
    ctx.line_to(1820, y - 70); ctx.line_to(1820, y + 70); ctx.line_to(1060, y + 70); ctx.line_to(980, y + 12); ctx.line_to(940, y + 12); ctx.line_to(860, y + 70); ctx.line_to(100, y + 70); ctx.close_path()
    rgb(ctx, (0.88, 0.88, 0.90)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    for k in range(18):
        ph = (t * 0.25 + k / 18) % 1
        x = lerp(130, 1790, ph)
        if x < 900:
            yy = y - 40 + (k % 4) * 27
            col = HEAT; r = 13
        else:
            yy = y + 55 * math.sin(k * 2.1 + t)
            col = COLD; r = 11
        ctx.new_path(); ctx.arc(x, yy, r, 0, 6.283); rgb(ctx, col); ctx.fill()
    cold_flakes(ctx, 1450, 380, t, n=6, spread=250)
    callout(ctx, 960, y - 14, 960, 260, "válvula de expansión", t, T * 0.2, size=48)
    tag(ctx, "pieza 4", 260, 280, t, T * 0.1, size=48)
    tag(ctx, "alta presión", 450, 720, t, T * 0.35, size=38)
    tag(ctx, "baja presión", 1450, 720, t, T * 0.45, size=38)
    sticker(ctx, "¡se enfría de golpe!", 1400, 900, t, T * 0.6, style="orange", size=66, rot=0.03)

def s20(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    active = int(prog(t, 2.0, T) * 4 * 1.5) % 4 if t > 2.0 else None
    cycle(ctx, t, T, active=active, t0=0.2, sp=0.4)
    sticker(ctx, "una y otra vez", 960, 540, t, T * 0.5, style="orange", size=84, rot=0.03 * math.sin(t * 2))

def s21(ctx, t, T):
    bg_warm(ctx, ROOM, floor=950)
    coils(ctx, 600, 420, 520, 360, -1.0, t, n=9)
    rnd = random.Random(7)
    for k in range(14):
        x = 600 - 240 + rnd.random() * 480; y0 = 260 + rnd.random() * 300
        ph = (t * 0.35 + rnd.random()) % 1
        droplet(ctx, x, y0 + ph * ph * 380, 6 + 6 * min(1, ph * 3))
    ctx.new_path(); ctx.move_to(860, 600); ctx.curve_to(900, 750, 860, 820, 900, 900); ctx.set_line_width(14); rgb(ctx, OUT); ctx.stroke()
    ph = (t * 0.9) % 1
    droplet(ctx, 900, 910 + ph * 30, 12)
    # vaso con agua helada
    gx, gy = 1400, 640
    ctx.new_path(); ctx.move_to(gx - 120, gy - 200); ctx.line_to(gx - 95, gy + 200); ctx.line_to(gx + 95, gy + 200); ctx.line_to(gx + 120, gy - 200); ctx.close_path()
    rgb(ctx, (0.80, 0.92, 0.99)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(3):
        outline_box(ctx, gx - 80 + k * 45, gy - 120 + (k % 2) * 60, 60, 60, WHITE, r=8, lw=4)
    for k in range(7):
        droplet(ctx, gx - 125 + (k % 2) * 250 + (k % 2 and -6 or 6), gy - 140 + k * 45, 8)
    sticker(ctx, "también seca el aire", 600, 160, t, T * 0.3, style="orange", size=66, rot=-0.03)
    sticker(ctx, "gotea", 1450, 220, t, T * 0.6, size=62, rot=0.05)

def s22(ctx, t, T):
    bg_dark(ctx, t)
    s = back(prog(t, 0.3, 0.8))
    ctx.save(); ctx.translate(960, 420); ctx.scale(s, s)
    counter(ctx, 0, 0, "1 TONELADA", "de refrigeración", size=160, color=PAPER)
    ctx.restore()
    if t > 1.4:
        draw_text(ctx, "=", 960, 700, 110, MUSTARD, ARCHIVO)
        n = int(12000 * ease(prog(t, 1.6, 3.0)))
        draw_text(ctx, f"{n:,}".replace(",", ".") + " BTU por hora", 960, 860, 90, PAPER, ARCHIVO)
    sticker(ctx, "¿toneladas?", 1600, 180, t, T * 0.5, style="orange", size=70, rot=0.05)

def s23(ctx, t, T):
    bg_warm(ctx, SKYB, floor=920)
    m = ease_io(prog(t, 1.0, T - 0.5))
    hgt = lerp(420, 60, m)
    outline_box(ctx, 380, 920 - hgt, 560, hgt, (0.85, 0.95, 1.0), r=18)
    ctx.new_path()
    ctx.save(); ctx.translate(660, 940); ctx.scale(1, 0.12); ctx.arc(0, 0, 300 + 200 * m, 0, 6.283); ctx.restore()
    rgb(ctx, (0.55, 0.80, 0.98), 0.8); ctx.fill()
    tag(ctx, "unos 900 kg de hielo", 660, 360 if hgt > 300 else 760, t, 0.4, size=42)
    # reloj de 24 h
    cx, cy, r = 1420, 470, 190
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r - 20, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(0.001, m)); ctx.close_path(); rgb(ctx, MUSTARD, 0.6); ctx.fill()
    a = -math.pi / 2 + 2 * math.pi * m
    ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "24 h", cx, cy + r + 60, 60, OUT, ARCHIVO)
    sticker(ctx, "en un día", 1420, 120, t, T * 0.35, style="orange", size=74, rot=0.04)

def s24(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    bolt(ctx, 330, 540, 1.6 + 0.1 * math.sin(t * 5))
    tag(ctx, "1 de electricidad", 330, 760, t, 0.3, size=40)
    outdoor(ctx, 900, 540, 0.75, t, hot=0.6)
    for k in range(3):
        s = back(prog(t, 1.2 + k * 0.4, 1.6 + k * 0.4))
        if s > 0: heat_ball(ctx, 1380 + k * 150, 540 + 20 * math.sin(t * 2 + k), 55 * s, t, k)
    tag(ctx, "3 o más de calor movido", 1530, 760, t, 2.4, size=40)
    sticker(ctx, "mueve, no crea", 960, 190, t, T * 0.5, style="orange", size=80, rot=-0.03)

def s25(ctx, t, T):
    bg_warm(ctx, PEACH, floor=930)
    bulb(ctx, 420, 380, 1.3)
    tag(ctx, "unos 100 vatios", 420, 640, t, 0.4, size=44)
    GUIA.draw(ctx, 720, 740, 0.8, t, mood="happy", look=(-1, -0.5), arm_l=-120, arm_r=20)
    n = int(1 + 7 * ease(prog(t, 1.4, T * 0.8)))
    for k in range(n):
        person(ctx, 1000 + (k % 4) * 170, 700 + (k // 4) * 200, 1.0, [GRAY, TEAL, WOOD, RED][k % 4])
    for k in range(3): heat_waves(ctx, 1150 + k * 200, 440, t + k * 0.4, n=2, h=160, alpha=prog(n, 2, 7))
    sticker(ctx, "tu cuerpo calienta", 1260, 200, t, T * 0.25, style="orange", size=70, rot=0.03)

def s26(ctx, t, T):
    bg_warm(ctx, (0.99, 0.78, 0.48), floor=940)
    remote(ctx, 1300, 520, 1.4, "16°", t, blink=True)
    GUIA.draw(ctx, 600, 690, 1.05, t, mood="angry" if t < T * 0.5 else "surprised", look=(1, -0.2), arm_r=-100, sweat=True, walk=max(0, 1.2 - t))
    stamp(ctx, "ERROR", 1300, 180, t, T * 0.55, size=100, rot=-0.1)
    sticker(ctx, "error común", 600, 200, t, T * 0.2, style="orange", size=76, rot=-0.04)

def s27(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    for i, (txt, x) in enumerate((("16°", 520), ("24°", 1400))):
        remote(ctx, x - 230, 420, 0.8, txt, t)
        gauge(ctx, x + 110, 470, 140, 0.55 + 0.02 * math.sin(t * 3 + i), "ritmo", color=COLD)
    tag(ctx, "mismo ritmo", 960, 140, t, 0.5, size=46)
    # consumo
    p = ease(prog(t, 1.4, T))
    for i, (x, amt) in enumerate(((520, 1.0), (1400, 0.45))):
        ctx.new_path(); outline_box(ctx, x - 250, 780, 500, 60, WHITE, r=30, lw=5)
        rrect(ctx, x - 242, 788, 484 * amt * p, 44, 22); rgb(ctx, ORANGE if i == 0 else GREEN); ctx.fill()
        bolt(ctx, x - 300, 810, 0.5)
    tag(ctx, "más tiempo, más luz", 520, 920, t, T * 0.5, size=38)
    sticker(ctx, "no enfría más rápido", 960, 1010, t, T * 0.3, style="orange", size=60, rot=-0.02)

def s28(ctx, t, T):
    house(ctx, t, blow=1.0, hot=0.0, flow_p=1.0, warm_in=True, color=lambda u: lerp_c(HEAT, COLD, u))
    ctx.save(); ctx.rectangle(1000, 0, W, H); ctx.clip()
    rgb(ctx, (0.85, 0.92, 1.0), 0.55); ctx.paint()
    ctx.restore()
    cold_flakes(ctx, 1450, 320, t, n=10, spread=330)
    for k in range(3): heat_waves(ctx, 420 + k * 100, 520, t + k * 0.3, n=2, h=150)
    s = back(prog(t, 0.6, 1.1))
    if s > 0:
        ctx.save(); ctx.translate(1180, 380); ctx.scale(s, s)
        ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        a = t * 2
        ctx.new_path(); ctx.arc(0, 0, 40, a, a + 4.2); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
    tag(ctx, "válvula inversora", 1250, 270, t, 0.9, size=36)
    sticker(ctx, "bomba de calor", 500, 800, t, T * 0.35, style="orange", size=80, rot=-0.03)
    sticker(ctx, "también calienta", 1500, 950, t, T * 0.6, size=58, rot=0.04)

def s29(ctx, t, T):
    bg_dark(ctx, t)
    globe(ctx, 560, 560, 300, t)
    n = int(lerp(6, 22, ease(prog(t, 2.0, T * 0.8))))
    rnd = random.Random(11)
    for k in range(n):
        a = rnd.random() * 6.283; rr = rnd.random() * 230
        mini_ac(ctx, 560 + rr * math.cos(a), 560 + rr * math.sin(a), 0.55)
    v = lerp(1600, 5600, ease(prog(t, 2.0, T * 0.8)))
    counter(ctx, 1380, 420, f"{int(v):,}".replace(",", ".") + " M", "aires acondicionados", size=130, color=PAPER)
    tag(ctx, "hoy: 1.600 millones", 1380, 700, t, 0.4, size=40)
    tag(ctx, "2050: hasta 5.600 millones", 1380, 800, t, T * 0.5, size=40)
    tag(ctx, "Agencia Internacional de Energía", 1380, 960, t, 0.8, size=30)
    sticker(ctx, "más del triple", 560, 140, t, T * 0.6, style="orange", size=70, rot=-0.03)

def s30(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    cx, cy, r = 640, 560, 300
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); rgb(ctx, (0.55, 0.60, 0.72)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    p = ease(prog(t, 0.6, 1.8))
    ctx.new_path(); ctx.move_to(cx + 30 * p, cy - 20 * p); ctx.arc(cx + 30 * p, cy - 20 * p, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.10 * p); ctx.close_path()
    rgb(ctx, ORANGE); ctx.fill_preserve(); rgb(ctx, OUT); ctx.stroke()
    bolt(ctx, cx, cy + 40, 1.2, col=(0.80, 0.82, 0.88))
    counter(ctx, 1420, 430, f"{int(round(10 * p))} %", "de toda la electricidad del mundo", size=180)
    tag(ctx, "aire acondicionado + ventiladores", 1380, 760, t, T * 0.3, size=38)
    sticker(ctx, "cada grado importa", 1380, 940, t, T * 0.6, style="orange", size=66, rot=-0.03)

def s31(ctx, t, T):
    bg_warm(ctx, (0.93, 0.85, 0.70), floor=900)
    tag(ctx, "Brooklyn, Nueva York · 1902", 960, 110, t, 0.2, size=44)
    # imprenta
    outline_box(ctx, 200, 420, 520, 380, (0.40, 0.42, 0.48), r=20)
    for k in range(2):
        ctx.new_path(); ctx.arc(330 + k * 260, 560, 70, 0, 6.283); rgb(ctx, (0.25, 0.27, 0.30)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        a = t * 3 + k
        ctx.new_path(); ctx.move_to(330 + k * 260, 560); ctx.line_to(330 + k * 260 + 60 * math.cos(a), 560 + 60 * math.sin(a)); ctx.set_line_width(8); rgb(ctx, GRAY); ctx.stroke()
    wv = ease(prog(t, 0.8, 2.0))
    paper_sheet(ctx, 1050, 520, 1.2, wv, wv, t)
    paper_sheet(ctx, 1450, 560, 1.0, wv, wv * 0.8, t + 1)
    for k in range(5):
        ph = (t * 0.4 + k / 5) % 1
        droplet(ctx, 900 + k * 160, 300 + 30 * math.sin(t + k), 10 + 4 * ph, (0.55, 0.78, 0.95))
    sticker(ctx, "humedad", 460, 300, t, T * 0.3, style="orange", size=78, rot=-0.04)
    sticker(ctx, "colores movidos", 1250, 900, t, T * 0.6, size=60, rot=0.03)

def s32(ctx, t, T):
    bg_warm(ctx, (0.80, 0.88, 0.96), floor=940)
    outline_box(ctx, 900, 230, 760, 520, (0.22, 0.38, 0.62), r=12)
    ctx.save(); ctx.rectangle(900, 230, 760, 520); ctx.clip()
    p = prog(t, 0.6, 2.4)
    ctx.new_path()
    for k in range(int(9 * p) + 1):
        ctx.move_to(1000, 330 + k * 40); ctx.line_to(1350, 330 + k * 40)
    ctx.set_line_width(5); rgb(ctx, PAPER, 0.9); ctx.stroke()
    ctx.restore()
    if p > 0.6:
        draw_text(ctx, "1902", 1520, 690, 56, PAPER, ARCHIVO)
        flow(ctx, [(1380, 400), (1560, 400), (1560, 560)], t, COLD, n=4, speed=0.4, r=10, width=0, tube=False)
    CARRIER.draw(ctx, 480, 640, 1.05, t, "happy" if t > T * 0.5 else "determined", look=(1, 0), arm_r=-60)
    tag(ctx, "Willis Carrier, 25 años", 480, 160, t, 0.3, size=42)
    paper_sheet(ctx, 1280, 900, 0.5, 0, 0, t)
    sticker(ctx, "para cuidar papel", 1280, 140, t, T * 0.6, style="orange", size=68, rot=0.03)
    stamp(ctx, "NO PERSONAS", 1600, 880, t, T * 0.75, size=60, rot=-0.1)

def s33(ctx, t, T):
    bg_warm(ctx, (0.25, 0.22, 0.35), floor=900)
    outline_box(ctx, 560, 160, 800, 230, (0.75, 0.15, 0.20), r=16)
    for k in range(18):
        on = ((int(t * 6) + k) % 3) != 0
        x = 590 + k * (740 / 17)
        for yy in (180, 370):
            ctx.new_path(); ctx.arc(x, yy, 9, 0, 6.283); rgb(ctx, (1, 0.9, 0.5) if on else (0.5, 0.4, 0.3)); ctx.fill()
    draw_text(ctx, "RIVOLI", 960, 282, 130, (1.0, 0.92, 0.6), ARCHIVO)
    outline_box(ctx, 760, 520, 400, 380, (0.15, 0.18, 0.28), r=8)
    cold_flakes(ctx, 960, 560, t, n=8, spread=170)
    for k in range(5):
        ph = (t * 0.25 + k / 5) % 1
        person(ctx, lerp(200, 900, ph) if k % 2 else lerp(1720, 1020, ph), 900, 1.15, [TEAL, WOOD, MUSTARD, RED, GRAY][k])
    sun(ctx, 1700, 120, 50, t)
    tag(ctx, "Nueva York · 1925", 300, 120, t, 0.3, size=40)
    sticker(ctx, "escapar del calor", 1500, 470, t, T * 0.5, style="orange", size=64, rot=0.04)

def s34(ctx, t, T):
    wall_scene(ctx, t, wall_x=960, sky=(0.99, 0.80, 0.50))
    sun(ctx, 1730, 150, 70, t)
    outdoor(ctx, 1440, 650, 1.0, t, hot=1.0)
    indoor(ctx, 480, 230, 0.8, t, blow=1.0)
    GUIA.draw(ctx, 480, 660, 0.95, t, mood="happy", arm_l=150, arm_r=150)
    cold_flakes(ctx, 480, 450, t, n=6, spread=160)
    sticker(ctx, "el calor de alguien", 1440, 250, t, T * 0.45, style="orange", size=66, rot=0.04)
    sticker(ctx, "que está fresco", 480, 1000, t, T * 0.7, size=58, rot=-0.03)

def s35(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    card_box(ctx, 480, 450, 560, 380, "24 a 26 °C", (0.70, 0.90, 0.72), t, 0.3, size=86)
    card_box(ctx, 1440, 450, 560, 380, "lo más\nfrío posible", (0.70, 0.84, 1.0), t, 0.7, size=78)
    s = back(prog(t, 1.1, 1.5))
    if s > 0:
        ctx.new_path(); ctx.arc(960, 450, 90 * s, 0, 6.283); rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "VS", 960, 455, 70 * s, WHITE, ARCHIVO)
    GUIA.draw(ctx, 960, 780, 0.7, t, mood="think", look=(math.sin(t * 1.5), -0.5), arm_r=-150)
    sticker(ctx, "¿tú qué haces?", 960, 140, t, T * 0.4, style="orange", size=76, rot=-0.03)

def s36(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    GUIA.draw(ctx, 960, 700, 1.1, t, mood="happy", arm_r=-140 + 25 * math.sin(t * 6), arm_l=20)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártelo", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 37)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
