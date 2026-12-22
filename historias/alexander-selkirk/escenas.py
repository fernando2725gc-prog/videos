# Alexander Selkirk, el Robinson Crusoe real (historia real, acabado cinemático: kit/cine.py)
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

# ------------------------------------------------------------------ mapa
def LL(lon, lat): return (300 + (lon + 90) * 46.7, 80 + (10 - lat) * 16.7)
COAST = [(-77.5, 9.5), (-77.4, 7.5), (-77.3, 4), (-78.8, 1.5), (-80.1, 0), (-80.9, -2.2), (-81.3, -4.6), (-79.9, -6.8), (-78.5, -9.5),
         (-77, -12), (-76.2, -14), (-74.5, -16), (-71.3, -17.8), (-70.3, -18.5), (-70.2, -23.6), (-70.9, -27), (-71.5, -30),
         (-71.6, -33), (-72.6, -36), (-73.5, -38.5), (-73.7, -41.5), (-74.0, -44), (-74.5, -46), (-74.8, -48)]
def pac_map(ctx, t, p=1.0):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t, 80, CYAN)
    pts = [LL(*c) for c in COAST]
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.line_to(1960, pts[-1][1]); ctx.line_to(1960, -10); ctx.line_to(pts[0][0], -10); ctx.close_path(); ctx.set_source_rgba(0.10, 0.20, 0.26, 0.9); ctx.fill()
    neon_line(ctx, pts, CYAN, 4, p, glow_w=16)
    label(ctx, "OCÉANO PACÍFICO", 560, 640, 40, (0.6, 0.8, 0.95), font=LILITA)
    label(ctx, "Chile", 1540, 790, 34, (0.75, 0.85, 0.95))
def pin_at(ctx, lon, lat, name, t, t0, col=WARN, dx=0, dy=-40, size=34):
    x, y = LL(lon, lat); p = pop(t, t0)
    if prog(t, t0, t0 + 0.1) <= 0: return x, y
    glow(ctx, x, y, 50 * p, col, 0.6); ctx.arc(x, y, 10 * p, 0, 2 * math.pi); rgb(ctx, col); ctx.fill()
    label(ctx, name, x + dx, y + dy, size, WHITE, font=LILITA)
    return x, y

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    night_shore(ctx, t, fire_x=None, moon=(1580, 170))
    a = ease(prog(t, T * 0.35, T * 0.6))
    if a > 0:
        glow(ctx, 520, 742, 300 * a, FIRE, 0.55 * a); fire(ctx, 520, 745, 0.28 * a + 0.001, t, a > 0.5)
    ship(ctx, 1560 - 60 * prog(t, 0, T), 820, 0.55, t); ship(ctx, 1830 - 60 * prog(t, 0, T), 860, 0.40, t + 1)
    tag(ctx, "Islas Juan Fernández", 330, 110, t, 0.4, size=44); tag(ctx, "enero de 1709", 330, 195, t, 1.0, size=38)
    sticker(ctx, "UNA LUZ", 640, 520, t, T * 0.62, style="orange", size=88, rot=0.03)

def s02(ctx, t, T):
    sky(ctx, t, "dawn", sun=(1500, 640)); sea(ctx, t, 640, top=(0.35, 0.40, 0.50), bot=(0.08, 0.12, 0.20), shine=(1500, (1, 0.8, 0.55)))
    island(ctx, 1600, 650, 900, 300, (0.12, 0.12, 0.18), seed=8)
    shore(ctx, 870, (0.25, 0.18, 0.14)); foam(ctx, t, 872)
    rowboat(ctx, 1500 - 300 * ease(prog(t, 0, T * 0.6)), 860, 1.0, t)
    man(ctx, 560, 990, 300, t, SIL, pose="wave" if t > T * 0.3 else "stand", skins=True)
    sticker(ctx, "+4 AÑOS SIN HABLAR", 600, 260, t, T * 0.55, style="orange", size=70, rot=-0.03)
    tag(ctx, "pieles de cabra", 920, 600, t, T * 0.3, size=36)

def s03(ctx, t, T):
    vgrad(ctx, (0.02, 0.03, 0.07), (0.07, 0.10, 0.18)); sea(ctx, t, 720, top=(0.04, 0.08, 0.14), bot=(0.01, 0.02, 0.05))
    k = ease(prog(t, 0.5, T * 0.7))
    ship(ctx, 560, 760 + 140 * k, 0.55, t, lantern=False, tilt=0.5 * k)
    label(ctx, "?", 960, 520, 260, GOLD, font=LILITA)
    dividers(ctx, 1450, 330, 1.0, 0.3 + 0.05 * math.sin(t)); glow(ctx, 1450, 450, 200, GOLD, 0.15)
    sticker(ctx, "ÉL PIDIÓ QUEDARSE", 960, 900, t, T * 0.25, style="orange", size=70)
    tag(ctx, "300 años después", 1450, 680, t, T * 0.6, size=38)

def s04(ctx, t, T):
    sky(ctx, t, "dusk", sun=(1350, 600)); sea(ctx, t, 700, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16), shine=(1350, (1, 0.8, 0.5)))
    island(ctx, 820, 720, 1700, 460, (0.06, 0.06, 0.10), seed=12)
    man(ctx, 1180, 716, 40, t, SIL, skins=True)
    label(ctx, "ALEXANDER SELKIRK", 960, 170, 110, WHITE, font=LILITA)
    big_number(ctx, "4 años y 4 meses", 960, 300, t, 0.8, 70, GOLD)
    sticker(ctx, "EL ROBINSON CRUSOE REAL", 960, 940, t, T * 0.5, style="orange", size=64)

def s05(ctx, t, T):
    sky(ctx, t, "dusk", sun=(450, 620)); sea(ctx, t, 760, top=(0.45, 0.30, 0.30), bot=(0.06, 0.06, 0.12), shine=(450, (1, 0.8, 0.5)))
    rnd = random.Random(5)
    for i in range(11):
        x = 980 + i * 90; w = rnd.uniform(70, 100); h = rnd.uniform(80, 140)
        ctx.rectangle(x, 800 - h, w, h + 40); rgb(ctx, SIL); ctx.fill()
        ctx.move_to(x - 8, 800 - h); ctx.line_to(x + w / 2, 800 - h - 50); ctx.line_to(x + w + 8, 800 - h); ctx.close_path(); ctx.fill()
        ctx.rectangle(x + w / 2 - 8, 800 - h + 30, 16, 20); ctx.set_source_rgba(1, 0.75, 0.4, 0.8 if (i + int(t)) % 3 else 0.3); ctx.fill()
    ctx.rectangle(900, 830, 1100, 260); rgb(ctx, SIL); ctx.fill()
    for i, x in enumerate((380, 620, 780)): rowboat(ctx, x, 860 + i * 20, 0.7, t + i, men=1, oar=False)
    tag(ctx, "Lower Largo, Escocia", 420, 120, t, 0.4, size=44); tag(ctx, "1676", 420, 205, t, 1.0, size=40)
    sticker(ctx, "HIJO DE UN ZAPATERO", 1350, 300, t, T * 0.4, style="paper", size=56)

