# Escenas: Violet Jessop, "la insumergible"
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *

SEA, SEA_D, NIGHT = (0.16, 0.32, 0.44), (0.07, 0.15, 0.24), (0.06, 0.08, 0.17)
AEGEAN = (0.12, 0.42, 0.58)
HOSP_GREEN = (0.30, 0.62, 0.38)
UNIF = (0.45, 0.20, 0.28)
VIOLET = Char("violet", outfit=UNIF, hair=HAIR_BROWN, style="bun", skirt=True, shoes=(0.12, 0.10, 0.10))
NURSE = Char("nurse", outfit=(0.80, 0.86, 0.94), hair=HAIR_BROWN, style="bun", skirt=True, hat=PAPER, scarf=RED, shoes=(0.12, 0.10, 0.10))
OLDV = Char("oldv", outfit=(0.52, 0.40, 0.55), hair=HAIR_GRAY, style="bun", skirt=True, glasses=True)
GIRL = Char("girlv", outfit=(0.85, 0.75, 0.55), hair=HAIR_BROWN, style="long", skirt=True)
MOTHER = Char("mother", outfit=(0.35, 0.30, 0.42), hair=HAIR_DARK, style="bun", skirt=True)
FATHER = Char("father", outfit=(0.55, 0.42, 0.28), hair=HAIR_BROWN, style="short", skirt=False, beard=HAIR_BROWN, hat=(0.45, 0.32, 0.20))
OFFICER = Char("moody", outfit=(0.12, 0.14, 0.24), hair=HAIR_DARK, style="short", skirt=False, cap=(0.10, 0.12, 0.20), shoes=(0.08, 0.08, 0.08))
CAPTAIN = Char("bartlett", outfit=(0.12, 0.14, 0.24), hair=HAIR_GRAY, style="short", skirt=False, beard=HAIR_GRAY, cap=(0.10, 0.12, 0.20))
STRANGER = Char("stranger", outfit=(0.55, 0.30, 0.30), hair=HAIR_DARK, style="long", skirt=True)
HUSBAND = Char("lewis", outfit=(0.20, 0.22, 0.32), hair=HAIR_BROWN, style="short", skirt=False)
DOCTOR = Char("doctor", outfit=(0.92, 0.92, 0.92), hair=HAIR_GRAY, style="short", skirt=False, beard=HAIR_GRAY, glasses=True)

def shake(t, a): return a * math.sin(t * 41), a * 0.5 * math.cos(t * 37)

# ------------------------------------------------------------ objetos
def liner(name, hull=(0.10, 0.10, 0.13), hospital=False, scale_tag=""):
    """transatlantico de 4 chimeneas visto de lado (origen en la linea de flotacion)"""
    def d(c):
        body = PAPER if hospital else hull
        c.move_to(-520, -90); c.line_to(500, -90); c.line_to(470, 60); c.line_to(-480, 60); c.close_path(); rgb(c, body); c.fill()
        if hospital:
            c.rectangle(-500, -20, 990, 22); rgb(c, HOSP_GREEN); c.fill()
            for x in (-300, 250):
                c.rectangle(x - 34, -78, 68, 22); c.rectangle(x - 11, -100, 22, 66); rgb(c, RED); c.fill()
        else:
            c.rectangle(-480, 30, 950, 30); rgb(c, (0.55, 0.15, 0.12)); c.fill()
        c.rectangle(-430, -160, 860, 70); rgb(c, PAPER); c.fill()
        for k in range(18):
            c.new_sub_path(); c.arc(-400 + k * 47, -125, 8, 0, 6.283)
        rgb(c, (0.98, 0.86, 0.50)); c.fill()
        for k in range(14):
            c.new_sub_path(); c.arc(-380 + k * 60, -55, 6, 0, 6.283)
        rgb(c, (0.98, 0.86, 0.50) if not hospital else (0.4, 0.5, 0.6)); c.fill()
        for x in (-250, -90, 70, 230):
            c.move_to(x - 30, -160); c.line_to(x + 30, -160); c.line_to(x + 40, -330); c.line_to(x - 20, -330); c.close_path()
            rgb(c, MUSTARD if not hospital else (0.90, 0.68, 0.30)); c.fill()
            c.rectangle(x - 20, -330, 60, 34); rgb(c, INK); c.fill()
        for x in (-470, 450):
            c.rectangle(x - 4, -380, 8, 220); rgb(c, WOOD_D); c.fill()
        draw_text(c, name, 300, 0, 34, MUSTARD if not hospital else INK, ARCHIVO)
    return sprite(("liner", name, hospital), d, 1100, 520)

def warship():
    def d(c):
        c.move_to(-380, -40); c.line_to(360, -40); c.line_to(420, -60); c.line_to(380, 50); c.line_to(-360, 50); c.close_path(); rgb(c, (0.42, 0.45, 0.50)); c.fill()
        c.rectangle(-200, -120, 260, 80); c.fill()
        for x in (-120, 0): c.rectangle(x, -210, 40, 90); rgb(c, (0.30, 0.32, 0.36)); c.fill()
        c.rectangle(80, -80, 140, 14); rgb(c, (0.30, 0.32, 0.36)); c.fill()
        draw_text(c, "HMS HAWKE", -80, 10, 28, PAPER, ARCHIVO)
    return sprite("hawke", d, 860, 300)

def small_ship(name, col=(0.25, 0.25, 0.30)):
    def d(c):
        c.move_to(-300, -40); c.line_to(300, -40); c.line_to(260, 50); c.line_to(-270, 50); c.close_path(); rgb(c, col); c.fill()
        c.rectangle(-180, -110, 300, 70); rgb(c, PAPER); c.fill()
        c.rectangle(-30, -200, 50, 90); rgb(c, RED); c.fill(); c.rectangle(-30, -200, 50, 20); rgb(c, INK); c.fill()
        draw_text(c, name, 0, 10, 30, PAPER, ARCHIVO)
    return sprite(("small", name), d, 680, 300)

