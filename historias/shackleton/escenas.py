# Escenas: Shackleton y el Endurance (ejemplo completo)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
ICE, ICE_D, ICE_B = (0.93, 0.96, 0.98), (0.72, 0.82, 0.90), (0.55, 0.70, 0.82)
SEA, SEA_D = (0.16, 0.30, 0.40), (0.08, 0.17, 0.25)
CAP_RED, CAP_TEAL, CAP_GRAY, CAP_GOLD = (0.70, 0.22, 0.20), (0.25, 0.52, 0.56), (0.55, 0.56, 0.60), (0.82, 0.62, 0.28)

def polar_char(name, outfit, cap, beard=None, scarf=None, skin=SKIN):
    return Char(name, outfit=outfit, hair=HAIR_DARK, style="short", skirt=False, cap=cap, beard=beard, scarf=scarf, skin=skin, shoes=(0.25, 0.18, 0.12))
SHACK = polar_char("shack", (0.24, 0.33, 0.30), CAP_RED, scarf=MUSTARD)
SHACK_B = polar_char("shackb", (0.24, 0.33, 0.30), CAP_RED, beard=HAIR_DARK, scarf=MUSTARD)
WORS = polar_char("wors", (0.22, 0.26, 0.42), CAP_TEAL, beard=HAIR_BROWN)
CREAN = polar_char("crean", (0.46, 0.34, 0.22), CAP_GRAY, beard=HAIR_DARK)
WILD = polar_char("wild", (0.36, 0.40, 0.48), CAP_GOLD, beard=HAIR_GRAY)
HURLEY = polar_char("hurley", (0.52, 0.42, 0.30), (0.20, 0.25, 0.40))
CREW = [polar_char(f"crew{i}", o, c, beard=b) for i, (o, c, b) in enumerate((
    ((0.30, 0.30, 0.35), CAP_TEAL, None), ((0.45, 0.25, 0.22), CAP_GRAY, HAIR_BROWN), ((0.25, 0.35, 0.45), CAP_GOLD, None),
    ((0.40, 0.42, 0.30), CAP_RED, HAIR_DARK), ((0.35, 0.28, 0.40), CAP_TEAL, HAIR_GRAY)))]
PARDO = Char("pardo", outfit=(0.14, 0.18, 0.32), hair=HAIR_DARK, style="short", skirt=False, hat=(0.12, 0.14, 0.24), beard=None, shoes=(0.1, 0.1, 0.1))
MANAGER = Char("manager", outfit=(0.55, 0.50, 0.42), hair=HAIR_BLOND, style="short", skirt=False, beard=HAIR_BLOND)

# ------------------------------------------------------------ objetos polares
def ship(broken=0):
    def d(c):
        hull = (0.14, 0.14, 0.18)
        for mx, mh in ((-150, 360), (0, 400), (150, 330)):
            if broken and mx == 0: mh = 200
            c.rectangle(mx - 7, -mh, 14, mh); rgb(c, WOOD_D); c.fill()
            for k in range(3 if not (broken and mx == 0) else 1):
                yy = -mh + 40 + k * 90; ww = 120 - k * 18
                c.rectangle(mx - ww / 2, yy, ww, 8); c.fill()
                rrect(c, mx - ww / 2 + 6, yy + 6, ww - 12, 22, 10); rgb(c, PAPER, 0.9); c.fill(); rgb(c, WOOD_D)
        if not broken:
            c.move_to(-150, -360); c.line_to(-330, -10); c.move_to(150, -330); c.line_to(300, -20); c.set_line_width(3); rgb(c, INK, 0.6); c.stroke()
        c.rectangle(60, -110, 36, 80); rgb(c, (0.20, 0.20, 0.24)); c.fill()
        c.move_to(-330, -40); c.line_to(320, -40); c.line_to(270, 70); c.curve_to(100, 90, -150, 90, -290, 60); c.close_path(); rgb(c, hull); c.fill()
        c.rectangle(-320, -36, 630, 14); rgb(c, PAPER); c.fill()
        draw_text(c, "ENDURANCE", 120, 20, 30, (0.85, 0.75, 0.40), ARCHIVO)
        c.move_to(-330, -40); c.line_to(-380, -70); c.line_to(-320, -20); c.close_path(); rgb(c, hull); c.fill()
    return sprite(("ship", broken), d, 820, 560)

def floe(w, h, seed, col=ICE):
    rnd = random.Random(seed); n = 9
    pts = [(math.cos(i / n * 6.283) * w / 2 * rnd.uniform(0.8, 1.05), math.sin(i / n * 6.283) * h / 2 * rnd.uniform(0.75, 1.05)) for i in range(n)]
    def d(c):
        c.move_to(pts[0][0], pts[0][1] + 18)
        for p in pts[1:]: c.line_to(p[0], p[1] + 18)
        c.close_path(); rgb(c, ICE_B); c.fill()
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, col); c.fill()
    return sprite(("floe", w, h, seed, col), d, w + 40, h + 60, shadow=(6, 10), blur=8, shadow_alpha=0.3)

def iceberg(seed, s=1.0):
    rnd = random.Random(seed)
    def d(c):
        pts = [(-200, 120), (-170, -20), (-110, -90), (-60, -60), (0, -160), (60, -120), (120, -40), (180, 0), (210, 120)]
        pts = [(x + rnd.uniform(-15, 15), y + rnd.uniform(-15, 15)) for x, y in pts]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, ICE); c.fill()
        c.move_to(0, -150); c.line_to(60, -110); c.line_to(200, 120); c.line_to(40, 120); c.close_path(); rgb(c, ICE_D); c.fill()
    return sprite(("berg", seed), d, 460, 320)

def tent(col=(0.62, 0.58, 0.40)):
    def d(c):
        c.move_to(-110, 70); c.line_to(0, -90); c.line_to(110, 70); c.close_path(); rgb(c, col); c.fill()
        c.move_to(0, -90); c.line_to(110, 70); c.line_to(30, 70); c.close_path(); rgb(c, tuple(x * 0.8 for x in col)); c.fill()
        c.move_to(-20, 70); c.line_to(0, 10); c.line_to(20, 70); c.close_path(); rgb(c, (0.2, 0.2, 0.2)); c.fill()
    return sprite(("tent", col), d, 260, 200)