def s06(ctx, t, T):
    pac_map(ctx, t, ease(prog(t, 0, 1.2)))
    p = ease(prog(t, T * 0.3, T * 0.9))
    route = [LL(-74, -58), LL(-80, -50), LL(-82, -40), LL(-80, -30), LL(-82, -15), LL(-84, -2)]
    neon_line(ctx, route, WARN, 5, p, glow_w=16)
    tag(ctx, "1703", 420, 140, t, 0.4, size=44); tag(ctx, "expedición de William Dampier", 600, 225, t, 1.0, size=36)
    sticker(ctx, "CORSARIOS", 1500, 300, t, T * 0.25, style="orange", size=80)
    label(ctx, "contra barcos de España y Francia", 1500, 420, 36, GOLD)

def s07(ctx, t, T):
    sky(ctx, t, "dusk", sun=None); clouds(ctx, t, 200, 0.7, (0.25, 0.18, 0.25))
    sea(ctx, t, 760, top=(0.22, 0.16, 0.24), bot=(0.04, 0.04, 0.09))
    ship(ctx, 960, 870, 1.25, t, SIL, lantern=True)
    man(ctx, 700, 830, 150, t, (0.01, 0.01, 0.03), pose="point", hat=True)
    man(ctx, 1220, 830, 150, t, (0.01, 0.01, 0.03), pose="plead", flip=True)
    a = 0.5 + 0.5 * math.sin(t * 8)
    neon_line(ctx, [(830, 650), (900, 620), (950, 660), (1010, 620), (1080, 650)], WARN, 6, prog(t, 1, 1.6), glow_w=18)
    tag(ctx, "Cinque Ports", 360, 120, t, 0.4, size=44); tag(ctx, "capitán Thomas Stradling", 470, 205, t, 1.0, size=36)
    sticker(ctx, "DESCONFIANZA", 1520, 200, t, T * 0.45, style="orange", size=66)

def s08(ctx, t, T):
    pac_map(ctx, t)
    jx, jy = pin_at(ctx, -78.8, -33.6, "Más a Tierra", t, 0.6, dy=-46)
    cx, cy = LL(-71.6, -33.0)
    measure(ctx, jx + 20, jy + 60, cx - 10, jy + 60, "670 km", t, 1.4, GOLD)
    tag(ctx, "septiembre de 1704", 420, 140, t, 0.4, size=44); tag(ctx, "archipiélago Juan Fernández", 520, 225, t, 1.0, size=36)
    sticker(ctx, "HACÍA AGUA", 640, 420, t, T * 0.5, style="orange", size=70)

def s09(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    # casco en corte con agua que sube
    hx, hy = 760, 700
    ctx.move_to(hx - 420, hy - 200); ctx.line_to(hx + 420, hy - 200); ctx.line_to(hx + 320, hy + 120); ctx.line_to(hx - 320, hy + 120); ctx.close_path()
    ctx.set_source_rgba(0.05, 0.12, 0.20, 0.9); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, CYAN); ctx.stroke()
    lev = 30 + 150 * ease(prog(t, 0.3, T * 0.8))
    ctx.save(); ctx.move_to(hx - 420, hy - 200); ctx.line_to(hx + 420, hy - 200); ctx.line_to(hx + 320, hy + 120); ctx.line_to(hx - 320, hy + 120); ctx.close_path(); ctx.clip()
    ctx.move_to(hx - 450, hy + 120 - lev)
    for x in range(-450, 460, 30): ctx.line_to(hx + x, hy + 120 - lev + 6 * math.sin(x * 0.03 + t * 3))
    ctx.line_to(hx + 450, hy + 200); ctx.line_to(hx - 450, hy + 200); ctx.close_path(); ctx.set_source_rgba(0.2, 0.6, 0.9, 0.6); ctx.fill(); ctx.restore()
    for i in range(5):
        dx = hx - 300 + i * 150; ph = (t * 1.5 + i * 0.3) % 1
        ctx.arc(dx, hy - 180 + ph * 250, 6, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.85, 1, 1 - ph); ctx.fill()
    man(ctx, 1500, 920, 300, t, (0.85, 0.85, 0.9), pose="point", flip=True)
    label(ctx, "«prefiero quedarme en la isla»", 1450, 300, 46, GOLD, font=LILITA)
    sticker(ctx, "ME QUEDO", 1500, 470, t, T * 0.6, style="orange", size=80)

def s10(ctx, t, T):
    sky(ctx, t, "day", sun=(1600, 200)); sea(ctx, t, 600, top=(0.25, 0.48, 0.62), bot=(0.08, 0.22, 0.34))
    ship(ctx, 1580, 640, 0.45, t, (0.10, 0.12, 0.16), lantern=False)
    rowboat(ctx, 1200 + 300 * ease(prog(t, T * 0.6, T)), 690, 0.6, t)
    shore(ctx, 720, SAND); foam(ctx, t, 722)
    items = (("mosquete", "musket"), ("pólvora", "powder"), ("hacha", "axe"), ("cuchillo", "knife"), ("olla", "pot"), ("Biblia", "bible"))
    for i, (n, k) in enumerate(items):
        item_card(ctx, 190 + i * 245, 880, 0.8, n, k, t, 0.6 + i * 0.5)
    sticker(ctx, "EL CAPITÁN SE NEGÓ", 700, 200, t, T * 0.72, style="orange", size=70)

def s11(ctx, t, T):
    sky(ctx, t, "dusk", sun=(1500, 700)); sea(ctx, t, 700, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16), shine=(1500, (1, 0.8, 0.5)))
    s = 0.35 * (1 - 0.8 * ease(prog(t, 0, T)))
    ship(ctx, 1450 + 100 * prog(t, 0, T), 705, s + 0.03, t, lantern=False)
    island(ctx, 520, 940, 1300, 700, (0.05, 0.06, 0.09), seed=21)
    shore(ctx, 940, (0.10, 0.08, 0.08))
    man(ctx, 980, 960, 120, t, SIL, flip=True)
    sticker(ctx, "SOLO", 1500, 300, t, T * 0.45, style="orange", size=110)

