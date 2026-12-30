# Piezas comunes para todas las historias (estilo papel recortado, 1920x1080)
import sys, os, math, random
KIT = os.path.dirname(os.path.abspath(__file__))
if KIT not in sys.path: sys.path.insert(0, KIT)
import papel as P
P.W, P.H = 1920, 1080
from papel import *
from props import *
from chars import *
import cairo
W, H = 1920, 1080
FOG = (0.70, 0.82, 0.74)
DATES = {d: (("diciembre", 24 + d, 1971) if d <= 7 else ("enero", d - 7, 1972)) for d in range(0, 12)}

# ------------------------------------------------------------ piezas extra
def leaf(color=(0.10, 0.30, 0.18)):
    def d(c):
        c.move_to(0, 160); c.curve_to(-170, 60, -150, -150, 0, -170); c.curve_to(150, -150, 170, 60, 0, 160); c.close_path(); rgb(c, color); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR)
        for k in range(4):
            y = -110 + k * 60
            c.move_to(-200, y + 30); c.line_to(-60, y + 4); c.line_to(-200, y + 18); c.close_path(); c.fill()
            c.move_to(200, y + 30); c.line_to(60, y + 4); c.line_to(200, y + 18); c.close_path(); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
        c.move_to(0, 160); c.line_to(0, -150); c.set_line_width(6); rgb(c, tuple(min(1, x * 1.5) for x in color)); c.stroke()
    return sprite(("leaf", color), d, 380, 360, shadow=(14, 20), blur=16, shadow_alpha=0.5)

def ticket():
    def d(c):
        rrect(c, -230, -90, 460, 180, 14); rgb(c, PAPER); c.fill()
        c.rectangle(-230, -90, 120, 180); rgb(c, ORANGE); c.fill()
        draw_text(c, "LANSA", -170, -40, 30, PAPER, ARCHIVO)
        draw_text(c, "508", -170, 20, 52, PAPER, ARCHIVO)
        draw_text(c, "DE LIMA", 60, -40, 32, INK, ARCHIVO)
        draw_text(c, "A PUCALLPA", 60, 8, 32, INK, ARCHIVO)
        draw_text(c, "24 · DIC · 1971", 60, 58, 26, TEAL, RUBIK)
        for y in range(-80, 90, 16): c.rectangle(-112, y, 4, 8)
        rgb(c, (0.8, 0.78, 0.7)); c.fill()
    return sprite("ticket", d, 480, 200)

def peru_board():
    def d(c):
        rrect(c, -520, -330, 1040, 660, 16); rgb(c, WOOD_D); c.fill()
        rrect(c, -495, -305, 990, 610, 8); rgb(c, (0.80, 0.70, 0.52)); c.fill()
        pts = [(-300, -260), (-160, -280), (60, -210), (200, -120), (260, 40), (180, 160), (60, 250), (-40, 290), (-120, 200), (-220, 60), (-330, -80)]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, (0.86, 0.80, 0.62)); c.fill_preserve(); c.set_line_width(5); rgb(c, WOOD_D, 0.6); c.stroke()
        rnd = random.Random(2)
        for _ in range(60):
            x, y = rnd.uniform(-60, 230), rnd.uniform(-150, 200)
            c.new_sub_path(); c.arc(x, y, rnd.uniform(6, 14), 0, 6.283)
        rgb(c, (0.40, 0.62, 0.38), 0.55); c.fill()
        draw_text(c, "OCÉANO PACÍFICO", -400, 200, 26, (0.35, 0.50, 0.65), RUBIK)
        draw_text(c, "PERÚ", 120, -230, 40, WOOD_D, ARCHIVO)
    return sprite("peru", d, 1060, 680)

def pin(ctx, x, y, color=RED):
    ctx.arc(x + 3, y + 5, 13, 0, 6.283); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    ctx.arc(x, y, 13, 0, 6.283); rgb(ctx, color); ctx.fill()
    ctx.arc(x - 4, y - 4, 4, 0, 6.283); rgb(ctx, PAPER, 0.7); ctx.fill()

def string(ctx, x1, y1, x2, y2, p, color=RED):
    p = clamp(p)
    if p <= 0: return
    ctx.move_to(x1, y1); ctx.line_to(lerp(x1, x2, p), lerp(y1, y2, p)); ctx.set_line_width(4); rgb(ctx, color); ctx.stroke()