def lifeboat(name="", col=WOOD):
    def d(c):
        c.move_to(-200, -30); c.line_to(200, -30); c.curve_to(190, 40, 120, 60, 0, 60); c.curve_to(-120, 60, -190, 40, -200, -30); c.close_path(); rgb(c, col); c.fill()
        c.rectangle(-200, -34, 400, 12); rgb(c, WOOD_D); c.fill()
        if name: draw_text(c, name, 0, 18, 24, PAPER, ARCHIVO)
    return sprite(("lboat", name, col), d, 440, 140)

def wave_curl(col=SEA):
    def d(c):
        c.move_to(-300, 200); c.curve_to(-250, 0, -80, -200, 120, -170); c.curve_to(260, -150, 300, -40, 220, 0)
        c.curve_to(160, -60, 60, -60, 40, 20); c.curve_to(20, 100, 200, 180, 300, 200); c.close_path(); rgb(c, col); c.fill()
        c.move_to(120, -170); c.curve_to(260, -150, 300, -40, 220, 0); c.curve_to(240, -80, 200, -130, 120, -150); c.close_path(); rgb(c, PAPER); c.fill()
    return sprite(("wave", col), d, 640, 440)

def sextant():
    def d(c):
        c.move_to(0, -100); c.line_to(-90, 80); c.arc(0, 0, 120, math.pi * 0.62, math.pi * 0.38 + 0.0) if False else None
        c.move_to(0, -110); c.line_to(-95, 70); c.line_to(95, 70); c.close_path(); c.set_line_width(12); rgb(c, MUSTARD); c.stroke()
        c.arc(0, -20, 110, 0.55, math.pi - 0.55); c.set_line_width(14); c.stroke()
        c.rectangle(-8, -120, 16, 30); rgb(c, INK); c.fill()
    return sprite("sextant", d, 260, 260)

def mountains(seed, col=(0.62, 0.68, 0.78), w=2200):
    rnd = random.Random(seed)
    def d(c):
        x = -w / 2; c.move_to(x, 200)
        peaks = []
        while x < w / 2:
            px = x + rnd.uniform(140, 260); py = rnd.uniform(-220, -60); peaks.append((px, py))
            c.line_to(px, py); x = px + rnd.uniform(140, 260); c.line_to(x, rnd.uniform(40, 120))
        c.line_to(w / 2, 200); c.close_path(); rgb(c, col); c.fill()
        for px, py in peaks:
            c.move_to(px, py); c.line_to(px - 60, py + 70); c.line_to(px - 20, py + 55); c.line_to(px + 10, py + 80); c.line_to(px + 55, py + 60); c.close_path(); rgb(c, PAPER); c.fill()
    return sprite(("mtn", seed, col), d, w + 40, 480, shadow=(0, 0), shadow_alpha=0)

def station():
    def d(c):
        for i, (x, w, h, col) in enumerate(((-300, 220, 160, RED), (-50, 260, 200, (0.80, 0.78, 0.70)), (240, 200, 150, RED))):
            c.rectangle(x - w / 2, -h, w, h); rgb(c, col); c.fill()
            c.move_to(x - w / 2 - 10, -h); c.line_to(x, -h - 70); c.line_to(x + w / 2 + 10, -h); c.close_path(); rgb(c, (0.25, 0.25, 0.30)); c.fill()
            for k in range(2): c.rectangle(x - w / 3 + k * w / 3, -h + 40, 34, 40); rgb(c, (0.98, 0.86, 0.5)); c.fill()
        c.rectangle(80, -360, 40, 180); rgb(c, (0.25, 0.25, 0.30)); c.fill()
    return sprite("station", d, 760, 460)

def tug():
    def d(c):
        c.move_to(-260, -20); c.line_to(260, -20); c.line_to(220, 60); c.line_to(-230, 60); c.close_path(); rgb(c, (0.18, 0.20, 0.26)); c.fill()
        c.rectangle(-260, -24, 520, 10); rgb(c, RED); c.fill()
        c.rectangle(-120, -110, 200, 90); rgb(c, PAPER); c.fill()
        for k in range(4): c.rectangle(-100 + k * 45, -90, 30, 26); rgb(c, SKY); c.fill()
        c.rectangle(10, -210, 50, 100); rgb(c, (0.15, 0.15, 0.18)); c.fill(); c.rectangle(10, -200, 50, 14); rgb(c, RED); c.fill()
        c.rectangle(180, -240, 8, 220); rgb(c, WOOD_D); c.fill()
        c.rectangle(188, -240, 90, 30); rgb(c, PAPER); c.fill(); c.rectangle(188, -210, 90, 30); rgb(c, (0.82, 0.12, 0.15)); c.fill()
        c.rectangle(188, -240, 30, 30); rgb(c, (0.10, 0.20, 0.55)); c.fill()
        c.arc(203, -225, 7, 0, 6.283); rgb(c, PAPER); c.fill()
        draw_text(c, "YELCHO", -10, 22, 28, PAPER, ARCHIVO)
    return sprite("tug", d, 600, 340)

def penguin():
    def d(c):
        c.save(); c.scale(0.8, 1); c.arc(0, 0, 40, 0, 6.283); c.restore(); rgb(c, INK); c.fill()
        c.save(); c.translate(0, 8); c.scale(0.55, 0.85); c.arc(0, 0, 36, 0, 6.283); c.restore(); rgb(c, PAPER); c.fill()
        c.arc(0, -36, 22, 0, 6.283); rgb(c, INK); c.fill()
        c.move_to(4, -36); c.line_to(26, -30); c.line_to(4, -28); c.close_path(); rgb(c, MUSTARD); c.fill()
        c.arc(6, -40, 4, 0, 6.283); rgb(c, PAPER); c.fill()
    return sprite("peng", d, 110, 140, shadow=(3, 5), blur=4)

def camera_box():
    def d(c):
        rrect(c, -90, -60, 180, 120, 10); rgb(c, (0.25, 0.22, 0.20)); c.fill()
        c.arc(30, 0, 40, 0, 6.283); rgb(c, INK); c.fill(); c.arc(30, 0, 22, 0, 6.283); rgb(c, SKY, 0.6); c.fill()
        c.rectangle(-60, -90, 50, 30); rgb(c, (0.25, 0.22, 0.20)); c.fill()
        for k in range(3): c.rectangle(-70 + k * 14, 70, 6, 120); rgb(c, WOOD_D); c.fill()
    return sprite("camera", d, 220, 300)

