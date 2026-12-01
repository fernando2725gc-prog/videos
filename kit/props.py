# Biblioteca de objetos en estilo papel recortado. Cada funcion devuelve un Sprite listo para .blit()
import math, random, cairo
from papel import *

def computer():
    def d(c):
        rrect(c, -190, -170, 380, 300, 26); rgb(c, CREAM); c.fill()
        rrect(c, -150, -135, 300, 220, 14); rgb(c, SCREEN); c.fill()
        for i, w in enumerate((180, 120, 150, 90)):
            rrect(c, -120, -105 + i * 32, w, 12, 6); rgb(c, (0.45, 0.85, 0.60)); c.fill()
        for i in range(3): c.arc(110 + i * 18, 108, 5, 0, 6.283); rgb(c, GRAY); c.fill()
        c.rectangle(-50, 130, 100, 40); rgb(c, (0.85, 0.82, 0.72)); c.fill()
        rrect(c, -130, 165, 260, 26, 10); rgb(c, CREAM); c.fill()
    return sprite("computer", d, 420, 400)

def screen_lines(c, x, y, t, n=4, color=(0.45, 0.85, 0.60)):
    """lineas de codigo que se escriben solas (dibujar encima del monitor)"""
    for i in range(n):
        w = 40 + (i * 53 % 140)
        p = clamp(t * 1.5 - i * 0.6)
        if p > 0: rrect(c, x, y + i * 32, w * p, 12, 6); rgb(c, color); c.fill()

def keyboard():
    def d(c):
        rrect(c, -230, -60, 460, 120, 18); rgb(c, CREAM); c.fill()
        for r in range(3):
            for k in range(11):
                rrect(c, -205 + k * 37.5, -42 + r * 30, 30, 22, 5); rgb(c, (0.88, 0.85, 0.76)); c.fill()
    return sprite("keyboard", d, 480, 140)

def hand(sleeve=(0.32, 0.38, 0.55)):
    def d(c):
        rrect(c, -50, 0, 100, 420, 30); rgb(c, sleeve); c.fill()
        rrect(c, -62, -80, 124, 110, 46); rgb(c, SKIN); c.fill()
        for i in range(4):
            rrect(c, -56 + i * 30, -130, 24, 70, 12); rgb(c, SKIN); c.fill()
        rrect(c, 52, -60, 26, 60, 13); rgb(c, SKIN); c.fill()
    return sprite(("hand", sleeve), d, 170, 600)

def door(color=WOOD):
    def d(c):
        c.rectangle(-150, -280, 300, 560); rgb(c, WOOD_D); c.fill()
        c.rectangle(-130, -262, 260, 542); rgb(c, color); c.fill()
        for (x, y, w, h) in ((-100, -230, 200, 200), (-100, 10, 200, 230)):
            rrect(c, x, y, w, h, 8); c.set_line_width(8); rgb(c, WOOD_D, 0.55); c.stroke()
        c.arc(95, 20, 14, 0, 6.283); rgb(c, MUSTARD); c.fill()
    return sprite(("door", color), d, 320, 580)

def key():
    def d(c):
        c.arc(0, -70, 34, 0, 6.283); c.set_line_width(14); rgb(c, MUSTARD); c.stroke()
        c.rectangle(-7, -40, 14, 130); c.fill()
        c.rectangle(7, 50, 26, 12); c.fill(); c.rectangle(7, 74, 18, 12); c.fill()
    return sprite("key", d, 110, 220)

def calendar(month, day, year, head=TEAL):
    def d(c):
        rrect(c, -150, -170, 300, 340, 14); rgb(c, PAPER); c.fill()
        c.rectangle(-150, -170, 300, 90); rgb(c, head); c.fill()
        for x in (-80, 80):
            rrect(c, x - 8, -190, 16, 40, 8); rgb(c, GRAY); c.fill()
        draw_text(c, month, 0, -124, 44, PAPER, RUBIK)
        draw_text(c, str(day), 0, 10, 150, INK, ARCHIVO)
        draw_text(c, str(year), 0, 125, 40, head, RUBIK)
    return sprite(("cal", month, day, year, head), d, 320, 400)

