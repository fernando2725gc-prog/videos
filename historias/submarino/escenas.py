# Cómo funciona un submarino (cómo funciona, acabado cinemático: kit/cine.py)
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *

# subtítulos palabra a palabra abajo: pegatinas y etiquetas nunca por debajo de y≈880
_sticker, _tag = sticker, tag
def sticker(ctx, s, x, y, *a, **k): return _sticker(ctx, s, x, min(y, 850), *a, **k)
def tag(ctx, s, x, y, *a, **k): return _tag(ctx, s, x, min(y, 900), *a, **k)

SEA = (0.20, 0.62, 1.00); SEA_D = (0.08, 0.30, 0.62); AIR = (0.85, 0.95, 1.0); STEEL = (0.72, 0.80, 0.90)
HULL = (0.16, 0.22, 0.30)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def title(ctx, s, t, t0=0.1, y=110, size=64, col=WHITE):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(0, (1 - p) * -30); label(ctx, s, 960, y, size, col, font=LILITA); ctx.restore()

def path_pts(ctx, pts):
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)

# ------------------------------------------------------------------ fondos
def snow(ctx, t, n=70, seed=4, a=0.35, col=(0.8, 0.9, 1.0)):
    rnd = random.Random(seed)
    for i in range(n):
        x = (rnd.uniform(0, 1920) + 14 * math.sin(t * 0.4 + i)) % 1920
        y = (rnd.uniform(0, 1080) + t * rnd.uniform(8, 25)) % 1080
        ctx.arc(x, y, rnd.uniform(1.2, 3.2), 0, 2 * math.pi); ctx.set_source_rgba(*col, a * rnd.uniform(0.3, 1)); ctx.fill()

def ocean(ctx, t, depth=0.3, rays=True):
    """depth 0 = superficie clara, 1 = abismo"""
    top = lerp_c((0.06, 0.40, 0.62), (0.01, 0.03, 0.08), depth)
    bot = lerp_c((0.02, 0.14, 0.30), (0.00, 0.01, 0.03), depth)
    vgrad(ctx, top, bot)
    if rays and depth < 0.7:
        god_rays(ctx, 960, -200, t, n=7, col=(0.6, 0.9, 1.0), a=0.09 * (1 - depth / 0.7), spread=1.0, length=1300)
    snow(ctx, t, n=int(40 + 60 * depth), a=0.25 + 0.2 * depth)

def surface(ctx, t, y=300):
    vgrad(ctx, (0.10, 0.20, 0.36), (0.32, 0.48, 0.66), 0, y)
    vgrad(ctx, (0.08, 0.42, 0.66), (0.01, 0.08, 0.18), y, 1080)
    ctx.move_to(0, y)
    for i in range(0, 97): ctx.line_to(i * 20, y + 6 * math.sin(t * 2 + i * 0.5))
    ctx.line_to(1920, 1080); ctx.line_to(0, 1080); ctx.close_path(); ctx.set_source_rgba(0.1, 0.5, 0.8, 0.25); ctx.fill()
    ctx.move_to(0, y)
    for i in range(0, 97): ctx.line_to(i * 20, y + 6 * math.sin(t * 2 + i * 0.5))
    ctx.set_line_width(3); ctx.set_source_rgba(0.8, 0.95, 1, 0.8); ctx.stroke()
    god_rays(ctx, 960, y - 100, t, n=6, col=(0.6, 0.9, 1.0), a=0.07, length=900)
    snow(ctx, t, n=30, a=0.2)

def bubbles(ctx, x, y, t, n=12, spread=60, rise=260, seed=1, a=0.8, r=7):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * rnd.uniform(0.6, 1.2) + rnd.random()) % 1
        bx = x + rnd.uniform(-spread, spread) + 10 * math.sin(t * 4 + i)
        by = y - ph * rise
        ctx.arc(bx, by, r * (0.5 + rnd.random()), 0, 2 * math.pi)
        ctx.set_source_rgba(*AIR, a * (1 - ph)); ctx.set_line_width(2); ctx.stroke()

def depth_gauge(ctx, x, y, meters, col=CYAN):
    rrect(ctx, x - 150, y - 55, 300, 110, 16); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    neon_rect(ctx, x - 150, y - 55, 300, 110, col, lw=3)
    label(ctx, f"{int(meters):,} m".replace(",", "."), x, y - 8, 54, WHITE, font=LILITA)
    label(ctx, "profundidad", x, y + 36, 24, col)

# ------------------------------------------------------------------ el submarino en corte (coordenadas locales)
OUTER = None
def _outer(ctx):
    ctx.move_to(-470, 0)
    ctx.curve_to(-470, -70, -400, -105, -300, -110)
    ctx.line_to(330, -110); ctx.curve_to(450, -110, 520, -60, 520, 0)
    ctx.curve_to(520, 60, 450, 110, 330, 110); ctx.line_to(-300, 110)
    ctx.curve_to(-400, 105, -470, 70, -470, 0); ctx.close_path()