def suitcase(color=ORANGE):
    def d(c):
        rrect(c, -40, -60, 80, 20, 8); c.set_line_width(8); rgb(c, WOOD_D); c.stroke()
        rrect(c, -90, -48, 180, 120, 12); rgb(c, color); c.fill()
        c.rectangle(-90, 0, 180, 10); rgb(c, tuple(x * 0.75 for x in color)); c.fill()
    return sprite(("suit", color), d, 200, 150)

def bubble_sprite(s, size=48):
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10)); e = text_extent(tmp, s, size, LILITA)
    w, h = e.width + 80, size * 2
    def d(c):
        rrect(c, -w / 2, -h / 2, w, h, 30); rgb(c, PAPER); c.fill()
        c.move_to(-w * 0.2, h / 2 - 2); c.line_to(-w * 0.32, h / 2 + 40); c.line_to(-w * 0.05, h / 2 - 2); c.close_path(); c.fill()
        draw_text(c, s, 0, 2, size, INK, LILITA)
    return sprite(("bub", s, size), d, w + 20, h + 60)

def bat():
    def d(c):
        c.move_to(0, -10); c.curve_to(-40, -40, -80, -30, -110, 0); c.curve_to(-80, -5, -70, 15, -50, 10); c.curve_to(-35, 20, -15, 10, 0, 20)
        c.curve_to(15, 10, 35, 20, 50, 10); c.curve_to(70, 15, 80, -5, 110, 0); c.curve_to(80, -30, 40, -40, 0, -10); rgb(c, INK); c.fill()
    return sprite("bat", d, 240, 90, shadow=(4, 8), blur=5)

def clapper():
    def d(c):
        c.rectangle(-170, -40, 340, 200); rgb(c, INK); c.fill()
        c.save(); c.translate(-170, -40); c.rotate(-0.25)
        c.rectangle(0, -50, 340, 50); rgb(c, PAPER); c.fill()
        for k in range(5):
            c.move_to(20 + k * 68, -50); c.line_to(54 + k * 68, -50); c.line_to(34 + k * 68, 0); c.line_to(0 + k * 68, 0); c.close_path(); rgb(c, INK); c.fill()
        c.restore()
        draw_text(c, "ALAS DE LA", 0, 40, 34, PAPER, ARCHIVO); draw_text(c, "ESPERANZA", 0, 95, 40, MUSTARD, ARCHIVO)
    return sprite("clap", d, 380, 320)

def cap():
    def d(c):
        c.move_to(-120, -10); c.line_to(0, -60); c.line_to(120, -10); c.line_to(0, 40); c.close_path(); rgb(c, INK); c.fill()
        rrect(c, -60, 10, 120, 50, 10); c.fill()
        c.move_to(90, -6); c.line_to(100, 70); c.set_line_width(5); rgb(c, MUSTARD); c.stroke()
    return sprite("cap", d, 260, 160)

def helicopter():
    def d(c):
        rrect(c, -110, -50, 220, 100, 50); rgb(c, ORANGE); c.fill()
        c.rectangle(90, -14, 180, 24); c.fill()
        c.arc(-40, -8, 34, 0, 6.283); rgb(c, SKY); c.fill()
        c.rectangle(-80, 60, 160, 10); rgb(c, INK); c.fill(); c.rectangle(-60, 48, 8, 16); c.fill(); c.rectangle(50, 48, 8, 16); c.fill()
        c.rectangle(-6, -70, 12, 22); c.fill()
    return sprite("heli", d, 400, 170)

def card(label, icon, color):
    def d(c):
        rrect(c, -170, -200, 340, 400, 20); rgb(c, PAPER); c.fill()
        c.arc(0, -50, 90, 0, 6.283); rgb(c, color); c.fill()
        icon(c)
        draw_text(c, label, 0, 130, 40, INK, LILITA)
    return sprite(("card", label), d, 360, 420)

def ic_drop(c):
    c.move_to(0, -110); c.curve_to(50, -40, 50, -20, 0, 0); c.curve_to(-50, -20, -50, -40, 0, -110); rgb(c, PAPER); c.fill()
def ic_arrow(c):
    c.move_to(-50, -60); c.line_to(30, -60); c.line_to(30, -85); c.line_to(70, -50); c.line_to(30, -15); c.line_to(30, -40); c.line_to(-50, -40); c.close_path(); rgb(c, PAPER); c.fill()
def ic_house(c):
    c.move_to(-50, -40); c.line_to(0, -100); c.line_to(50, -40); c.close_path(); rgb(c, PAPER); c.fill(); c.rectangle(-36, -42, 72, 50); c.fill()