def corkboard():
    def d(c):
        rrect(c, -330, -230, 660, 460, 16); rgb(c, WOOD_D); c.fill()
        rrect(c, -305, -205, 610, 410, 8); rgb(c, (0.78, 0.58, 0.36)); c.fill()
        rnd = random.Random(4)
        for _ in range(260):
            c.new_sub_path(); c.arc(rnd.uniform(-300, 300), rnd.uniform(-200, 200), rnd.uniform(1, 3), 0, 6.283)
        rgb(c, (0.62, 0.42, 0.24), 0.6); c.fill()
    return sprite("cork", d, 680, 480)

def note(lines=4, color=PAPER, w=200, h=170, label=None):
    def d(c):
        c.rectangle(-w / 2, -h / 2, w, h); rgb(c, color); c.fill()
        if label:
            draw_text(c, label, 0, -h / 2 + 34, 30, INK, ARCHIVO)
        for i in range(lines):
            c.rectangle(-w / 2 + 22, -h / 2 + (70 if label else 40) + i * 28, (w - 60) if i % 3 != 2 else (w - 110), 6); rgb(c, (0.55, 0.58, 0.68)); c.fill()
        c.arc(0, -h / 2 + 10, 8, 0, 6.283); rgb(c, RED); c.fill()
    return sprite(("note", lines, color, w, h, label), d, w + 20, h + 20)

def magnifier():
    def d(c):
        c.save(); c.rotate(0.7); rrect(c, -16, 70, 32, 160, 14); rgb(c, WOOD_D); c.fill(); c.restore()
        c.arc(0, 0, 95, 0, 6.283); rgb(c, MUSTARD); c.fill()
        c.arc(0, 0, 78, 0, 6.283); rgb(c, SKY, 0.55); c.fill()
        c.arc(-25, -25, 22, 0, 6.283); rgb(c, PAPER, 0.5); c.fill()
    return sprite("magnifier", d, 330, 330)

def envelope():
    def d(c):
        c.rectangle(-110, -70, 220, 140); rgb(c, PAPER); c.fill()
        c.move_to(-110, -70); c.line_to(0, 15); c.line_to(110, -70); c.set_line_width(5); rgb(c, (0.75, 0.72, 0.64)); c.stroke()
    return sprite("envelope", d, 240, 160)

def phone():
    def d(c):
        rrect(c, -110, -40, 220, 110, 30); rgb(c, TEAL); c.fill()
        c.arc(0, 15, 42, 0, 6.283); rgb(c, CREAM); c.fill()
        for i in range(10):
            a = i * 0.55 - 1.3
            c.arc(30 * math.cos(a), 15 + 30 * math.sin(a), 6, 0, 6.283); rgb(c, TEAL); c.fill()
        rrect(c, -130, -95, 260, 50, 25); rgb(c, TEAL); c.fill()
    return sprite("phone", d, 290, 200)

def floppy(color=TEAL):
    def d(c):
        rrect(c, -60, -60, 120, 120, 8); rgb(c, color); c.fill()
        c.rectangle(-34, -60, 68, 44); rgb(c, GRAY); c.fill()
        c.rectangle(-40, 10, 80, 50); rgb(c, PAPER); c.fill()
    return sprite(("floppy", color), d, 140, 140)

def mug():
    def d(c):
        rrect(c, -50, -50, 100, 110, 14); rgb(c, CREAM); c.fill()
        c.arc(55, 5, 24, -1.4, 1.4); c.set_line_width(12); c.stroke()
        c.save(); c.translate(0, -48); c.scale(1, 0.3); c.arc(0, 0, 44, 0, 6.283); c.restore(); rgb(c, (0.40, 0.22, 0.12)); c.fill()
    return sprite("mug", d, 160, 140)