def plate(k=0):
    def d(c):
        c.rectangle(-60, -45, 120, 90); rgb(c, (0.75, 0.82, 0.86), 0.9); c.fill()
        rnd = random.Random(k)
        for _ in range(3):
            c.new_sub_path(); c.arc(rnd.uniform(-40, 40), rnd.uniform(-25, 25), rnd.uniform(10, 26), 0, 6.283)
        rgb(c, (0.35, 0.40, 0.45), 0.6); c.fill()
    return sprite(("plate", k), d, 140, 110, shadow=(3, 5), blur=4)

def glove():
    def d(c):
        rrect(c, -40, -20, 80, 90, 30); rgb(c, CAP_RED); c.fill()
        rrect(c, -46, -70, 60, 70, 28); c.fill(); rrect(c, 20, -40, 34, 50, 16); c.fill()
        c.rectangle(-42, 50, 84, 22); rgb(c, MUSTARD); c.fill()
    return sprite("glove", d, 130, 170)

def antarctica_board():
    def d(c):
        rrect(c, -560, -340, 1120, 680, 16); rgb(c, WOOD_D); c.fill()
        rrect(c, -535, -315, 1070, 630, 8); rgb(c, (0.62, 0.74, 0.82)); c.fill()
        pts = [(-300, -60), (-200, -170), (-40, -200), (120, -160), (300, -150), (420, -40), (380, 120), (220, 220), (0, 240), (-200, 200), (-320, 100), (-260, 20)]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, ICE); c.fill_preserve(); c.set_line_width(4); rgb(c, ICE_B); c.stroke()
        c.move_to(-470, -200); c.line_to(-330, -150); c.line_to(-360, -90); c.close_path(); rgb(c, ICE); c.fill()
        draw_text(c, "ANTÁRTIDA", 60, 40, 44, ICE_B, ARCHIVO)
        draw_text(c, "mar de Weddell", -150, -110, 26, SEA, RUBIK)
        c.arc(-400, -240, 10, 0, 6.283); rgb(c, (0.60, 0.55, 0.50)); c.fill()
        c.save(); c.translate(200, -280); c.scale(2, 1); c.arc(0, 0, 14, 0, 6.283); c.restore(); c.fill()
    return sprite("antboard", d, 1140, 700)

BOARD = {"weddell": (-150, -150), "elefante": (-400, -240), "georgia": (200, -280), "polo": (60, 20), "otro": (300, 150), "inicio": (-200, -170)}
def bp(key, cx, cy, s): x, y = BOARD[key]; return cx + x * s, cy + y * s

def polar_bg(ctx, t, night=False, aurora=False, camx=0.0, bergs=True, ground=True, horizon=700):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    if night: g.add_color_stop_rgb(0, 0.05, 0.07, 0.18); g.add_color_stop_rgb(1, 0.16, 0.20, 0.36)
    else: g.add_color_stop_rgb(0, 0.52, 0.68, 0.82); g.add_color_stop_rgb(1, 0.86, 0.91, 0.95)
    ctx.set_source(g); ctx.paint()
    if night:
        rnd = random.Random(1)
        for i in range(110):
            ctx.new_sub_path(); ctx.arc(rnd.random() * W, rnd.random() * horizon * 0.8, rnd.uniform(1, 2.4), 0, 6.283)
        rgb(ctx, PAPER, 0.7); ctx.fill()
    if aurora:
        for k, col in enumerate(((0.35, 0.95, 0.65), (0.30, 0.80, 0.85), (0.55, 0.95, 0.55))):
            ctx.move_to(-50, 220 + k * 40)
            for i in range(0, W + 100, 60):
                ctx.line_to(i, 200 + k * 40 + 50 * math.sin(i / 260 + t * 0.6 + k))
            for i in range(W + 100, -100, -60):
                ctx.line_to(i, 290 + k * 40 + 50 * math.sin(i / 260 + t * 0.6 + k) + 60 * math.sin(i / 180 + k))
            ctx.close_path(); rgb(ctx, col, 0.16); ctx.fill()
    if bergs:
        for i in range(6):
            iceberg(i).blit(ctx, (i * 380 - camx * 0.25) % (W + 500) - 250, horizon - 70, scale=0.55 + 0.15 * (i % 2), alpha=0.85 if not night else 0.6)
    if ground:
        ctx.rectangle(0, horizon, W, H - horizon); rgb(ctx, ICE_D if not night else (0.45, 0.52, 0.64)); ctx.fill()
        for i in range(10):
            x = (i * 230 - camx * 0.8) % (W + 300) - 150
            ctx.move_to(x, horizon + 40 + i % 3 * 90); ctx.line_to(x + 200, horizon + 50 + i % 3 * 90); ctx.set_line_width(4); rgb(ctx, ICE_B, 0.6); ctx.stroke()

def snow(ctx, t, n=90, a=0.8, wind=40):
    rnd = random.Random(5)
    for i in range(n):
        x = (rnd.random() * W + t * wind * (0.5 + rnd.random())) % W; y = (rnd.random() * H + t * 70 * (0.6 + rnd.random())) % H
        ctx.new_sub_path(); ctx.arc(x, y, rnd.uniform(2, 5), 0, 6.283)
    rgb(ctx, PAPER, a); ctx.fill()

def sea(ctx, t, y=760, rough=1.0, col=SEA):
    ctx.rectangle(0, y, W, H - y); rgb(ctx, col); ctx.fill()
    for row in range(4):
        yy = y + 30 + row * 80; ph = t * (1.2 + row * 0.3) * rough
        ctx.move_to(0, yy)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + 14 * rough * math.sin(x / 90 + ph + row))
        ctx.set_line_width(5); rgb(ctx, PAPER, 0.35); ctx.stroke()

def storm_sea_sky(ctx):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.22, 0.25, 0.30); g.add_color_stop_rgb(1, 0.40, 0.45, 0.50); ctx.set_source(g); ctx.paint()

def shake(t, a): return a * math.sin(t * 41), a * 0.5 * math.cos(t * 37)

def cracks(ctx, x, y, p, seed=1, col=PAPER):
    rnd = random.Random(seed)
    for k in range(5):
        a = rnd.uniform(0, 6.28); L = 140 * p * rnd.uniform(0.6, 1.2)
        ctx.move_to(x, y); xx, yy = x, y
        for j in range(4):
            xx += L / 4 * math.cos(a + rnd.uniform(-0.5, 0.5)); yy += L / 4 * math.sin(a + rnd.uniform(-0.5, 0.5)); ctx.line_to(xx, yy)
        ctx.set_line_width(5); rgb(ctx, col, 0.9); ctx.stroke()