def ic_heart(c):
    c.move_to(0, -10); c.curve_to(-70, -60, -40, -120, 0, -85); c.curve_to(40, -120, 70, -60, 0, -10); rgb(c, PAPER); c.fill()
def ic_bulb(c):
    c.arc(0, -70, 42, 0, 6.283); rgb(c, PAPER); c.fill(); c.rectangle(-20, -32, 40, 26); c.fill()
def ic_steps(c):
    for i, (x, y) in enumerate(((-40, -20), (10, -60), (40, -100))):
        c.save(); c.translate(x, y); c.scale(0.7, 1); c.arc(0, 0, 18, 0, 6.283); c.restore(); rgb(c, PAPER); c.fill()

# ------------------------------------------------------------ escenografia
def jungle_bg(ctx, t, camx=0.0, rays=True, dark=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10 - dark * 0.05, 0.25 - dark * 0.1, 0.22 - dark * 0.08); g.add_color_stop_rgb(1, 0.05, 0.13, 0.10)
    ctx.set_source(g); ctx.paint()
    if rays:
        for k in range(4):
            x = 300 + k * 430 - camx * 0.1; a = 0.06 + 0.03 * math.sin(t * 0.8 + k)
            ctx.move_to(x, 0); ctx.line_to(x + 120, 0); ctx.line_to(x + 420, H); ctx.line_to(x + 180, H); ctx.close_path(); rgb(ctx, (1, 0.97, 0.8), a); ctx.fill()
    for i in range(11):
        x = (i * 210 - camx * 0.3) % (W + 400) - 200
        tree_paper(i % 2, (0.10, 0.28, 0.21)).blit(ctx, x, 620 + (i % 3) * 20, scale=0.85)
    fg = cairo.LinearGradient(0, 560, 0, 800); fg.add_color_stop_rgba(0, *FOG, 0); fg.add_color_stop_rgba(0.5, *FOG, 0.22); fg.add_color_stop_rgba(1, *FOG, 0)
    ctx.rectangle(0, 560, W, 240); ctx.set_source(fg); ctx.fill()
    for i in range(8):
        x = (i * 290 + 80 - camx * 0.6) % (W + 500) - 250
        tree_paper((i + 1) % 2, (0.14, 0.38, 0.25)).blit(ctx, x, 800 + (i % 2) * 30, scale=1.25)
    ctx.rectangle(0, 870, W, H - 870); rgb(ctx, (0.08, 0.20, 0.13)); ctx.fill()

def jungle_fg(ctx, t, camx=0.0):
    for (x, y, r, s) in ((-30, 1000, 0.5, 1.3), (180, 1080, 0.1, 1.0), (W - 150, 1060, -0.3, 1.1), (W + 20, 960, -0.7, 1.3)):
        leaf().blit(ctx, x - camx * 1.2 % 1, y, rot=r + 0.03 * math.sin(t * 1.5 + x), scale=s)

def river(ctx, t, y=860, h=220, speed=90):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.30, 0.55, 0.62); g.add_color_stop_rgb(1, 0.18, 0.38, 0.48)
    ctx.rectangle(0, y, W, h); ctx.set_source(g); ctx.fill()
    for k in range(22):
        xx = (k * 160 + t * speed) % (W + 200) - 100; yy = y + 25 + (k * 41) % (h - 40)
        ctx.move_to(xx, yy); ctx.curve_to(xx + 20, yy - 8, xx + 40, yy + 8, xx + 64, yy); ctx.set_line_width(4); rgb(ctx, PAPER, 0.45); ctx.stroke()

def rain(ctx, t, n=170, a=0.28, slant=10):
    rnd = random.Random(8)
    for i in range(n):
        x = (rnd.random() * W + t * 140) % W; y = (rnd.random() * H + t * 1100 * (0.7 + rnd.random() * 0.5)) % H
        ctx.move_to(x, y); ctx.line_to(x - slant, y + 38); ctx.set_line_width(2.5); rgb(ctx, PAPER, a); ctx.stroke()

def flash(ctx, a):
    if a > 0: ctx.rectangle(0, 0, W, H); rgb(ctx, (1, 1, 0.95), a); ctx.fill()

def blackout(ctx, a):
    if a > 0: ctx.rectangle(0, 0, W, H); rgb(ctx, (0, 0, 0), a); ctx.fill()

def storm_sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.12, 0.13, 0.18); g.add_color_stop_rgb(1, 0.24, 0.26, 0.32)
    ctx.set_source(g); ctx.paint()