def building(floors=7, cols=4, color=GRAY, lit_seed=1):
    w, h = cols * 50 + 40, floors * 56 + 40
    def d(c):
        c.rectangle(-w / 2, -h / 2, w, h); rgb(c, color); c.fill()
        c.rectangle(-w / 2 - 10, -h / 2 - 14, w + 20, 18); rgb(c, (0.80, 0.82, 0.86)); c.fill()
        rnd = random.Random(lit_seed)
        for f in range(floors):
            for k in range(cols):
                lit = rnd.random() < 0.55
                c.rectangle(-w / 2 + 24 + k * 50, -h / 2 + 22 + f * 56, 34, 38); rgb(c, (0.98, 0.86, 0.50) if lit else NAVY_D); c.fill()
    return sprite(("bld", floors, cols, color, lit_seed), d, w + 30, h + 30)

def moon():
    def d(c):
        c.arc(0, 0, 50, 0, 6.283); rgb(c, CREAM); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); c.arc(24, -12, 46, 0, 6.283); c.fill()
    return sprite("moon", d, 120, 120, shadow=(0, 0), shadow_alpha=0)

def paper_plane():
    def d(c):
        c.move_to(-90, 10); c.line_to(100, -40); c.line_to(-30, 50); c.close_path(); rgb(c, PAPER); c.fill()
        c.move_to(-30, 50); c.line_to(100, -40); c.line_to(-10, 20); c.close_path(); rgb(c, (0.85, 0.83, 0.76)); c.fill()
    return sprite("pplane", d, 220, 120)

def dotted_arc(ctx, x1, y1, x2, y2, lift, p, color=PAPER):
    n = int(40 * clamp(p))
    for k in range(n + 1):
        u = k / 40
        x, y = lerp(x1, x2, u), lerp(y1, y2, u) - lift * math.sin(math.pi * u)
        if k % 2 == 0: ctx.arc(x, y, 5, 0, 6.283); rgb(ctx, color); ctx.fill()

def radar():
    def d(c):
        c.arc(0, 0, 200, 0, 6.283); rgb(c, CREAM); c.fill()
        c.arc(0, 0, 180, 0, 6.283); rgb(c, (0.14, 0.30, 0.24)); c.fill()
        for r in (60, 120, 175):
            c.arc(0, 0, r, 0, 6.283); c.set_line_width(3); rgb(c, (0.35, 0.65, 0.45), 0.6); c.stroke()
        c.move_to(-180, 0); c.line_to(180, 0); c.move_to(0, -180); c.line_to(0, 180); c.stroke()
    return sprite("radar", d, 420, 420)

def radar_sweep(ctx, x, y, t, r=180):
    a = t * 2.5
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    ctx.move_to(x, y); ctx.arc(x, y, r, a - 0.8, a); ctx.close_path()
    rgb(ctx, (0.45, 0.85, 0.55), 0.35); ctx.fill()

# ---- objetos para historias ----
def plane_paper(broken=False):
    def d(c):
        rrect(c, -260, -42, 520, 84, 42); rgb(c, PAPER); c.fill()
        c.move_to(-230, -30); c.line_to(-285, -120); c.line_to(-195, -38); c.close_path(); rgb(c, ORANGE); c.fill()
        c.move_to(-20, 10); c.line_to(-110, 130); c.line_to(-20, 130); c.line_to(80, 10); c.close_path(); rgb(c, CREAM); c.fill()
        for i in range(8): c.arc(-170 + i * 44, -8, 10, 0, 6.283); rgb(c, SKY); c.fill()
        c.rectangle(-260, 4, 520, 10); rgb(c, ORANGE); c.fill()
    return sprite("planep", d, 600, 300)

def cloud_paper(color=(0.42, 0.45, 0.54)):
    def d(c):
        for dx, dy, r in ((-90, 15, 65), (0, -25, 90), (95, 15, 65), (0, 35, 65)):
            c.new_sub_path(); c.arc(dx, dy, r, 0, 6.283)
        rgb(c, color); c.fill()
    return sprite(("cloudp", color), d, 340, 230)