def s12(ctx, t, T):
    sky(ctx, t, "dusk", sun=(960, 700)); sea(ctx, t, 700, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16), shine=(960, (1, 0.8, 0.5)))
    shore(ctx, 880, (0.12, 0.09, 0.08)); foam(ctx, t, 882)
    man(ctx, 760, 900, 200, t, SIL, pose="sit", skins=False)
    rnd = random.Random(2)
    for i in range(5):
        x = 1100 + i * 140; ctx.save(); ctx.translate(x, 950); ctx.scale(0.7, 0.7)
        ctx.save(); ctx.scale(1.8, 0.8); ctx.arc(0, 0, 20, 0, 2 * math.pi); ctx.restore(); rgb(ctx, (0.55, 0.18, 0.12)); ctx.fill()
        for k in (-1, 1): ctx.move_to(30, k * 6); ctx.line_to(70, k * 26); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    tag(ctx, "langostas", 1380, 1020, t, T * 0.4, size=34)
    sticker(ctx, "ESPERANDO UNA VELA", 900, 220, t, T * 0.25, style="paper", size=62)

def s13(ctx, t, T):
    sky(ctx, t, "day", sun=(300, 180)); sea(ctx, t, 640, top=(0.30, 0.45, 0.55), bot=(0.10, 0.20, 0.28))
    shore(ctx, 760, (0.42, 0.34, 0.26)); foam(ctx, t, 762)
    for i in range(8):
        sea_lion(ctx, 220 + i * 190 + (i % 2) * 40, 870 + (i % 3) * 45, 0.8 + 0.2 * (i % 2), t + i, (0.12, 0.10, 0.10), flip=i % 2 == 0)
    man(ctx, 1700 + 120 * ease(prog(t, T * 0.5, T)), 860, 180, t, SIL, pose="run" if t > T * 0.5 else "stand")
    sticker(ctx, "LOBOS MARINOS", 700, 230, t, T * 0.25, style="orange", size=76)
    tag(ctx, "temporada de apareamiento", 700, 350, t, T * 0.4, size=36)

def s14(ctx, t, T):
    vgrad(ctx, (0.30, 0.45, 0.40), (0.70, 0.75, 0.55), 0, 1080); god_rays(ctx, 1300, -100, t, 7, (1.0, 0.95, 0.7), 0.10)
    forest(ctx, 760, (0.12, 0.22, 0.18), 3, hmin=300, hmax=520, t=t)
    forest(ctx, 900, (0.06, 0.12, 0.10), 9, hmin=380, hmax=600, t=t)
    ctx.rectangle(0, 890, 1920, 200); rgb(ctx, (0.06, 0.10, 0.08)); ctx.fill()
    for i, (x, fl) in enumerate(((620, False), (840, True), (1050, False))):
        goat(ctx, x + 10 * math.sin(t + i), 960, 1.0 + 0.1 * i, t, SIL, fl)
    for i, (n, k) in enumerate((("carne", "goat"), ("nabos", "pot"), ("pimienta", "note"))):
        pass
    label(ctx, "carne · leche · piel", 840, 560, 50, GOLD, font=LILITA)
    tag(ctx, "nabos silvestres", 1550, 520, t, T * 0.45, size=36); tag(ctx, "hojas de col", 1550, 600, t, T * 0.55, size=36); tag(ctx, "pimienta", 1550, 680, t, T * 0.65, size=36)
    sticker(ctx, "CABRAS", 400, 260, t, 0.8, style="orange", size=96)

def s15(ctx, t, T):
    sky(ctx, t, "night", moon=(1650, 150)); forest(ctx, 820, (0.03, 0.05, 0.08), 4, hmin=300, hmax=500, t=t, sway=3)
    ctx.rectangle(0, 810, 1920, 280); rgb(ctx, (0.05, 0.05, 0.06)); ctx.fill()
    hut(ctx, 520, 880, 1.3, SIL, lit=True, t=t); hut(ctx, 1450, 880, 1.0, SIL, lit=False)
    p = prog(t, T * 0.35, T * 0.75)
    ctx.save(); ctx.translate(960, 960)
    for k in (-1, 1): ctx.save(); ctx.rotate(k * 0.25 + 0.15 * math.sin(t * 14) * (1 - p)); ctx.rectangle(-4, -120, 8, 120); rgb(ctx, (0.35, 0.22, 0.12)); ctx.fill(); ctx.restore()
    ctx.restore()
    if p > 0.6: fire(ctx, 960, 965, 0.35 * ease((p - 0.6) / 0.4) + 0.01, t)
    tag(ctx, "madera de pimiento", 960, 120, t, 0.5, size=40)
    sticker(ctx, "2 CHOZAS", 300, 260, t, 0.9, style="orange", size=76)
    sticker(ctx, "FUEGO", 1600, 400, t, T * 0.7, style="paper", size=66)

def s16(ctx, t, T):
    vgrad(ctx, (0.04, 0.05, 0.10), (0.12, 0.12, 0.20)); glow(ctx, 960, 900, 800, (0.35, 0.42, 0.70), 0.35)
    ctx.rectangle(0, 900, 1920, 180); rgb(ctx, (0.08, 0.06, 0.06)); ctx.fill()
    # hombre acostado
    ctx.save(); ctx.translate(960, 880); ctx.rotate(-math.pi / 2); man(ctx, 0, 0, 260, t, (0.30, 0.28, 0.34), beard=True); ctx.restore()
    for i in range(7):
        x = -100 + ((t * 120 + i * 260) % 2200) if i % 2 else 2000 - ((t * 110 + i * 300) % 2200)
        rat(ctx, x, 905, 1.3, t, (0.32, 0.26, 0.26), flip=i % 2 == 0)
    sticker(ctx, "RATAS", 480, 300, t, 0.8, style="orange", size=100)
    tag(ctx, "le mordían los pies", 1400, 330, t, T * 0.4, size=40)

def s17(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.10, 0.12, 0.18)); ctx.rectangle(0, 900, 1920, 180); rgb(ctx, (0.08, 0.07, 0.07)); ctx.fill()
    hut(ctx, 960, 910, 1.4, SIL, lit=True, t=t)
    n = int(1 + 7 * ease(prog(t, 0.5, T * 0.7)))
    for i in range(n):
        x = [380, 560, 1360, 1540, 240, 1700, 760, 1180][i]; cat(ctx, x, 980, 1.0, t, SIL, flip=x > 960)
    for i in range(3):
        rat(ctx, 960 + (i - 1) * 300 + (2200 * ease(prog(t, T * 0.55, T))) * (1 if i else -1), 1000, 1.0, t, (0.10, 0.08, 0.08), flip=i == 0)
    sticker(ctx, "GATOS", 960, 230, t, 0.8, style="orange", size=100)