def lifeboat(label="", col=PAPER):
    def d(c):
        c.move_to(-210, -30); c.line_to(210, -30); c.curve_to(200, 40, 120, 60, 0, 60); c.curve_to(-120, 60, -200, 40, -210, -30); c.close_path(); rgb(c, col); c.fill()
        c.rectangle(-210, -34, 420, 12); rgb(c, WOOD_D); c.fill()
        if label: draw_text(c, label, 0, 18, 30, INK, ARCHIVO)
    return sprite(("lb", label, col), d, 460, 140)

def baby():
    def d(c):
        c.save(); c.scale(1.5, 1); c.arc(0, 0, 34, 0, 6.283); c.restore(); rgb(c, CREAM); c.fill()
        c.arc(-30, -4, 22, 0, 6.283); rgb(c, SKIN); c.fill()
        c.arc(-36, -6, 3, 0, 6.283); c.arc(-24, -6, 3, 0, 6.283); rgb(c, INK); c.fill()
        c.move_to(-10, -30); c.curve_to(10, -10, 10, 20, -10, 30); c.set_line_width(4); rgb(c, (0.85, 0.75, 0.6)); c.stroke()
    return sprite("baby", d, 130, 100, shadow=(3, 5), blur=4)

def iceberg():
    def d(c):
        pts = [(-200, 120), (-160, -30), (-90, -100), (-40, -60), (10, -170), (70, -110), (130, -40), (190, 10), (210, 120)]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, (0.90, 0.95, 0.98)); c.fill()
        c.move_to(10, -170); c.line_to(70, -110); c.line_to(210, 120); c.line_to(40, 120); c.close_path(); rgb(c, (0.70, 0.82, 0.90)); c.fill()
    return sprite("berg", d, 460, 330)

def propeller(ctx, x, y, t, r=170, speed=3.0, col=(0.78, 0.62, 0.30)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * speed)
    for k in range(3):
        ctx.rotate(2.094)
        ctx.move_to(0, 0); ctx.curve_to(r * 0.3, -r * 0.35, r * 0.9, -r * 0.3, r, 0); ctx.curve_to(r * 0.8, r * 0.25, r * 0.3, r * 0.2, 0, 0)
        rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, (0.45, 0.33, 0.12)); ctx.stroke()
    ctx.arc(0, 0, r * 0.18, 0, 6.283); rgb(ctx, (0.45, 0.33, 0.12)); ctx.fill()
    ctx.restore()

def sheep():
    def d(c):
        for dx, dy in ((-30, 0), (0, -14), (30, 0), (-15, 14), (15, 14), (0, 4)):
            c.new_sub_path(); c.arc(dx, dy, 26, 0, 6.283)
        rgb(c, PAPER); c.fill()
        c.save(); c.translate(52, -4); c.scale(1.2, 1); c.arc(0, 0, 16, 0, 6.283); c.restore(); rgb(c, INK); c.fill()
        for x in (-28, -8, 14, 32): c.rectangle(x, 30, 8, 26); c.fill()
    return sprite("sheep", d, 170, 120, shadow=(3, 5), blur=4)

def house(col=(0.85, 0.72, 0.55)):
    def d(c):
        c.rectangle(-150, -100, 300, 200); rgb(c, col); c.fill()
        c.move_to(-180, -100); c.line_to(0, -230); c.line_to(180, -100); c.close_path(); rgb(c, (0.55, 0.28, 0.20)); c.fill()
        c.rectangle(-30, 10, 60, 90); rgb(c, WOOD_D); c.fill()
        for x in (-100, 70): c.rectangle(x, -60, 50, 50); rgb(c, (0.98, 0.86, 0.5)); c.fill()
        c.rectangle(80, -220, 34, 80); rgb(c, (0.45, 0.25, 0.18)); c.fill()
    return sprite(("house", col), d, 380, 360)

def newspaper(head, sub):
    def d(c):
        rrect(c, -330, -230, 660, 460, 6); rgb(c, (0.95, 0.93, 0.86)); c.fill()
        draw_text(c, "THE DAILY PAPER", 0, -185, 30, INK, ARCHIVO)
        c.rectangle(-300, -160, 600, 4); rgb(c, INK); c.fill()
        draw_text(c, head, 0, -95, 96, INK, ARCHIVO)
        draw_text(c, sub, 0, -20, 34, RED, LILITA)
        for k in range(6):
            c.rectangle(-300, 30 + k * 30, 270, 10); c.rectangle(30, 30 + k * 30, 270, 10)
        rgb(c, (0.70, 0.68, 0.62)); c.fill()
    return sprite(("news", head, sub), d, 700, 500)

def world_board():
    def d(c):
        rrect(c, -560, -340, 1120, 680, 16); rgb(c, WOOD_D); c.fill()
        rrect(c, -535, -315, 1070, 630, 8); rgb(c, (0.62, 0.78, 0.86)); c.fill()
        land = (0.86, 0.80, 0.62)
        # America del Sur
        c.move_to(-330, -40); c.line_to(-230, -20); c.line_to(-200, 60); c.line_to(-250, 160); c.line_to(-300, 270); c.line_to(-330, 200); c.line_to(-360, 40); c.close_path(); rgb(c, land); c.fill()
        # America del Norte
        c.move_to(-470, -290); c.line_to(-260, -290); c.line_to(-250, -170); c.line_to(-330, -80); c.line_to(-390, -120); c.line_to(-480, -200); c.close_path(); c.fill()
        # Europa y Africa
        c.move_to(60, -270); c.line_to(200, -280); c.line_to(220, -150); c.line_to(130, -110); c.line_to(70, -150); c.close_path(); c.fill()
        c.move_to(60, -90); c.line_to(250, -100); c.line_to(300, 40); c.line_to(220, 220); c.line_to(150, 230); c.line_to(90, 40); c.close_path(); c.fill()
        c.save(); c.translate(20, -215); c.scale(1, 1.6); c.arc(0, 0, 22, 0, 6.283); c.restore(); c.fill()   # islas britanicas
        draw_text(c, "OCÉANO ATLÁNTICO", -90, 30, 26, (0.35, 0.52, 0.66), RUBIK)
        draw_text(c, "ARGENTINA", -275, 140, 26, WOOD_D, ARCHIVO)
        draw_text(c, "INGLATERRA", 20, -280, 24, WOOD_D, ARCHIVO)
    return sprite("worldb", d, 1140, 700)
