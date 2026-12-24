# Tom Neale, el hombre que eligió vivir solo en una isla (historia real, acabado cinemático: kit/cine.py)
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *

SIL = (0.03, 0.04, 0.07)           # siluetas
ISL = (0.05, 0.08, 0.10); ISL2 = (0.08, 0.13, 0.15)
SAND = (0.55, 0.45, 0.32); FIRE = (1.0, 0.55, 0.18); RED_SP = (0.85, 0.20, 0.18)
DUSK_T = (0.10, 0.10, 0.25); DUSK_B = (0.95, 0.50, 0.28)
DAY_T = (0.20, 0.42, 0.62); DAY_B = (0.80, 0.78, 0.68)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

# ------------------------------------------------------------------ escenario
def sky(ctx, t, kind="night", sun=None, moon=(1500, 200), stars=True):
    if kind == "night": night_sky(ctx, t, moon=moon, stars=stars)
    elif kind == "dusk":
        vgrad(ctx, DUSK_T, DUSK_B, 0, 780)
        if sun: glow(ctx, sun[0], sun[1], 520, (1.0, 0.65, 0.35), 0.55); ctx.arc(sun[0], sun[1], 70, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.86, 0.6, 0.95); ctx.fill()
    elif kind == "dawn":
        vgrad(ctx, (0.18, 0.20, 0.38), (0.98, 0.70, 0.48), 0, 780)
        if sun: glow(ctx, sun[0], sun[1], 600, (1.0, 0.80, 0.55), 0.5)
    else:
        vgrad(ctx, DAY_T, DAY_B, 0, 780)
        if sun: glow(ctx, sun[0], sun[1], 400, (1.0, 0.95, 0.8), 0.6)

def sea(ctx, t, y=760, top=(0.06, 0.18, 0.30), bot=(0.01, 0.05, 0.10), shine=None, n=16):
    vgrad(ctx, top, bot, y, 1080)
    for i in range(n):
        yy = y + 6 + (i / n) ** 1.6 * (1080 - y); amp = 2 + 6 * i / n
        ctx.move_to(0, yy)
        for x in range(0, 1960, 40): ctx.line_to(x, yy + amp * math.sin(x * 0.012 + t * 1.4 + i * 1.7))
        ctx.set_line_width(1.2 + 2 * i / n); ctx.set_source_rgba(0.75, 0.85, 1.0, 0.05 + 0.06 * i / n); ctx.stroke()
    if shine:
        sx, col = shine; rnd = random.Random(7)
        for i in range(70):
            yy = y + rnd.uniform(4, 1080 - y); w = (20 + 160 * (yy - y) / (1080 - y)) * rnd.uniform(0.3, 1.0)
            a = 0.25 + 0.25 * math.sin(t * 3 + i)
            ctx.rectangle(sx - w / 2 + 20 * math.sin(t + i), yy, w, 2.5); ctx.set_source_rgba(col[0], col[1], col[2], max(0, a)); ctx.fill()

def island(ctx, x, base, w, h, col=ISL, seed=1, trees=True):
    rnd = random.Random(seed); n = 26
    pts = []
    for i in range(n + 1):
        u = i / n; env = math.sin(math.pi * u) ** 0.8
        pts.append((x - w / 2 + u * w, base - h * env * (0.55 + 0.45 * rnd.random())))
    ctx.move_to(x - w / 2 - 40, base)
    for p in pts: ctx.line_to(*p)
    ctx.line_to(x + w / 2 + 40, base); ctx.close_path(); rgb(ctx, col); ctx.fill()
    if trees:
        for i in range(int(w / 26)):
            u = rnd.random(); px = x - w / 2 + u * w; env = math.sin(math.pi * u) ** 0.8
            py = base - h * env * 0.5 * rnd.uniform(0.4, 1.0)
            ctx.arc(px, py, rnd.uniform(8, 18), 0, 2 * math.pi); rgb(ctx, col); ctx.fill()

def shore(ctx, y=880, col=(0.20, 0.16, 0.12)):
    ctx.move_to(0, y)
    for x in range(0, 1961, 60): ctx.line_to(x, y + 14 * math.sin(x * 0.006))
    ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path(); rgb(ctx, col); ctx.fill()

def foam(ctx, t, y=880):
    for k in range(3):
        ph = (t * 0.35 + k / 3) % 1
        ctx.move_to(0, y - 8 + ph * 20)
        for x in range(0, 1961, 40): ctx.line_to(x, y - 8 + ph * 20 + 4 * math.sin(x * 0.02 + k))
        ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.25 * (1 - ph)); ctx.stroke()

def tree(ctx, x, base, h, col=SIL, seed=1, sway=0.0, t=0):
    rnd = random.Random(seed); s = sway * math.sin(t * 1.2 + seed)
    ctx.move_to(x - h * 0.035, base); ctx.line_to(x - h * 0.02 + s * 0.4, base - h * 0.6); ctx.line_to(x + h * 0.02 + s * 0.4, base - h * 0.6); ctx.line_to(x + h * 0.035, base); ctx.close_path(); rgb(ctx, col); ctx.fill()
    for i in range(9):
        a = rnd.uniform(0, 2 * math.pi); r = h * rnd.uniform(0.10, 0.20)
        ctx.arc(x + s + math.cos(a) * h * 0.18, base - h * 0.72 + math.sin(a) * h * 0.14, r, 0, 2 * math.pi); ctx.fill()

def forest(ctx, base, col, seed, x0=-50, x1=1970, hmin=200, hmax=380, t=0, sway=6):
    rnd = random.Random(seed); x = x0
    while x < x1:
        tree(ctx, x, base, rnd.uniform(hmin, hmax), col, rnd.randint(0, 999), sway, t); x += rnd.uniform(60, 140)

def ship(ctx, x, y, s, t, col=SIL, lantern=True, flip=False, sails=1.0, tilt=0.0, lcol=FIRE):
    bob = 6 * math.sin(t * 1.3 + x * 0.01); rock = 0.02 * math.sin(t * 1.1 + x) + tilt
    ctx.save(); ctx.translate(x, y + bob * s); ctx.rotate(rock); ctx.scale(-s if flip else s, s)
    ctx.move_to(-180, -40); ctx.line_to(170, -40); ctx.line_to(210, -75); ctx.line_to(150, 10); ctx.line_to(-150, 10); ctx.line_to(-200, -70); ctx.close_path(); rgb(ctx, col); ctx.fill()
    ctx.rectangle(-200, -95, 70, 55); ctx.fill()
    for mx, mh in ((-90, 300), (20, 360), (120, 280)):
        ctx.rectangle(mx - 4, -40 - mh, 8, mh); ctx.fill()
        if sails > 0:
            for k in range(3):
                sy = -40 - mh + 30 + k * mh * 0.28; sw = (70 - k * 8) * sails
                ctx.move_to(mx - sw, sy); ctx.curve_to(mx - sw * 0.9, sy + mh * 0.13, mx + sw * 0.9, sy + mh * 0.13, mx + sw, sy)
                ctx.line_to(mx + sw * 0.95, sy + mh * 0.22); ctx.line_to(mx - sw * 0.95, sy + mh * 0.22); ctx.close_path()
                ctx.set_source_rgba(col[0] + 0.08, col[1] + 0.08, col[2] + 0.10, 1); ctx.fill(); rgb(ctx, col)
    ctx.move_to(210, -75); ctx.line_to(300, -140); ctx.set_line_width(5); ctx.stroke()
    if lantern:
        for lx in (-170, 190):
            glow(ctx, lx, -110, 50, lcol, 0.6 + 0.2 * math.sin(t * 5 + lx)); ctx.arc(lx, -110, 6, 0, 2 * math.pi); rgb(ctx, (1, 0.85, 0.5)); ctx.fill()
        for wx in range(-120, 140, 45):
            ctx.rectangle(wx, -28, 10, 8); ctx.set_source_rgba(1, 0.75, 0.4, 0.7); ctx.fill()
    ctx.restore()