def s18(ctx, t, T):
    night_shore(ctx, t, fire_x=None, moon=(1650, 160), isl=False)
    ctx.rectangle(0, 760, 1920, 320); rgb(ctx, (0.06, 0.05, 0.05)); ctx.fill()
    fire(ctx, 960, 900, 0.75, t)
    man(ctx, 760, 940, 260, t, SIL, pose="dance", skins=True)
    for i, x in enumerate((300, 470, 1300, 1500, 1680)): cat(ctx, x, 960, 0.9, t, SIL, flip=x > 960)
    goat(ctx, 1150, 960, 1.0, t, SIL, flip=True)
    for i in range(4):
        ph = (t * 0.4 + i / 4) % 1; x = 700 + 80 * math.sin(i * 2 + t); y = 640 - 300 * ph
        note(ctx, x, y, 1.0, a=1 - ph)
    sticker(ctx, "CANTABA Y BAILABA", 960, 180, t, T * 0.4, style="orange", size=72)

def s19(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.10, 0.12, 0.20)); glow(ctx, 960, 540, 800, GOLD, 0.10)
    label(ctx, "¿CUÁNTO AGUANTARÍAS TÚ?", 960, 190, 96, WHITE, font=LILITA)
    for i, (n, k) in enumerate((("mosquete", "musket"), ("cuchillo", "knife"), ("olla", "pot"), ("1 libro", "book"))):
        item_card(ctx, 420 + i * 360, 470, 0.9, n, k, t, 0.6 + i * 0.3)
    for i, s in enumerate(("1 SEMANA", "1 MES", "1 AÑO")):
        p = pop(t, T * 0.45 + i * 0.4)
        if prog(t, T * 0.45 + i * 0.4, T) > 0:
            ctx.save(); ctx.translate(560 + i * 400, 800); ctx.scale(p, p)
            rrect(ctx, -170, -60, 340, 120, 30); ctx.set_source_rgba(0.95, 0.55, 0.15, 0.95); ctx.fill()
            draw_text(ctx, s, 0, 0, 54, WHITE, LILITA); ctx.restore()
    sticker(ctx, "COMENTA", 960, 980, t, T * 0.7, style="paper", size=62)

def s20(ctx, t, T):
    vgrad(ctx, (0.03, 0.03, 0.06), (0.10, 0.07, 0.06)); ctx.rectangle(0, 860, 1920, 220); rgb(ctx, (0.07, 0.05, 0.04)); ctx.fill()
    fire(ctx, 1450, 900, 0.45, t)
    book(ctx, 820, 760, 1.4, t)
    man(ctx, 600, 900, 300, t, SIL, pose="read", skins=True)
    for i in range(5):
        ph = (t * 0.25 + i / 5) % 1
        note(ctx, 900 + 300 * ph + 40 * math.sin(i * 3 + t), 600 - 380 * ph, 0.9, a=1 - ph)
    tag(ctx, "su Biblia", 820, 440, t, 0.6, size=40)
    sticker(ctx, "UNA VOZ HUMANA", 1450, 240, t, T * 0.65, style="orange", size=64)

def s21(ctx, t, T):
    vgrad(ctx, (0.15, 0.12, 0.10), (0.45, 0.30, 0.20)); glow(ctx, 760, 500, 700, AMBER, 0.3)
    man(ctx, 760, 1080, 900, t, SIL, skins=True)
    p = ease(prog(t, T * 0.3, T * 0.5))
    ctx.save(); ctx.translate(1350, 500); ctx.rotate(-0.6); ctx.rectangle(-150 * p, -8, 300 * p, 16); rgb(ctx, (0.75, 0.72, 0.68)); ctx.fill(); ctx.restore()
    tag(ctx, "un clavo como aguja", 1400, 620, t, T * 0.4, size=40)
    sticker(ctx, "PIELES DE CABRA", 1400, 230, t, 0.8, style="orange", size=70)
    sticker(ctx, "DESCALZO", 1400, 850, t, T * 0.7, style="paper", size=62)

def s22(ctx, t, T):
    sky(ctx, t, "day", sun=(300, 160))
    for i, (col, h, sd) in enumerate((((0.30, 0.40, 0.42), 420, 2), ((0.18, 0.26, 0.24), 320, 5))):
        island(ctx, 960, 980, 2600, h, col, seed=sd, trees=True)
    ctx.rectangle(0, 900, 1920, 180); rgb(ctx, (0.10, 0.14, 0.10)); ctx.fill()
    x = -200 + 2300 * prog(t, 0, T)
    goat(ctx, x + 280, 960, 1.1, t, SIL, run=True); man(ctx, x, 960, 260, t, SIL, pose="run", skins=True)
    n = int(500 * ease(prog(t, T * 0.45, T * 0.85)))
    big_number(ctx, f"≈{n}", 1450, 330, t, T * 0.45, 150, GOLD, sub="cabras, según contó", sub_size=40)
    sticker(ctx, "SIN PÓLVORA", 420, 220, t, 0.7, style="orange", size=70)

def s23(ctx, t, T):
    sky(ctx, t, "dusk", sun=None)
    ctx.move_to(0, 380); ctx.line_to(820, 380); ctx.line_to(900, 1080); ctx.line_to(0, 1080); ctx.close_path(); rgb(ctx, (0.08, 0.07, 0.08)); ctx.fill()
    ctx.rectangle(0, 960, 1920, 120); ctx.fill()
    f = ease(prog(t, T * 0.15, T * 0.4))
    if f < 1:
        ctx.save(); ctx.translate(860 + 200 * f, 380 + 560 * f * f); ctx.rotate(2.5 * f)
        man(ctx, 0, 0, 180, t, SIL, pose="run" if f == 0 else "wave", skins=True); ctx.restore()
        goat(ctx, 980 + 220 * f, 380 + 570 * f * f, 0.8, t, SIL, run=f == 0)
    else:
        goat(ctx, 1200, 965, 0.8, 0, SIL); ctx.save(); ctx.translate(1240, 950); ctx.rotate(-math.pi / 2 + 0.05); man(ctx, 0, 0, 180, 0, SIL, skins=True); ctx.restore()
    if t > T * 0.5:
        glow(ctx, 1500, 260, 180, (0.85, 0.9, 1.0), 0.3); ctx.arc(1500, 260, 50, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.92, 1, 0.9); ctx.fill()
        big_number(ctx, "casi 1 día", 1500, 430, t, T * 0.5, 80, GOLD)
    sticker(ctx, "SIN PODER MOVERSE", 1400, 660, t, T * 0.6, style="orange", size=60)