BOARD = {"bahia": (-270, 175), "southampton": (30, -195), "ny": (-300, -150), "egeo": (200, -150)}
def bp(k, cx=960, cy=560, s=1.0): x, y = BOARD[k]; return cx + x * s, cy + y * s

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

def bubbles(ctx, t, x, y, n=14, spread=120):
    rnd = random.Random(4)
    for k in range(n):
        ph = (t * 0.5 + rnd.random()) % 1
        ctx.new_sub_path(); ctx.arc(x + rnd.uniform(-spread, spread) + 10 * math.sin(t * 3 + k), y - ph * 500, rnd.uniform(5, 14), 0, 6.283)
    ctx.set_line_width(3); rgb(ctx, PAPER, 0.7); ctx.stroke()

def counter(ctx, x, y, value, label, size=150, color=PAPER):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    draw_text(ctx, label, x, y + size * 0.7, size * 0.3, color, RUBIK)

def ship_card(ctx, name, year, x, y, t, t0, sank=None, rot=0.0):
    s = back(prog(t, t0, t0 + 0.5))
    if s <= 0: return
    def d(c):
        rrect(c, -170, -210, 340, 420, 18); rgb(c, PAPER); c.fill()
        rrect(c, -150, -190, 300, 200, 10); rgb(c, SKY); c.fill()
        c.rectangle(-150, -40, 300, 50); rgb(c, SEA); c.fill()
        for k, xx in enumerate((-60, -20, 20, 60)): c.rectangle(xx - 10, -120, 20, 60); rgb(c, MUSTARD); c.fill()
        c.move_to(-120, -60); c.line_to(120, -60); c.line_to(100, -20); c.line_to(-105, -20); c.close_path(); rgb(c, INK); c.fill()
        draw_text(c, name, 0, 70, 44, INK, ARCHIVO)
        draw_text(c, year, 0, 130, 38, RED, RUBIK)
    sprite(("scard", name, year), d, 360, 440).blit(ctx, x, y, rot=rot, scale=s * 0.9)
    if sank: stamp(ctx, sank, x, y - 40, t, t0 + 0.6, size=44, rot=-0.2)

def star(ctx, x, y, r, col):
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path(); rgb(ctx, col); ctx.fill()

def heart(ctx, x, y, r, col):
    ctx.move_to(x, y + r); ctx.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.4, x, y - r * 0.5)
    ctx.curve_to(x + r * 0.6, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r); rgb(ctx, col); ctx.fill()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    sky(ctx); sea(ctx, t, 640, AEGEAN)
    liner("BRITANNIC", hospital=True).blit(ctx, 1500, 620, rot=0.12, scale=0.55)
    p = ease_io(prog(t, 0.3, T))
    sx, sy = shake(t, 3 + 5 * p)
    propeller(ctx, 1420, 760, t, r=150, speed=4 + 2 * p)
    bx = lerp(520, 1050, p)
    ctx.save(); ctx.translate(sx, sy)
    NURSE.draw(ctx, bx - 40, 640, 0.75, t, "scared", look=(1, 0), arm_r=-60)
    lifeboat().blit(ctx, bx, 760, rot=0.05 * math.sin(t * 2), scale=0.9)
    ctx.restore()
    tag(ctx, "21 de noviembre de 1916 · Mar Egeo", 560, 90, t, 0.3, size=40)
    sticker(ctx, "¡las hélices!", 1450, 280, t, T * 0.45, style="orange", size=84, rot=0.05)

def s02(ctx, t, T):
    sky(ctx); sea(ctx, t, 640, AEGEAN)
    p = prog(t, 0.2, 1.4)
    y = lerp(560, 860, ease_io(p))
    NURSE.draw(ctx, 700, y, 0.8, t, "scared", arm_l=170, arm_r=170, alpha=1 - prog(t, 1.3, 1.6))
    if t > 1.5:
        for k in range(3):
            ph = ((t - 1.5) * 0.6 + k / 3) % 1
            ctx.save(); ctx.translate(700, 700); ctx.scale(1, 0.3); ctx.arc(0, 0, 60 + 260 * ph, 0, 6.283); ctx.restore()
            ctx.set_line_width(6); rgb(ctx, PAPER, 0.7 * (1 - ph)); ctx.stroke()
        lifeboat().blit(ctx, 1150 + 40 * math.sin(t * 0.7), 680 + bob(t, 0, 6), rot=0.06 * math.sin(t * 1.3), scale=0.8)
    if t > 1.3:
        for k in range(10):
            a = k / 10 * math.pi; r = 40 + 120 * prog(t, 1.3, 2.2)
            ctx.new_sub_path(); ctx.arc(700 + r * math.cos(a) * 1.4, 680 - r * math.sin(a), 14, 0, 6.283)
        rgb(ctx, PAPER, 1 - prog(t, 1.8, 2.6)); ctx.fill()
    g = prog(t, T * 0.5, T * 0.8)
    if g > 0:
        ctx.rectangle(0, 0, W, H); rgb(ctx, NIGHT, 0.7 * g); ctx.fill()
        liner("TITANIC").blit(ctx, 1300, 600, scale=0.6, alpha=g)
        tag(ctx, "Titanic · 1912", 1300, 240, t, T * 0.6, size=42)
    sticker(ctx, "¡saltó!", 520, 230, t, 1.6, style="orange", size=90, rot=-0.05)
    sticker(ctx, "no era la primera vez", 560, 380, t, T * 0.4, size=64, rot=0.03)