def people_row(ctx, n, x0, y, gap, t, color_fn, scale=0.9, t0=0.0):
    for i in range(n):
        s = back(prog(t, t0 + i * 0.04, t0 + 0.25 + i * 0.04))
        if s > 0: person_icon(color_fn(i)).blit(ctx, x0 + i * gap, y, scale=scale * s)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    polar_bg(ctx, t, night=True, aurora=True)
    sx, sy = shake(t, 6 * (0.5 + 0.5 * math.sin(t * 2)) * prog(t, 0.5, 1.5))
    sq = ease(prog(t, 0.3, T * 0.8))
    ctx.save(); ctx.translate(sx, sy)
    ship().blit(ctx, 960, 640, rot=-0.05 - 0.10 * sq, scale=1.0)
    cracks(ctx, 900, 690, sq, 3)
    for side in (-1, 1):
        for k in range(3):
            floe(420, 160, k * 7 + (side > 0)).blit(ctx, 960 + side * lerp(900, 480, sq) + side * k * 140, 760 + k * 70, rot=side * 0.15)
    ctx.restore()
    snow(ctx, t, 70, 0.6)
    tag(ctx, "1915", 960, 90, t, 0.3, size=50)
    sticker(ctx, "28 hombres", 420, 260, t, T * 0.25, size=90, rot=-0.04)
    sticker(ctx, "nadie sabe dónde están", 1440, 300, t, T * 0.75, style="orange", size=64, rot=0.03)

def s02(ctx, t, T):
    polar_bg(ctx, t, night=True, aurora=True)
    ship().blit(ctx, 1320, 600, rot=-0.15, scale=0.7, alpha=0.9)
    for i, ch in enumerate([SHACK] + CREW[:4]):
        ch.draw(ctx, 260 + i * 150, 820, 0.7, t + i, "sad" if t < T * 0.6 else "determined", look=(1, -0.3))
    snow(ctx, t, 70, 0.6)
    sticker(ctx, "sin forma de pedir ayuda", 700, 220, t, T * 0.1, size=70, rot=-0.03)
    stamp(ctx, "VOLVIERON TODOS", 1300, 900, t, T * 0.78, size=80, color=ORANGE)

def deep_sea(ctx, t, depth_light=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.08, 0.16); g.add_color_stop_rgb(1, 0.01, 0.03, 0.07); ctx.set_source(g); ctx.paint()
    rnd = random.Random(9)
    for i in range(120):
        x = (rnd.random() * W + t * 10) % W; y = (rnd.random() * H - t * 15 * rnd.random()) % H
        ctx.new_sub_path(); ctx.arc(x, y, rnd.uniform(1, 3), 0, 6.283)
    rgb(ctx, PAPER, 0.35); ctx.fill()
    ctx.rectangle(0, 900, W, 180); rgb(ctx, (0.08, 0.10, 0.14)); ctx.fill()

def light_beam(ctx, x, y, tx, ty, a=0.35):
    g = cairo.LinearGradient(x, y, tx, ty); g.add_color_stop_rgba(0, 1, 0.97, 0.8, a); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.02)
    ang = math.atan2(ty - y, tx - x) + math.pi / 2
    ctx.move_to(x, y); ctx.line_to(tx + 300 * math.cos(ang), ty + 300 * math.sin(ang)); ctx.line_to(tx - 300 * math.cos(ang), ty - 300 * math.sin(ang)); ctx.close_path()
    ctx.set_source(g); ctx.fill()

def s03(ctx, t, T):
    deep_sea(ctx, t)
    ship(1).blit(ctx, 1000, 760, rot=0.08, scale=1.0, alpha=0.25 + 0.6 * prog(t, 0.8, T * 0.7))
    lx = lerp(400, 1600, ease_io(prog(t, 0, T)))
    light_beam(ctx, lx, 120, 1000, 760, 0.30)
    rrect(ctx, lx - 60, 80, 120, 70, 20); rgb(ctx, ORANGE); ctx.fill()
    tag(ctx, "3.000 m de profundidad", 960, 100, t, 0.3, size=44)
    stamp(ctx, "INTACTO", 1500, 300, t, T * 0.6, size=90, color=ORANGE)

def s04(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY); spotlight(ctx, 620, 0, width=900, length=1000, alpha=0.2)
    p = back(prog(t, 0.1, 0.5))
    ctx.save(); ctx.translate(620, 540); ctx.rotate(-0.05); ctx.scale(p, p)
    rrect(ctx, -250, -330, 500, 640, 10); rgb(ctx, PAPER); ctx.fill(); ctx.rectangle(-215, -295, 430, 470); rgb(ctx, ICE_D); ctx.fill()
    ctx.rectangle(-215, -295, 430, 470); ctx.clip()
    SHACK.draw(ctx, 0, 40, 1.1, t, "determined")
    ctx.restore()
    if p > 0.6: draw_text(ctx, "Ernest Shackleton", 610, 800, 40, INK, LILITA)
    sticker(ctx, "LA HISTORIA REAL DE", 1320, 380, t, 0.4, size=60)
    sticker(ctx, "SHACKLETON", 1320, 520, t, 0.8, style="orange", size=110, rot=0.02)
    sticker(ctx, "y el Endurance", 1320, 680, t, 1.4, size=64, rot=-0.03)

def s05(ctx, t, T):
    bg_room(ctx, 0, 940); spotlight(ctx, 1080, 0, width=1100, length=960, alpha=0.14)
    s = 0.8; cx, cy = 1180, 500
    antarctica_board().blit(ctx, cx, cy, scale=s * back(prog(t, 0.1, 0.5)))
    pin(ctx, *bp("polo", cx, cy, s), MUSTARD)
    tag(ctx, "Polo Sur: ya conquistado", cx + 60 * s, cy + 100, t, T * 0.15, size=32)
    p = prog(t, T * 0.5, T * 0.9)
    a = bp("weddell", cx, cy, s); b = bp("otro", cx, cy, s)
    for k in range(int(30 * p)):
        u = k / 30; ctx.new_sub_path(); ctx.arc(lerp(a[0], b[0], u), lerp(a[1], b[1], u), 6, 0, 6.283)
    rgb(ctx, RED); ctx.fill()
    SHACK.draw(ctx, 300, 640, 1.0, t, "determined", arm_r=-90)
    sticker(ctx, "cruzarla a pie", 1180, 900, t, T * 0.55, style="orange", size=70)
    tag(ctx, "≈ 2.900 km", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 60, t, T * 0.85, size=40)