def bolt_paper():
    def d(c):
        c.move_to(10, -150); c.line_to(-50, 10); c.line_to(0, 10); c.line_to(-30, 150); c.line_to(60, -30); c.line_to(10, -30); c.line_to(40, -150); c.close_path()
        rgb(c, (1.0, 0.86, 0.35)); c.fill()
    return sprite("bolt", d, 160, 330)

def tree_paper(kind=0, color=GREEN):
    def d(c):
        c.rectangle(-14, -40, 28, 220); rgb(c, WOOD_D); c.fill()
        if kind == 0:
            for k in range(7):
                a = -math.pi / 2 + (k - 3) * 0.42
                c.save(); c.translate(0, -40); c.rotate(a)
                c.move_to(0, 0); c.curve_to(50, -40, 120, -25, 160, 25); c.curve_to(110, 0, 50, 12, 0, 0); rgb(c, color); c.fill(); c.restore()
        else:
            for dx, dy, r in ((-70, -60, 80), (70, -60, 80), (0, -130, 95), (0, -20, 70)):
                c.new_sub_path(); c.arc(dx, dy, r, 0, 6.283)
            rgb(c, color); c.fill()
    return sprite(("treep", kind, color), d, 360, 460)

def seat_paper():
    def d(c):
        for i in range(3):
            rrect(c, -165 + i * 110, -130, 100, 160, 18); rgb(c, (0.25, 0.35, 0.65)); c.fill()
            rrect(c, -165 + i * 110, 25, 100, 40, 10); rgb(c, (0.20, 0.28, 0.55)); c.fill()
    return sprite("seatp", d, 360, 230)

def hut_paper():
    def d(c):
        for i in range(4): c.rectangle(-120 + i * 75, -10, 14, 120); rgb(c, WOOD_D); c.fill()
        c.rectangle(-140, -30, 280, 26); c.fill()
        c.rectangle(-125, -150, 250, 125); rgb(c, WOOD); c.fill()
        c.rectangle(-30, -110, 60, 85); rgb(c, WOOD_D); c.fill()
        c.move_to(-185, -140); c.line_to(0, -260); c.line_to(185, -140); c.close_path(); rgb(c, MUSTARD); c.fill()
    return sprite("hutp", d, 400, 400)

def person_icon(color=GRAY):
    def d(c):
        c.arc(0, -40, 22, 0, 6.283); rgb(c, color); c.fill()
        rrect(c, -26, -14, 52, 64, 20); c.fill()
    return sprite(("pers", color), d, 70, 120, shadow=(3, 5), blur=4)

def girl_paper(glasses=False):
    """personaje en papel: chica rubia con vestido celeste"""
    def d(c):
        c.move_to(-75, 40); c.line_to(75, 40); c.line_to(95, 230); c.line_to(-95, 230); c.close_path(); rgb(c, SKY); c.fill()
        for x in (-35, 35): c.rectangle(x - 9, 228, 18, 70); rgb(c, SKIN); c.fill()
        c.move_to(-95, -40); c.curve_to(-120, -170, 120, -170, 95, -40); c.line_to(100, 90); c.line_to(-100, 90); c.close_path(); rgb(c, MUSTARD); c.fill()
        c.arc(0, -40, 85, 0, 6.283); rgb(c, SKIN); c.fill()
        c.move_to(-88, -60); c.curve_to(-70, -150, 70, -150, 88, -60); c.curve_to(40, -95, -40, -95, -88, -60); rgb(c, MUSTARD); c.fill()
        for x in (-30, 30): c.arc(x, -35, 9, 0, 6.283); rgb(c, INK); c.fill()
        c.arc(0, -5, 16, 0.3, math.pi - 0.3); c.set_line_width(5); c.stroke()
        if glasses:
            for x in (-30, 30): c.arc(x, -35, 22, 0, 6.283); c.set_line_width(5); rgb(c, INK); c.stroke()
    return sprite(("girl", glasses), d, 260, 560)