def s03(ctx, t, T):
    sky(ctx, storm=True)
    bg_room(ctx, 0, 820, wall=(0.18, 0.18, 0.26))
    ctx.rectangle(260, 160, 420, 320); rgb(ctx, (0.08, 0.09, 0.14)); ctx.fill()
    rain_win = random.Random(1)
    for k in range(40):
        x = 260 + rain_win.random() * 420; yy = 160 + ((rain_win.random() * 320 + t * 500) % 320)
        ctx.move_to(x, yy); ctx.line_to(x - 6, yy + 22)
    ctx.set_line_width(2); rgb(ctx, SKY, 0.6); ctx.stroke()
    ctx.rectangle(1050, 720, 520, 30); rgb(ctx, WOOD_D); ctx.fill()
    ring = (t % 1.2) < 0.6
    sx, sy = shake(t, 6 if ring else 0)
    phone().blit(ctx, 1310 + sx, 640 + sy, scale=1.1)
    if ring:
        for k in range(3):
            ctx.arc(1310, 600, 170 + k * 40, -2.4, -0.7); ctx.set_line_width(6); rgb(ctx, MUSTARD, 0.8 - k * 0.2); ctx.stroke()
    flash(ctx, 0.5 * max(0, 1 - abs((t % 3.1) - 0.1) * 8))
    sticker(ctx, "¿quién llamó?", 960, 920, t, T * 0.5, style="orange", size=86, rot=-0.03)

def s04(ctx, t, T):
    bg_plain(ctx, t * 4)
    spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    for i, (n, y) in enumerate((("OLYMPIC", "1911"), ("TITANIC", "1912"), ("BRITANNIC", "1916"))):
        ship_card(ctx, n, y, 420 + i * 540, 460 + bob(t, i, 6), t, 0.4 + i * 0.4, rot=(i - 1) * 0.06)
    VIOLET.draw(ctx, 960, 870, 0.62, t, "happy", arm_r=-120, arm_l=20)
    sticker(ctx, "la insumergible", 960, 120, t, T * 0.55, style="orange", size=96, rot=-0.03)

def s05(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.20, 0.24, 0.36))
    world_board().blit(ctx, 760, 520, scale=0.9)
    px, py = bp("bahia", 760, 520, 0.9)
    if t > 0.6: pin(ctx, px, py)
    tag(ctx, "Bahía Blanca · 2 oct 1887", px + 40, py + 70, t, 0.8, size=34)
    FATHER.draw(ctx, 1560, 804, 0.85, t, "happy", look=(-1, 0), arm_l=40)
    for i in range(3): sheep().blit(ctx, 1420 + i * 130 + 8 * math.sin(t + i), 950 + bob(t, i, 3), scale=0.7)
    sticker(ctx, "inmigrantes irlandeses", 1520, 200, t, T * 0.45, size=62, rot=0.04)

def s06(ctx, t, T):
    bg_room(ctx, 0, 880, wall=(0.30, 0.36, 0.48))
    for i in range(9):
        s = back(prog(t, 0.2 + i * 0.08, 0.5 + i * 0.08))
        gone = i in (2, 5, 7)
        a = 1 - 0.75 * prog(t, 1.6, 2.2) if gone else 1
        person_icon(MUSTARD if i == 0 else GRAY).blit(ctx, 330 + i * 150, 180, scale=s, alpha=a)
    tag(ctx, "9 hermanos · 6 sobrevivieron", 960, 290, t, 1.8, size=36)
    rrect(ctx, 520, 700, 520, 110, 14); rgb(ctx, PAPER); ctx.fill()
    GIRL.draw(ctx, 700, 760, 0.55, t, "sad" if t < T * 0.7 else "happy", tilt=-1.45)
    DOCTOR.draw(ctx, 1250, 818, 0.8, t, "sad", look=(-1, 0.2))
    sticker(ctx, "tuberculosis", 1500, 470, t, T * 0.3, size=66, rot=0.05)
    stamp(ctx, "SOBREVIVIÓ", 760, 560, t, T * 0.72, size=70)

def s07(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.20, 0.24, 0.36))
    world_board().blit(ctx, 960, 540)
    ax, ay = bp("bahia", 960, 540); bx, by = bp("southampton", 960, 540)
    pin(ctx, ax, ay)
    p = ease_io(prog(t, 0.6, T * 0.6))
    dotted_arc(ctx, ax, ay, bx, by, 200, p, RED)
    if p >= 1: pin(ctx, bx, by)
    tag(ctx, "Inglaterra", bx + 140, by - 30, t, T * 0.6, size=36)
    MOTHER.draw(ctx, 1640, 832, 0.75, t, "sad", walk=t, look=(-1, 0))
    suitcase(WOOD).blit(ctx, 1720, 960, scale=0.6)
    sticker(ctx, "a los 16 años", 380, 160, t, T * 0.3, style="orange", size=70, rot=-0.04)

def s08(ctx, t, T):
    sky(ctx); sea(ctx, t, 760)
    sx = lerp(2200, 1200, ease(prog(t, 0, 2.0)))
    small_ship("ORINOCO", (0.20, 0.24, 0.36)).blit(ctx, sx, 760, rot=0.02 * math.sin(t))
    ctx.rectangle(0, 740, 760, 40); rgb(ctx, WOOD_D); ctx.fill()
    VIOLET.draw(ctx, 420, 730, 0.9, t, "determined", look=(1, 0), arm_r=-40)
    suitcase(ORANGE).blit(ctx, 560, 700, scale=0.55)
    tag(ctx, "1908 · Royal Mail Line", 420, 120, t, 0.5, size=40)
    sticker(ctx, "21 años", 1300, 260, t, T * 0.5, style="orange", size=90)

def s09(ctx, t, T):
    bg_room(ctx, -t * 20, 860, wall=(0.55, 0.30, 0.28))
    VIOLET.draw(ctx, 760, 774, 0.95, t, "happy", walk=t, arm_r=-95, look=(1, 0))
    rrect(ctx, 800 + 90 * 0.95, 600, 140, 14, 7); rgb(ctx, GRAY); ctx.fill()
    mug().blit(ctx, 905, 570, scale=0.45)
    # reloj con las horas pasando
    ctx.arc(1480, 380, 150, 0, 6.283); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(10); rgb(ctx, INK); ctx.stroke()
    for a, L, w in ((t * 2.5, 110, 8), (t * 0.25, 70, 12)):
        ctx.move_to(1480, 380); ctx.line_to(1480 + L * math.sin(a), 380 - L * math.cos(a)); ctx.set_line_width(w); ctx.stroke()
    sticker(ctx, "vestido sencillo", 420, 200, t, T * 0.15, size=62, rot=-0.04)
    sticker(ctx, "jornadas largas", 1480, 640, t, T * 0.55, style="orange", size=66, rot=0.04)