def s06(ctx, t, T):
    bg_room(ctx, 0, 900); spotlight(ctx, 760, 0, width=1100, length=920, alpha=0.18)
    ship().blit(ctx, 760, 600, scale=back(prog(t, 0.1, 0.5)) * 1.0 + 0.02 * math.sin(t))
    sticker(ctx, "ENDURANCE", 1480, 300, t, 0.6, style="orange", size=96)
    sticker(ctx, "= resistencia", 1480, 450, t, T * 0.25, size=74)
    tag(ctx, "«Fortitudine vincimus»", 1480, 640, t, T * 0.5, size=40)
    tag(ctx, "con resistencia, venceremos", 1480, 720, t, T * 0.58, size=34, rot=0.03)

def s07(ctx, t, T):
    polar_bg(ctx, t, ground=False, horizon=700, camx=t * 30)
    sea(ctx, t, 700)
    ship().blit(ctx, lerp(300, 1300, prog(t, 0, T)), 660 + 8 * math.sin(t * 1.5), rot=0.02 * math.sin(t * 1.5), scale=0.75)
    tag(ctx, "diciembre 1914 · Georgia del Sur", 960, 90, t, 0.3, size=40)
    people_row(ctx, 28, 330, 960, 46, t, lambda i: ORANGE, 0.55, T * 0.35)
    sticker(ctx, "28 a bordo", 1520, 260, t, T * 0.4, style="orange", size=72)