def sub(ctx, x, y, s, t, ballast=0.0, trim=0.4, pitch=0.0, planes=0.0, hi=None, vent=0.0, blow=0.0, cut=True, prop=1.0,
        neutral=False):
    """submarino en corte lateral. ballast 0-1 (agua en los tanques), trim 0-1 (agua en los de compensación),
    planes = ángulo de los timones (rad), hi: 'ballast','pressure','trim','planes','vent'"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(pitch); ctx.scale(s, s)
    C = lambda k: GOLD if hi == k else CYAN
    # cuerpo
    _outer(ctx); ctx.set_source_rgba(*HULL, 0.92 if not cut else 0.55); ctx.fill()
    # vela (torre)
    rrect(ctx, -90, -200, 170, 100, 18); ctx.set_source_rgba(*HULL, 0.95); ctx.fill_preserve()
    ctx.set_line_width(4); ctx.set_source_rgba(*CYAN, 0.8); ctx.stroke()
    neon_line(ctx, [(30, -200), (30, -260), (55, -260)], CYAN, lw=3, glow_w=6)
    # timones de la vela
    ctx.save(); ctx.translate(-10, -160); ctx.rotate(planes)
    ctx.move_to(-10, 0); ctx.line_to(85, -6); ctx.line_to(85, 6); ctx.close_path()
    ctx.set_source_rgb(*(GOLD if hi == "planes" else STEEL)); ctx.fill(); ctx.restore()
    # timones de popa
    ctx.save(); ctx.translate(-440, 0); ctx.rotate(planes)
    ctx.move_to(-90, -5); ctx.line_to(20, -10); ctx.line_to(20, 10); ctx.line_to(-90, 5); ctx.close_path()
    ctx.set_source_rgb(*(GOLD if hi == "planes" else STEEL)); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(-470, 0)
    ctx.move_to(0, 0); ctx.line_to(-70, -95); ctx.line_to(-40, -95); ctx.line_to(20, 0); ctx.close_path()
    ctx.set_source_rgb(*STEEL); ctx.fill(); ctx.restore()
    # hélice
    ctx.save(); ctx.translate(-560, 0)
    for k in range(3):
        a = t * 9 * prop + k * 2 * math.pi / 3
        ctx.save(); ctx.scale(0.35, 1); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.curve_to(20, -20, 20, -60, 0, -70); ctx.curve_to(-20, -60, -10, -20, 0, 0)
        ctx.set_source_rgb(*AMBER); ctx.fill(); ctx.restore()
    ctx.restore()
    if cut:
        # tanques de lastre: proa y popa, entre los dos cascos
        for (x0, x1) in ((330, 515), (-468, -330)):
            ctx.save(); _outer(ctx); ctx.clip()
            ctx.rectangle(x0, -110, x1 - x0, 220); ctx.set_source_rgba(*AIR, 0.10); ctx.fill()
            if ballast > 0:
                lv = 110 - 220 * clamp(ballast)
                ctx.rectangle(x0, lv, x1 - x0, 110 - lv); ctx.set_source_rgba(*SEA, 0.75); ctx.fill()
                ctx.move_to(x0, lv)
                for i in range(12): ctx.line_to(x0 + i * (x1 - x0) / 11, lv + 3 * math.sin(t * 5 + i))
                ctx.set_line_width(2); ctx.set_source_rgba(0.8, 0.95, 1, 0.8); ctx.stroke()
            ctx.restore()
            if hi == "ballast": glow(ctx, (x0 + x1) / 2, 0, 150, GOLD, 0.35)
            neon_line(ctx, [(x0 if x0 > 0 else x1, -108), (x0 if x0 > 0 else x1, 108)], C("ballast"), lw=4)
            # válvula de ventilación (arriba) y abertura (abajo)
            vx = (x0 + x1) / 2
            ctx.rectangle(vx - 14, -122, 28, 14); ctx.set_source_rgb(*(GOLD if hi == "vent" else STEEL)); ctx.fill()
            if vent > 0: bubbles(ctx, vx, -130, t, n=8, spread=18, rise=200, seed=int(vx), a=vent)
            for k in range(3):
                ctx.rectangle(vx - 40 + k * 30, 104, 16, 8); ctx.set_source_rgb(0.02, 0.05, 0.1); ctx.fill()
            if blow > 0:
                for k in range(4):
                    ph = (t * 2 + k * 0.25) % 1
                    ctx.arc(vx - 30 + k * 20, 112 + ph * 60, 6, 0, 2 * math.pi); ctx.set_source_rgba(*SEA, blow * (1 - ph)); ctx.fill()
        # casco de presión
        if hi == "pressure": glow(ctx, -20, 0, 360, GOLD, 0.25)
        rrect(ctx, -330, -80, 660, 160, 80); ctx.set_source_rgba(0.04, 0.09, 0.16, 0.95); ctx.fill_preserve()
        ctx.set_line_width(12 if hi == "pressure" else 8); ctx.set_source_rgb(*(GOLD if hi == "pressure" else STEEL)); ctx.stroke()
        # interior: cubiertas y luces
        neon_line(ctx, [(-300, 10), (300, 10)], (0.5, 0.7, 0.9), lw=2, glow_w=4)
        for k in range(8):
            ctx.arc(-260 + k * 74, -45, 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 0.6 + 0.4 * math.sin(t * 3 + k) ** 2); ctx.fill()
        # tanques de compensación
        for k, tx in enumerate((-150, 70)):
            if hi == "trim": glow(ctx, tx + 40, 45, 90, GOLD, 0.4)
            rrect(ctx, tx, 22, 80, 46, 8); ctx.set_source_rgba(*AIR, 0.12); ctx.fill()
            lv = 68 - 46 * clamp(trim + 0.08 * math.sin(t * 1.3 + k))
            ctx.rectangle(tx + 2, lv, 76, 68 - lv); ctx.set_source_rgba(*SEA, 0.8); ctx.fill()
            neon_rect(ctx, tx, 22, 80, 46, C("trim"), lw=3)
        # botellas de aire comprimido
        for k in range(3):
            rrect(ctx, 200 + k * 30, 20, 22, 50, 10); ctx.set_source_rgb(*(AMBER if blow > 0 else (0.55, 0.6, 0.7))); ctx.fill()
    # contorno exterior
    _outer(ctx); ctx.set_line_width(5); ctx.set_source_rgba(*CYAN, 0.9); ctx.stroke()
    if neutral:
        neon_line(ctx, [(-600, 0), (650, 0)], GOLD, lw=2, glow_w=6)
    ctx.restore()

# ------------------------------------------------------------------ otras piezas
def ship(ctx, x, y, s, t, col=(0.30, 0.36, 0.46)):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.5)); ctx.scale(s, s)
    ctx.move_to(-420, -40); ctx.line_to(420, -40); ctx.line_to(370, 50); ctx.line_to(-380, 50); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(*CYAN, 0.7); ctx.stroke()
    ctx.rectangle(-420, -56, 840, 16); ctx.set_source_rgb(0.42, 0.48, 0.58); ctx.fill()
    rrect(ctx, 120, -150, 90, 94, 8); ctx.set_source_rgb(0.42, 0.48, 0.58); ctx.fill()
    ctx.restore()

def block(ctx, x, y, w, h, col, txt=None):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 10); ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.stroke()
    if txt: label(ctx, txt, x, y + 8, 30, WHITE, font=LILITA)

def fish(ctx, x, y, s, t, bladder=0.5, hi=False, flip=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    w = math.sin(t * 6) * 0.15
    ctx.move_to(-150, 0); ctx.curve_to(-100, -80, 90, -90, 150, 0); ctx.curve_to(90, 90, -100, 80, -150, 0); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.60, 0.25); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.stroke()
    ctx.save(); ctx.translate(-150, 0); ctx.rotate(w)
    ctx.move_to(0, 0); ctx.line_to(-80, -60); ctx.line_to(-80, 60); ctx.close_path(); ctx.set_source_rgb(0.95, 0.50, 0.20); ctx.fill(); ctx.restore()
    ctx.arc(100, -15, 12, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(103, -15, 6, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    r = 18 + 26 * clamp(bladder)
    if hi: glow(ctx, -10, 5, 90, GOLD, 0.5)
    ctx.save(); ctx.translate(-10, 5); ctx.scale(1.7, 1); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*AIR, 0.85); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgb(*(GOLD if hi else CYAN)); ctx.stroke()
    ctx.restore()

def press_arrows(ctx, x, y, r, t, n=12, col=WARN, p=1.0, L=110):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.1
        pulse = 0.5 + 0.5 * math.sin(t * 4 - k)
        r0 = r + L + 20 * pulse; r1 = r + 12
        neon_arrow(ctx, x + r0 * math.cos(a), y + r0 * math.sin(a), x + r1 * math.cos(a), y + r1 * math.sin(a), col, lw=5, p=p, head=18)

def sphere(ctx, x, y, r, t, hi=False, crack=0.0, window=True, inside=True):
    if hi: glow(ctx, x, y, r * 1.8, GOLD, 0.3)
    g = cairo.RadialGradient(x - r * 0.4, y - r * 0.4, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, 0.85, 0.88, 0.92); g.add_color_stop_rgb(1, 0.30, 0.34, 0.40)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    if inside:
        ctx.arc(x, y, r * 0.78, 0, 2 * math.pi); ctx.set_source_rgba(0.03, 0.07, 0.13, 0.95); ctx.fill()
        ctx.arc(x, y, r * 0.78, 0, 2 * math.pi); ctx.set_line_width(2); ctx.set_source_rgba(*GOLD, 0.6); ctx.stroke()
        for k in range(5):
            ctx.arc(x - r * 0.4 + k * r * 0.2, y + r * 0.2, 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.8, 0.4, 0.5 + 0.5 * math.sin(t * 3 + k) ** 2); ctx.fill()
    if window:
        wx, wy = x + r * 0.62, y + r * 0.1
        ctx.arc(wx, wy, r * 0.2, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.85, 1.0, 0.7); ctx.fill()
        ctx.arc(wx, wy, r * 0.2, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgb(0.2, 0.22, 0.25); ctx.stroke()
        if crack > 0:
            rnd = random.Random(3)
            for k in range(5):
                a = rnd.uniform(0, 2 * math.pi); L = r * 0.18 * crack
                ctx.move_to(wx, wy); ctx.line_to(wx + L * math.cos(a), wy + L * math.sin(a))
            ctx.set_line_width(2); ctx.set_source_rgb(1, 1, 1); ctx.stroke()

def trieste(ctx, x, y, s, t, hi=None, shot=1.0, drop=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # flotador
    if hi == "float": glow(ctx, 0, -60, 420, GOLD, 0.25)
    rrect(ctx, -420, -150, 840, 190, 95); ctx.set_source_rgb(0.85, 0.88, 0.92); ctx.fill_preserve()
    ctx.set_line_width(5); ctx.set_source_rgb(*(GOLD if hi == "float" else CYAN)); ctx.stroke()
    if hi == "float":
        rrect(ctx, -390, -120, 780, 130, 65); ctx.set_source_rgba(1.0, 0.75, 0.25, 0.45 + 0.1 * math.sin(t * 3)); ctx.fill()
    ctx.rectangle(-60, -200, 120, 50); ctx.set_source_rgb(0.75, 0.78, 0.84); ctx.fill()
    # tolvas de lastre
    for hx in (-150, 150):
        if hi == "shot": glow(ctx, hx, 75, 90, GOLD, 0.4)
        ctx.move_to(hx - 50, 40); ctx.line_to(hx + 50, 40); ctx.line_to(hx + 20, 110); ctx.line_to(hx - 20, 110); ctx.close_path()
        ctx.set_source_rgb(*(GOLD if hi == "shot" else (0.45, 0.48, 0.55))); ctx.fill()
        if drop > 0:
            rnd = random.Random(hx)
            for k in range(26):
                ph = (t * 1.5 + rnd.random()) % 1
                ctx.arc(hx + rnd.uniform(-15, 15), 115 + ph * 260, 5, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.62, 0.68, drop * (1 - ph)); ctx.fill()
    # esfera
    ctx.move_to(0, 40); ctx.line_to(0, 70); ctx.set_line_width(14); ctx.set_source_rgb(0.5, 0.55, 0.62); ctx.stroke()
    sphere(ctx, 0, 150, 85, t, hi=(hi == "sphere"))
    ctx.restore()

def egg(ctx, x, y, s, t, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.78, 1); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    g = cairo.RadialGradient(-40, -60, 10, 0, 0, 170); g.add_color_stop_rgb(0, 1, 0.98, 0.92); g.add_color_stop_rgb(1, 0.85, 0.75, 0.6)
    ctx.set_source(g); ctx.fill()
    for sy in (-1, 1):
        neon_arrow(ctx, 0, sy * (300 - 40 * squeeze), 0, sy * 165, WARN, lw=8, head=26)
    ctx.restore()

def bottle(ctx, x, y, s, t, squeeze=0.0, dy=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sq = 22 * squeeze
    ctx.move_to(-40, -330); ctx.line_to(40, -330); ctx.line_to(40, -290); ctx.curve_to(110, -250, 110 - sq, -200, 110 - sq, -150)
    ctx.line_to(110 - sq, 250); ctx.curve_to(110 - sq, 290, 80, 300, 0, 300); ctx.curve_to(-80, 300, -110 + sq, 290, -110 + sq, 250)
    ctx.line_to(-110 + sq, -150); ctx.curve_to(-110 + sq, -200, -110, -250, -40, -290); ctx.close_path()
    ctx.set_source_rgba(*SEA, 0.35); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(0.85, 0.95, 1, 0.9); ctx.stroke()
    ctx.rectangle(-48, -360, 96, 34); ctx.set_source_rgb(0.95, 0.3, 0.3); ctx.fill()
    # capuchón (ludión)
    cy = -200 + dy
    ctx.rectangle(-16, cy, 32, 90); ctx.set_source_rgba(0.2, 0.4, 0.95, 0.9); ctx.fill()
    bub = 50 - 22 * squeeze
    ctx.rectangle(-12, cy + 4, 24, bub); ctx.set_source_rgba(*AIR, 0.95); ctx.fill()
    ctx.rectangle(-18, cy + 88, 36, 22); ctx.set_source_rgb(0.95, 0.75, 0.2); ctx.fill()
    ctx.restore()
    if squeeze > 0.05:
        for sx in (-1, 1):
            neon_arrow(ctx, x + sx * (s * 260), y, x + sx * (s * 125), y, WARN, lw=6, p=squeeze, head=20)

def sonar_rings(ctx, x, y, t, col=CYAN, n=4, maxr=600, a0=-0.6, a1=0.6):
    for k in range(n):
        ph = (t * 0.5 + k / n) % 1
        ctx.arc(x, y, 30 + ph * maxr, a0, a1); ctx.set_line_width(4); ctx.set_source_rgba(*col, 0.9 * (1 - ph)); ctx.stroke()

def card_box(ctx, x, y, w, h, col=CYAN, a=0.12):
    rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*col, a); ctx.fill()
    neon_rect(ctx, x, y, w, h, col, lw=3)

def year_card(ctx, x, y, t, t0, year, name, place, col=GOLD):
    p = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    card_box(ctx, -230, -150, 460, 300, col, 0.10)
    label(ctx, year, 0, -70, 84, col, font=LILITA)
    label(ctx, name, 0, 20, 48, WHITE, font=LILITA)
    label(ctx, place, 0, 85, 30, CYAN)
    ctx.restore()

def turtle_sub(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t)); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.8, 1); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.55, 0.38, 0.22); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(0.85, 0.65, 0.4); ctx.stroke()
    for k in range(4):
        ctx.move_to(-80, -60 + k * 40); ctx.line_to(80, -60 + k * 40); ctx.set_line_width(2); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.6); ctx.stroke()
    rrect(ctx, -30, -140, 60, 40, 10); ctx.set_source_rgb(0.7, 0.55, 0.25); ctx.fill()
    ctx.restore()

def cigar(ctx, x, y, s, t, col=(0.45, 0.50, 0.58), tower=True, fins=False):
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 1.2)); ctx.scale(s, s)
    ctx.move_to(-300, 0); ctx.curve_to(-300, -60, -200, -70, -100, -70); ctx.line_to(180, -70); ctx.curve_to(300, -70, 330, -20, 330, 0)
    ctx.curve_to(330, 20, 300, 70, 180, 70); ctx.line_to(-100, 70); ctx.curve_to(-200, 70, -300, 60, -300, 0); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*CYAN, 0.8); ctx.stroke()
    if tower:
        rrect(ctx, -40, -120, 110, 55, 12); ctx.set_source_rgb(*col); ctx.fill()
    if fins:
        ctx.move_to(-290, 0); ctx.line_to(-360, -60); ctx.line_to(-340, 0); ctx.line_to(-360, 60); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    ctx.restore()

def fishsub(ctx, x, y, s, t):
    """el Ictíneo: casco en forma de pez"""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 1.1)); ctx.scale(s, s)
    ctx.move_to(-280, 0); ctx.curve_to(-180, -110, 160, -120, 280, 0); ctx.curve_to(160, 120, -180, 110, -280, 0); ctx.close_path()
    ctx.set_source_rgb(0.62, 0.42, 0.25); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(0.9, 0.7, 0.45); ctx.stroke()
    for k in range(4):
        ctx.arc(-120 + k * 80, -30, 12, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.9, 1, 0.8); ctx.fill()
    ctx.save(); ctx.translate(-290, 0); ctx.rotate(t * 6)
    for k in range(4):
        ctx.save(); ctx.rotate(k * math.pi / 2); ctx.scale(0.4, 1); ctx.arc(0, -30, 30, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*AMBER); ctx.fill()
    ctx.restore(); ctx.restore()

def globe_pacific(ctx, x, y, r, t):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.05, 0.25, 0.45); ctx.fill()
    # masas de tierra muy simples (Asia/Australia a la izquierda, América a la derecha)
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    for (dx, dy, rx, ry) in ((-0.85, -0.45, 0.45, 0.35), (-0.75, 0.55, 0.30, 0.22), (0.95, -0.2, 0.25, 0.6)):
        ctx.save(); ctx.translate(x + dx * r, y + dy * r); ctx.scale(rx * r, ry * r); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.20, 0.42, 0.30); ctx.fill()
    ctx.restore()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*CYAN, 0.8); ctx.stroke()
    mx, my = x - 0.35 * r, y + 0.05 * r
    pulse = 0.5 + 0.5 * math.sin(t * 4)
    ctx.arc(mx, my, 12 + 10 * pulse, 0, 2 * math.pi); ctx.set_source_rgba(*WARN, 0.5); ctx.fill()
    ctx.arc(mx, my, 10, 0, 2 * math.pi); ctx.set_source_rgb(*WARN); ctx.fill()
    return mx, my

def mountain_vs_trench(ctx, t, t0):
    p = ease(prog(t, t0, t0 + 1.5))
    sea = 430
    ctx.rectangle(0, sea, 1920, 650); ctx.set_source_rgba(0.05, 0.25, 0.5, 0.6); ctx.fill()
    neon_line(ctx, [(0, sea), (1920, sea)], CYAN, lw=3)
    # Everest (8 849 m) a la izquierda, fosa (~10 900 m) a la derecha; escala 0,05 px/m
    k = 0.040
    ex = 560; eh = 8849 * k * p
    ctx.move_to(ex - 300, sea); ctx.line_to(ex, sea - eh); ctx.line_to(ex + 300, sea); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.50, 0.48); ctx.fill()
    ctx.move_to(ex - 70, sea - eh + 70 * p); ctx.line_to(ex, sea - eh); ctx.line_to(ex + 70, sea - eh + 70 * p); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    tx = 1350; th = 10900 * k * p
    ctx.move_to(tx - 320, sea); ctx.line_to(tx - 40, sea + th); ctx.line_to(tx + 40, sea + th); ctx.line_to(tx + 320, sea)
    ctx.set_source_rgba(0.01, 0.03, 0.08, 1); ctx.close_path(); ctx.fill()
    if p > 0.95:
        label(ctx, "Everest  8.849 m", ex, sea - eh - 40, 40, WHITE, font=LILITA)
        label(ctx, "Fosa de las Marianas", tx - 340, sea + 80, 34, CYAN, align="r")
        label(ctx, "≈ 10.900 m", tx - 340, sea + 135, 50, GOLD, align="r", font=LILITA)
    return tx, sea + th

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    ocean(ctx, t, depth=0.85, rays=False)
    sh = 6 * math.sin(t * 25) * prog(t, T * 0.62, T * 0.66) * (1 - prog(t, T * 0.7, T * 0.8))
    ctx.save(); ctx.translate(sh, 0)
    glow(ctx, 960, 560, 420, CYAN, 0.10)
    sphere(ctx, 960, 560, 200, t, crack=ease(prog(t, T * 0.62, T * 0.75)))
    ctx.restore()
    depth_gauge(ctx, 1600, 200, lerp(8200, 9000, ease(prog(t, 0, T * 0.62))))
    tag(ctx, "23 ENE 1960 · OCÉANO PACÍFICO", 420, 170, t, 0.4, size=34)
    if t > T * 0.62:
        sticker(ctx, "¡CRAC!", 1500, 600, t, T * 0.63, style="orange", size=80)
    letterbox(ctx, 60)

def s02(ctx, t, T):
    ocean(ctx, t, depth=0.9, rays=False)
    sphere(ctx, 760, 560, 170, t, crack=1.0)
    press_arrows(ctx, 760, 560, 170, t, p=ease(prog(t, 0.3, 1.3)))
    big_number(ctx, "+1 t", 1450, 420, t, 1.0, size=170, col=GOLD, sub="por cada centímetro cuadrado", sub_size=36)
    if t > T * 0.6:
        neon_arrow(ctx, 760, 790, 760, 900, CYAN, p=ease(prog(t, T * 0.6, T * 0.6 + 0.8)))
        sticker(ctx, "SIGUEN BAJANDO", 1450, 740, t, T * 0.62, style="orange", size=62)

def s03(ctx, t, T):
    ocean(ctx, t, depth=0.2)
    bottle(ctx, 640, 560, 1.15, t, squeeze=0.5 + 0.5 * math.sin(t * 1.6), dy=150 * (0.5 + 0.5 * math.sin(t * 1.6)))
    for i, ch in enumerate("¿?"):
        label(ctx, ch, 1250 + i * 170, 420 + 20 * math.sin(t * 3 + i), 240, GOLD, font=LILITA)
    sticker(ctx, "SUBMARINO EN UNA BOTELLA", 1340, 700, t, 1.0, size=56)

def s04(ctx, t, T):
    ocean(ctx, t, depth=0.35)
    sub(ctx, 1400, 640 + 12 * math.sin(t * 0.9), 0.72, t, ballast=0.5 + 0.5 * math.sin(t * 0.7),
        hi=["ballast", "pressure", "trim", "planes"][int(t * 0.8) % 4])
    p = ease(prog(t, 0.2, 0.8))
    label(ctx, "CÓMO FUNCIONA", 520, 360, 76, WHITE, font=LILITA)
    label(ctx, "UN SUBMARINO", 520, 480, 104, GOLD, font=LILITA)
    neon_line(ctx, [(180, 560), (860, 560)], CYAN, lw=4, p=p)
    label(ctx, "flotar · hundirse · quedarse quieto · subir", 520, 620, 32)

def s05(ctx, t, T):
    surface(ctx, t, y=520)
    ship(ctx, 650, 480, 0.8, t)
    ctx.save(); ctx.translate(1400, 760 + min(250, t * 60)); ctx.rotate(t * 0.5)
    ctx.rectangle(-50, -30, 100, 60); ctx.set_source_rgb(0.6, 0.62, 0.66); ctx.fill(); ctx.restore()
    label(ctx, "acero", 1400, 700, 36, WHITE)
    title(ctx, "¿Por qué flota un barco de acero?", t, 0.3, y=150, size=62)
    tag(ctx, "ARQUÍMEDES · SIGLO III a. C.", 1500, 300, t, T * 0.55, size=34)

def s06(ctx, t, T):
    surface(ctx, t, y=360)
    sink = ease(prog(t, 0.5, 2.5))
    block(ctx, 600, 360 + 60 * sink, 220, 220, (0.55, 0.45, 0.35), "objeto")
    neon_arrow(ctx, 600, 560 + 60 * sink, 600, 470 + 60 * sink, GOLD, lw=8, p=ease(prog(t, 2.0, 3.0)))
    label(ctx, "EMPUJE DEL AGUA", 600, 700, 40, GOLD, font=LILITA)
    neon_arrow(ctx, 600, 200, 600, 260 + 60 * sink, WARN, lw=8, p=ease(prog(t, 3.0, 4.0)))
    label(ctx, "PESO", 600, 170, 40, WARN, font=LILITA)
    card_box(ctx, 1080, 300, 680, 360, CYAN)
    label(ctx, "pesa MENOS que el agua", 1420, 400, 40, WHITE); label(ctx, "= FLOTA", 1420, 455, 52, CYAN, font=LILITA)
    if t > T * 0.6:
        label(ctx, "pesa MÁS que el agua", 1420, 545, 40, WHITE); label(ctx, "= SE HUNDE", 1420, 600, 52, WARN, font=LILITA)
    sticker(ctx, "ARQUÍMEDES", 1420, 220, t, 1.0, size=60)

def s07(ctx, t, T):
    surface(ctx, t, y=520)
    ship(ctx, 960, 480, 1.4, t)
    ctx.save(); ctx.translate(960, 480 + 4 * math.sin(t * 1.5)); ctx.scale(1.4, 1.4)
    ctx.rectangle(-360, -30, 720, 70); ctx.set_source_rgba(*AIR, 0.25 + 0.1 * math.sin(t * 3)); ctx.fill()
    ctx.restore()
    callout(ctx, 960, 520, 1450, 760, "LLENO DE AIRE", t, 1.0, size=44, color=CYAN)
    big_number(ctx, "100.000 t", 960, 180, t, T * 0.5, size=110, col=GOLD, sub="un portaaviones y flota", sub_size=34)

def s08(ctx, t, T):
    ocean(ctx, t, depth=0.3)
    sub(ctx, 960, 560 + 120 * math.sin(t * 0.6), 1.0, t, ballast=0.5 + 0.5 * math.sin(t * 0.6), hi="ballast", prop=0.0)
    cross_p = ease(prog(t, 0.8, 1.6))
    label(ctx, "MOTOR PARA BAJAR", 960, 160, 56, WHITE, font=LILITA)
    neon_line(ctx, [(640, 160), (1280, 140)], WARN, lw=8, p=cross_p)
    sticker(ctx, "CAMBIA SU PESO", 960, 860, t, T * 0.45, style="orange", size=66)

def s09(ctx, t, T):
    ocean(ctx, t, depth=0.35)
    sub(ctx, 960, 560, 1.25, t, ballast=0.0, hi="pressure" if t < T * 0.45 else "ballast")
    callout(ctx, 960, 470, 600, 220, "CASCO DE PRESIÓN", t, 1.0, size=42, color=GOLD)
    callout(ctx, 960 + 420 * 1.25, 560, 1500, 250, "TANQUES DE LASTRE", t, T * 0.5, size=42, color=CYAN)
    callout(ctx, 960 - 400 * 1.25, 560, 300, 850, "CASCO EXTERIOR", t, T * 0.3, size=36, color=CYAN)

def s10(ctx, t, T):
    surface(ctx, t, y=470)
    sub(ctx, 960, 540, 1.2, t, ballast=0.0, hi="vent")
    callout(ctx, 960 + 422 * 1.2, 540 - 120 * 1.2, 1450, 200, "VÁLVULAS (ARRIBA)", t, 1.0, size=38, color=GOLD)
    callout(ctx, 960 + 422 * 1.2, 540 + 110 * 1.2, 1450, 850, "ABERTURAS (ABAJO)", t, T * 0.5, size=38, color=CYAN)
    sticker(ctx, "TANQUES CON AIRE", 450, 230, t, 0.6, size=58)

def s11(ctx, t, T):
    u = prog(t, 0.8, T - 1.0)
    ocean(ctx, t, depth=0.2 + 0.3 * u)
    sub(ctx, 960, 450 + 260 * ease(u), 1.15, t, ballast=ease(prog(t, 0.8, T * 0.55)), vent=1.0 - prog(t, T * 0.5, T * 0.6),
        hi="ballast", pitch=0.04 * u)
    depth_gauge(ctx, 1650, 160, 20 + 280 * ease(u))
    sticker(ctx, "SALE AIRE · ENTRA AGUA", 520, 160, t, 1.0, style="orange", size=56)

def s12(ctx, t, T):
    u = prog(t, 1.2, T - 0.8)
    ocean(ctx, t, depth=0.5 - 0.35 * u)
    sub(ctx, 960, 720 - 300 * ease(u), 1.15, t, ballast=1.0 - ease(prog(t, 1.0, T * 0.6)), blow=1.0 - prog(t, T * 0.6, T * 0.7),
        hi="ballast", pitch=-0.05 * u)
    depth_gauge(ctx, 1650, 160, 300 - 280 * ease(u))
    sticker(ctx, "AIRE COMPRIMIDO", 500, 160, t, 0.8, style="orange", size=60)

def s13(ctx, t, T):
    ocean(ctx, t, depth=0.45)
    sub(ctx, 960, 560 + 4 * math.sin(t * 0.8), 1.1, t, ballast=0.5, neutral=True)
    neon_arrow(ctx, 960, 900, 960, 720, GOLD, lw=8, p=ease(prog(t, 1.0, 2.0)))
    neon_arrow(ctx, 960, 200, 960, 380, WARN, lw=8, p=ease(prog(t, 1.5, 2.5)))
    label(ctx, "EMPUJE", 1080, 830, 36, GOLD, font=LILITA, align="l"); label(ctx, "PESO", 1080, 260, 36, WARN, font=LILITA, align="l")
    sticker(ctx, "FLOTABILIDAD NEUTRA", 480, 160, t, T * 0.45, style="orange", size=56)
    label(ctx, "=", 1300, 560, 120, WHITE, font=LILITA)

def s14(ctx, t, T):
    ocean(ctx, t, depth=0.45)
    sub(ctx, 960, 620, 1.55, t, ballast=0.5, trim=0.5 + 0.35 * math.sin(t * 0.9), hi="trim")
    callout(ctx, 960 - 110 * 1.55, 620 + 45 * 1.55, 520, 250, "TANQUES DE COMPENSACIÓN", t, 0.8, size=40, color=GOLD)
    sticker(ctx, "KILO POR KILO", 1450, 220, t, T * 0.45, size=60)

def s15(ctx, t, T):
    ocean(ctx, t, depth=0.4)
    a = 0.25 * math.sin(t * 0.7)
    sub(ctx, 960, 540 + 60 * math.sin(t * 0.7 - 1), 1.0, t, ballast=0.5, pitch=a * 0.5, planes=-a, hi="planes", prop=1.5)
    callout(ctx, 960 - 440, 540, 380, 230, "TIMONES DE PROFUNDIDAD", t, 1.0, size=38, color=GOLD)
    sticker(ctx, "COMO ALAS", 1480, 230, t, T * 0.5, size=62)

def s16(ctx, t, T):
    ocean(ctx, t, depth=0.3)
    b = 0.5 + 0.5 * math.sin(t * 0.9)
    fish(ctx, 600, 560 - 160 * (b - 0.5), 1.4, t, bladder=b, hi=True)
    sub(ctx, 1400, 560 - 160 * (b - 0.5), 0.6, t, ballast=1 - b, hi="ballast")
    callout(ctx, 586, 567 - 160 * (b - 0.5), 300, 230, "VEJIGA NATATORIA", t, 1.0, size=38, color=GOLD)
    sticker(ctx, "UN PEZ DE ACERO", 1300, 230, t, T * 0.55, style="orange", size=62)

def s17(ctx, t, T):
    ocean(ctx, t, depth=0.55, rays=False)
    p = ease(prog(t, 0.5, T * 0.8))
    x0, y0, y1 = 520, 150, 950
    neon_line(ctx, [(x0, y0), (x0, y1)], CYAN, lw=4)
    marks = [(0, "0 m", "1 atm"), (0.2, "10 m", "2 atm"), (0.5, "100 m", "11 atm"), (0.95, "1.000 m", "≈ 100 atm")]
    for i, (f, d, a) in enumerate(marks):
        if p * 1.05 >= f:
            yy = y0 + f * (y1 - y0) * 0.9
            neon_line(ctx, [(x0 - 30, yy), (x0 + 30, yy)], GOLD, lw=4)
            label(ctx, d, x0 - 60, yy + 12, 38, WHITE, align="r", font=LILITA)
            label(ctx, a, x0 + 60, yy + 12, 40, GOLD, align="l", font=LILITA)
    r = 60 + 0 * p
    sphere(ctx, 1400, 560, 130, t, inside=False, window=False)
    press_arrows(ctx, 1400, 560, 130, t, n=10, p=1.0, L=60 + 80 * p)
    sticker(ctx, "+1 ATMÓSFERA CADA 10 m", 1400, 200, t, 1.0, style="orange", size=50)

def s18(ctx, t, T):
    ocean(ctx, t, depth=0.5, rays=False)
    egg(ctx, 560, 560, 1.15, t, squeeze=0.5 + 0.5 * math.sin(t * 2))
    sphere(ctx, 1350, 560, 170, t, inside=False, window=False, hi=True)
    press_arrows(ctx, 1350, 560, 170, t, n=14, col=GOLD)
    sticker(ctx, "SIN ESQUINAS", 1350, 230, t, T * 0.4, size=62)
    label(ctx, "la fuerza se reparte", 1350, 860, 36, CYAN)

def s19(ctx, t, T):
    ocean(ctx, t, depth=0.8, rays=False)
    p = ease(prog(t, T * 0.4, T * 0.55))
    ctx.save(); ctx.translate(960, 540)
    r = 200 * (1 - 0.55 * p)
    ctx.save(); ctx.scale(1 + 0.2 * p, 1 - 0.3 * p); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_line_width(8); ctx.set_source_rgba(*STEEL, 0.9); ctx.stroke()
    ctx.restore()
    press_arrows(ctx, 960, 540, 200, t, n=12, col=WARN)
    big_number(ctx, "< 1 s", 1550, 420, t, T * 0.5, size=140, col=GOLD, sub="fracción de segundo", sub_size=34)
    sticker(ctx, "IMPLOSIÓN", 420, 200, t, T * 0.35, size=66)

def s20(ctx, t, T):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t)
    card_box(ctx, 260, 180, 1400, 560, CYAN, 0.08)
    label(ctx, "JUNIO DE 2023 · ATLÁNTICO NORTE", 960, 270, 44, GOLD, font=LILITA)
    label(ctx, "Sumergible Titan, rumbo a los restos del Titanic", 960, 350, 40, WHITE)
    label(ctx, "5 ocupantes fallecidos", 960, 420, 38, (0.8, 0.85, 0.95))
    if t > T * 0.45:
        neon_line(ctx, [(400, 470), (1520, 470)], CYAN, lw=2, p=ease(prog(t, T * 0.45, T * 0.55)))
        label(ctx, "Guardia Costera de EE. UU. (informe de 2025):", 960, 540, 34, CYAN)
        label(ctx, "falló el casco de fibra de carbono", 960, 600, 40, WHITE, font=LILITA)
        label(ctx, "una tragedia que se pudo evitar", 960, 660, 40, WHITE, font=LILITA)

def s21(ctx, t, T):
    ocean(ctx, t, depth=0.6, rays=False)
    for i, (xx, nm) in enumerate(((560, "ACERO"), (960, "TITANIO"))):
        sphere(ctx, xx, 520, 150, t, inside=False, window=False, hi=(int(t) % 2 == i))
        label(ctx, nm, xx, 740, 48, GOLD, font=LILITA)
    trieste(ctx, 1550, 470, 0.45 * pop(t, T * 0.55), t, hi="sphere")
    sticker(ctx, "PROBAR UNA Y OTRA VEZ", 760, 180, t, 0.8, size=56)

def s22(ctx, t, T):
    ocean(ctx, t, depth=0.25)
    trieste(ctx, 1150, 470 + 10 * math.sin(t), 0.95, t)
    tag(ctx, "DISEÑO: AUGUSTE PICCARD · ITALIA", 470, 180, t, 0.6, size=32)
    tag(ctx, "1958: MARINA DE EE. UU.", 470, 280, t, T * 0.4, size=32)
    sticker(ctx, "BATISCAFO", 450, 760, t, 1.2, style="orange", size=70)

def s23(ctx, t, T):
    ocean(ctx, t, depth=0.3)
    trieste(ctx, 960, 400, 1.1, t, hi="sphere" if t < T * 0.5 else "float")
    callout(ctx, 960 + 70, 400 + 165 * 1.1, 1500, 800, "ESFERA: 2,16 m · PARED 12,7 cm", t, 1.0, size=36, color=GOLD)
    callout(ctx, 960 - 300, 400 - 60 * 1.1, 560, 150, "FLOTADOR: +80.000 L DE GASOLINA", t, T * 0.5, size=36, color=GOLD)

def s24(ctx, t, T):
    ocean(ctx, t, depth=0.6, rays=False)
    p = 0.5 + 0.5 * math.sin(t * 1.2)
    ctx.save(); ctx.translate(560, 540); ctx.scale(1 - 0.5 * p, 1 - 0.5 * p)
    ctx.arc(0, 0, 160, 0, 2 * math.pi); ctx.set_source_rgba(*AIR, 0.5); ctx.fill(); ctx.restore()
    label(ctx, "AIRE", 560, 800, 52, WHITE, font=LILITA); label(ctx, "se aplasta", 560, 850, 34, WARN)
    rrect(ctx, 1240, 400, 300, 280, 30); ctx.set_source_rgba(1.0, 0.75, 0.25, 0.7); ctx.fill()
    label(ctx, "GASOLINA", 1390, 800, 52, GOLD, font=LILITA); label(ctx, "casi no cambia", 1390, 850, 34, CYAN)
    press_arrows(ctx, 1390, 540, 150, t, n=10, col=WARN, L=60)
    title(ctx, "¿Por qué gasolina?", t, 0.3, y=150, size=64)

def s25(ctx, t, T):
    ocean(ctx, t, depth=0.5, rays=False)
    drop = prog(t, T * 0.55, T * 0.65)
    trieste(ctx, 960, 420 - 120 * ease(prog(t, T * 0.65, T)), 1.0, t, hi="shot", drop=drop)
    callout(ctx, 810, 500, 380, 250, "PERDIGONES DE HIERRO", t, 0.8, size=38, color=GOLD)
    callout(ctx, 1110, 500, 1540, 250, "ELECTROIMANES", t, T * 0.3, size=38, color=CYAN)
    if t > T * 0.55:
        sticker(ctx, "SIN LUZ, SUBE SOLO", 960, 840, t, T * 0.56, style="orange", size=60)

def s26(ctx, t, T):
    u = prog(t, 0, T * 0.75)
    ocean(ctx, t, depth=0.5 + 0.45 * u, rays=False)
    trieste(ctx, 1150, 440, 0.8, t)
    depth_gauge(ctx, 400, 200, lerp(0, 9000, ease(u)))
    big_number(ctx, "4 h 47 min", 400, 520, t, 1.0, size=90, col=GOLD, sub="de descenso", sub_size=34)
    tag(ctx, "JACQUES PICCARD · DON WALSH", 400, 720, t, 1.6, size=32)
    if t > T * 0.75:
        sticker(ctx, "VENTANA AGRIETADA", 1250, 830, t, T * 0.76, style="orange", size=58)

def s27(ctx, t, T):
    vgrad(ctx, (0.04, 0.10, 0.20), (0.0, 0.01, 0.04))
    tx, ty = mountain_vs_trench(ctx, t, 0.5)
    if t > 2.2:
        trieste(ctx, tx, min(ty - 40, 440 + (t - 2.2) * 200), 0.12, t)
    big_number(ctx, "×1.000", 1650, 200, t, T * 0.55, size=110, col=WARN, sub="la presión de la superficie", sub_size=30)
    tag(ctx, "20 MIN EN EL FONDO · 3 h 15 min DE SUBIDA", 560, 860, t, T * 0.7, size=30)

def s28(ctx, t, T):
    ocean(ctx, t, depth=0.8, rays=False)
    p = ease(prog(t, 0.5, T * 0.6))
    label(ctx, "1960", 520, 470, 140, GOLD, font=LILITA)
    label(ctx, "2012", 1400, 470, 140, GOLD, font=LILITA)
    neon_line(ctx, [(700, 430), (1220, 430)], CYAN, lw=6, p=p)
    big_number(ctx, "52 años", 960, 650, t, 1.2, size=90, col=WHITE, sub="sin que nadie volviera", sub_size=34)
    tag(ctx, "JAMES CAMERON · DEEPSEA CHALLENGER", 1400, 280, t, T * 0.6, size=30)

def s29(ctx, t, T):
    ocean(ctx, t, depth=0.4)
    Explicador().draw(ctx, 520, 820, 1.1, t, mood="think" if t < T * 0.5 else "happy", arm_r=40 + 20 * math.sin(t * 3))
    card_box(ctx, 900, 260, 860, 420, GOLD, 0.10)
    label(ctx, "¿Bajarías al fondo", 1330, 380, 64, WHITE, font=LILITA)
    label(ctx, "del mar?", 1330, 460, 64, WHITE, font=LILITA)
    label(ctx, "SÍ  o  NI LOCO", 1330, 590, 70, GOLD, font=LILITA)
    sticker(ctx, "COMENTA", 1330, 200, t, 0.8, style="orange", size=60)

def s30(ctx, t, T):
    surface(ctx, t, y=360)
    ship(ctx, 1350, 330, 0.7, t, col=(0.35, 0.25, 0.20))
    turtle_sub(ctx, 760, 640 + 10 * math.sin(t), 1.2, t)
    year_card(ctx, 380, 300, t, 0.6, "1776", "TURTLE", "puerto de Nueva York")
    if t > T * 0.6:
        sticker(ctx, "CASCO FORRADO DE COBRE", 1350, 520, t, T * 0.62, style="orange", size=52)

def s31(ctx, t, T):
    ocean(ctx, t, depth=0.25)
    fishsub(ctx, 1220, 620, 1.2, t)
    year_card(ctx, 420, 340, t, 0.6, "1859", "ICTÍNEO", "puerto de Barcelona")
    if t > T * 0.55:
        bubbles(ctx, 1220, 520, t, n=10, spread=120, rise=300, a=0.9)
        sticker(ctx, "MOTOR QUE DA OXÍGENO", 1220, 300, t, T * 0.56, style="orange", size=54)
    tag(ctx, "NARCÍS MONTURIOL", 420, 590, t, 1.0, size=34)

def s32(ctx, t, T):
    ocean(ctx, t, depth=0.3)
    cigar(ctx, 1220, 620, 1.3, t, col=(0.40, 0.45, 0.52))
    for k in range(3):
        rrect(ctx, 1120 + k * 70, 600, 50, 40, 6); ctx.set_source_rgba(1.0, 0.85, 0.3, 0.6 + 0.4 * math.sin(t * 5 + k) ** 2); ctx.fill()
    year_card(ctx, 420, 340, t, 0.6, "1888", "PERAL", "La Carraca, Cádiz")
    tag(ctx, "8 SEP 1888", 420, 590, t, 1.0, size=34)
    sticker(ctx, "MOTORES ELÉCTRICOS", 1220, 330, t, T * 0.5, style="orange", size=56)

def s33(ctx, t, T):
    ocean(ctx, t, depth=0.5, rays=False)
    ctx.rectangle(0, 0, 1920, 230); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.85); ctx.fill()
    for k in range(14):
        ctx.move_to(k * 150, 230); ctx.line_to(k * 150 + 60, 290 + 20 * (k % 3)); ctx.line_to(k * 150 + 120, 230)
        ctx.set_source_rgba(0.85, 0.95, 1.0, 0.85); ctx.fill()
    xx = -300 + ((t * 120) % 2600)
    cigar(ctx, xx, 760, 0.85, t, col=(0.20, 0.24, 0.30), fins=True)
    year_card(ctx, 420, 490, t, 0.6, "1955", "NAUTILUS", "primer submarino nuclear")
    tag(ctx, "3 AGO 1958 · BAJO EL POLO NORTE", 1350, 380, t, T * 0.55, size=32)

def s34(ctx, t, T):
    ocean(ctx, t, depth=0.6, rays=False)
    sub(ctx, 560, 540, 0.6, t, ballast=0.5, cut=False)
    sonar_rings(ctx, 900, 540, t, col=CYAN, maxr=800)
    ctx.save(); ctx.translate(1600, 700); ctx.move_to(-200, 200); ctx.line_to(0, -80); ctx.line_to(220, 200); ctx.close_path()
    ctx.set_source_rgb(0.18, 0.22, 0.28); ctx.fill(); ctx.restore()
    cross_p = ease(prog(t, 0.8, 1.4))
    label(ctx, "GPS", 560, 200, 70, WHITE, font=LILITA); neon_line(ctx, [(480, 210), (640, 170)], WARN, lw=8, p=cross_p)
    sticker(ctx, "SONAR", 1300, 220, t, T * 0.35, style="orange", size=70)
    big_number(ctx, "×4", 1600, 420, t, T * 0.6, size=110, col=GOLD, sub="más rápido que en el aire", sub_size=30)

def s35(ctx, t, T):
    ocean(ctx, t, depth=0.35)
    sub(ctx, 960, 560 + 100 * math.sin(t * 0.8), 0.95, t, ballast=0.5 + 0.5 * math.sin(t * 0.8), hi="ballast")
    label(ctx, "“se hunde porque es pesado”", 960, 160, 46, WHITE)
    label(ctx, "“sube porque tiene motor”", 960, 220, 46, WHITE)
    neon_line(ctx, [(560, 190), (1360, 190)], WARN, lw=8, p=ease(prog(t, 1.2, 2.0)))
    sticker(ctx, "MITO", 380, 320, t, 1.4, size=70)
    sticker(ctx, "AGUA Y AIRE", 1500, 860, t, T * 0.55, style="orange", size=60)

def s36(ctx, t, T):
    ocean(ctx, t, depth=0.15)
    bottle(ctx, 760, 560, 1.2, t, squeeze=0.0)
    callout(ctx, 760, 560 - 200 * 1.2 + 40, 1350, 300, "CAPUCHÓN + BURBUJA", t, 1.0, size=40, color=GOLD)
    callout(ctx, 760, 560 - 200 * 1.2 + 120, 1350, 520, "PLASTILINA", t, T * 0.4, size=40, color=CYAN)
    sticker(ctx, "BOTELLA LLENA", 1350, 760, t, T * 0.7, size=56)

def s37(ctx, t, T):
    ocean(ctx, t, depth=0.15)
    sq = 0.5 + 0.5 * math.sin(t * 1.4)
    bottle(ctx, 640, 560, 1.2, t, squeeze=sq, dy=320 * sq)
    label(ctx, "APRIETA: BAJA", 1350, 330, 56, WARN, font=LILITA)
    label(ctx, "SUELTA: SUBE", 1350, 430, 56, CYAN, font=LILITA)
    sticker(ctx, "LUDIÓN", 1350, 600, t, T * 0.5, style="orange", size=70)
    tag(ctx, "DIABLILLO DE DESCARTES", 1350, 740, t, T * 0.55, size=32)

def s38(ctx, t, T):
    ocean(ctx, t, depth=0.4)
    k = int(t / max(1.0, T / 5)) % 5
    sub(ctx, 960, 560, 1.05, t, ballast=0.5 + 0.5 * math.sin(t), vent=1.0 if k == 0 else 0, blow=1.0 if k == 1 else 0,
        planes=0.2 * math.sin(t * 2) if k == 3 else 0, hi=["ballast", "ballast", "trim", "planes", "pressure"][k])
    items = ["TANQUES DE LASTRE", "AIRE COMPRIMIDO", "COMPENSACIÓN", "TIMONES", "CASCO REDONDO"]
    label(ctx, items[k], 960, 170, 64, GOLD, font=LILITA)

def s39(ctx, t, T):
    ocean(ctx, t, depth=0.5, rays=False)
    trieste(ctx, 520, 520, 0.5, t)
    ctx.save(); ctx.translate(1400, 520 + 15 * math.sin(t * 1.3))
    rrect(ctx, -170, -90, 340, 180, 40); ctx.set_source_rgb(0.95, 0.75, 0.15); ctx.fill()
    ctx.arc(110, 0, 45, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.85, 1, 0.8); ctx.fill()
    for sx in (-1, 1):
        neon_line(ctx, [(sx * 60, 90), (sx * 90, 150)], STEEL, lw=6, glow_w=4)
    ctx.restore()
    label(ctx, "PERSONAS", 520, 830, 60, WHITE, font=LILITA); label(ctx, "ROBOTS", 1400, 830, 60, GOLD, font=LILITA)
    label(ctx, "vs", 960, 540, 90, WHITE, font=LILITA)
    sticker(ctx, "¿Y TÚ QUÉ OPINAS?", 960, 200, t, 0.8, style="orange", size=62)

def s40(ctx, t, T):
    ocean(ctx, t, depth=0.3)
    sub(ctx, 1350, 600 + 15 * math.sin(t), 0.7, t, ballast=0.4, cut=False)
    Explicador().draw(ctx, 520, 860, 1.05, t, mood="happy", arm_r=60 + 25 * math.sin(t * 4))
    label(ctx, "SUSCRÍBETE", 1350, 260, 90, GOLD, font=LILITA)
    label(ctx, "nos vemos en el próximo video", 1350, 340, 38, WHITE)

SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