def s10(ctx, t, T):
    sky(ctx); sea(ctx, t, 780)
    s = lerp(0.6, 0.95, ease(prog(t, 0, T)))
    liner("OLYMPIC").blit(ctx, 1080, 780, scale=s, rot=0.01 * math.sin(t))
    # bandera White Star
    ctx.save(); ctx.translate(250, 220)
    ctx.move_to(0, 0)
    for i in range(9): ctx.line_to(i * 30, 8 * math.sin(i * 0.8 + t * 4))
    for i in range(8, -1, -1): ctx.line_to(i * 30, 120 + 8 * math.sin(i * 0.8 + t * 4))
    ctx.close_path(); rgb(ctx, RED); ctx.fill()
    star(ctx, 125, 60, 34, PAPER)
    ctx.restore()
    ctx.rectangle(244, 210, 8, 400); rgb(ctx, WOOD_D); ctx.fill()
    tag(ctx, "1911 · White Star Line", 1000, 90, t, 0.5, size=42)
    sticker(ctx, "gemelo del Titanic", 1500, 230, t, T * 0.6, style="orange", size=70, rot=0.04)

def s11(ctx, t, T):
    sky(ctx); sea(ctx, t, 760)
    p = ease_io(prog(t, 0.3, T * 0.45))
    hit = t > T * 0.45
    sx, sy = shake(t, 10 if hit and t < T * 0.65 else 0)
    ctx.save(); ctx.translate(sx, sy)
    liner("OLYMPIC").blit(ctx, 760, 760, scale=0.75)
    warship().blit(ctx, lerp(1900, 1310, p), 790, rot=-0.15, scale=0.8)
    ctx.restore()
    if hit: cracks_at(ctx, 1150, 770, prog(t, T * 0.45, T * 0.6))
    tag(ctx, "20 sep 1911 · Southampton", 520, 90, t, 0.4, size=40)
    if hit: sticker(ctx, "¡CHOQUE!", 1300, 300, t, T * 0.45, style="orange", size=110, rot=0.06)

def cracks_at(ctx, x, y, p, seed=3):
    rnd = random.Random(seed)
    for k in range(6):
        a = rnd.uniform(0, 6.28); L = 120 * p * rnd.uniform(0.6, 1.2)
        ctx.move_to(x, y); xx, yy = x, y
        for j in range(4):
            xx += L / 4 * math.cos(a + rnd.uniform(-0.5, 0.5)); yy += L / 4 * math.sin(a + rnd.uniform(-0.5, 0.5)); ctx.line_to(xx, yy)
        ctx.set_line_width(6); rgb(ctx, PAPER, 0.95); ctx.stroke()

def s12(ctx, t, T):
    sky(ctx); sea(ctx, t, 760)
    for x, h in ((200, 300), (420, 220), (600, 360)):
        ctx.rectangle(x - 80, 760 - h, 160, h); rgb(ctx, (0.62, 0.50, 0.44)); ctx.fill()
    ctx.rectangle(0, 740, 760, 30); rgb(ctx, WOOD_D); ctx.fill()
    liner("OLYMPIC").blit(ctx, lerp(1700, 1250, ease(prog(t, 0, T * 0.6))), 770, scale=0.65)
    stamp(ctx, "0 MUERTOS", 1300, 260, t, T * 0.3, size=80, rot=-0.08, color=GREEN)
    tag(ctx, "accidente nº 1", 420, 120, t, T * 0.5, size=42)
    VIOLET.draw(ctx, 470, 730, 0.6, t, "neutral", look=(1, -0.2))

def s13(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.24, 0.20, 0.30))
    s = back(prog(t, 0.2, 0.8))
    newspaper("TITANIC", "«prácticamente insumergible»").blit(ctx, 960, 520, rot=lerp(1.5, -0.04, ease(prog(t, 0.2, 0.8))), scale=s * 1.2)
    tag(ctx, "abril de 1912", 960, 120, t, 1.0, size=44)
    sticker(ctx, "insumergible", 1500, 880, t, T * 0.6, style="orange", size=90, rot=0.05)

def s14(ctx, t, T):
    sky(ctx, night=True); sea(ctx, t, 760, SEA_D)
    p = prog(t, 0, T)
    liner("TITANIC").blit(ctx, lerp(700, 900, p), 770, scale=0.8)
    iceberg().blit(ctx, lerp(2100, 1600, ease(prog(t, T * 0.4, T))), 770, scale=1.0)
    day = 10 if t < T * 0.35 else 14
    calendar("ABRIL", day, 1912, head=RED).blit(ctx, 230, 300, scale=0.6, rot=-0.05)
    tag(ctx, "10 de abril · Southampton" if day == 10 else "14 de abril · 23:40", 760, 100, t, 0.3 if day == 10 else T * 0.35, size=40)
    sticker(ctx, "24 años", 1450, 230, t, T * 0.15, size=70, rot=0.04)
    if t > T * 0.8: sticker(ctx, "iceberg", 1600, 450, t, T * 0.8, style="orange", size=70)

def s15(ctx, t, T):
    sky(ctx, night=True)
    ctx.rectangle(0, 760, W, 320); rgb(ctx, (0.78, 0.66, 0.48)); ctx.fill()
    for x in range(0, W, 60): ctx.rectangle(x, 640, 8, 120)
    rgb(ctx, PAPER); ctx.fill(); ctx.rectangle(0, 640, W, 10); ctx.fill()
    VIOLET.draw(ctx, 700, 774, 0.95, t, "determined", arm_r=-110 + 10 * math.sin(t * 2), look=(1, 0))
    for i in range(5):
        x = lerp(200 + i * 70, 1400 + i * 80, ease_io(prog(t, 0.5 + i * 0.3, 2.5 + i * 0.3)))
        person_icon((0.55, 0.45, 0.60) if i % 2 else GRAY).blit(ctx, x, 940, scale=0.8)
    lifeboat("16").blit(ctx, 1600, 560, scale=0.8, rot=0.02 * math.sin(t * 2))
    sticker(ctx, "dar el ejemplo", 700, 320, t, T * 0.3, style="orange", size=80, rot=-0.04)
    tag(ctx, "según sus memorias", 1500, 160, t, T * 0.15, size=34)