def s24(ctx, t, T):
    sky(ctx, t, "day", sun=(1600, 200)); sea(ctx, t, 560, top=(0.25, 0.45, 0.60), bot=(0.08, 0.22, 0.34))
    island(ctx, 400, 1100, 1200, 700, (0.10, 0.14, 0.13), seed=30)
    man(ctx, 470, 470, 90, t, SIL, pose="point", skins=True)
    p = ease(prog(t, T * 0.3, T * 0.6))
    if p > 0:
        for i, x in enumerate((1300, 1600)): ship(ctx, x, 570, 0.18 + 0.07 * p, t + i, (0.45, 0.12, 0.10), lantern=False)
    sticker(ctx, "¡VELAS!", 1300, 260, t, T * 0.35, style="paper", size=80)
    sticker(ctx, "ESPAÑOLES", 1450, 760, t, T * 0.75, style="orange", size=76)

def s25(ctx, t, T):
    sky(ctx, t, "dusk", sun=None); vgrad(ctx, (0.25, 0.06, 0.08), (0.55, 0.20, 0.12), 0, 700)
    sea(ctx, t, 620, top=(0.30, 0.12, 0.12), bot=(0.06, 0.03, 0.05))
    ship(ctx, 1500, 650, 0.45, t, (0.15, 0.03, 0.04), lcol=WARN)
    shore(ctx, 760, (0.12, 0.07, 0.06))
    x0 = 1250 - 200 * ease(prog(t, T * 0.3, T))
    for i in range(4):
        sx = x0 + i * 90; man(ctx, sx, 960, 200, t, (0.06, 0.02, 0.03), pose="aim" if i % 2 else "run", flip=True, hat=True, beard=False)
        if i % 2 and int(t * 2 + i) % 3 == 0: glow(ctx, sx - 110, 800, 60, (1, 0.8, 0.4), 0.9)
    man(ctx, 300 - 200 * ease(prog(t, T * 0.5, T)), 960, 220, t, SIL, pose="run", flip=True, skins=True)
    tag(ctx, "Inglaterra en guerra con España", 520, 160, t, 0.5, size=40)
    sticker(ctx, "LO PERSIGUIERON", 600, 300, t, T * 0.45, style="orange", size=66)

def s26(ctx, t, T):
    vgrad(ctx, (0.02, 0.03, 0.06), (0.08, 0.10, 0.14)); forest(ctx, 960, (0.04, 0.06, 0.08), 12, hmin=500, hmax=700, t=t, sway=2)
    tree(ctx, 960, 1000, 900, (0.01, 0.02, 0.03), seed=4)
    ctx.save(); ctx.translate(960, 380); ctx.scale(0.9, 0.9); man(ctx, 0, 0, 150, 0, (0.30, 0.32, 0.38), pose="sit", skins=True); glow(ctx, 0, -90, 160, (0.6, 0.7, 1.0), 0.15); ctx.restore()
    for i, x in enumerate((640, 1260)):
        sx = x + 60 * math.sin(t * 0.6 + i * 2)
        man(ctx, sx, 1000, 230, t, (0.01, 0.01, 0.02), pose="aim", flip=i == 1, hat=True, beard=False)
        glow(ctx, sx + (60 if i == 0 else -60), 880, 120, FIRE, 0.6)
    sticker(ctx, "NO MIRARON ARRIBA", 960, 120, t, T * 0.45, style="orange", size=70)

def s27(ctx, t, T):
    k = prog(t, 0.3, T * 0.9); yr = min(4, 1 + int(k * 4))
    seasons = [((0.30, 0.45, 0.60), (0.80, 0.78, 0.65)), ((0.12, 0.12, 0.28), (0.95, 0.55, 0.32)), ((0.30, 0.32, 0.40), (0.60, 0.62, 0.66)), ((0.20, 0.40, 0.55), (0.85, 0.80, 0.60))]
    a, b = seasons[(yr - 1) % 4]; vgrad(ctx, a, b, 0, 780)
    sea(ctx, t, 700, top=(0.20, 0.30, 0.40), bot=(0.05, 0.08, 0.14))
    island(ctx, 960, 900, 1500, 520, (0.06, 0.08, 0.09), seed=33)
    big_number(ctx, f"AÑO {yr}", 960, 380, t, 0.3 + (yr - 1) * T * 0.22, 170, GOLD)
    for i in range(4):
        x = 660 + i * 200; on = i < yr
        ctx.arc(x, 1000, 22, 0, 2 * math.pi); rgb(ctx, GOLD if on else (0.3, 0.3, 0.35)); ctx.fill()
    sticker(ctx, "NO SABÍA NADA DEL MUNDO", 960, 120, t, T * 0.5, style="paper", size=58)

def s28(ctx, t, T):
    night_sky(ctx, t, moon=None); clouds(ctx, t, 160, 0.9, (0.18, 0.20, 0.28)); lightning(ctx, t + 0.5, 3.5, 1400)
    sea(ctx, t, 640, top=(0.06, 0.10, 0.16), bot=(0.01, 0.02, 0.05))
    k = ease(prog(t, 0.5, T * 0.6))
    ship(ctx, 900, 700 + 260 * k, 0.8, t, SIL, lantern=k < 0.5, tilt=0.6 * k)
    rain(ctx, t, 200, 0.35)
    tag(ctx, "isla de Malpelo", 420, 150, t, 0.5, size=42); tag(ctx, "frente a la actual Colombia", 520, 235, t, 1.0, size=36)
    sticker(ctx, "SE HUNDIÓ", 1450, 420, t, T * 0.35, style="orange", size=90)
    tag(ctx, "sobrevivientes: presos en Lima", 1350, 900, t, T * 0.65, size=38)