def rowboat(ctx, x, y, s, t, men=3, col=SIL, oar=True):
    ctx.save(); ctx.translate(x, y + 3 * math.sin(t * 2)); ctx.scale(s, s)
    ctx.move_to(-110, -20); ctx.line_to(110, -20); ctx.line_to(80, 10); ctx.line_to(-80, 10); ctx.close_path(); rgb(ctx, col); ctx.fill()
    for i in range(men):
        mx = -60 + i * 55; ctx.arc(mx, -62, 11, 0, 2 * math.pi); ctx.fill(); rrect(ctx, mx - 12, -52, 24, 34, 8); ctx.fill()
    if oar:
        a = 0.5 * math.sin(t * 3)
        ctx.move_to(-20, -40); ctx.line_to(-20 - 90 * math.cos(a), 20 + 20 * math.sin(a)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def man(ctx, x, base, h, t=0, col=SIL, pose="stand", flip=False, skins=False, beard=True, hat=False):
    s = h / 180.0; ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    run = pose == "run"; ph = t * 9
    lean = 0.18 if run else 0.0
    ctx.save(); ctx.rotate(lean)
    # piernas
    for k in (-1, 1):
        a = (0.55 * math.sin(ph) * k) if run else (0.08 * k if pose != "sit" else 0)
        ctx.save(); ctx.translate(k * 9, -74); ctx.rotate(a)
        if pose == "sit": ctx.rotate(-1.3)
        rrect(ctx, -8, 0, 16, 76, 7); ctx.fill(); ctx.restore()
    # cuerpo (con pieles: borde irregular)
    if skins:
        ctx.move_to(-26, -150); ctx.line_to(26, -150); ctx.line_to(30, -66)
        for i in range(7): ctx.line_to(30 - i * 10, -66 + (8 if i % 2 else 0))
        ctx.line_to(-30, -66); ctx.close_path(); ctx.fill()
    else:
        rrect(ctx, -22, -150, 44, 84, 16); ctx.fill()
    # brazos
    arms = {"stand": (0.15, -0.15), "wave": (0.15, -2.6), "run": (0.9 * math.sin(ph + 3), -0.9 * math.sin(ph + 3)),
            "sit": (0.6, -0.6), "read": (1.0, -1.0), "dance": (2.4 + 0.4 * math.sin(t * 4), -2.4 - 0.4 * math.sin(t * 4)),
            "plead": (-1.2, 1.2), "point": (0.15, -1.6), "aim": (-1.45, -1.55)}[pose if pose in ("stand", "wave", "run", "sit", "read", "dance", "plead", "point", "aim") else "stand"]
    for k, a in zip((-1, 1), arms):
        ctx.save(); ctx.translate(k * 22, -142); ctx.rotate(a); rrect(ctx, -6, 0, 12, 66, 6); ctx.fill(); ctx.restore()
    ctx.arc(0, -168, 17, 0, 2 * math.pi); ctx.fill()
    if beard: ctx.move_to(-14, -164); ctx.line_to(14, -164); ctx.line_to(4, -138); ctx.line_to(-4, -138); ctx.close_path(); ctx.fill()
    if skins:  # pelo largo
        ctx.move_to(-17, -175); ctx.curve_to(-30, -160, -24, -140, -20, -132); ctx.line_to(-12, -160); ctx.close_path(); ctx.fill()
    if hat: ctx.rectangle(-26, -188, 52, 6); ctx.fill(); rrect(ctx, -15, -206, 30, 20, 6); ctx.fill()
    ctx.restore(); ctx.restore()

def goat(ctx, x, base, s, t=0, col=SIL, flip=False, run=False, slit=False):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    ph = t * 10
    for i, lx in enumerate((-40, -25, 25, 40)):
        a = 0.5 * math.sin(ph + i * 1.6) if run else 0
        ctx.save(); ctx.translate(lx, -45); ctx.rotate(a); ctx.rectangle(-4, 0, 8, 45); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(0, -62); ctx.scale(1.6, 1.0); ctx.arc(0, 0, 33, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(40, -80); ctx.line_to(66, -118); ctx.line_to(82, -112); ctx.line_to(60, -70); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(80, -118); ctx.rotate(0.5); ctx.scale(1.5, 0.9); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(88, -110); ctx.line_to(90, -88); ctx.line_to(82, -104); ctx.fill()
    ctx.move_to(72, -128); ctx.curve_to(60, -160, 40, -160, 34, -140); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(70, -122); ctx.line_to(52, -118); ctx.set_line_width(5); ctx.stroke()
    if slit:
        ctx.move_to(58, -122); ctx.line_to(50, -110); ctx.set_line_width(3); ctx.set_source_rgba(1, 0.4, 0.3, 0.9); ctx.stroke()
    ctx.move_to(-52, -76); ctx.line_to(-64, -92); ctx.set_line_width(5); rgb(ctx, col); ctx.stroke()
    ctx.restore()

def cat(ctx, x, base, s, t=0, col=SIL, flip=False, eyes=True):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    ctx.save(); ctx.translate(0, -30); ctx.scale(1.0, 1.25); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.arc(4, -72, 18, 0, 2 * math.pi); ctx.fill()
    for k in (-1, 1): ctx.move_to(4 + k * 6, -84); ctx.line_to(4 + k * 16, -102); ctx.line_to(4 + k * 18, -80); ctx.close_path(); ctx.fill()
    w = 0.4 * math.sin(t * 2 + x)
    ctx.move_to(-20, -10); ctx.curve_to(-50, -10, -50 + 10 * w, -40, -36 + 20 * w, -60); ctx.set_line_width(7); ctx.stroke()
    if eyes:
        bl = 1 if (t * 0.7 + x * 0.013) % 3 > 0.12 else 0.1
        for k in (-1, 1):
            glow(ctx, 4 + k * 7, -74, 10, (0.6, 1.0, 0.4), 0.6 * bl)
            ctx.save(); ctx.translate(4 + k * 7, -74); ctx.scale(1, bl); ctx.arc(0, 0, 3.2, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.8, 1.0, 0.5, 1); ctx.fill()
    ctx.restore()

def rat(ctx, x, base, s, t=0, col=SIL, flip=False):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    ctx.save(); ctx.translate(0, -14); ctx.scale(1.7, 1); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(22, -18); ctx.line_to(40, -12); ctx.line_to(22, -6); ctx.fill()
    ctx.move_to(-22, -10); ctx.curve_to(-50, -4, -60, -20, -76, -14); ctx.set_line_width(3); ctx.stroke()
    glow(ctx, 30, -15, 6, WARN, 0.9); ctx.arc(30, -15, 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.3, 0.2, 1); ctx.fill()
    ctx.restore()

def sea_lion(ctx, x, base, s, t=0, col=SIL, flip=False):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    lift = 10 * math.sin(t * 1.5 + x)
    ctx.move_to(-110, 0); ctx.curve_to(-60, -40, 10, -50, 40, -80 - lift); ctx.curve_to(55, -110 - lift, 80, -110 - lift, 85, -95 - lift)
    ctx.line_to(60, -60); ctx.curve_to(50, -20, 30, 0, 20, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-10, -10); ctx.line_to(20, 0); ctx.line_to(-30, 0); ctx.fill()
    ctx.restore()

def fire(ctx, x, y, s, t, sparks=True):
    glow(ctx, x, y - 30 * s, 380 * s, FIRE, 0.55 + 0.08 * math.sin(t * 13))
    glow(ctx, x, y - 20 * s, 130 * s, (1.0, 0.85, 0.5), 0.7)
    for i, (c, hh, ww) in enumerate(((FIRE, 120, 46), ((1.0, 0.78, 0.30), 80, 30), ((1.0, 0.95, 0.75), 42, 15))):
        f = 1 + 0.15 * math.sin(t * 17 + i * 2.1)
        ctx.move_to(x - ww * s, y); ctx.curve_to(x - ww * s, y - hh * 0.5 * s, x + 8 * s * math.sin(t * 9), y - hh * s * f, x, y - hh * s * f)
        ctx.curve_to(x - 8 * s * math.sin(t * 7), y - hh * s * f, x + ww * s, y - hh * 0.5 * s, x + ww * s, y); ctx.close_path(); rgb(ctx, c); ctx.fill()
    for k in (-1, 1):
        ctx.save(); ctx.translate(x, y); ctx.rotate(k * 0.35); ctx.rectangle(-60 * s, -6 * s, 120 * s, 12 * s); rgb(ctx, (0.18, 0.10, 0.06)); ctx.fill(); ctx.restore()
    if sparks:
        rnd = random.Random(3)
        for i in range(16):
            ph = (t * rnd.uniform(0.4, 0.9) + rnd.random()) % 1
            px = x + rnd.uniform(-40, 40) * s + 20 * s * math.sin(t * 2 + i); py = y - (60 + ph * 300) * s
            ctx.arc(px, py, 2.5 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.75, 0.35, 1 - ph); ctx.fill()

def hut(ctx, x, base, s, col=SIL, lit=False, t=0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s); rgb(ctx, col)
    ctx.rectangle(-100, -110, 200, 110); ctx.fill()
    ctx.move_to(-140, -100); ctx.line_to(0, -210); ctx.line_to(140, -100); ctx.close_path(); ctx.fill()
    for i in range(14):
        ctx.move_to(-140 + i * 20, -100 + (i % 2) * 6); ctx.line_to(-130 + i * 20, -86); ctx.set_line_width(4); ctx.stroke()
    if lit:
        glow(ctx, 0, -50, 140, FIRE, 0.4 + 0.1 * math.sin(t * 9))
        rrect(ctx, -32, -90, 64, 90, 8); ctx.set_source_rgba(1.0, 0.62, 0.28, 0.9); ctx.fill()
    ctx.restore()

def book(ctx, x, y, s, t, glow_on=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow_on: glow(ctx, 0, -20, 260, (1.0, 0.85, 0.55), 0.45)
    for k in (-1, 1):
        ctx.move_to(0, 0); ctx.curve_to(k * 60, -20, k * 140, -10, k * 170, 0); ctx.line_to(k * 170, -150)
        ctx.curve_to(k * 140, -160, k * 60, -170, 0, -150); ctx.close_path(); rgb(ctx, (0.92, 0.86, 0.72)); ctx.fill()
        for i in range(7):
            yy = -130 + i * 16
            ctx.move_to(k * 20, yy); ctx.line_to(k * 150, yy + 4); ctx.set_line_width(2.4); ctx.set_source_rgba(0.35, 0.28, 0.20, 0.5); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -150); ctx.set_line_width(3); ctx.set_source_rgba(0.3, 0.2, 0.15, 0.7); ctx.stroke()
    ctx.restore()

def dividers(ctx, x, y, s, open_=0.35, col=GOLD):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in (-1, 1):
        ctx.save(); ctx.rotate(k * open_); ctx.move_to(-7, 0); ctx.line_to(7, 0); ctx.line_to(1.5, 260); ctx.line_to(-1.5, 260); ctx.close_path(); rgb(ctx, col); ctx.fill(); ctx.restore()
    ctx.arc(0, 0, 20, 0, 2 * math.pi); rgb(ctx, col); ctx.fill(); ctx.arc(0, 0, 8, 0, 2 * math.pi); rgb(ctx, (0.3, 0.22, 0.1)); ctx.fill()
    ctx.restore()

def item_card(ctx, x, y, s, title, kind, t, t0, col=GOLD):
    p = prog(t, t0, t0 + 0.4)
    if p <= 0: return
    sc = (0.6 + 0.4 * back(p)) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -120, 220, 240, 22); ctx.set_source_rgba(0.03, 0.06, 0.10, 0.85); ctx.fill()
    neon_line(ctx, [(-110, -120), (110, -120), (110, 120), (-110, 120)], col, 3, 1.0, closed=True, glow_w=10)
    rgb(ctx, col)
    if kind == "musket":
        ctx.save(); ctx.rotate(-0.5); ctx.rectangle(-80, -8, 150, 10); ctx.fill(); ctx.move_to(-80, -8); ctx.line_to(-100, 18); ctx.line_to(-60, 6); ctx.fill(); ctx.restore()
    elif kind == "powder":
        rrect(ctx, -40, -60, 80, 90, 14); ctx.fill(); ctx.rectangle(-12, -80, 24, 22); ctx.fill()
    elif kind == "axe":
        ctx.save(); ctx.rotate(0.5); ctx.rectangle(-6, -80, 12, 150); ctx.fill(); ctx.move_to(6, -80); ctx.curve_to(60, -90, 70, -30, 6, -30); ctx.fill(); ctx.restore()
    elif kind == "knife":
        ctx.save(); ctx.rotate(-0.6); ctx.rectangle(-70, -8, 50, 16); ctx.fill(); ctx.move_to(-20, -10); ctx.line_to(70, -2); ctx.line_to(-20, 10); ctx.fill(); ctx.restore()
    elif kind == "pot":
        ctx.move_to(-60, -40); ctx.line_to(60, -40); ctx.curve_to(60, 40, -60, 40, -60, -40); ctx.fill(); ctx.rectangle(-70, -48, 140, 10); ctx.fill()
    elif kind == "bible":
        rrect(ctx, -50, -70, 100, 130, 8); ctx.fill(); ctx.rectangle(-6, -50, 12, 70); rgb(ctx, (0.05, 0.05, 0.08)); ctx.fill(); ctx.rectangle(-26, -30, 52, 12); ctx.fill()
    elif kind == "clothes":
        ctx.move_to(-60, -60); ctx.line_to(-25, -70); ctx.line_to(0, -55); ctx.line_to(25, -70); ctx.line_to(60, -60); ctx.line_to(75, -20); ctx.line_to(45, -10); ctx.line_to(45, 50); ctx.line_to(-45, 50); ctx.line_to(-45, -10); ctx.line_to(-75, -20); ctx.close_path(); ctx.fill()
    elif kind == "goat": goat(ctx, -10, 40, 0.8, t, col)
    elif kind == "book": book(ctx, 0, 40, 0.45, t, False)
    elif kind == "eye":
        ctx.save(); ctx.scale(1.6, 0.9); ctx.arc(0, -20, 40, 0, 2 * math.pi); ctx.restore(); ctx.set_line_width(6); ctx.stroke(); ctx.arc(0, -20, 16, 0, 2 * math.pi); ctx.fill()
    elif kind == "note":
        ctx.arc(-20, 20, 18, 0, 2 * math.pi); ctx.fill(); ctx.rectangle(-4, -70, 8, 90); ctx.fill(); ctx.move_to(4, -70); ctx.curve_to(40, -60, 40, -30, 30, -20); ctx.set_line_width(8); ctx.stroke()
    label(ctx, title, 0, 92, 30, WHITE, font=LILITA)
    ctx.restore()

def note(ctx, x, y, s, col=(1, 0.85, 0.5), a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgba(col[0], col[1], col[2], a)
    ctx.save(); ctx.translate(-14, 0); ctx.scale(1.3, 1); ctx.arc(0, 0, 11, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.rectangle(-2, -60, 5, 60); ctx.fill(); ctx.move_to(3, -60); ctx.curve_to(26, -52, 28, -30, 18, -20); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def night_shore(ctx, t, fire_x=None, moon=(1520, 180), isl=True):
    sky(ctx, t, "night", moon=moon)
    sea(ctx, t, 700, shine=(moon[0], (0.85, 0.90, 1.0)) if moon else None)
    if isl: island(ctx, 760, 760, 1500, 430, ISL, seed=4)
    if fire_x: fire(ctx, fire_x, 742, 0.35, t)


# ------------------------------------------------------------------ piezas nuevas (atolón)
LAG = (0.25, 0.75, 0.80); REEF = (0.55, 0.85, 0.85)
def palm(ctx, x, base, h, col=SIL, t=0, seed=1, lean=0.15):
    s = 6 * math.sin(t * 1.1 + seed)
    tx, ty = x + h * lean + s, base - h
    ctx.move_to(x - 7, base); ctx.curve_to(x, base - h * 0.5, tx - 10, ty + h * 0.2, tx - 3, ty)
    ctx.line_to(tx + 3, ty); ctx.curve_to(tx - 4, ty + h * 0.2, x + 8, base - h * 0.5, x + 7, base); ctx.close_path(); rgb(ctx, col); ctx.fill()
    for i in range(7):
        a = -math.pi + i * math.pi / 6 + 0.08 * math.sin(t * 1.5 + i + seed)
        ex, ey = tx + math.cos(a) * h * 0.42, ty + math.sin(a) * h * 0.18 + h * 0.10
        ctx.move_to(tx, ty); ctx.curve_to(tx + math.cos(a) * h * 0.2, ty - h * 0.10, ex - math.cos(a) * 10, ey - 12, ex, ey)
        ctx.curve_to(ex - math.cos(a) * 20, ey - 2, tx + math.cos(a) * h * 0.2, ty - h * 0.03, tx, ty + 4); ctx.close_path(); ctx.fill()
    for k in (-1, 1): ctx.arc(tx + k * 7, ty + 10, 7, 0, 2 * math.pi); ctx.fill()

def motu(ctx, x, base, w, col=ISL, t=0, seed=1, palms=6, ph=160):
    ctx.save(); ctx.translate(x, base); ctx.scale(1, 0.22); ctx.arc(0, 0, w / 2, math.pi, 2 * math.pi); ctx.restore(); rgb(ctx, col); ctx.fill()
    rnd = random.Random(seed)
    for i in range(palms):
        px = x - w * 0.4 + rnd.random() * w * 0.8; palm(ctx, px, base - 4, rnd.uniform(0.7, 1.1) * ph, col, t, seed + i, rnd.uniform(-0.25, 0.25))

def atoll_top(ctx, cx, cy, rx, ry, t, p=1.0, n=22, keep=None, glow_on=True):
    """atolón visto desde arriba: anillo de arrecife, laguna turquesa e islotes"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.15, 0.62, 0.70, 0.55 * p); ctx.fill()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_line_width(14); ctx.set_source_rgba(0.75, 0.95, 0.95, 0.55 * p); ctx.stroke()
    rnd = random.Random(9)
    for i in range(n):
        a = i / n * 2 * math.pi + rnd.uniform(-0.08, 0.08); show = keep is None or i in keep
        if not show or prog(p, i / n * 0.8, i / n * 0.8 + 0.2) <= 0: continue
        x, y = cx + math.cos(a) * rx, cy + math.sin(a) * ry; r = rnd.uniform(14, 34) * (1.6 if i == 0 else 1)
        ctx.save(); ctx.translate(x, y); ctx.rotate(a + math.pi / 2); ctx.scale(1.8, 0.8); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        rgb(ctx, (0.85, 0.80, 0.62)); ctx.fill()
        ctx.save(); ctx.translate(x, y); ctx.rotate(a + math.pi / 2); ctx.scale(1.4, 0.55); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        rgb(ctx, (0.16, 0.45, 0.25)); ctx.fill()

def yacht(ctx, x, y, s, t, col=SIL, flip=False, tilt=0.0, light=False):
    bob = 5 * math.sin(t * 1.4 + x * 0.01)
    ctx.save(); ctx.translate(x, y + bob * s); ctx.rotate(0.02 * math.sin(t * 1.2) + tilt); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    ctx.move_to(-150, -20); ctx.line_to(160, -20); ctx.line_to(120, 14); ctx.line_to(-120, 14); ctx.close_path(); ctx.fill()
    ctx.rectangle(-40, -46, 80, 26); ctx.fill(); ctx.rectangle(-4, -330, 8, 310); ctx.fill()
    ctx.move_to(4, -320); ctx.line_to(140, -30); ctx.line_to(4, -30); ctx.close_path(); ctx.set_source_rgba(min(1, col[0] + 0.10), min(1, col[1] + 0.10), min(1, col[2] + 0.12), 1); ctx.fill()
    ctx.move_to(-4, -300); ctx.line_to(-120, -30); ctx.line_to(-4, -30); ctx.close_path(); ctx.fill()
    if light: glow(ctx, 0, -330, 40, (1, 0.9, 0.6), 0.6 + 0.3 * math.sin(t * 4))
    ctx.restore()

def steamer(ctx, x, y, s, t, col=SIL, smoke=True):
    bob = 4 * math.sin(t * 1.2 + x)
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(s, s); rgb(ctx, col)
    ctx.move_to(-260, -40); ctx.line_to(250, -40); ctx.line_to(290, -80); ctx.line_to(220, 16); ctx.line_to(-230, 16); ctx.close_path(); ctx.fill()
    ctx.rectangle(-120, -100, 200, 60); ctx.fill(); ctx.rectangle(-60, -150, 100, 50); ctx.fill(); ctx.rectangle(-20, -220, 40, 80); ctx.fill()
    ctx.rectangle(-230, -150, 6, 110); ctx.fill(); ctx.rectangle(180, -170, 6, 130); ctx.fill()
    for wx in range(-200, 220, 40): ctx.arc(wx, -20, 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.8, 0.5, 0.6); ctx.fill()
    if smoke:
        for i in range(6):
            ph = (t * 0.25 + i / 6) % 1
            ctx.arc(-ph * 220, -230 - ph * 160, 18 + 40 * ph, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.6, 0.65, 0.35 * (1 - ph)); ctx.fill()
    ctx.restore()

def tin_hut(ctx, x, base, s, col=SIL, lit=False, t=0, tanks=True):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s); rgb(ctx, col)
    ctx.rectangle(-150, -130, 300, 130); ctx.fill()
    ctx.move_to(-175, -125); ctx.line_to(175, -165); ctx.line_to(175, -145); ctx.line_to(-175, -105); ctx.close_path(); ctx.fill()
    for i in range(12):
        ctx.move_to(-170 + i * 30, -127 - i * 3.3); ctx.line_to(-170 + i * 30, -108 - i * 3.3); ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.stroke()
    rgb(ctx, col)
    if tanks:
        for k, tx in enumerate((200, 280)):
            rrect(ctx, tx - 34, -120, 68, 120, 14); ctx.fill()
            for j in range(3): ctx.rectangle(tx - 34, -100 + j * 34, 68, 3); ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill(); rgb(ctx, col)
    if lit:
        glow(ctx, -60, -70, 160, FIRE, 0.35 + 0.08 * math.sin(t * 7))
        rrect(ctx, -90, -100, 60, 50, 4); ctx.set_source_rgba(1.0, 0.70, 0.35, 0.95); ctx.fill()
        rrect(ctx, 30, -105, 50, 105, 4); ctx.set_source_rgba(1.0, 0.62, 0.28, 0.7); ctx.fill()
    ctx.restore()

def pig(ctx, x, base, s, t=0, col=SIL, flip=False, run=False):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    for i, lx in enumerate((-35, -20, 22, 36)):
        a = 0.5 * math.sin(t * 11 + i * 1.6) if run else 0
        ctx.save(); ctx.translate(lx, -26); ctx.rotate(a); ctx.rectangle(-5, 0, 10, 26); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(0, -46); ctx.scale(1.7, 1.0); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.arc(52, -52, 20, 0, 2 * math.pi); ctx.fill(); rrect(ctx, 64, -58, 18, 16, 5); ctx.fill()
    ctx.move_to(44, -68); ctx.line_to(50, -86); ctx.line_to(58, -68); ctx.fill()
    ctx.move_to(-50, -54); ctx.curve_to(-64, -64, -58, -76, -66, -70); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def chicken(ctx, x, base, s, t=0, col=SIL, flip=False):
    ctx.save(); ctx.translate(x, base); ctx.scale(-s if flip else s, s); rgb(ctx, col)
    peck = max(0, math.sin(t * 3 + x)) ** 8 * 0.6
    ctx.rectangle(-6, -20, 3, 20); ctx.fill(); ctx.rectangle(4, -20, 3, 20); ctx.fill()
    ctx.save(); ctx.translate(0, -34); ctx.scale(1.3, 1); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(-20, -40); ctx.line_to(-36, -62); ctx.line_to(-14, -46); ctx.fill()
    ctx.save(); ctx.translate(18, -46); ctx.rotate(peck); ctx.arc(6, -10, 10, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(14, -12); ctx.line_to(24, -8); ctx.line_to(14, -4); ctx.set_source_rgba(1, 0.7, 0.2, 1); ctx.fill()
    ctx.move_to(2, -20); ctx.line_to(6, -26); ctx.line_to(10, -20); ctx.set_source_rgba(0.9, 0.2, 0.15, 1); ctx.fill()
    ctx.restore(); ctx.restore()

def heli(ctx, x, y, s, t, col=SIL):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 2)); ctx.scale(s, s); rgb(ctx, col)
    ctx.save(); ctx.scale(1.6, 1); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(60, -10); ctx.line_to(220, -20); ctx.line_to(220, -4); ctx.line_to(60, 14); ctx.fill()
    ctx.rectangle(210, -50, 10, 50); ctx.fill(); ctx.rectangle(-4, -60, 8, 20); ctx.fill()
    w = 200 * abs(math.cos(t * 25)); ctx.rectangle(-w, -64, 2 * w, 6); ctx.fill()
    ctx.rectangle(-60, 48, 120, 5); ctx.fill(); ctx.rectangle(-40, 36, 5, 14); ctx.fill(); ctx.rectangle(35, 36, 5, 14); ctx.fill()
    ctx.save(); ctx.scale(1.2, 0.8); ctx.arc(-40, -10, 22, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.6, 0.8, 1.0, 0.35); ctx.fill()
    ctx.restore()

def bird(ctx, x, y, s, t, col=SIL, seed=0):
    f = math.sin(t * 6 + seed) * 0.6
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rgb(ctx, col)
    ctx.move_to(-60, -20 * f); ctx.curve_to(-30, -30 * f - 6, -10, -8, 0, 0); ctx.curve_to(10, -8, 30, -30 * f - 6, 60, -20 * f)
    ctx.curve_to(30, -20 * f + 6, 10, 4, 0, 6); ctx.curve_to(-10, 4, -30, -20 * f + 6, -60, -20 * f); ctx.fill()
    ctx.move_to(0, 4); ctx.line_to(-8, 26); ctx.line_to(0, 18); ctx.line_to(8, 26); ctx.close_path(); ctx.fill()
    ctx.restore()

def coins(ctx, x, y, s, t):
    glow(ctx, x, y - 40 * s, 320 * s, GOLD, 0.45 + 0.1 * math.sin(t * 3))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -90, 300, 110, 10); rgb(ctx, (0.30, 0.18, 0.08)); ctx.fill()
    ctx.save(); ctx.translate(0, -90); ctx.rotate(-0.25 - 0.05 * math.sin(t)); rrect(ctx, -150, -60, 300, 60, 16); rgb(ctx, (0.38, 0.23, 0.10)); ctx.fill(); ctx.restore()
    rnd = random.Random(4)
    for i in range(26):
        cx, cy = rnd.uniform(-130, 130), rnd.uniform(-115, -85)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.5); ctx.arc(0, 0, 16, 0, 2 * math.pi); ctx.restore(); rgb(ctx, (1, 0.80, 0.30)); ctx.fill()
    for i in range(10):
        ph = (t * 0.5 + i / 10) % 1; a = i * 2.4
        ctx.arc(math.cos(a) * 120 * ph, -110 - 120 * ph, 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.95, 0.6, 1 - ph); ctx.fill()
    ctx.restore()

def icon(ctx, kind, x, y, s, col=GOLD, t=0):
    """iconos simples en neón para tarjetas"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rgb(ctx, col)
    if kind == "radio":
        rrect(ctx, -70, -40, 140, 90, 12); ctx.fill(); ctx.move_to(40, -40); ctx.line_to(70, -100); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(-25, 5, 24, 0, 2 * math.pi); rgb(ctx, (0.05, 0.05, 0.08)); ctx.fill()
    elif kind == "shoe":
        ctx.move_to(-80, 20); ctx.line_to(-75, -30); ctx.line_to(-20, -30); ctx.curve_to(20, 0, 60, -5, 85, 10); ctx.line_to(85, 30); ctx.line_to(-80, 30); ctx.close_path(); ctx.fill()
        ctx.rectangle(-82, 30, 168, 12); rgb(ctx, (0.95, 0.95, 0.95)); ctx.fill()
    elif kind == "can":
        rrect(ctx, -45, -60, 90, 120, 10); ctx.fill(); ctx.rectangle(-45, -20, 90, 40); rgb(ctx, (0.95, 0.4, 0.25)); ctx.fill()
    elif kind == "flour":
        ctx.move_to(-55, 60); ctx.curve_to(-70, 0, -50, -50, -30, -60); ctx.line_to(30, -60); ctx.curve_to(50, -50, 70, 0, 55, 60); ctx.close_path(); ctx.fill()
        ctx.rectangle(-36, -72, 72, 14); ctx.fill()
    elif kind == "bandage":
        ctx.save(); ctx.rotate(-0.6); rrect(ctx, -90, -26, 180, 52, 26); ctx.fill(); ctx.rectangle(-30, -26, 60, 52); rgb(ctx, (0.95, 0.85, 0.7)); ctx.fill(); ctx.restore()
    elif kind == "tools": item_card_shape(ctx, "axe")
    elif kind == "fish":
        ctx.move_to(-70, 0); ctx.curve_to(-30, -45, 40, -40, 60, 0); ctx.curve_to(40, 40, -30, 45, -70, 0); ctx.fill(); ctx.move_to(60, 0); ctx.line_to(95, -30); ctx.line_to(95, 30); ctx.close_path(); ctx.fill()
    elif kind == "lobster":
        ctx.save(); ctx.scale(1, 0.5); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        for k in (-1, 1): ctx.arc(70, k * 35, 20, 0, 2 * math.pi); ctx.fill(); ctx.move_to(-50, k * 5); ctx.line_to(-90, k * 40); ctx.set_line_width(5); ctx.stroke()
    elif kind == "egg":
        ctx.save(); ctx.scale(0.8, 1); ctx.arc(0, 0, 55, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    elif kind == "papaya":
        ctx.save(); ctx.scale(0.7, 1); ctx.arc(0, 0, 65, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        for i in range(5): ctx.arc(-6 + (i % 2) * 12, -30 + i * 14, 6, 0, 2 * math.pi); rgb(ctx, (0.1, 0.1, 0.1)); ctx.fill()
    elif kind == "coconut":
        ctx.arc(0, 0, 58, 0, 2 * math.pi); ctx.fill()
        for k in (-1, 0, 1): ctx.arc(k * 18, -18 + abs(k) * 6, 7, 0, 2 * math.pi); rgb(ctx, (0.1, 0.06, 0.03)); ctx.fill()
    elif kind == "breadfruit":
        ctx.arc(0, 0, 58, 0, 2 * math.pi); ctx.fill()
        for i in range(12):
            a = i * 0.52; ctx.arc(math.cos(a) * 30, math.sin(a) * 30, 6, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    elif kind == "pearl":
        glow(ctx, 0, 0, 80, (1, 1, 1), 0.4); ctx.arc(0, 0, 36, 0, 2 * math.pi); rgb(ctx, (0.95, 0.95, 1.0)); ctx.fill()
    elif kind == "camera":
        rrect(ctx, -70, -40, 120, 80, 10); ctx.fill(); ctx.move_to(50, -20); ctx.line_to(90, -40); ctx.line_to(90, 40); ctx.line_to(50, 20); ctx.fill()
        ctx.arc(-40, -60, 22, 0, 2 * math.pi); ctx.fill(); ctx.arc(10, -60, 22, 0, 2 * math.pi); ctx.fill()
    elif kind == "mirror":
        ctx.arc(0, -20, 45, 0, 2 * math.pi); ctx.fill(); ctx.rectangle(-8, 20, 16, 50); ctx.fill()
        ctx.arc(-12, -32, 12, 0, 2 * math.pi); rgb(ctx, (1, 1, 1)); ctx.fill()
    ctx.restore()

def item_card_shape(ctx, kind):
    ctx.save(); ctx.rotate(0.5); ctx.rectangle(-6, -80, 12, 150); ctx.fill(); ctx.move_to(6, -80); ctx.curve_to(60, -90, 70, -30, 6, -30); ctx.fill(); ctx.restore()

def card(ctx, x, y, s, title, kind, t, t0, col=GOLD, cross=False):
    p = prog(t, t0, t0 + 0.4)
    if p <= 0: return
    sc = (0.6 + 0.4 * back(p)) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -120, 220, 240, 22); ctx.set_source_rgba(0.03, 0.06, 0.10, 0.85); ctx.fill()
    neon_line(ctx, [(-110, -120), (110, -120), (110, 120), (-110, 120)], col, 3, 1.0, closed=True, glow_w=10)
    icon(ctx, kind, 0, -15, 0.9, col, t)
    if cross:
        neon_line(ctx, [(-80, -95), (80, 65)], WARN, 9, prog(t, t0 + 0.5, t0 + 0.9), glow_w=18)
        neon_line(ctx, [(80, -95), (-80, 65)], WARN, 9, prog(t, t0 + 0.7, t0 + 1.1), glow_w=18)
    label(ctx, title, 0, 92, 30, WHITE, font=LILITA)
    ctx.restore()

def lying_man(ctx, x, y, s, t, col=SIL):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rgb(ctx, col)
    br = 2 * math.sin(t * 1.3)
    ctx.arc(-150, -30, 26, 0, 2 * math.pi); ctx.fill()
    rrect(ctx, -125, -50 - br, 150, 50 + br, 22); ctx.fill()
    rrect(ctx, 20, -36, 160, 30, 14); ctx.fill()
    ctx.restore()

def bed(ctx, x, y, s, col=(0.10, 0.08, 0.07)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rgb(ctx, col)
    ctx.rectangle(-240, -10, 480, 40); ctx.fill(); ctx.rectangle(-240, 30, 16, 60); ctx.fill(); ctx.rectangle(224, 30, 16, 60); ctx.fill()
    ctx.rectangle(-250, -70, 18, 160); ctx.fill()
    ctx.restore()

def counter(ctx, s, x, y, size=120, col=GOLD):
    label(ctx, s, x, y, size, col, font=LILITA)

def years_bar(ctx, t, t0, y=900, hi=None):
    """línea de tiempo 1952-1977 con las tres estancias"""
    x0, x1 = 260, 1660; f = lambda yr: x0 + (yr - 1952) / 25 * (x1 - x0)
    p = ease(prog(t, t0, t0 + 1.2))
    ctx.rectangle(x0, y - 4, (x1 - x0) * p, 8); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    for i, (a, b) in enumerate(((1952.8, 1954.5), (1960.2, 1964.0), (1967.4, 1977.2))):
        q = ease(prog(t, t0 + 0.5 + i * 0.5, t0 + 1.1 + i * 0.5))
        if q <= 0: continue
        col = GOLD if hi is None or hi == i else (0.5, 0.5, 0.55)
        rrect(ctx, f(a), y - 16, (f(b) - f(a)) * q, 32, 10); rgb(ctx, col); ctx.fill()
    for yr in (1952, 1960, 1967, 1977):
        label(ctx, str(yr), f(yr), y + 50, 30, WHITE)

# ------------------------------------------------------------------ mapa del Pacífico sur
def LL(lon, lat):
    lon = lon + 360 if lon < 0 else lon
    return (160 + (lon - 165) * 32, 60 + (-8 - lat) * 24)
NZ_N = [(172.7, -34.4), (174.3, -35.3), (175.9, -37.5), (178.5, -37.7), (177.9, -39.1), (176.9, -39.6), (176.2, -41.0), (175.2, -41.6),
        (174.6, -41.3), (175.0, -39.9), (173.8, -39.2), (174.6, -38.0), (174.4, -36.8), (172.7, -34.4)]
NZ_S = [(172.7, -40.5), (174.3, -41.0), (174.0, -41.8), (173.0, -43.0), (172.7, -43.8), (171.3, -44.5), (170.6, -45.9), (169.0, -46.6),
        (166.5, -46.0), (166.6, -45.3), (168.3, -44.0), (170.5, -42.9), (171.4, -41.7), (172.1, -40.8), (172.7, -40.5)]
def pac_map(ctx, t, p=1.0, nz=True):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t, 80, CYAN)
    if nz:
        for poly in (NZ_N, NZ_S):
            pts = [LL(*c) for c in poly]
            ctx.move_to(*pts[0])
            for q in pts[1:]: ctx.line_to(*q)
            ctx.close_path(); ctx.set_source_rgba(0.10, 0.20, 0.26, 0.9 * p); ctx.fill()
            neon_line(ctx, pts, CYAN, 4, p, glow_w=14)
    label(ctx, "OCÉANO PACÍFICO", 1100, 640, 40, (0.6, 0.8, 0.95), font=LILITA)
def pin_at(ctx, lon, lat, name, t, t0, col=WARN, dx=0, dy=-40, size=34):
    x, y = LL(lon, lat); p = pop(t, t0)
    if prog(t, t0, t0 + 0.1) <= 0: return x, y
    glow(ctx, x, y, 50 * p, col, 0.6); ctx.arc(x, y, 10 * p, 0, 2 * math.pi); rgb(ctx, col); ctx.fill()
    if name: label(ctx, name, x + dx, y + dy, size, WHITE, font=LILITA)
    return x, y
SUW = (-163.11, -13.27); RARO = (-159.78, -21.23); MOOREA = (-149.83, -17.53); MANI = (-161.0, -10.4)
WELL = (174.8, -41.3); GREY = (171.2, -42.45); TIMA = (171.25, -44.4)

def day_scene(ctx, t, sun=(1550, 180), y=640):
    sky(ctx, t, "day", sun=sun); sea(ctx, t, y, top=(0.20, 0.55, 0.68), bot=(0.06, 0.25, 0.38))

def lagoon_shore(ctx, t, y=820):
    shore(ctx, y, (0.78, 0.70, 0.52)); foam(ctx, t, y + 2)

def dusk_scene(ctx, t, sun=(1400, 640), y=700):
    sky(ctx, t, "dusk", sun=sun); sea(ctx, t, y, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16), shine=(sun[0], (1, 0.8, 0.5)))

def night_atoll(ctx, t, moon=(1560, 170), hut_x=700, lit=True):
    sky(ctx, t, "night", moon=moon); sea(ctx, t, 700, shine=(moon[0], (0.85, 0.90, 1.0)) if moon else None)
    motu(ctx, 820, 760, 1700, ISL, t, seed=3, palms=9, ph=230)
    tin_hut(ctx, hut_x, 752, 0.75, ISL, lit, t)

def ab_card(ctx, t, i, L, txt, col, draw):
    p = prog(t, 0.8 + i * 0.5, 1.3 + i * 0.5)
    if p <= 0: return
    x = 560 + i * 800; s = 0.7 + 0.3 * back(p)
    ctx.save(); ctx.translate(x, 560); ctx.scale(s, s)
    glow(ctx, 0, 0, 330, col, 0.15)
    rrect(ctx, -300, -230, 600, 460, 30); ctx.set_source_rgba(0.04, 0.08, 0.14, 0.92); ctx.fill()
    neon_line(ctx, [(-300, -230), (300, -230), (300, 230), (-300, 230)], col, 4, 1, closed=True)
    draw_text(ctx, L, 0, -100, 150, col, LILITA); label(ctx, txt, 0, 40, 40, WHITE, font=LILITA)
    draw(ctx); ctx.restore()

def pill(ctx, s, x, y, t, t0, col=(0.95, 0.55, 0.15), size=54, w=None):
    p = pop(t, t0)
    if prog(t, t0, t0 + 0.05) <= 0: return
    w = w or (len(s) * size * 0.55 + 80)
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    rrect(ctx, -w / 2, -size * 1.1, w, size * 2.2, size); ctx.set_source_rgba(col[0], col[1], col[2], 0.95); ctx.fill()
    draw_text(ctx, s, 0, 0, size, WHITE, LILITA); ctx.restore()

# ------------------------------------------------------------------ escenas
# desde 2026-12-24 el largo lleva subtítulos palabra a palabra abajo (y ~ 985-1040): nada de pegatinas ni etiquetas ahí
_sticker, _tag = sticker, tag
def sticker(ctx, s, x, y, *a, **k): return _sticker(ctx, s, x, min(y, 850), *a, **k)
def tag(ctx, s, x, y, *a, **k): return _tag(ctx, s, x, min(y, 900), *a, **k)
def s01(ctx, t, T):
    night_atoll(ctx, t, hut_x=720, lit=True)
    rowboat(ctx, 1380, 800, 0.55, t, men=0, oar=False)
    a = 0.5 + 0.5 * math.sin(t * 9)
    if t > T * 0.25: glow(ctx, 720, 640, 260, WARN, 0.25 * a)
    tag(ctx, "Atolón de Suwarrow", 360, 110, t, 0.2, size=44); tag(ctx, "mayo de 1954", 360, 195, t, 0.6, size=38)
    sticker(ctx, "SOLO EN UNA ISLA", 1300, 330, t, 0.0, style="orange", size=80, rot=0.03)
    tag(ctx, "Pacífico Sur", 1450, 470, t, T * 0.5, size=34)

def s02(ctx, t, T):
    vgrad(ctx, (0.05, 0.04, 0.05), (0.14, 0.10, 0.08)); glow(ctx, 1500, 260, 520, FIRE, 0.18)
    rrect(ctx, 1380, 150, 260, 200, 8); ctx.set_source_rgba(0.15, 0.25, 0.40, 0.6); ctx.fill()
    bed(ctx, 760, 760, 1.4); lying_man(ctx, 760, 742, 1.4, t, (0.02, 0.02, 0.03))
    for k, cx in enumerate((1150, 1260)):
        ctx.arc(cx, 820, 46, 0, 2 * math.pi); rgb(ctx, (0.25, 0.16, 0.08)); ctx.fill()
    d = min(4, 1 + int(prog(t, 0.6, T * 0.8) * 4))
    big_number(ctx, f"DÍA {d}", 400, 300, t, 0.4, 140, GOLD)
    card(ctx, 1500, 560, 0.9, "sin radio", "radio", t, T * 0.35, cross=True)
    sticker(ctx, "NADIE LO SABÍA", 1080, 210, t, T * 0.55, style="orange", size=66)

def s03(ctx, t, T):
    vgrad(ctx, (0.02, 0.03, 0.07), (0.07, 0.10, 0.18))
    atoll_top(ctx, 620, 540, 360, 250, t, ease(prog(t, 0, 1.5)))
    label(ctx, "?", 620, 560, 220, GOLD, font=LILITA)
    sticker(ctx, "VOLVIÓ… DOS VECES", 1360, 330, t, T * 0.3, style="orange", size=72, rot=-0.03)
    for i, s in enumerate(("1.ª", "2.ª", "3.ª")):
        pill(ctx, s, 1150 + i * 210, 620, t, T * 0.45 + i * 0.35, size=50, w=170)
    tag(ctx, "la frase final", 1360, 800, t, T * 0.75, size=40)

def s04(ctx, t, T):
    dusk_scene(ctx, t, sun=(1350, 620))
    motu(ctx, 900, 730, 1500, (0.06, 0.06, 0.10), t, seed=12, palms=10, ph=240)
    man(ctx, 1150, 722, 46, t, SIL)
    label(ctx, "TOM NEALE", 960, 170, 130, WHITE, font="Anton")
    big_number(ctx, "unos 16 años", 960, 320, t, 0.8, 76, GOLD)
    sticker(ctx, "NADIE LO OBLIGÓ", 960, 950, t, T * 0.45, style="orange", size=66)

def s05(ctx, t, T):
    pac_map(ctx, t, ease(prog(t, 0, 1.2)))
    w = pin_at(ctx, *WELL, "Wellington", t, 0.8, dx=150, dy=0); g = pin_at(ctx, *GREY, "Greymouth", t, T * 0.35, dx=-150, dy=0)
    ti = pin_at(ctx, *TIMA, "Timaru", t, T * 0.6, dx=-120, dy=10)
    neon_line(ctx, [w, g], WARN, 4, prog(t, T * 0.3, T * 0.4)); neon_line(ctx, [g, ti], WARN, 4, prog(t, T * 0.55, T * 0.65))
    tag(ctx, "6 de noviembre de 1902", 1250, 180, t, 0.4, size=44); tag(ctx, "Nueva Zelanda", 1250, 265, t, 1.0, size=38)
    sticker(ctx, "NACE TOM", 1350, 420, t, T * 0.2, style="orange", size=70)

def s06(ctx, t, T):
    sky(ctx, t, "dusk", sun=(500, 640)); sea(ctx, t, 720, top=(0.45, 0.30, 0.30), bot=(0.06, 0.06, 0.12), shine=(500, (1, 0.8, 0.5)))
    steamer(ctx, 1150 - 120 * prog(t, 0, T), 800, 1.3, t)
    tag(ctx, "Marina de Nueva Zelanda", 450, 120, t, 0.4, size=44); tag(ctx, "aprendiz de maquinista", 450, 205, t, 1.0, size=38)
    big_number(ctx, "18 años", 1500, 260, t, T * 0.3, 110, GOLD)
    sticker(ctx, "4 AÑOS EN EL PACÍFICO", 560, 390, t, T * 0.6, style="orange", size=60)

def s07(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=620)
    motu(ctx, 500, 700, 900, (0.12, 0.30, 0.22), t, seed=5, palms=7, ph=200)
    ship(ctx, 1350 + 80 * math.sin(t * 0.2), 720, 0.5, t, (0.10, 0.10, 0.14), lantern=False, sails=0.8)
    for i in range(4):
        x = 230 + i * 120; tree(ctx, x, 1000, 230, (0.10, 0.25, 0.12), seed=i, sway=8, t=t)
    shore(ctx, 940, (0.35, 0.30, 0.20))
    sticker(ctx, "DE ISLA EN ISLA", 1300, 260, t, T * 0.3, style="orange", size=76)
    tag(ctx, "barcos mercantes · plátanos", 1300, 400, t, T * 0.55, size=36)

def s08(ctx, t, T):
    pac_map(ctx, t)
    m = pin_at(ctx, *MOOREA, "Moorea (Tahití)", t, 0.6, dx=-60, dy=-46)
    tag(ctx, "años 30", 420, 140, t, 0.4, size=44); tag(ctx, "hasta 1943", 420, 225, t, 1.0, size=40)
    sticker(ctx, "TRABAJOS SUELTOS", 1300, 900, t, T * 0.4, style="paper", size=58)
    sticker(ctx, "UNA OFERTA", 700, 520, t, T * 0.75, style="orange", size=70)

def s09(ctx, t, T):
    pac_map(ctx, t)
    rnd = random.Random(2)
    isl = [(-165.8, -10.9), (-161.0, -10.4), (-161.1, -9.0), (-157.9, -8.9), (-163.1, -13.3), (-163.2, -18.1), (-159.8, -18.9),
           (-158.1, -19.8), (-157.3, -20.0), (-157.7, -20.2), (-157.8, -21.9), (-159.8, -21.2), (-158.9, -19.3), (-162.7, -10.9), (-157.3, -18.9)]
    for i, (lo, la) in enumerate(isl): pin_at(ctx, lo, la, None, t, 0.4 + i * 0.12, col=GOLD)
    tag(ctx, "Islas Cook · 1943", 560, 140, t, 0.4, size=44)
    big_number(ctx, "15 islas", 560, 330, t, 1.0, 100, GOLD)
    sticker(ctx, "TENDERO SUPLENTE", 600, 900, t, T * 0.45, style="orange", size=64)

def s10(ctx, t, T):
    vgrad(ctx, (0.05, 0.04, 0.06), (0.16, 0.10, 0.08)); glow(ctx, 960, 380, 600, FIRE, 0.22)
    ctx.move_to(940, 120); ctx.line_to(980, 120); ctx.line_to(960, 300); ctx.close_path(); rgb(ctx, (0.15, 0.10, 0.08)); ctx.fill()
    glow(ctx, 960, 320, 120, (1, 0.85, 0.5), 0.8)
    man(ctx, 640, 960, 380, t, SIL, pose="point"); man(ctx, 1280, 960, 380, t, SIL, flip=True, beard=False)
    book(ctx, 960, 820, 0.8, t)
    tag(ctx, "Robert Dean Frisbie", 380, 140, t, 0.4, size=42); tag(ctx, "Rarotonga", 380, 225, t, 1.0, size=38)
    sticker(ctx, "SUWARROW", 1500, 220, t, T * 0.75, style="orange", size=86, rot=0.04)

def s11(ctx, t, T):
    vgrad(ctx, (0.02, 0.10, 0.18), (0.01, 0.05, 0.10)); sea(ctx, t, 0, top=(0.03, 0.18, 0.30), bot=(0.01, 0.06, 0.12), n=10)
    atoll_top(ctx, 760, 540, 520, 300, t, ease(prog(t, 0, 2.0)))
    measure(ctx, 240, 900, 1280, 900, "19 km de laguna", t, T * 0.35, GOLD)
    tag(ctx, "930 km al norte de Rarotonga", 1520, 160, t, 0.6, size=36)
    sticker(ctx, "+20 ISLOTES", 1550, 420, t, T * 0.5, style="orange", size=66)
    for i in range(6): bird(ctx, (1400 + i * 90 + t * 30) % 2000, 300 + 40 * math.sin(i), 0.5, t, (0.95, 0.95, 0.95), i)

def s12(ctx, t, T):
    vgrad(ctx, (0.04, 0.03, 0.05), (0.18, 0.12, 0.06))
    coins(ctx, 620, 720, 1.4, t)
    tag(ctx, "siglo XIX: una caja de monedas", 620, 200, t, 0.4, size=40)
    tag(ctx, "1890: Robert Louis Stevenson", 1380, 520, t, T * 0.5, size=38)
    label(ctx, "«la isla más romántica del mundo»", 1380, 650, 46, GOLD, font=LILITA)
    sticker(ctx, "TESOROS", 1380, 320, t, T * 0.2, style="orange", size=86)

def s13(ctx, t, T):
    vgrad(ctx, (0.04, 0.05, 0.09), (0.10, 0.12, 0.18)); clouds(ctx, t, 160, 0.8, (0.18, 0.20, 0.28))
    sea(ctx, t, 720, top=(0.06, 0.12, 0.18), bot=(0.01, 0.03, 0.06))
    motu(ctx, 900, 790, 1300, ISL, t * 3, seed=7, palms=7, ph=200)
    rain(ctx, t, 260, 0.4); lightning(ctx, t, 3.7, 1300)
    n = 22 - int(16 * ease(prog(t, 0.8, T * 0.6)))
    big_number(ctx, f"{n} de 22 islotes", 960, 300, t, 0.5, 100, GOLD)
    tag(ctx, "ciclón de 1942", 360, 120, t, 0.3, size=44)
    sticker(ctx, "VIGÍAS DE LA GUERRA", 1450, 930, t, T * 0.62, style="paper", size=56)

def s14(ctx, t, T):
    day_scene(ctx, t, sun=(1600, 170), y=620)
    steamer(ctx, 1500, 690, 0.5, t, (0.10, 0.10, 0.14))
    motu(ctx, 760, 760, 1400, (0.10, 0.28, 0.20), t, seed=4, palms=9, ph=230)
    lagoon_shore(ctx, t, 860)
    man(ctx, 700 + 60 * ease(prog(t, 0.3, T * 0.5)), 960, 200, t, SIL, pose="point")
    tag(ctx, "1945", 360, 120, t, 0.3, size=48)
    sticker(ctx, "AQUÍ QUIERO VIVIR", 1250, 330, t, T * 0.4, style="orange", size=76, rot=-0.02)
    tag(ctx, "7 años de espera", 1250, 470, t, T * 0.75, size=38)

def s15(ctx, t, T):
    dusk_scene(ctx, t, sun=(1500, 660), y=690)
    steamer(ctx, 1500 + 260 * ease(prog(t, T * 0.3, T)), 740, 0.4, t)
    motu(ctx, 700, 800, 1500, (0.07, 0.07, 0.11), t, seed=9, palms=8, ph=220)
    lagoon_shore(ctx, t, 880)
    man(ctx, 640, 1000, 220, t, SIL); cat(ctx, 760, 1000, 0.8, t); cat(ctx, 840, 1004, 0.7, t + 1, flip=True)
    for i in range(3): rrect(ctx, 400 + i * 70, 940 - (i % 2) * 40, 64, 56, 4); rgb(ctx, (0.25, 0.18, 0.10)); ctx.fill()
    tag(ctx, "octubre de 1952", 360, 110, t, 0.3, size=44); tag(ctx, "islote Anchorage", 360, 195, t, 0.8, size=38)
    sticker(ctx, "2 GATOS", 1050, 560, t, T * 0.45, style="orange", size=70)
    measure(ctx, 1240, 860, 1840, 860, "1,5 km", t, T * 0.6, GOLD)

def s16(ctx, t, T):
    vgrad(ctx, (0.03, 0.05, 0.09), (0.08, 0.12, 0.18)); glow(ctx, 960, 540, 800, GOLD, 0.08)
    items = (("herramientas", "tools"), ("vendas", "bandage"), ("latas", "can"), ("harina", "flour"), ("6 zapatillas", "shoe"))
    for i, (n, k) in enumerate(items): card(ctx, 240 + i * 290, 420, 0.95, n, k, t, 0.4 + i * 0.5)
    card(ctx, 960, 790, 1.15, "radio", "radio", t, T * 0.55, cross=True)
    sticker(ctx, "NUNCA QUISO RADIO", 1500, 900, t, T * 0.7, style="orange", size=60)
    tag(ctx, "el coral corta como un cuchillo", 600, 150, t, T * 0.35, size=36)

def s17(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=600)
    motu(ctx, 960, 690, 2200, (0.12, 0.30, 0.20), t, seed=2, palms=12, ph=260)
    lagoon_shore(ctx, t, 820)
    tin_hut(ctx, 640, 900, 1.3, (0.20, 0.20, 0.22), False, t)
    for i, x in enumerate((1100, 1200, 1290)): chicken(ctx, x, 950 + (i % 2) * 20, 1.1, t, (0.12, 0.10, 0.08), flip=i % 2 == 1)
    pig(ctx, 1600 - 40 * math.sin(t * 0.5), 980, 1.4, t, (0.10, 0.08, 0.07), flip=True, run=True)
    tag(ctx, "choza de los vigías", 640, 500, t, 0.5, size=40)
    sticker(ctx, "Y CERDOS", 1550, 640, t, T * 0.7, style="orange", size=72)

def s18(ctx, t, T):
    day_scene(ctx, t, sun=(400, 160), y=640)
    lagoon_shore(ctx, t, 860)
    tree(ctx, 760, 1000, 720, (0.08, 0.16, 0.10), seed=3, sway=4, t=t)
    ctx.rectangle(640, 560, 240, 16); rgb(ctx, (0.25, 0.16, 0.08)); ctx.fill()
    man(ctx, 760, 560, 150, t, SIL, pose="aim")
    for i in range(3): pig(ctx, (1300 + i * 220 + 60 * t) % 2100 - 100, 1000 - i * 15, 1.0, t, (0.10, 0.08, 0.07), run=True)
    sticker(ctx, "SE COMÍAN EL HUERTO", 1350, 300, t, T * 0.3, style="orange", size=62)
    tag(ctx, "varios meses", 1350, 440, t, T * 0.6, size=38)

def s19(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.10, 0.12, 0.20)); glow(ctx, 960, 540, 800, GOLD, 0.10)
    label(ctx, "¿CUÁNTO AGUANTARÍAS TÚ?", 960, 170, 96, WHITE, font="Anton")
    atoll_top(ctx, 520, 480, 230, 150, t, ease(prog(t, 0.4, 1.6)))
    cat(ctx, 1320, 560, 1.4, t); cat(ctx, 1480, 566, 1.2, t + 1, flip=True)
    card(ctx, 1000, 470, 0.8, "sin radio", "radio", t, 0.9, cross=True)
    for i, s in enumerate(("1 SEMANA", "1 MES", "1 AÑO")): pill(ctx, s, 560 + i * 400, 800, t, T * 0.45 + i * 0.4, size=54, w=340)
    sticker(ctx, "COMENTA", 1650, 330, t, T * 0.7, style="paper", size=62)

def s20(ctx, t, T):
    day_scene(ctx, t, sun=(1600, 170), y=600)
    shore(ctx, 760, (0.45, 0.36, 0.22))
    for i in range(7):
        x = 300 + i * 150; h = 60 + 30 * math.sin(i)
        ctx.move_to(x, 900); ctx.curve_to(x - 30, 900 - h, x + 30, 900 - h, x, 900 - h * 1.4); ctx.set_line_width(6); rgb(ctx, (0.15, 0.45, 0.20)); ctx.stroke()
        ctx.arc(x, 900 - h * 1.4, 18, 0, 2 * math.pi); ctx.fill()
    man(ctx, 1450, 1000, 300, t, SIL, pose="read")
    glow(ctx, 1380, 720, 90, GOLD, 0.5 + 0.3 * math.sin(t * 5))
    for i in range(8):
        a = t * 2 + i; ctx.arc(1380 + 50 * math.cos(a), 720 + 50 * math.sin(a), 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.5, 0.8); ctx.fill()
    sticker(ctx, "SIN ABEJAS", 500, 260, t, T * 0.45, style="orange", size=80)
    tag(ctx, "polinizaba a mano, flor por flor", 600, 400, t, T * 0.6, size=36)

def s21(ctx, t, T):
    vgrad(ctx, (0.03, 0.05, 0.09), (0.06, 0.14, 0.18)); glow(ctx, 960, 540, 800, AMBER, 0.08)
    foods = (("pescado", "fish"), ("langosta", "lobster"), ("huevos", "egg"), ("papaya", "papaya"), ("coco", "coconut"), ("fruta del pan", "breadfruit"))
    for i, (n, k) in enumerate(foods): card(ctx, 240 + (i % 3) * 300, 250 + (i // 3) * 290, 0.85, n, k, t, 0.4 + i * 0.4)
    sea(ctx, t, 820, top=(0.08, 0.30, 0.38), bot=(0.02, 0.10, 0.16), n=8)
    rowboat(ctx, 1500, 850, 1.0, t, men=1, oar=False)
    ctx.move_to(1470, 750); ctx.line_to(1700, 610); ctx.line_to(1720, 900); ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.stroke()
    sticker(ctx, "SIN JEFE", 1500, 300, t, T * 0.6, style="orange", size=72)

def s22(ctx, t, T):
    day_scene(ctx, t, sun=(1600, 170), y=620)
    motu(ctx, 520, 720, 1000, (0.12, 0.30, 0.20), t, seed=6, palms=6, ph=210)
    yacht(ctx, 1900 - 450 * ease(prog(t, T * 0.25, T * 0.7)), 760, 0.8, t, (0.92, 0.92, 0.95))
    m = min(10, int(prog(t, 0.3, T * 0.3) * 10) + 1)
    big_number(ctx, f"{m} meses", 520, 260, t, 0.3, 120, GOLD, sub="sin ver a nadie")
    tag(ctx, "aviso del cónsul británico en Tahití", 1300, 160, t, T * 0.5, size=34)
    sticker(ctx, "2 PAREJAS", 1350, 980, t, T * 0.65, style="orange", size=64)

def s23(ctx, t, T):
    day_scene(ctx, t, sun=(400, 170), y=600)
    lagoon_shore(ctx, t, 760)
    p = ease(prog(t, 0.5, T * 0.9))
    for i in range(int(10 * p) + 1):
        rrect(ctx, 760 + i * 100, 820 - 6, 96, 60, 4); rgb(ctx, (0.55, 0.50, 0.42)); ctx.fill()
    man(ctx, 640, 960, 240, t, SIL, pose="read")
    rrect(ctx, 1120, 150, 600, 40, 20); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    rrect(ctx, 1120, 150, 600 * p, 40, 20); rgb(ctx, GOLD); ctx.fill()
    tag(ctx, "el muelle de la guerra", 1420, 260, t, 0.4, size=38)
    sticker(ctx, "SOLO", 500, 300, t, T * 0.5, style="orange", size=86)

def s24(ctx, t, T):
    br = T * 0.55
    if t < br:
        day_scene(ctx, t, sun=(400, 170), y=600); lagoon_shore(ctx, t, 760)
        for i in range(11): rrect(ctx, 760 + i * 100, 814, 96, 60, 4); rgb(ctx, (0.55, 0.50, 0.42)); ctx.fill()
        big_number(ctx, "6 meses", 960, 300, t, 0.4, 140, GOLD, sub="¡terminado!")
    else:
        u = t - br
        vgrad(ctx, (0.04, 0.05, 0.09), (0.10, 0.12, 0.18)); clouds(ctx, t, 160, 0.8, (0.18, 0.20, 0.28))
        sea(ctx, t * 2, 600, top=(0.06, 0.12, 0.18), bot=(0.01, 0.03, 0.06)); rain(ctx, t, 300, 0.45); lightning(ctx, t, 2.5, 1500)
        lagoon_shore(ctx, t, 760)
        rnd = random.Random(1)
        for i in range(11):
            dx = rnd.uniform(-1, 1) * 600 * ease(min(1, u / 2)); dy = -rnd.uniform(100, 500) * math.sin(min(math.pi, u * 1.5))
            ctx.save(); ctx.translate(800 + i * 100 + dx, 840 + dy); ctx.rotate(u * rnd.uniform(-3, 3)); rrect(ctx, -48, -30, 96, 60, 4); rgb(ctx, (0.45, 0.42, 0.36)); ctx.fill(); ctx.restore()
        sticker(ctx, "AL DÍA SIGUIENTE", 960, 250, t, br + 0.3, style="orange", size=80)
    tag(ctx, "una tormenta", 360, 980, t, br + 0.8, size=40)

def s25(ctx, t, T):
    dusk_scene(ctx, t, sun=(1500, 650), y=680)
    rowboat(ctx, 900, 820, 1.6, t, men=0, oar=False)
    man(ctx, 860, 790, 220, t, SIL, pose="point" if t < T * 0.3 else "plead")
    p = ease(prog(t, 0.4, 1.4)); ctx.move_to(940, 640); ctx.curve_to(1050, 600, 1150 , 640, 1100 + 100 * p, 700 + 200 * p); ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    if t > T * 0.3:
        a = 0.6 + 0.4 * math.sin(t * 10)
        neon_line(ctx, [(860, 610), (866, 650), (856, 690), (864, 730)], WARN, 8, 1, glow_w=30)
        glow(ctx, 860, 670, 120, WARN, 0.4 * a)
    tag(ctx, "mayo de 1954", 360, 120, t, 0.3, size=44)
    sticker(ctx, "4 DÍAS PARALIZADO", 1400, 330, t, T * 0.55, style="orange", size=70)

def s26(ctx, t, T):
    sky(ctx, t, "dawn", sun=(1500, 640)); sea(ctx, t, 640, top=(0.35, 0.40, 0.50), bot=(0.08, 0.12, 0.20), shine=(1500, (1, 0.8, 0.55)))
    yacht(ctx, 1950 - 600 * ease(prog(t, 0, T * 0.5)), 700, 0.9, t, (0.92, 0.92, 0.95))
    motu(ctx, 500, 760, 1100, (0.10, 0.10, 0.16), t, seed=8, palms=7, ph=230)
    tin_hut(ctx, 450, 760, 0.6, (0.10, 0.10, 0.16), True, t)
    sticker(ctx, "POR CASUALIDAD", 1300, 260, t, T * 0.25, style="orange", size=80)
    tag(ctx, "las versiones no coinciden", 1300, 400, t, T * 0.55, size=36)

def s27(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    for i in range(14):
        y = 200 + i * 52; w = 64 - abs(i - 7) * 2
        rrect(ctx, 560 - w / 2, y, w, 40, 10); ctx.set_source_rgba(0.75, 0.9, 1.0, 0.5); ctx.fill()
    glow(ctx, 560, 200 + 10 * 52, 120, WARN, 0.5 + 0.2 * math.sin(t * 6))
    callout(ctx, 600, 200 + 10 * 52, 900, 560, "¿hernia de disco?", t, T * 0.15, size=40)
    callout(ctx, 600, 200 + 9 * 52, 900, 400, "¿artritis?", t, T * 0.4, size=40)
    steamer(ctx, 1500, 900, 0.5, t, (0.75, 0.85, 0.95), smoke=False)
    tag(ctx, "de vuelta a Rarotonga", 1500, 160, t, T * 0.65, size=38)
    sticker(ctx, "FIN DE LA 1.ª VEZ", 1500, 300, t, T * 0.8, style="orange", size=60)

def s28(ctx, t, T):
    vgrad(ctx, (0.06, 0.05, 0.08), (0.20, 0.14, 0.10)); glow(ctx, 600, 520, 500, FIRE, 0.2)
    ctx.rectangle(260, 380, 700, 520); rgb(ctx, (0.10, 0.08, 0.07)); ctx.fill()
    for i in range(4): ctx.rectangle(300, 430 + i * 100, 620, 8); ctx.set_source_rgba(1, 0.8, 0.5, 0.3); ctx.fill()
    for i in range(10): rrect(ctx, 320 + (i % 5) * 120, 370 + (i // 5) * 100 + 60, 60, 52, 6); ctx.set_source_rgba(0.9, 0.6, 0.3, 0.6); ctx.fill()
    man(ctx, 1220, 960, 300, t, SIL); man(ctx, 1380, 960, 270, t, SIL, beard=False, flip=True)
    man(ctx, 1520, 960, 150, t, SIL, beard=False); man(ctx, 1620, 960, 130, t, SIL, beard=False, flip=True)
    tag(ctx, "1956: se casó con Sarah Haua", 1400, 140, t, 0.4, size=38); tag(ctx, "hijos: Arthur y Stella", 1400, 225, t, 1.0, size=36)
    big_number(ctx, "6 años", 600, 220, t, T * 0.5, 110, GOLD, sub="atendiendo una tienda")
    sticker(ctx, "PENSABA EN SU ISLA", 1420, 390, t, T * 0.75, style="orange", size=60)

def s29(ctx, t, T):
    dusk_scene(ctx, t, sun=(500, 650), y=690)
    yacht(ctx, 400 + 900 * ease(prog(t, 0, T)), 760, 1.0, t, SIL, light=True)
    tag(ctx, "1960", 1500, 120, t, 0.3, size=48)
    big_number(ctx, "57 años", 1450, 300, t, 0.9, 110, GOLD)
    sticker(ctx, "EN UN YATE PRIVADO", 1250, 960, t, T * 0.5, style="orange", size=62)

def s30(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=640)
    motu(ctx, 800, 760, 1500, (0.12, 0.30, 0.20), t, seed=11, palms=9, ph=230)
    heli(ctx, 1100 - 200 * math.sin(t * 0.3), 300 + 100 * ease(prog(t, 0, T * 0.4)), 1.0, t, (0.15, 0.18, 0.22))
    pill(ctx, "30 MIN", 1500, 520, t, T * 0.3, size=56, w=280)
    tag(ctx, "buque de guerra de EE. UU.", 420, 120, t, 0.4, size=38)
    tag(ctx, "el escritor Noel Barber", 1400, 960, t, T * 0.6, size=40)
    sticker(ctx, "VISITAS", 420, 280, t, T * 0.2, style="orange", size=72)

def s31(ctx, t, T):
    dusk_scene(ctx, t, sun=(960, 650), y=700)
    motu(ctx, 960, 780, 1700, (0.06, 0.06, 0.10), t, seed=14, palms=8, ph=230)
    man(ctx, 760, 900, 300, t, SIL, beard=False, pose="point"); man(ctx, 1160, 900, 300, t, SIL, pose="wave" if t > T * 0.55 else "stand", flip=True)
    big_number(ctx, "14 meses después", 960, 150, t, 0.3, 70, GOLD)
    sticker(ctx, "¿MUERTO?", 600, 380, t, T * 0.2, style="paper", size=80, rot=-0.05)
    sticker(ctx, "VIVO", 1350, 380, t, T * 0.6, style="orange", size=96, rot=0.05)

def s32(ctx, t, T):
    vgrad(ctx, (0.04, 0.05, 0.09), (0.10, 0.12, 0.18)); clouds(ctx, t, 160, 0.8, (0.18, 0.20, 0.28))
    sea(ctx, t * 2, 640, top=(0.06, 0.12, 0.18), bot=(0.01, 0.03, 0.06)); rain(ctx, t, 300, 0.45); lightning(ctx, t, 3.1, 600)
    k = ease(prog(t, T * 0.3, T * 0.7))
    yacht(ctx, 1200 - 200 * k, 760, 1.0, t, (0.85, 0.85, 0.9), tilt=0.7 * k)
    for i in range(12): ctx.arc(700 + i * 80, 830 + 8 * math.sin(i * 2), 26, math.pi, 2 * math.pi); ctx.set_source_rgba(0.75, 0.95, 0.95, 0.5); ctx.fill()
    tag(ctx, "una pareja y su hija", 420, 120, t, 0.4, size=40)
    sticker(ctx, "NAUFRAGARON", 1350, 300, t, T * 0.7, style="orange", size=80)

def s33(ctx, t, T):
    day_scene(ctx, t, sun=(400, 160), y=620)
    steamer(ctx, 1600, 650, 0.3, t, (0.20, 0.22, 0.26))
    lagoon_shore(ctx, t, 820)
    man(ctx, 520, 980, 260, t, SIL, pose="wave"); man(ctx, 680, 980, 240, t, SIL, beard=False); man(ctx, 800, 980, 140, t, SIL, beard=False, pose="wave")
    fl = 0.5 + 0.5 * math.sin(t * 12)
    if t > T * 0.25:
        glow(ctx, 560, 700, 70, (1, 1, 1), 0.9 * fl)
        neon_line(ctx, [(560, 700), (1600, 630)], (1, 1, 0.85), 4, prog(t, T * 0.25, T * 0.4), glow_w=20)
    card(ctx, 1200, 360, 0.8, "espejo", "mirror", t, 0.5)
    sticker(ctx, "SEÑALES CON EL SOL", 1350, 940, t, T * 0.55, style="orange", size=60)

def s34(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=620)
    for i in range(4): rowboat(ctx, 500 + i * 300 + 20 * math.sin(t + i), 760 + (i % 2) * 40, 0.8, t + i, men=3)
    for i in range(5): icon(ctx, "pearl", 380 + i * 120, 900, 0.6, t=t)
    tag(ctx, "buzos de perlas de Manihiki", 1300, 130, t, 0.4, size=40)
    sticker(ctx, "LA INVASIÓN", 1350, 940, t, T * 0.45, style="orange", size=70)
    tag(ctx, "y la edad", 1350, 280, t, T * 0.75, size=40)

def s35(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.12, 0.10, 0.14)); glow(ctx, 960, 540, 800, AMBER, 0.10)
    rrect(ctx, 210, 260, 420, 460, 24); ctx.set_source_rgba(0.95, 0.92, 0.86, 1); ctx.fill()
    ctx.rectangle(210, 260, 420, 110); rgb(ctx, (0.85, 0.20, 0.18)); ctx.fill()
    draw_text(ctx, "DICIEMBRE", 420, 315, 50, WHITE, LILITA); draw_text(ctx, "27", 420, 520, 220, (0.1, 0.1, 0.12), LILITA); draw_text(ctx, "1963", 420, 670, 50, (0.3, 0.3, 0.3), LILITA)
    label(ctx, "«me estaba haciendo viejo…»", 1250, 380, 54, WHITE, font=LILITA)
    label(ctx, "«…y la idea de morir solo", 1250, 500, 50, GOLD, font=LILITA)
    label(ctx, "no me atraía especialmente»", 1250, 580, 50, GOLD, font=LILITA)
    sticker(ctx, "SE FUE POR SU CUENTA", 1250, 850, t, T * 0.4, style="orange", size=62)

def s36(ctx, t, T):
    vgrad(ctx, (0.04, 0.03, 0.05), (0.15, 0.11, 0.08)); glow(ctx, 600, 540, 520, GOLD, 0.25)
    p = pop(t, 0.3)
    ctx.save(); ctx.translate(600, 540); ctx.scale(p, p); ctx.rotate(-0.05)
    rrect(ctx, -230, -320, 460, 640, 12); rgb(ctx, (0.10, 0.30, 0.38)); ctx.fill()
    island(ctx, 0, 120, 300, 90, (0.9, 0.8, 0.55), seed=2, trees=False); palm(ctx, 40, 80, 150, (0.9, 0.8, 0.55), t)
    draw_text(ctx, "AN ISLAND", 0, -220, 60, WHITE, "Anton"); draw_text(ctx, "TO ONESELF", 0, -150, 60, WHITE, "Anton")
    draw_text(ctx, "TOM NEALE", 0, 250, 40, GOLD, LILITA); ctx.restore()
    tag(ctx, "Londres, 1966", 1350, 150, t, 0.6, size=44)
    for i, s in enumerate(("francés", "alemán", "neerlandés", "persa")): pill(ctx, s, 1150 + (i % 2) * 360, 420 + (i // 2) * 160, t, 1.2 + i * 0.4, col=(0.15, 0.45, 0.65), size=46, w=320)
    sticker(ctx, "SE VENDIÓ MUY BIEN", 1330, 860, t, T * 0.6, style="orange", size=64)

def s37(ctx, t, T):
    dusk_scene(ctx, t, sun=(960, 660), y=700)
    motu(ctx, 960, 780, 1800, (0.06, 0.06, 0.10), t, seed=15, palms=9, ph=230)
    tin_hut(ctx, 560, 780, 0.6, (0.06, 0.06, 0.10), True, t)
    man(ctx, 760, 774, 70, t, SIL, beard=False); man(ctx, 1340, 774, 70, t, SIL, pose="plead")
    tag(ctx, "1964: una semana", 560, 380, t, 0.4, size=38); tag(ctx, "1965: sin comida", 1340, 380, t, T * 0.45, size=38)
    sticker(ctx, "NO ERA TAN FÁCIL", 960, 160, t, T * 0.7, style="orange", size=72)

def s38(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=620)
    yacht(ctx, 1400, 720, 0.8, t, (0.92, 0.92, 0.95))
    lagoon_shore(ctx, t, 820)
    n = int(12 * ease(prog(t, 0.5, T * 0.6)))
    for i in range(n): rrect(ctx, 300 + (i % 6) * 80, 960 - (i // 6) * 66, 74, 62, 4); rgb(ctx, (0.30, 0.20, 0.10)); ctx.fill()
    man(ctx, 920, 1000, 230, t, SIL, pose="wave")
    tag(ctx, "junio de 1967", 420, 120, t, 0.3, size=44)
    big_number(ctx, "64 años", 1450, 260, t, 0.9, 110, GOLD)
    sticker(ctx, "TERCERA VEZ", 1300, 940, t, T * 0.5, style="orange", size=72)

def s39(ctx, t, T):
    day_scene(ctx, t, sun=(400, 160), y=640)
    for i in range(4): yacht(ctx, 600 + i * 330, 720 + (i % 2) * 40, 0.45 + 0.1 * (i % 2), t + i, (0.92, 0.92, 0.95))
    lagoon_shore(ctx, t, 860)
    man(ctx, 380, 1010, 220, t, SIL, pose="wave")
    card(ctx, 1550, 330, 0.9, "TV alemana", "camera", t, T * 0.45)
    tag(ctx, "su hija Stella, enfermera", 700, 140, t, T * 0.7, size=38)
    sticker(ctx, "EL ERMITAÑO FAMOSO", 960, 960, t, T * 0.25, style="orange", size=62)

def s40(ctx, t, T):
    dusk_scene(ctx, t, sun=(1500, 660), y=690)
    yacht(ctx, 1950 - 500 * ease(prog(t, 0, T * 0.5)), 750, 0.8, t, SIL, light=True)
    motu(ctx, 560, 790, 1100, (0.06, 0.06, 0.10), t, seed=16, palms=7, ph=220)
    tin_hut(ctx, 520, 790, 0.6, (0.06, 0.06, 0.10), True, t)
    tag(ctx, "marzo de 1977", 360, 120, t, 0.3, size=44)
    sticker(ctx, "ENFERMO", 1300, 300, t, T * 0.4, style="orange", size=80)

def s41(ctx, t, T):
    vgrad(ctx, (0.03, 0.03, 0.06), (0.10, 0.08, 0.12)); glow(ctx, 960, 620, 500, (1, 0.8, 0.5), 0.15 + 0.03 * math.sin(t * 3))
    ctx.rectangle(950, 560, 20, 200); rgb(ctx, (0.92, 0.88, 0.80)); ctx.fill()
    fire(ctx, 960, 560, 0.12, t, sparks=False)
    big_number(ctx, "1902 – 1977", 960, 260, t, 0.4, 100, WHITE)
    tag(ctx, "noviembre de 1977", 500, 880, t, T * 0.3, size=40); tag(ctx, "Rarotonga", 1420, 880, t, T * 0.5, size=40)
    sticker(ctx, "LEJOS DE SU ISLA", 960, 990, t, T * 0.7, style="paper", size=56)

def s42(ctx, t, T):
    day_scene(ctx, t, sun=(1650, 160), y=700)
    motu(ctx, 960, 800, 2000, (0.12, 0.30, 0.20), t, seed=17, palms=10, ph=240)
    rnd = random.Random(3)
    for i in range(26):
        x = (rnd.uniform(0, 2000) + t * rnd.uniform(20, 60)) % 2100 - 90; y = rnd.uniform(160, 560)
        bird(ctx, x, y + 20 * math.sin(t + i), rnd.uniform(0.5, 1.0), t, (0.08, 0.08, 0.10), i)
    tag(ctx, "1978: parque nacional", 420, 120, t, 0.4, size=44)
    big_number(ctx, "8.500 fragatas", 1300, 260, t, T * 0.35, 90, GOLD, sub="cerca del 9 % del mundo")

def s43(ctx, t, T):
    dusk_scene(ctx, t, sun=(1500, 660), y=690)
    yacht(ctx, 1300, 740, 0.6, t, SIL, light=True)
    motu(ctx, 700, 790, 1300, (0.06, 0.06, 0.10), t, seed=18, palms=8, ph=220)
    man(ctx, 640, 784, 60, t, SIL, beard=False); man(ctx, 700, 784, 56, t, SIL, beard=False, flip=True)
    tag(ctx, "2 guardas, de abril a octubre", 600, 140, t, 0.4, size=40)
    sticker(ctx, "SOLO CON PERMISO", 1350, 330, t, T * 0.4, style="orange", size=66)

def s44(ctx, t, T):
    vgrad(ctx, (0.02, 0.08, 0.14), (0.01, 0.04, 0.08)); sea(ctx, t, 0, top=(0.03, 0.18, 0.30), bot=(0.01, 0.06, 0.12), n=8)
    atoll_top(ctx, 960, 560, 420, 260, t, 1.0)
    man(ctx, 960, 600, 90, t, (0.95, 0.95, 0.95))
    k = ease(prog(t, T * 0.3, T * 0.8))
    for i in range(8):
        a = i / 8 * 2 * math.pi + t * 0.1; r = 900 - 380 * k
        yacht(ctx, 960 + math.cos(a) * r, 560 + math.sin(a) * r * 0.6, 0.22, t + i, (0.92, 0.92, 0.95))
    sticker(ctx, "HUYÓ DE LA GENTE", 520, 160, t, 0.5, style="paper", size=60, rot=-0.03)
    sticker(ctx, "…Y SE HIZO FAMOSO", 1400, 960, t, T * 0.55, style="orange", size=66, rot=0.03)

def s45(ctx, t, T):
    night_atoll(ctx, t, hut_x=720, lit=True)
    big_number(ctx, "volvió 2 veces más", 1250, 330, t, T * 0.6, 80, GOLD)
    tag(ctx, "mayo de 1954", 360, 120, t, 0.3, size=40)
    years_bar(ctx, t, 0.8, y=830)

def s46(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.08, 0.12, 0.20))
    label(ctx, "¿Vivirías solo en una isla?", 960, 150, 80, WHITE, font="Anton")
    def da(c): atoll_top(c, 0, 150, 160, 50, t, 1.0, n=12)
    def db(c): label(c, "NI POR TODO EL DINERO", 0, 160, 34, CYAN, font=LILITA)
    ab_card(ctx, t, 0, "A", "sí, por la paz y la libertad", GOLD, da)
    ab_card(ctx, t, 1, "B", "no lo haría", CYAN, db)
    sticker(ctx, "COMENTA A O B", 960, 950, t, T * 0.5, style="orange", size=66)

def s47(ctx, t, T):
    dusk_scene(ctx, t, sun=(960, 640), y=700)
    motu(ctx, 960, 780, 1400, (0.06, 0.06, 0.10), t, seed=12, palms=9, ph=240)
    man(ctx, 1100, 772, 44, t, SIL)
    sticker(ctx, "SUSCRÍBETE", 480, 300, t, 0.8, style="orange", size=80)
    sticker(ctx, "COMPARTE", 1450, 360, t, 1.6, style="paper", size=70)

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