def s16(ctx, t, T):
    sky(ctx, night=True)
    liner("TITANIC").blit(ctx, 600, 820, scale=1.3, rot=0.04)
    low = ease_io(prog(t, T * 0.5, T))
    by = lerp(380, 820, low)
    for x in (1200, 1640):
        ctx.move_to(x, 0); ctx.line_to(x, by - 30); ctx.set_line_width(4); rgb(ctx, PAPER, 0.8); ctx.stroke()
    VIOLET.draw(ctx, 1390, by - 30, 0.55, t, "surprised" if t < T * 0.5 else "sad", arm_l=-30, arm_r=30, look=(-1, 0))
    lifeboat("16").blit(ctx, 1420, by, scale=0.85)
    hp = ease(prog(t, 0.5, 1.5))
    OFFICER.draw(ctx, 1000, 560, 0.75, t, "determined", arm_r=-80, look=(1, 0))
    baby().blit(ctx, lerp(1080, 1390, hp), lerp(500, by - 90, hp) if t < T * 0.5 else by - 90, scale=0.7)
    tag(ctx, "oficial James Moody", 1000, 260, t, 0.4, size=34)
    sticker(ctx, "un bebé", 1600, 180, t, T * 0.3, style="orange", size=80, rot=0.05)

def s17(ctx, t, T):
    sky(ctx, night=True); sea(ctx, t, 720, SEA_D)
    sk = ease_io(prog(t, 0.3, T * 0.6))
    ctx.save(); ctx.rectangle(0, 0, W, 735); ctx.clip()
    liner("TITANIC").blit(ctx, 960, 720 + 380 * sk, rot=-0.15 - 0.5 * sk, scale=0.8)
    ctx.restore()
    for i, x in enumerate((300, 560, 1500)): lifeboat().blit(ctx, x, 760 + bob(t, i, 5), scale=0.45)
    n = int(1500 * ease(prog(t, T * 0.45, T * 0.75)))
    if t > T * 0.45: counter(ctx, 960, 230, f"+{n:,}".replace(",", "."), "personas murieron", 130)
    if t > T * 0.75:
        small_ship("CARPATHIA").blit(ctx, lerp(2200, 1600, ease(prog(t, T * 0.75, T))), 740, scale=0.6)
    tag(ctx, "15 de abril de 1912", 300, 90, t, 0.4, size=40)

def s18(ctx, t, T):
    sky(ctx, dawn=True); ctx.rectangle(0, 800, W, 280); rgb(ctx, (0.78, 0.66, 0.48)); ctx.fill()
    grab = prog(t, T * 0.35, T * 0.5)
    run = ease_io(prog(t, T * 0.5, T * 0.9))
    VIOLET.draw(ctx, 760, 774, 0.95, t, "neutral" if grab == 0 else "surprised", arm_r=-60 if grab < 1 else 20, look=(1, 0))
    sx = lerp(1700, 980, ease(prog(t, 0, T * 0.35))) + 900 * run
    STRANGER.draw(ctx, sx, 774, 0.95, t, "sad", walk=t if (run > 0 or t < T * 0.35) else 0, flip=run > 0, look=(-1, 0))
    bx = lerp(870, sx - 60, grab) if run == 0 else sx - 60
    baby().blit(ctx, bx, 700, scale=0.75)
    tag(ctx, "a bordo del Carpathia", 960, 100, t, 0.3, size=40)
    if t > T * 0.55: sticker(ctx, "sin decir nada", 600, 330, t, T * 0.55, style="orange", size=76, rot=-0.04)
    if t > T * 0.75: draw_text(ctx, "?", 760, 560 + bob(t, 0, 8), 110, MUSTARD, LILITA)