def s08(ctx, t, T):
    polar_bg(ctx, t, ground=False, horizon=700)
    sea(ctx, t, 700, 0.5)
    sq = ease(prog(t, 0.2, T * 0.75))
    ship().blit(ctx, 960, 650, scale=0.8)
    rnd = random.Random(4)
    for k in range(12):
        side = -1 if k % 2 else 1
        tx = 960 + side * (180 + (k // 2) * 160); ty = 760 + (k % 3) * 70
        sx = tx + side * 900 * (1 - sq)
        floe(rnd.uniform(260, 380), rnd.uniform(90, 140), k).blit(ctx, sx, ty, rot=rnd.uniform(-0.2, 0.2))
    tag(ctx, "enero 1915", 960, 90, t, 0.3, size=44)
    stamp(ctx, "ATRAPADO", 960, 330, t, T * 0.7, size=100)
    sticker(ctx, "como un insecto en ámbar", 960, 980, t, T * 0.82, size=56)

def s09(ctx, t, T):
    polar_bg(ctx, t, night=True, aurora=True)
    ship().blit(ctx, 1450, 600, rot=-0.06, scale=0.6)
    bx = 960 + 260 * math.sin(t * 1.6); by = 900 - abs(math.sin(t * 3.2)) * 120
    for i, ch in enumerate(CREW[:4]):
        x = 600 + i * 230
        ch.draw(ctx, x + 30 * math.sin(t * 1.6 + i), 820, 0.6, t + i, "happy", walk=t * 0.7, look=((bx - x) / 300, 0))
    ctx.arc(bx, by, 22, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
    snow(ctx, t, 60, 0.6)
    tag(ctx, "invierno antártico", 960, 90, t, 0.3, size=44)
    sticker(ctx, "fútbol sobre el hielo", 600, 320, t, T * 0.62, style="orange", size=70)

def s10(ctx, t, T):
    polar_bg(ctx, t, night=True)
    sq = ease(prog(t, 0, T * 0.7))
    sx, sy = shake(t, 9 * (abs(math.sin(t * 2.5)) > 0.85))
    ctx.save(); ctx.translate(sx, sy)
    ship(1 if t > T * 0.55 else 0).blit(ctx, 960, 650 + 30 * sq, rot=-0.10 - 0.18 * sq, scale=0.95)
    cracks(ctx, 880, 700, sq, 5); cracks(ctx, 1080, 680, sq * 0.8, 9)
    for side in (-1, 1):
        floe(520, 200, 30 + side).blit(ctx, 960 + side * lerp(700, 430, sq), 780, rot=side * (0.1 + 0.2 * sq))
    ctx.restore()
    for k in range(3):
        if (t + k * 0.9) % 2.7 < 0.6:
            sticker(ctx, "¡CRAC!", 400 + k * 560, 260 + k * 60, (t + k * 0.9) % 2.7, 0, style="orange", size=80, rot=(-1) ** k * 0.1)
    SHACK.draw(ctx, 260, 820, 0.7, t, "determined", arm_r=-150)
    stamp(ctx, "ABANDONAR EL BARCO", 1300, 950, t, T * 0.72, size=70)

def s11(ctx, t, T):
    polar_bg(ctx, t)
    sk = ease(prog(t, T * 0.55, T * 0.95))
    ctx.save(); ctx.rectangle(0, 0, W, 712); ctx.clip()
    ship(1).blit(ctx, 1350, 560 + 260 * sk, rot=-0.3 - 0.4 * sk, scale=0.45)
    ctx.restore()
    for i, x in enumerate((360, 640, 900)): tent((0.62, 0.58, 0.40) if i % 2 else (0.45, 0.55, 0.42)).blit(ctx, x, 850, scale=1.2)
    CREW[0].draw(ctx, 1120, 860, 0.6, t, "sad", look=(1, -0.3))
    snow(ctx, t, 50, 0.7)
    tag(ctx, "21 de noviembre de 1915", 960, 90, t, T * 0.5, size=44)
    sticker(ctx, "se hundió", 1350, 320, t, T * 0.85, style="orange", size=80)

def s12(ctx, t, T):
    polar_bg(ctx, t)
    for i, x in enumerate((420, 960, 1500)): lifeboat(("JAMES CAIRD", "DUDLEY DOCKER", "STANCOMB WILLS")[i]).blit(ctx, x, 980, scale=0.9)
    SHACK.draw(ctx, 960, 700, 0.95, t, "determined", arm_r=-100 + 20 * math.sin(t * 2))
    for i, ch in enumerate(CREW[:4]):
        ch.draw(ctx, (300, 520, 1400, 1620)[i], 760, 0.7, t + i, "neutral", look=((960 - (300, 520, 1400, 1620)[i]) / 600, 0))
    for i, lab in enumerate(("cocina", "guardia", "botes", "caza")):
        note(1, (PAPER, MUSTARD, SKY, PAPER)[i], 200, 120, lab).blit(ctx, 360 + i * 400, 260, rot=(-1) ** i * 0.06, scale=back(prog(t, T * (0.45 + i * 0.07), T * (0.5 + i * 0.07))))
    sticker(ctx, "el enemigo: el miedo", 960, 100, t, T * 0.2, style="orange", size=70)

def s12b(ctx, t, T):
    polar_bg(ctx, t)
    SHACK.draw(ctx, 620, 720, 1.1, t, "neutral", arm_r=-70)
    HURLEY.draw(ctx, 1300, 720, 1.1, t + 1, "sad" if t < T * 0.6 else "happy", arm_l=60, look=(-1, 0))
    p = ease_io(prog(t, T * 0.35, T * 0.65))
    glove().blit(ctx, lerp(720, 1180, p), 640 - 120 * math.sin(math.pi * p), rot=p * 6.28, scale=0.9)
    snow(ctx, t, 80, 0.8, wind=120)
    sticker(ctx, "le dio sus guantes", 960, 200, t, T * 0.5, style="orange", size=80)

def s12c(ctx, t, T):
    bg_room(ctx, 0, 900, wall=(0.24, 0.30, 0.42))
    spotlight(ctx, 420, 0, width=800, length=900, alpha=0.18)
    HURLEY.draw(ctx, 420, 640, 1.0, t, "sad")
    camera_box().blit(ctx, 650, 720, scale=0.9)
    keep = {3, 11, 18}
    for k in range(24):
        r, c2 = divmod(k, 6); x = 960 + c2 * 145; y = 260 + r * 125
        s = back(prog(t, 0.3 + k * 0.03, 0.5 + k * 0.03))
        gone = prog(t, T * 0.5 + k * 0.04, T * 0.55 + k * 0.04) if k not in keep else 0
        if s > 0:
            plate(k).blit(ctx, x, y + 40 * gone, rot=0.1 * gone, scale=s, alpha=1 - 0.75 * gone)
            if gone > 0.3: cracks(ctx, x, y + 40 * gone, 0.4, k, (0.95, 0.95, 1))
    tag(ctx, "solo poco más de 100", 1320, 820, t, T * 0.62, size=40)
    sticker(ctx, "gracias a esas fotos", 1320, 960, t, T * 0.78, style="orange", size=60)

def s13(ctx, t, T):
    storm_sea_sky(ctx)
    for i in range(5): floe(300, 100, 50 + i, ICE).blit(ctx, (i * 420 - t * 60) % (W + 400) - 200, 740 + (i % 2) * 40)
    sea(ctx, t, 760, 2.0, (0.16, 0.28, 0.36))
    for i, x in enumerate((480, 960, 1440)):
        lifeboat().blit(ctx, x + 20 * math.sin(t + i), 790 + 24 * math.sin(t * 2.2 + i * 1.3), rot=0.12 * math.sin(t * 2.2 + i), scale=0.75)
    rain(ctx, t, 120, 0.25, 30)
    tag(ctx, "abril 1916", 960, 90, t, 0.3, size=44)
    sticker(ctx, "7 días en los botes", 960, 280, t, T * 0.4, style="orange", size=76)

def island(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-700, 120); ctx.line_to(-520, -120); ctx.line_to(-380, -60); ctx.line_to(-200, -260); ctx.line_to(-40, -140); ctx.line_to(140, -300); ctx.line_to(330, -110); ctx.line_to(520, -170); ctx.line_to(720, 120); ctx.close_path(); rgb(ctx, (0.30, 0.30, 0.34)); ctx.fill()
    for px, py in ((-200, -260), (140, -300), (520, -170)):
        ctx.move_to(px, py); ctx.line_to(px - 70, py + 80); ctx.line_to(px + 70, py + 80); ctx.close_path(); rgb(ctx, PAPER); ctx.fill()
    ctx.rectangle(-700, 100, 1400, 60); rgb(ctx, (0.45, 0.42, 0.40)); ctx.fill()
    ctx.restore()

def s14(ctx, t, T):
    polar_bg(ctx, t, ground=False, bergs=False, horizon=760)
    island(ctx, 960, 760, 1.2)
    sea(ctx, t, 900, 0.8)
    for i, x in enumerate((600, 900, 1250)): lifeboat().blit(ctx, x, 880, rot=0.05 * (i - 1), scale=0.6)
    for i, ch in enumerate(CREW[:3]): ch.draw(ctx, 700 + i * 260, 760, 0.55, t + i, "happy" if t < T * 0.55 else "sad")
    tag(ctx, "isla Elefante", 960, 90, t, 0.3, size=44)
    sticker(ctx, "tierra tras 497 días", 960, 230, t, T * 0.3, style="orange", size=76)
    sticker(ctx, "deshabitada", 1500, 360, t, T * 0.7, size=64, rot=0.04)

def s15(ctx, t, T):
    bg_room(ctx, 0, 940); spotlight(ctx, 960, 0, width=1300, length=960, alpha=0.14)
    s = 0.85; cx, cy = 900, 520
    antarctica_board().blit(ctx, cx, cy, scale=s * back(prog(t, 0.1, 0.45)))
    e = bp("elefante", cx, cy, s); g = bp("georgia", cx, cy, s)
    pin(ctx, *e); pin(ctx, *g, TEAL)
    tag(ctx, "isla Elefante", e[0] - 10, e[1] + 60, t, 0.5, size=30); tag(ctx, "Georgia del Sur", g[0] + 60, g[1] - 60, t, 0.7, size=30)
    string(ctx, *e, *g, prog(t, T * 0.55, T * 0.85))
    lifeboat("JAMES CAIRD").blit(ctx, 1560, 700, rot=-0.05, scale=0.9 * back(prog(t, T * 0.3, T * 0.4)))
    tag(ctx, "apenas 7 metros", 1560, 820, t, T * 0.4, size=36)
    sticker(ctx, "1.300 km", 1560, 380, t, T * 0.8, style="orange", size=110)

def s16(ctx, t, T):
    storm_sea_sky(ctx)
    sun = prog(t, T * 0.6, T * 0.7) * (1 - prog(t, T * 0.85, T * 0.95))
    if sun > 0:
        ctx.arc(1500, 220, 70, 0, 6.283); rgb(ctx, (1.0, 0.88, 0.50), sun); ctx.fill()
    wy = 760 - 260 * max(0, math.sin(t * 0.9))
    wave_curl((0.14, 0.26, 0.34)).blit(ctx, 520 + 60 * math.sin(t * 0.9), 640, scale=1.5)
    sea(ctx, t, 820, 2.5, (0.12, 0.24, 0.32))
    lifeboat("JAMES CAIRD").blit(ctx, 960, wy + 60, rot=-0.3 * math.cos(t * 0.9), scale=0.8)
    WORS.draw(ctx, 960, wy - 30, 0.45, t, "determined", arm_r=-140)
    sextant().blit(ctx, 1030, wy - 120, rot=-0.3, scale=0.35 * prog(t, T * 0.55, T * 0.6))
    rain(ctx, t, 160, 0.3, 40)
    sticker(ctx, "16 días", 420, 200, t, T * 0.1, style="orange", size=100)
    tag(ctx, "Frank Worsley · sextante", 1500, 420, t, T * 0.62, size=36)

def s17(ctx, t, T):
    polar_bg(ctx, t, ground=False, bergs=False, horizon=700)
    mountains(3).blit(ctx, 960, 560, scale=1.0)
    ctx.rectangle(0, 700, W, 120); rgb(ctx, ICE_D); ctx.fill()
    sea(ctx, t, 820, 0.8)
    lifeboat("JAMES CAIRD").blit(ctx, 360, 820, rot=0.05, scale=0.6)
    station().blit(ctx, 1700, 690, scale=0.35, alpha=0.9)
    p = prog(t, T * 0.45, T * 0.9)
    for k in range(int(40 * p)):
        u = k / 40; x = lerp(420, 1650, u); y = 700 - 330 * math.sin(math.pi * u) + 40 * math.sin(u * 20)
        ctx.new_sub_path(); ctx.arc(x, y, 6, 0, 6.283)
    rgb(ctx, RED); ctx.fill()
    tag(ctx, "Georgia del Sur · 10 de mayo de 1916", 960, 90, t, 0.3, size=40)
    stamp(ctx, "LADO EQUIVOCADO", 700, 300, t, T * 0.3, size=70)

def s18(ctx, t, T):
    camx = t * 80
    polar_bg(ctx, t, night=t > T * 0.5, bergs=False, ground=False, horizon=900, camx=camx)
    mountains(5, (0.55, 0.60, 0.72)).blit(ctx, 960 - (camx * 0.3) % 400, 560, scale=1.1)
    slide = prog(t, T * 0.65, T)
    ctx.move_to(0, 1000); ctx.line_to(W, 640 if slide > 0 else 760); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, ICE); ctx.fill()
    for i, ch in enumerate((SHACK_B, WORS, CREAN)):
        if slide <= 0:
            ch.draw(ctx, 600 + i * 220, 820 - i * 30, 0.6, t + i, "determined", walk=t * 0.8, look=(1, 0))
        else:
            ch.draw(ctx, lerp(1500, 300, ease_io(slide)) + i * 90, lerp(700, 900, ease_io(slide)) - i * 20, 0.55, t, "scared" if i == 1 else "happy", arm_l=120, arm_r=-120, tilt=0.3)
    snow(ctx, t, 100, 0.8, 90)
    tag(ctx, "≈ 36 horas", 960, 90, t, 0.3, size=44)
    sticker(ctx, "tornillos en las botas", 600, 240, t, T * 0.2, size=66, t1=T * 0.6)
    sticker(ctx, "¡se deslizaron!", 1300, 260, t, T * 0.7, style="orange", size=80)

def s19(ctx, t, T):
    polar_bg(ctx, t, bergs=False, horizon=720)
    mountains(8).blit(ctx, 960, 560, scale=1.0, alpha=0.8)
    station().blit(ctx, 1300, 760, scale=1.0)
    for k in range(5):
        r = 20 + ((t * 30 + k * 30) % 150); ctx.new_sub_path(); ctx.arc(1400 + r * 0.4, 380 - r, 20 + r * 0.2, 0, 6.283); rgb(ctx, PAPER, 0.5 * (1 - r / 170)); ctx.fill()
    for i, ch in enumerate((SHACK_B, WORS, CREAN)):
        dx, _, _ = slide_in(t, 0.2 + i * 0.2, dx=-600)
        ch.draw(ctx, 300 + i * 170 + dx, 860, 0.65, t + i, "neutral", look=(1, 0))
    MANAGER.draw(ctx, 980, 860, 0.7, t, "surprised", look=(-1, 0))
    if T * 0.55 < t: bubble_sprite("¿quién es usted?", 44).blit(ctx, 1080, 520, scale=back(prog(t, T * 0.55, T * 0.62)))
    tag(ctx, "Stromness · 20 de mayo de 1916", 960, 90, t, 0.3, size=40)

def s20(ctx, t, T):
    bg_room(ctx, 0, 940); spotlight(ctx, 960, 0, width=1300, length=960, alpha=0.14)
    s = 0.85; cx, cy = 960, 520
    antarctica_board().blit(ctx, cx, cy, scale=s)
    e = bp("elefante", cx, cy, s); g = bp("georgia", cx, cy, s); pin(ctx, *e); pin(ctx, *g, TEAL)
    for k in range(3):
        p = prog(t, T * (0.3 + k * 0.18), T * (0.42 + k * 0.18))
        mx = lerp(g[0], e[0], 0.7 * p); my = lerp(g[1], e[1], 0.7 * p) + 40 + k * 50
        if p > 0:
            ctx.move_to(g[0], g[1] + 40 + k * 50); ctx.line_to(mx, my); ctx.set_line_width(6); rgb(ctx, ORANGE); ctx.stroke()
        if p >= 1: stamp(ctx, "✗", mx - 10, my, t, T * (0.42 + k * 0.18), size=60) if False else sticker(ctx, "hielo", mx + 70, my, t, T * (0.42 + k * 0.18), size=40)
    tag(ctx, "22 hombres esperando", e[0] + 40, e[1] + 230, t, 0.4, size=34)
    sticker(ctx, "3 intentos fallidos", 960, 960, t, T * 0.85, style="orange", size=70)

def overturned(ctx, x, y, s):
    lifeboat(col=(0.55, 0.35, 0.18)).blit(ctx, x - 120 * s, y, rot=math.pi, scale=s)
    lifeboat(col=(0.60, 0.38, 0.20)).blit(ctx, x + 140 * s, y + 10, rot=math.pi, scale=s)
    ctx.rectangle(x - 360 * s, y + 40 * s, 720 * s, 40 * s); rgb(ctx, (0.35, 0.33, 0.33)); ctx.fill()

def s20b(ctx, t, T):
    polar_bg(ctx, t, bergs=False, ground=False, horizon=760)
    island(ctx, 960, 780, 1.2)
    overturned(ctx, 900, 820, 1.2)
    for k in range(4): penguin().blit(ctx, 1450 + k * 90, 900 + (k % 2) * 30, rot=0.08 * math.sin(t * 3 + k), scale=0.9)
    WILD.draw(ctx, 420, 820, 0.8, t, "happy", arm_r=-120)
    for i, ch in enumerate(CREW[1:4]): ch.draw(ctx, 760 + i * 170, 900, 0.5, t + i, "neutral", look=(-1, 0))
    if t > T * 0.6: bubble_sprite("¡preparen sus cosas!", 46).blit(ctx, 560, 420, scale=back(prog(t, T * 0.6, T * 0.67)))
    tag(ctx, "más de 4 meses", 960, 90, t, 0.3, size=44)
    snow(ctx, t, 50, 0.7)

def s21(ctx, t, T):
    polar_bg(ctx, t, ground=False, bergs=False, horizon=760)
    island(ctx, 1500, 780, 0.7)
    sea(ctx, t, 820, 1.0)
    tug().blit(ctx, lerp(-300, 700, ease(prog(t, 0.2, T * 0.4))), 760 + 6 * math.sin(t * 2), scale=0.9)
    tag(ctx, "30 de agosto de 1916", 960, 90, t, 0.3, size=44)
    tag(ctx, "Yelcho · Armada de Chile", 560, 520, t, T * 0.3, size=36)
    PARDO.draw(ctx, 300, 900, 0.6, t, "determined") if t > T * 0.35 else None
    tag(ctx, "piloto Luis Pardo", 300, 690, t, T * 0.38, size=32)
    if T * 0.62 < t: bubble_sprite("¿están todos bien?", 44).blit(ctx, 900, 300, scale=back(prog(t, T * 0.62, T * 0.68)))
    if T * 0.8 < t: bubble_sprite("¡TODOS A SALVO!", 54).blit(ctx, 1500, 420, scale=back(prog(t, T * 0.8, T * 0.86)))

def s22(ctx, t, T):
    bg_plain(ctx, 0, 0, NAVY); spotlight(ctx, 960, 0, width=1500, length=1000, alpha=0.14)
    for i in range(28):
        r, c2 = divmod(i, 14); x = 300 + c2 * 100; y = 470 + r * 160
        s = back(prog(t, 0.2 + i * 0.05, 0.45 + i * 0.05))
        person_icon(ORANGE).blit(ctx, x, y, scale=1.1 * s)
    stamp(ctx, "28 DE 28", 960, 230, t, T * 0.55, size=110, color=ORANGE)
    sticker(ctx, "ni uno solo murió", 960, 900, t, T * 0.7, size=80)

def s23(ctx, t, T):
    deep_sea(ctx, t)
    ship(1).blit(ctx, 960, 760, rot=0.05, scale=1.15, alpha=0.4 + 0.6 * prog(t, 0.5, T * 0.5))
    lx = lerp(500, 1300, ease_io(prog(t, 0, T * 0.6)))
    light_beam(ctx, lx, 140, 1100, 780, 0.38)
    rrect(ctx, lx - 70, 100, 140, 80, 20); rgb(ctx, ORANGE); ctx.fill()
    tag(ctx, "marzo de 2022", 960, 90, t, 0.3, size=44)
    sticker(ctx, "3.008 m", 360, 300, t, T * 0.3, style="orange", size=96)
    stamp(ctx, "CASI INTACTO", 1500, 300, t, T * 0.6, size=70, color=ORANGE)

def s24(ctx, t, T):
    bg_room(ctx, 0, 900); spotlight(ctx, 960, 0, width=1500, length=920, alpha=0.14)
    cards = [("PLAN ROTO", ic_arrow, GRAY), ("NUEVA META", ic_bulb, MUSTARD), ("TODOS A CASA", ic_house, ORANGE)]
    for i, (lab, ic, col) in enumerate(cards):
        _, dy, _ = slide_in(t, T * (0.35 + i * 0.13), dy=600)
        card(lab, ic, col).blit(ctx, 420 + i * 540, 470 + dy, rot=(-1) ** i * 0.03)
    stamp(ctx, "FRACASO", 420, 200, t, T * 0.12, size=70, color=GRAY)
    SHACK_B.draw(ctx, 1780, 820, 0.6, t, "determined")

def s25(ctx, t, T):
    polar_bg(ctx, t, night=True, aurora=True)
    corkboard().blit(ctx, 1150, 470, scale=1.1 * back(prog(t, 0.1, 0.45)))
    note(1, PAPER, 360, 170, "JAMES CAIRD").blit(ctx, 1000, 460, rot=-0.05, scale=back(prog(t, T * 0.45, T * 0.52)))
    note(1, SKY, 360, 170, "ESPERAR EN LA ISLA").blit(ctx, 1320, 500, rot=0.05, scale=back(prog(t, T * 0.52, T * 0.6)))
    SHACK_B.draw(ctx, 330, 760, 0.9, t, "neutral", arm_r=-80)
    tag(ctx, "1915 · 28 hombres · volvieron todos", 960, 90, t, 0.3, size=40)
    sticker(ctx, "¿tú qué habrías hecho?", 1150, 880, t, T * 0.6, style="orange", size=70)

def s26(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY); spotlight(ctx, 960, 0, width=1200, length=1000, alpha=0.18)
    press = 1 - 0.08 * math.sin(clamp(prog(t, T * 0.4, T * 0.5)) * math.pi)
    sub = t > T * 0.47
    sticker(ctx, "SUSCRITO" if sub else "SUSCRÍBETE", 960, 420, t, 0.3, style="paper" if sub else "orange", size=110 * press)
    sticker(ctx, "like", 760, 600, t, T * 0.2, size=70, rot=-0.05)
    sticker(ctx, "comparte", 1160, 600, t, T * 0.28, size=70, rot=0.05)
    SHACK_B.draw(ctx, 1600, 700, 0.8, t, "happy", arm_r=-140 + 25 * math.sin(t * 8))
    tag(ctx, "nos vemos en la próxima historia", 960, 860, t, T * 0.55, size=46)

SCENES = {k: globals()[k] for k in ["s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s10", "s11", "s12", "s12b", "s12c", "s13", "s14", "s15", "s16", "s17", "s18", "s19", "s20", "s20b", "s21", "s22", "s23", "s24", "s25", "s26"]}
ORDER = list(SCENES)

wrap = make_wrap(SCENES, ORDER)