def altimeter(ctx, x, y, value, h=700):
    rrect(ctx, x - 50, y - h / 2 - 30, 100, h + 60, 20); rgb(ctx, PAPER); ctx.fill()
    for k in range(0, 31):
        yy = y + h / 2 - h * k / 30
        ctx.rectangle(x - 30, yy - 2, 30 if k % 5 == 0 else 16, 4); rgb(ctx, INK, 0.7); ctx.fill()
    py = y + h / 2 - h * value / 3000
    ctx.move_to(x + 10, py); ctx.line_to(x + 50, py - 18); ctx.line_to(x + 50, py + 18); ctx.close_path(); rgb(ctx, ORANGE); ctx.fill()
    draw_text(ctx, f"{int(value):,}".replace(",", ".") + " m", x - 70, py, 56, PAPER, LILITA, align="r")

def day_cal(ctx, d, x=1720, y=170, scale=0.6, t=0, t0=0):
    m, dd, yy = DATES[d]
    calendar(m, dd, yy, RED).blit(ctx, x, y, rot=0.04, scale=scale * back(prog(t, t0, t0 + 0.35)))
    tag(ctx, f"día {d}", x, y + 150 * scale + 40, t, t0 + 0.2, size=36, rot=-0.04)

def energy(ctx, x, y, v):
    rrect(ctx, x, y, 420, 56, 28); rgb(ctx, PAPER); ctx.fill()
    rrect(ctx, x + 8, y + 8, 404 * clamp(v), 40, 20); rgb(ctx, ORANGE if v < 0.45 else MUSTARD); ctx.fill()
    draw_text(ctx, "ENERGÍA", x + 210, y - 34, 40, PAPER, LILITA)

def push(ctx, t, T, z=0.06):
    s = 1 + z * ease_io(t / T)
    ctx.translate(W / 2, H / 2); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)

def seated(ctx, ch, x, y, s, t, expr="neutral", look=(0, 0), rot=0.0, glasses=None):
    """personaje sentado en una fila de asientos (vista frontal)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    seat_paper().blit(ctx, 0, 0, scale=1.0)
    ch.draw(ctx, 0, -60, 0.55, t, expr, look=look, arm_l=40, arm_r=-40, glasses=glasses)
    ctx.rectangle(-150, 18, 300, 14); rgb(ctx, (0.85, 0.80, 0.30)); ctx.fill()
    ctx.restore()


BLOOM = True

def make_wrap(SCENES, ORDER, zoom=0.05, look="v2"):
    """envuelve cada escena: acercamiento lento de camara, acabado (luz, papel, vineta) y transicion de franjas.
    look="v2" (por defecto desde el 2026-12-17) usa finish(); look="v1" deja la vineta oscura antigua;
    look="cine" (desde el 2026-12-21) es el acabado cinemático de kit/cine.py, con fundidos a negro;
    look="cine2" (desde el 2026-12-30) usa kit/acabado.py: LUT de color de cine, halación, viñeta y grano fino."""
    def wrap(sid):
        fn = SCENES[sid]; i = ORDER.index(sid)
        def f(ctx, t, T):
            ctx.save(); push(ctx, t, T, zoom); fn(ctx, t, T); ctx.restore()
            if look == "v1": vignette(ctx, 0.40)
            elif look == "cine2":
                # acabado de cine v2 (2026-12-30): LUT de color, halación cálida, viñeta y grano fino
                from acabado import acabado_pro
                acabado_pro(ctx, t)
                a = max(1 - t / 0.35 if i > 0 else 0, 1 - (T - t) / 0.35 if i < len(ORDER) - 1 else 0)
                if a > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, min(1, a)); ctx.fill()
            elif look == "cine":  # estilo cinemático: casi sin textura de papel, más viñeta, grano de película y fundido a negro
                finish(ctx, t, light=(0.22, 0.08), vig=0.40, paper=0.10)
                if BLOOM:
                    from estilo3d import bloom; bloom(ctx, thr=0.74, strength=0.45)   # brillo de luces (2026-12-28)
                film_grain(ctx, t, 0.05)
                a = max(1 - t / 0.35 if i > 0 else 0, 1 - (T - t) / 0.35 if i < len(ORDER) - 1 else 0)
                if a > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, min(1, a)); ctx.fill()
            else: finish(ctx, t)
            if look not in ("cine", "cine2"): stripe_wipe(ctx, t, T, d=0.5, enter=i > 0, leave=i < len(ORDER) - 1)
        return f
    return wrap

def lerp_c(a, b, x): return tuple(lerp(a[i], b[i], clamp(x)) for i in range(3))