def s19(ctx, t, T):
    bg_room(ctx, 0, 880, wall=(0.28, 0.34, 0.44))
    sw = prog(t, T * 0.4, T * 0.5)
    ch = VIOLET if sw < 0.5 else NURSE
    ch.draw(ctx, 960, 746, 1.05, t, "determined", arm_r=-30)
    if 0 < sw < 1:
        ctx.arc(960, 650, 300 * math.sin(sw * math.pi), 0, 6.283); rgb(ctx, PAPER, 0.85); ctx.fill()
    c = back(prog(t, T * 0.5, T * 0.7))
    if c > 0:
        ctx.save(); ctx.translate(1450, 420); ctx.scale(c, c)
        ctx.arc(0, 0, 110, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
        ctx.rectangle(-70, -22, 140, 44); ctx.rectangle(-22, -70, 44, 140); rgb(ctx, RED); ctx.fill(); ctx.restore()
    tag(ctx, "1914 · Primera Guerra Mundial", 960, 100, t, 0.4, size=40)
    sticker(ctx, "enfermera voluntaria", 500, 380, t, T * 0.6, style="orange", size=70, rot=-0.04)

def s20(ctx, t, T):
    sky(ctx); sea(ctx, t, 790, AEGEAN)
    liner("BRITANNIC", hospital=True).blit(ctx, 960, 790, scale=lerp(0.75, 1.0, ease(prog(t, 0, T))))
    for i, (n, y) in enumerate((("OLYMPIC", ""), ("TITANIC", ""), ("BRITANNIC", ""))):
        s = back(prog(t, 0.3 + i * 0.3, 0.7 + i * 0.3))
        if s > 0:
            w = (300, 310, 340)[i]
            rrect(ctx, 120, 120 + i * 70, w * s, 46, 10); rgb(ctx, (MUSTARD, MUSTARD, HOSP_GREEN)[i]); ctx.fill()
            draw_text(ctx, n, 120 + w * s + 90, 145 + i * 70, 30, INK, ARCHIVO)
    tag(ctx, "barco hospital", 1500, 120, t, T * 0.4, size=44)
    sticker(ctx, "el más grande de los tres", 1300, 260, t, T * 0.6, style="orange", size=62, rot=0.03)

def s21(ctx, t, T):
    sky(ctx); sea(ctx, t, 700, AEGEAN)
    boom = t > T * 0.35
    sx, sy = shake(t, 14 * max(0, 1 - (t - T * 0.35)) if boom else 0)
    ctx.save(); ctx.translate(sx, sy)
    liner("BRITANNIC", hospital=True).blit(ctx, 900, 700, scale=0.8, rot=0.03 * prog(t, T * 0.35, T))
    # mina bajo el agua
    if not boom:
        ctx.arc(1000, 900, 50, 0, 6.283); rgb(ctx, (0.15, 0.15, 0.18)); ctx.fill()
        for k in range(8):
            a = k * 0.785; ctx.move_to(1000 + 50 * math.cos(a), 900 + 50 * math.sin(a)); ctx.line_to(1000 + 72 * math.cos(a), 900 + 72 * math.sin(a))
        ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    if boom:
        r = 260 * ease(prog(t, T * 0.35, T * 0.55)); a = 1 - prog(t, T * 0.5, T * 0.8)
        ctx.arc(1000, 760, r, 0, 6.283); rgb(ctx, ORANGE, 0.7 * a); ctx.fill()
        ctx.arc(1000, 760, r * 0.6, 0, 6.283); rgb(ctx, MUSTARD, 0.8 * a); ctx.fill()
        flash(ctx, 0.6 * max(0, 1 - (t - T * 0.35) * 4))
    # reloj 08:12
    rrect(ctx, 1500, 120, 300, 130, 16); rgb(ctx, INK); ctx.fill()
    draw_text(ctx, "08:12", 1650, 188, 80, (1.0, 0.35, 0.30), ARCHIVO)
    tag(ctx, "Canal de Kea, Grecia", 420, 100, t, 0.4, size=40)
    if boom: sticker(ctx, "¡una mina!", 500, 300, t, T * 0.38, style="orange", size=96, rot=-0.05)

def s22(ctx, t, T):
    sky(ctx); sea(ctx, t, 640, AEGEAN)
    liner("BRITANNIC", hospital=True).blit(ctx, 700, 640, scale=0.6, rot=0.10)
    CAPTAIN.draw(ctx, 300, 818, 0.8, t, "determined", arm_r=-100, look=(1, -0.2))
    propeller(ctx, 1450, 780, t, r=190, speed=5)
    for i in range(2):
        p = ease_io(prog(t, T * 0.4, T))
        lifeboat().blit(ctx, lerp(900 + i * 140, 1330 + i * 60, p), 800 + i * 70 + bob(t, i, 6), rot=0.08 * math.sin(t * 3 + i), scale=0.55)
    tag(ctx, "capitán Charles Bartlett", 300, 600, t, 0.4, size=34)
    sticker(ctx, "los motores seguían girando", 1250, 200, t, T * 0.3, style="orange", size=62, rot=0.03)

def s23(ctx, t, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.20, 0.55, 0.70); g.add_color_stop_rgb(1, 0.03, 0.12, 0.22); ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 0, W, 90); rgb(ctx, PAPER, 0.25); ctx.fill()
    up = ease_io(prog(t, 0.5, T * 0.6))
    NURSE.draw(ctx, 820, lerp(900, 330, up), 0.85, t, "eyes_closed" if up < 0.5 else "determined", arm_l=170, arm_r=170)
    bubbles(ctx, t, 820, 950)
    # cronometro de 55 minutos
    m = int(55 * ease(prog(t, T * 0.45, T * 0.9)))
    ctx.arc(1480, 520, 170, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
    ctx.move_to(1480, 520); ctx.arc(1480, 520, 150, -math.pi / 2, -math.pi / 2 + 6.283 * m / 60); ctx.close_path(); rgb(ctx, RED, 0.85); ctx.fill()
    draw_text(ctx, f"{m} min", 1480, 760, 70, PAPER, ARCHIVO)
    sticker(ctx, "golpe en la cabeza", 500, 180, t, T * 0.25, size=62, rot=-0.04)
    sticker(ctx, "55 minutos", 1480, 280, t, T * 0.7, style="orange", size=76, rot=0.04)

def s24(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.18, 0.22, 0.32))
    total = int(1066 * ease(prog(t, 0.3, 2.0)))
    counter(ctx, 520, 320, f"{total:,}".replace(",", "."), "personas a bordo", 150)
    if t > T * 0.25: counter(ctx, 1400, 320, "30", "murieron", 150, (1.0, 0.45, 0.40))
    for i, (n, y) in enumerate((("OLYMPIC", "1911"), ("TITANIC", "1912"), ("BRITANNIC", "1916"))):
        x = 520 + i * 440
        s = back(prog(t, T * 0.5 + i * 0.3, T * 0.5 + 0.4 + i * 0.3))
        if s > 0:
            rrect(ctx, x - 170, 620, 340, 120, 14); rgb(ctx, PAPER); ctx.fill()
            draw_text(ctx, n, x, 668, 40, INK, ARCHIVO); draw_text(ctx, y, x, 714, 30, RED, RUBIK)
        stamp(ctx, "SOBREVIVIÓ", x, 860, t, T * 0.6 + i * 0.3, size=48, rot=-0.1, color=GREEN)

def s25(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.20, 0.24, 0.36))
    cx, cy, R = 760, 560, 330
    ctx.arc(cx, cy, R, 0, 6.283); rgb(ctx, (0.45, 0.65, 0.80)); ctx.fill()
    rnd = random.Random(7)
    for k in range(6):
        ctx.save(); ctx.translate(cx + rnd.uniform(-200, 200), cy + rnd.uniform(-200, 200)); ctx.scale(1.4, 1)
        ctx.arc(0, 0, rnd.uniform(40, 90), 0, 6.283); ctx.restore()
    rgb(ctx, (0.86, 0.80, 0.62)); ctx.fill()
    for lap in range(2):
        p = ease_io(prog(t, 0.5 + lap * T * 0.35, 0.5 + (lap + 1) * T * 0.35))
        if p > 0:
            ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.35)
            ctx.arc(0, 0, R + 60 + lap * 40, 0, 6.283 * p); ctx.restore()
            ctx.set_dash([14, 12]); ctx.set_line_width(6); rgb(ctx, RED); ctx.stroke(); ctx.set_dash([])
    tag(ctx, "Red Star Line · Belgenland", 1500, 300, t, 0.5, size=38)
    sticker(ctx, "2 vueltas al mundo", 1500, 520, t, T * 0.5, style="orange", size=70, rot=0.04)
    VIOLET.draw(ctx, 1500, 876, 0.6, t, "happy", arm_r=-140)