def s29(ctx, t, T):
    # izquierda: isla con fuego; derecha: barco hundido
    ctx.save(); ctx.rectangle(0, 0, 960, 1080); ctx.clip()
    sky(ctx, t, "dusk", sun=(480, 620)); sea(ctx, t, 700, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16))
    island(ctx, 480, 760, 800, 300, (0.06, 0.06, 0.10), seed=40); man(ctx, 520, 755, 60, t, SIL, skins=True)
    ctx.restore()
    ctx.save(); ctx.rectangle(960, 0, 960, 1080); ctx.clip()
    vgrad(ctx, (0.02, 0.06, 0.12), (0.0, 0.01, 0.03))
    ship(ctx, 1440, 900, 0.6, 0, (0.04, 0.10, 0.14), lantern=False, tilt=0.5)
    for i in range(12):
        ph = (t * 0.3 + i / 12) % 1; ctx.arc(1300 + (i * 37) % 300, 860 - ph * 700, 4 + (i % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.85, 1, 0.5 * (1 - ph)); ctx.fill()
    ctx.restore()
    ctx.move_to(960, 0); ctx.line_to(960, 1080); ctx.set_line_width(6); rgb(ctx, WHITE); ctx.stroke()
    label(ctx, "se quedó: VIVIÓ", 480, 160, 56, GOLD, font=LILITA); label(ctx, "el barco: SE HUNDIÓ", 1440, 160, 56, (0.6, 0.85, 1.0), font=LILITA)
    sticker(ctx, "TENÍA RAZÓN", 960, 940, t, T * 0.45, style="orange", size=86)

def s30(ctx, t, T):
    sky(ctx, t, "day", sun=(1600, 180)); sea(ctx, t, 640, top=(0.20, 0.42, 0.58), bot=(0.06, 0.18, 0.30))
    x = 300 + 500 * prog(t, 0, T)
    ship(ctx, x + 500, 760, 0.85, t, (0.10, 0.10, 0.14), lantern=False); ship(ctx, x, 720, 0.6, t + 1, (0.14, 0.14, 0.18), lantern=False)
    tag(ctx, "Duke", x + 520, 380, t, 0.5, size=40); tag(ctx, "Duchess", x, 420, t, 0.9, size=36)
    tag(ctx, "capitán Woodes Rogers", 460, 130, t, 1.2, size=40); tag(ctx, "piloto: William Dampier", 1460, 130, t, T * 0.45, size=40)
    sticker(ctx, "OTRA EXPEDICIÓN", 960, 980, t, 0.8, style="orange", size=66)

def s31(ctx, t, T):
    night_shore(ctx, t, fire_x=None, moon=None)
    fire(ctx, 520, 745, 0.3, t)
    ship(ctx, 1450, 860, 0.7, t); ship(ctx, 1780, 900, 0.5, t + 1)
    for i in range(3):
        a = 0.5 + 0.5 * math.sin(t * 6 + i)
        glow(ctx, 1330 + i * 60, 830, 30, WARN, 0.5 * a)
    if t > T * 0.6:
        a = ease(prog(t, T * 0.6, T)); ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(1.0, 0.75, 0.5, 0.18 * a); ctx.fill()
    sticker(ctx, "¿ENEMIGOS?", 960, 220, t, 0.8, style="orange", size=86)
    tag(ctx, "según el diario de Rogers", 960, 350, t, 1.4, size=36)

def s32(ctx, t, T):
    sky(ctx, t, "dawn", sun=(1400, 640)); sea(ctx, t, 640, top=(0.35, 0.40, 0.50), bot=(0.08, 0.12, 0.20), shine=(1400, (1, 0.8, 0.55)))
    shore(ctx, 860, (0.30, 0.22, 0.16)); foam(ctx, t, 862)
    rowboat(ctx, 1450, 880, 1.1, t, men=4, oar=False)
    for i in range(3): man(ctx, 1180 - i * 90 - 120 * ease(prog(t, 0, T * 0.4)), 1000, 230, t, SIL, hat=True, beard=False, flip=True)
    man(ctx, 560, 1000, 260, t, SIL, pose="wave" if int(t * 2) % 2 else "stand", skins=True)
    tag(ctx, "2 de febrero de 1709", 520, 140, t, 0.5, size=44)
    sticker(ctx, "EL GOBERNADOR", 600, 300, t, T * 0.65, style="orange", size=72)

def s33(ctx, t, T):
    sky(ctx, t, "day", sun=(1600, 160))
    island(ctx, 960, 980, 2600, 380, (0.22, 0.30, 0.28), seed=7)
    ctx.rectangle(0, 900, 1920, 180); rgb(ctx, (0.10, 0.14, 0.10)); ctx.fill()
    x = -300 + 2600 * prog(t, 0, T)
    man(ctx, x, 960, 250, t, SIL, pose="run", skins=True)
    for i in range(2): man(ctx, x - 500 - i * 160, 960, 230, t + i, (0.12, 0.12, 0.15), pose="run", hat=True, beard=False)
    ctx.save(); ctx.translate(x - 260, 960); rgb(ctx, (0.12, 0.12, 0.15))
    ctx.save(); ctx.translate(0, -50); ctx.scale(1.8, 1); ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore(); ctx.fill(); ctx.arc(42, -70, 18, 0, 2 * math.pi); ctx.fill()
    for lx in (-26, 26): ctx.save(); ctx.translate(lx, -40); ctx.rotate(0.6 * math.sin(t * 10 + lx)); ctx.rectangle(-4, 0, 8, 40); ctx.fill(); ctx.restore()
    ctx.restore()
    tag(ctx, "segundo oficial", 420, 130, t, 0.5, size=40); tag(ctx, "tripulación con escorbuto", 480, 215, t, 1.0, size=36)
    sticker(ctx, "2-3 CABRAS AL DÍA", 1450, 230, t, T * 0.4, style="orange", size=64)
    sticker(ctx, "MÁS RÁPIDO QUE EL PERRO", 1350, 420, t, T * 0.7, style="paper", size=50)

def s34(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    sw = 1 + 0.25 * ease(prog(t, T * 0.3, T * 0.6)) + 0.03 * math.sin(t * 6)
    ctx.save(); ctx.translate(640, 620); ctx.scale(sw, sw)
    ctx.move_to(-200, 0); ctx.line_to(-200, -80); ctx.curve_to(-120, -90, -60, -170, 20, -170); ctx.line_to(40, -60); ctx.curve_to(120, -50, 200, -40, 200, 0); ctx.close_path()
    ctx.set_source_rgba(0.40, 0.26, 0.16, 1); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, GOLD); ctx.stroke()
    ctx.restore()
    if t > T * 0.4: stamp(ctx, "¡AY!", 640, 400, t, T * 0.4, size=90, color=RED)
    label(ctx, "después de años descalzo", 640, 820, 46, WHITE)
    label(ctx, "comida salada", 1400, 820, 46, WHITE)
    ctx.save(); ctx.translate(1400, 600); rrect(ctx, -170, -40, 340, 80, 40); rgb(ctx, (0.85, 0.85, 0.85)); ctx.fill()
    rnd = random.Random(1)
    for i in range(40): ctx.arc(rnd.uniform(-120, 120), -60 - ((t * 120 + i * 30) % 200), 3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore()
    sticker(ctx, "VOLVER NO FUE FÁCIL", 960, 180, t, 0.8, style="orange", size=70)

def s35(ctx, t, T):
    vgrad(ctx, (0.02, 0.03, 0.08), (0.05, 0.09, 0.16)); night_sky(ctx, t, (0.02, 0.03, 0.08), (0.05, 0.09, 0.16), moon=None)
    cx, cy, R = 760, 560, 360
    glow(ctx, cx, cy, R * 1.5, CYAN, 0.18)
    ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.set_source_rgba(0.05, 0.16, 0.26, 1); ctx.fill()
    for i in range(-3, 4):
        ctx.save(); ctx.translate(cx, cy); ctx.scale(math.cos((i / 4 + t * 0.05) % 1 * math.pi), 1); ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.restore(); ctx.set_line_width(1.5); ctx.set_source_rgba(0.4, 0.8, 1, 0.3); ctx.stroke()
    for la in range(-3, 4):
        y = cy + la * R / 4; w = math.sqrt(max(0, R * R - (y - cy) ** 2)); ctx.move_to(cx - w, y); ctx.line_to(cx + w, y); ctx.stroke()
    p = ease(prog(t, 0.5, T * 0.8))
    pts = [(cx + R * 0.9 * math.cos(a), cy + R * 0.35 * math.sin(a)) for a in [i * 0.2 for i in range(32)]]
    neon_line(ctx, pts, GOLD, 5, p, glow_w=16)
    tag(ctx, "vuelta al mundo", 1450, 300, t, 0.6, size=42)
    big_number(ctx, "1 de octubre de 1711", 1450, 520, t, T * 0.4, 64, GOLD, sub="llegó a Inglaterra")
    sticker(ctx, "8 AÑOS FUERA", 1450, 800, t, T * 0.6, style="orange", size=72)

def _cover(ctx, x, y, title, year, col, t, t0):
    p = pop(t, t0)
    if prog(t, t0, t0 + 0.1) <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p); ctx.rotate(-0.04)
    glow(ctx, 0, 0, 380, col, 0.15)
    rrect(ctx, -210, -290, 420, 580, 10); rgb(ctx, col); ctx.fill()
    ctx.rectangle(-180, -260, 360, 520); ctx.set_line_width(3); ctx.set_source_rgba(1, 0.9, 0.7, 0.6); ctx.stroke()
    label(ctx, title, 0, -60, 46, (1, 0.93, 0.78), font=LILITA)
    label(ctx, year, 0, 160, 70, GOLD, font=LILITA)
    ctx.restore()

def s36(ctx, t, T):
    vgrad(ctx, (0.06, 0.04, 0.04), (0.18, 0.12, 0.08)); glow(ctx, 960, 540, 900, AMBER, 0.18)
    _cover(ctx, 560, 560, "The Englishman", "1713", (0.30, 0.18, 0.14), t, 0.6)
    _cover(ctx, 1360, 560, "Robinson Crusoe", "1719", (0.20, 0.26, 0.20), t, T * 0.35)
    label(ctx, "Richard Steele", 560, 920, 40, WHITE); label(ctx, "Daniel Defoe", 1360, 920, 40, WHITE)
    sticker(ctx, "¿EL MODELO?", 960, 140, t, T * 0.6, style="orange", size=76)

def s37(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    for i, (n, yrs, place, col) in enumerate((("ROBINSON (novela)", "28 años", "isla del Caribe", CYAN), ("SELKIRK (real)", "4 años y 4 meses", "isla del Pacífico", GOLD))):
        x = 520 + i * 880; p = pop(t, 0.6 + i * 0.6)
        if prog(t, 0.6 + i * 0.6, T) <= 0: continue
        ctx.save(); ctx.translate(x, 540); ctx.scale(p, p)
        rrect(ctx, -380, -330, 760, 660, 30); ctx.set_source_rgba(0.03, 0.08, 0.14, 0.9); ctx.fill()
        neon_line(ctx, [(-380, -330), (380, -330), (380, 330), (-380, 330)], col, 4, 1, closed=True)
        label(ctx, n, 0, -240, 50, col, font=LILITA); label(ctx, yrs, 0, -60, 84, WHITE, font=LILITA); label(ctx, place, 0, 60, 44, (0.8, 0.85, 0.9))
        goat(ctx, -60, 290, 0.9, t, col); man(ctx, 120, 300, 170, t, col, skins=True)
        ctx.restore()
    sticker(ctx, "SE PARECEN DEMASIADO", 960, 980, t, T * 0.65, style="orange", size=60)

def s38(ctx, t, T):
    sky(ctx, t, "dusk", sun=(1500, 720)); vgrad(ctx, (0.10, 0.10, 0.20), (0.55, 0.35, 0.30), 0, 760)
    sea(ctx, t, 720, top=(0.30, 0.25, 0.30), bot=(0.05, 0.05, 0.10), shine=(1500, (1, 0.75, 0.5)))
    ship(ctx, 760, 820, 0.8, t, SIL, lantern=True)
    tag(ctx, "HMS Weymouth", 760, 360, t, 0.6, size=42)
    tag(ctx, "13 de diciembre de 1721", 1450, 160, t, 1.0, size=42); tag(ctx, "frente a África occidental", 1450, 245, t, 1.5, size=36)
    big_number(ctx, "45 años", 1450, 460, t, T * 0.55, 96, (0.92, 0.88, 0.80))
    sticker(ctx, "SEPULTADO EN EL MAR", 1450, 650, t, T * 0.75, style="paper", size=52)

def s39(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    for i, (x, w, h, old, new) in enumerate(((620, 520, 260, "Más a Tierra", "Isla Robinson Crusoe"), (1380, 300, 220, "Más Afuera", "Isla Alejandro Selkirk"))):
        island(ctx, x, 700, w, h, (0.10, 0.25, 0.30), seed=50 + i, trees=False)
        neon_line(ctx, [(x - w / 2, 700), (x + w / 2, 700)], CYAN, 3, 1)
        p = prog(t, T * 0.35 + i * 0.6, T * 0.35 + i * 0.6 + 0.5)
        label(ctx, old, x, 800, 40, (0.6, 0.7, 0.8))
        if p > 0:
            ctx.move_to(x - 140, 800); ctx.line_to(x - 140 + 280 * ease(p), 800); ctx.set_line_width(5); rgb(ctx, WARN); ctx.stroke()
            label(ctx, new, x, 880, 48, GOLD, font=LILITA)
    tag(ctx, "Chile, 1966", 960, 160, t, 0.5, size=46)
    sticker(ctx, "ÉL NUNCA LA PISÓ", 1450, 330, t, T * 0.75, style="orange", size=54)

def s40(ctx, t, T):
    vgrad(ctx, (0.30, 0.40, 0.48), (0.70, 0.68, 0.60), 0, 420)
    for i, col in enumerate(((0.36, 0.26, 0.18), (0.30, 0.21, 0.14), (0.24, 0.17, 0.11), (0.18, 0.12, 0.08))):
        ctx.rectangle(0, 420 + i * 165, 1920, 165); rgb(ctx, col); ctx.fill()
    rrect(ctx, 520, 470, 880, 520, 8); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    for gx in range(520, 1400, 110):
        ctx.move_to(gx, 470); ctx.line_to(gx, 990); ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.stroke()
    p = ease(prog(t, T * 0.3, T * 0.55))
    glow(ctx, 960, 760, 200 * p + 1, GOLD, 0.6 * p)
    ctx.save(); ctx.translate(960, 760); ctx.rotate(0.4); ctx.rectangle(-60, -7, 120, 14); rgb(ctx, (0.70, 0.52, 0.30)); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(700 + 40 * math.sin(t * 3), 640); ctx.rotate(-0.6); ctx.rectangle(-8, -150, 16, 150); rgb(ctx, (0.35, 0.25, 0.15)); ctx.fill()
    ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.line_to(0, 70); ctx.close_path(); rgb(ctx, (0.7, 0.7, 0.72)); ctx.fill(); ctx.restore()
    if t > T * 0.55: dividers(ctx, 1600, 520, 1.1, 0.35); label(ctx, "compás de navegación", 1600, 880, 40, GOLD, font=LILITA)
    tag(ctx, "2005", 300, 150, t, 0.5, size=50); tag(ctx, "excavación en la isla", 380, 235, t, 1.0, size=36)
    sticker(ctx, "¿DE SELKIRK?", 960, 150, t, T * 0.7, style="orange", size=70)

def s41(ctx, t, T):
    vgrad(ctx, (0.25, 0.32, 0.30), (0.62, 0.62, 0.50)); glow(ctx, 900, 500, 700, (1, 0.9, 0.7), 0.3)
    ctx.rectangle(0, 900, 1920, 180); rgb(ctx, (0.12, 0.14, 0.10)); ctx.fill()
    goat(ctx, 760, 930, 3.6, t, (0.10, 0.10, 0.10), slit=True)
    if t > T * 0.5:
        ring_x, ring_y = 760 + 55 * 3.6, 930 - 118 * 3.6
        ctx.arc(ring_x, ring_y, 90, 0, 2 * math.pi * ease(prog(t, T * 0.5, T * 0.65))); ctx.set_line_width(8); rgb(ctx, WARN); ctx.stroke()
    tag(ctx, "1741", 1500, 200, t, 0.5, size=50); tag(ctx, "expedición del comodoro Anson", 1480, 285, t, 1.0, size=36)
    sticker(ctx, "OREJA MARCADA", 1450, 620, t, T * 0.55, style="orange", size=70)

def s42(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.12, 0.10, 0.12)); glow(ctx, 960, 560, 800, AMBER, 0.12)
    for i, (n, k) in enumerate((("cazar", "goat"), ("leer", "book"), ("cantar", "note"), ("vigilar", "eye"))):
        item_card(ctx, 360 + i * 400, 520, 1.25, n, k, t, 0.5 + i * 0.5)
    label(ctx, "le dio un orden a su soledad", 960, 860, 56, GOLD, font=LILITA)
    sticker(ctx, "RUTINAS", 960, 170, t, 0.4, style="orange", size=86)

def s43(ctx, t, T):
    night_shore(ctx, t, fire_x=None, moon=(1580, 170))
    fire(ctx, 520, 745, 0.32, t)
    man(ctx, 600, 748, 60, t, SIL, skins=True, pose="wave")
    ship(ctx, 1500, 840, 0.5, t); ship(ctx, 1780, 870, 0.38, t + 1)
    sticker(ctx, "SIGO AQUÍ", 640, 460, t, T * 0.45, style="orange", size=90, rot=0.03)
    tag(ctx, "4 años y 4 meses", 1400, 160, t, T * 0.7, size=40)

def s44(ctx, t, T):
    vgrad(ctx, (0.03, 0.04, 0.08), (0.08, 0.12, 0.20))
    label(ctx, "Si fueras Selkirk…", 960, 150, 76, WHITE, font=LILITA)
    for i, (L, txt, col) in enumerate((("A", "me quedo en la isla", GOLD), ("B", "sigo en el barco", CYAN))):
        p = prog(t, 0.8 + i * 0.5, 1.3 + i * 0.5)
        if p <= 0: continue
        x = 560 + i * 800; s = 0.7 + 0.3 * back(p)
        ctx.save(); ctx.translate(x, 560); ctx.scale(s, s)
        glow(ctx, 0, 0, 330, col, 0.15)
        rrect(ctx, -300, -230, 600, 460, 30); ctx.set_source_rgba(0.04, 0.08, 0.14, 0.92); ctx.fill()
        neon_line(ctx, [(-300, -230), (300, -230), (300, 230), (-300, 230)], col, 4, 1, closed=True)
        draw_text(ctx, L, 0, -90, 150, col, LILITA); label(ctx, txt, 0, 60, 44, WHITE, font=LILITA)
        if i == 0: island(ctx, 0, 200, 260, 80, col, seed=3, trees=False)
        else: ship(ctx, 0, 200, 0.25, t, col, lantern=False)
        ctx.restore()
    sticker(ctx, "COMENTA A O B", 960, 950, t, T * 0.5, style="orange", size=66)

def s45(ctx, t, T):
    sky(ctx, t, "dusk", sun=(960, 640)); sea(ctx, t, 700, top=(0.55, 0.36, 0.30), bot=(0.08, 0.08, 0.16), shine=(960, (1, 0.8, 0.5)))
    island(ctx, 960, 760, 1300, 380, (0.06, 0.06, 0.10), seed=12)
    man(ctx, 1100, 752, 44, t, SIL, skins=True)
    sticker(ctx, "SUSCRÍBETE", 480, 300, t, 0.8, style="orange", size=80)
    sticker(ctx, "COMPARTE", 1450, 360, t, 1.6, style="paper", size=70)

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