def s26(ctx, t, T):
    sky(ctx)
    ctx.rectangle(0, 820, W, 260); rgb(ctx, GREEN); ctx.fill()
    if t < T * 0.45:
        VIOLET.draw(ctx, 820, 789, 0.9, t, "happy", look=(1, 0))
        HUSBAND.draw(ctx, 1100, 789, 0.9, t, "happy", look=(-1, 0))
        heart(ctx, 960, 420 + bob(t, 0, 10), 70, RED)
        tag(ctx, "1923 · se casó a los 36", 960, 120, t, 0.3, size=40)
        stamp(ctx, "1 AÑO", 1450, 300, t, T * 0.3, size=60, rot=0.1)
    else:
        house().blit(ctx, 1200, 740, scale=1.1)
        OLDV.draw(ctx, 760, 789, 0.9, t, "happy", look=(1, 0), arm_r=-40)
        tag(ctx, "1950 · Great Ashfield, Inglaterra", 960, 120, t, T * 0.47, size=40)
        sticker(ctx, "más de 40 años en el mar", 760, 300, t, T * 0.6, style="orange", size=62, rot=-0.03)

def s27(ctx, t, T):
    bg_room(ctx, 0, 820, wall=(0.18, 0.18, 0.26))
    ctx.rectangle(260, 160, 420, 320); rgb(ctx, (0.08, 0.09, 0.14)); ctx.fill()
    flash(ctx, 0.4 * max(0, 1 - abs((t % 2.7) - 0.1) * 8))
    OLDV.draw(ctx, 1050, 760, 1.0, t, "neutral" if t < T * 0.6 else "surprised", arm_r=-150, look=(1, -0.1))
    phone().blit(ctx, 1450, 760, scale=0.8)
    b = back(prog(t, T * 0.3, T * 0.45))
    if b > 0: bubble_sprite("¿usted salvó a un bebé?", 46).blit(ctx, 1350, 330, scale=b)
    if t > T * 0.8: bubble_sprite("Sí", 50).blit(ctx, 760, 480, scale=back(prog(t, T * 0.8, T * 0.9)))
    tag(ctx, "una noche de tormenta", 450, 560, t, 0.3, size=36)

def s28(ctx, t, T):
    bg_room(ctx, 0, 820, wall=(0.18, 0.18, 0.26))
    OLDV.draw(ctx, 1050, 760, 1.0, t, "surprised" if t < T * 0.6 else "sad", arm_r=-150 if t < T * 0.3 else 10, look=(1, -0.1))
    phone().blit(ctx, 1450, 760, scale=0.8)
    b = back(prog(t, 0.2, 0.5))
    if t < T * 0.35: bubble_sprite("yo era ese bebé", 54).blit(ctx, 1350, 330, scale=b)
    elif t < T * 0.5:
        for k in range(3): draw_text(ctx, "ja", 1250 + k * 110, 330 + 20 * math.sin(t * 8 + k), 64, MUSTARD, LILITA)
    else:
        draw_text(ctx, "click", 1500, 600, 50, GRAY, LILITA)
        sticker(ctx, "nadie sabe quién llamó", 760, 220, t, T * 0.6, style="orange", size=70, rot=-0.03)
    tag(ctx, "según su biógrafo", 450, 560, t, T * 0.4, size=34)

def s29(ctx, t, T):
    sky(ctx, dawn=True)
    ctx.rectangle(0, 820, W, 260); rgb(ctx, GREEN); ctx.fill()
    house().blit(ctx, 1250, 740, scale=1.1)
    sea(ctx, t, 1000, SEA, 0.3)
    calendar("MAYO", 5, 1971, head=GRAY).blit(ctx, 420, 420, scale=0.8, rot=-0.04)
    sticker(ctx, "83 años", 420, 760, t, T * 0.3, style="orange", size=80, rot=0.03)
    tag(ctx, "en tierra firme", 1250, 300, t, T * 0.55, size=40)

def s30(ctx, t, T):
    bg_plain(ctx, t * 3, color=(0.16, 0.18, 0.28))
    for i, n in enumerate(("OLYMPIC", "TITANIC", "BRITANNIC")):
        y = 260 + i * 220
        rrect(ctx, 200, y - 70, 560, 140, 14); rgb(ctx, PAPER); ctx.fill()
        draw_text(ctx, n, 480, y, 54, INK, ARCHIVO)
        stamp(ctx, "HUNDIDO" if i else "CHOCÓ", 960, y, t, 0.5 + i * 0.4, size=50, rot=-0.12)
    VIOLET.draw(ctx, 1500, 760, 1.0, t, "happy", arm_l=150, arm_r=150)
    stamp(ctx, "INSUMERGIBLE", 1500, 260, t, T * 0.55, size=80, rot=0.08, color=GREEN)

def s31(ctx, t, T):
    bg_plain(ctx, t * 3)
    for i, (lab, col, v) in enumerate((("VALENTÍA", ORANGE, 0.55), ("NECESIDAD", TEAL, 0.45))):
        x = 620 + i * 680
        s = back(prog(t, 0.3 + i * 0.3, 0.8 + i * 0.3))
        if s <= 0: continue
        rrect(ctx, x - 250, 260, 500, 420, 22); rgb(ctx, PAPER); ctx.fill()
        draw_text(ctx, lab, x, 340, 60, col, ARCHIVO)
        hh = 220 * v * ease(prog(t, T * 0.4, T * 0.8)) * (1 + 0.05 * math.sin(t * 3 + i))
        ctx.rectangle(x - 60, 640 - hh, 120, hh); rgb(ctx, col); ctx.fill()
    sticker(ctx, "¿y tú qué piensas?", 960, 880, t, T * 0.3, style="orange", size=84, rot=-0.03)
    sticker(ctx, "comenta", 960, 120, t, T * 0.6, size=64)

def s32(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    VIOLET.draw(ctx, 960, 760, 1.0, t, "happy", arm_r=-140 + 25 * math.sin(t * 6))
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártela", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 33)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
