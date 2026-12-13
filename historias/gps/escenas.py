# Cómo funciona el GPS (formato explicativo, kit/explicar.py)
import sys, os, importlib.util
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char

# reutiliza utilidades del explicativo de cables submarinos
_spec = importlib.util.spec_from_file_location("ibm_escenas", os.path.join(_HERE, "..", "internet-bajo-el-mar", "escenas.py"))
_ibm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_ibm)
card_box, counter, pop, polyline_at, draw_poly, pulses = _ibm.card_box, _ibm.counter, _ibm.pop, _ibm.polyline_at, _ibm.draw_poly, _ibm.pulses
smooth_path, world_map, MapProj, satellite, globe, crack = _ibm.smooth_path, _ibm.world_map, _ibm.MapProj, _ibm.satellite, _ibm.globe, _ibm.crack

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74)
LIGHT = (0.55, 0.98, 1.0); ALERT = (0.92, 0.22, 0.18); MAPSEA = (0.55, 0.78, 0.92); LAND = (0.86, 0.80, 0.62)
BLUE = (0.20, 0.50, 0.98); SIG = (0.45, 0.95, 0.75); SPACE1 = (0.05, 0.07, 0.16); SPACE2 = (0.16, 0.20, 0.38)
STREET = (0.93, 0.92, 0.88); PARK = (0.72, 0.86, 0.66); ROAD = (0.99, 0.99, 0.98)
GUIA = Explicador(acc=TEAL)

# ------------------------------------------------------------ utilidades
def space_bg(ctx, t, n=90, seed=3):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *SPACE1); g.add_color_stop_rgb(1, *SPACE2); ctx.set_source(g); ctx.paint()
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1, 3), 0, 6.283); rgb(ctx, WHITE, 0.45 + 0.4 * math.sin(t * 2 + k)); ctx.fill()

def map_screen(ctx, x, y, w, h, t, dot=True, jitter=0.0, acc_r=0.0):
    """pantalla de mapa con calles y punto azul"""
    ctx.save(); rrect(ctx, x, y, w, h, 12); ctx.clip()
    rgb(ctx, STREET); ctx.paint()
    ctx.rectangle(x + w * 0.58, y + h * 0.08, w * 0.34, h * 0.26); rgb(ctx, PARK); ctx.fill()
    ctx.rectangle(x + w * 0.05, y + h * 0.66, w * 0.3, h * 0.25); rgb(ctx, MAPSEA); ctx.fill()
    for k in range(5):
        ctx.rectangle(x, y + h * (0.12 + k * 0.2), w, h * 0.045); rgb(ctx, ROAD); ctx.fill()
    for k in range(3):
        ctx.rectangle(x + w * (0.18 + k * 0.32), y, w * 0.07, h); rgb(ctx, ROAD); ctx.fill()
    ctx.move_to(x + w * 0.1, y + h * 0.95); ctx.line_to(x + w * 0.9, y + h * 0.05); ctx.set_line_width(w * 0.05); rgb(ctx, YEL); ctx.stroke()
    ctx.restore()
    if dot:
        cx = x + w / 2 + jitter * math.sin(t * 7.3) * w * 0.25; cy = y + h / 2 + jitter * math.cos(t * 5.1) * h * 0.18
        if acc_r > 0:
            ctx.arc(cx, cy, acc_r, 0, 6.283); rgb(ctx, BLUE, 0.18); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, BLUE, 0.6); ctx.stroke()
        r = w * 0.07
        ctx.arc(cx, cy, r * (1.6 + 0.5 * math.sin(t * 4)), 0, 6.283); rgb(ctx, BLUE, 0.25); ctx.fill()
        ctx.arc(cx, cy, r, 0, 6.283); rgb(ctx, WHITE); ctx.fill()
        ctx.arc(cx, cy, r * 0.72, 0, 6.283); rgb(ctx, BLUE); ctx.fill()

def phone_map(ctx, x, y, s, t, dot=True, jitter=0.0, acc_r=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -90 + 10, -170 + 12, 180, 340, 26); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -90, -170, 180, 340, (0.15, 0.16, 0.20), r=26)
    map_screen(ctx, -75, -145, 150, 280, t, dot=dot, jitter=jitter, acc_r=acc_r)
    ctx.restore()

def rings(ctx, x, y, t, col=SIG, n=4, rmax=260, speed=0.6, lw=6, a=0.9):
    for k in range(n):
        f = (t * speed + k / n) % 1
        ctx.new_path(); ctx.arc(x, y, 20 + f * rmax, 0, 6.283); ctx.set_line_width(lw); rgb(ctx, col, a * (1 - f)); ctx.stroke()

def beam(ctx, x1, y1, x2, y2, t, col=SIG, n=5, speed=0.5, r=9, lw=4, dash=True):
    ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x2, y2)
    if dash: ctx.set_dash([14, 12])
    ctx.set_line_width(lw); rgb(ctx, col, 0.55); ctx.stroke(); ctx.set_dash([])
    pulses(ctx, [(x1, y1), (x2, y2)], t, n=n, speed=speed, r=r, col=col)

def atomic_clock(ctx, x, y, s, t, label=True, col=YEL):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150 + 10, -150 + 12, 300, 300, 30); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -150, -150, 300, 300, col, r=30)
    ctx.arc(0, -10, 105, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(12):
        a = k * math.pi / 6; ctx.move_to(88 * math.cos(a), -10 + 88 * math.sin(a)); ctx.line_to(98 * math.cos(a), -10 + 98 * math.sin(a))
    ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for ln, sp, w in ((60, 0.15, 8), (85, 2.2, 4)):
        a = t * sp - math.pi / 2; ctx.move_to(0, -10); ctx.line_to(ln * math.cos(a), -10 + ln * math.sin(a)); ctx.set_line_width(w); rgb(ctx, ALERT if w == 4 else OUT); ctx.stroke()
    # átomo
    for k in range(3):
        ctx.save(); ctx.translate(0, 115); ctx.rotate(k * math.pi / 3 + t * 0.8); ctx.scale(1, 0.35); ctx.arc(0, 0, 34, 0, 6.283); ctx.restore()
        ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 115, 7, 0, 6.283); rgb(ctx, ALERT); ctx.fill()
    ctx.restore()

def orbit_system(ctx, cx, cy, R, t, n_planes=6, per=4, sat_s=0.18, tilt=0.32, show=1.0, speed=0.12, hl=None):
    """Tierra con 6 órbitas inclinadas y satélites que las recorren"""
    sats = []
    for i in range(n_planes):
        ang = i * math.pi / n_planes
        a = R * 2.15; b = a * tilt
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(1, tilt); ctx.arc(0, 0, a, 0, 6.283 * min(1, show * n_planes - i) if show * n_planes - i > 0 else 0.0001); ctx.restore()
        ctx.set_line_width(3); rgb(ctx, WHITE, 0.35 if hl is None or hl == i else 0.12); ctx.stroke()
        for k in range(per):
            th = t * speed + k * 6.283 / per + i * 0.5
            px, py = a * math.cos(th), b * math.sin(th)
            x = cx + px * math.cos(ang) - py * math.sin(ang); y = cy + px * math.sin(ang) + py * math.cos(ang)
            sats.append((x, y, math.sin(th), i))
    back_ = [s for s in sats if s[2] < 0]; front = [s for s in sats if s[2] >= 0]
    def draw_s(L):
        for x, y, z, i in L:
            if show * n_planes - i <= 0: continue
            satellite(ctx, x, y, sat_s * (0.85 + 0.15 * z), rot=0.3)
    draw_s(back_)
    globe(ctx, cx, cy, R, t)
    draw_s(front)
    return sats

def ground(ctx, y=880, col=(0.55, 0.75, 0.45)):
    ctx.rectangle(0, y, W, H - y); rgb(ctx, col); ctx.fill()
    ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def sky(ctx, top=(0.45, 0.70, 0.95), bot=(0.85, 0.93, 0.99)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()

def tower_block(ctx, x, base, w, h, col=(0.62, 0.66, 0.74), seed=1):
    outline_box(ctx, x, base - h, w, h, col, r=6, lw=6)
    rnd = random.Random(seed)
    for r in range(int(h // 70)):
        for c in range(int(w // 60)):
            ctx.rectangle(x + 18 + c * 60, base - h + 24 + r * 70, 30, 36); rgb(ctx, (0.95, 0.88, 0.55) if rnd.random() < 0.4 else (0.35, 0.40, 0.52)); ctx.fill()

def dish(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(0, -110); ctx.line_to(40, 0); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); ctx.translate(0, -130); ctx.rotate(-0.6 + 0.1 * math.sin(t))
    ctx.new_path(); ctx.arc(0, 0, 80, 0, math.pi); ctx.close_path(); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, 60); ctx.set_line_width(5); ctx.stroke()
    ctx.restore(); ctx.restore()

def timeline(ctx, years, active, t, y=860, x0=220, x1=1700):
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    n = len(years)
    for i, yv in enumerate(years):
        x = x0 + (x1 - x0) * (i / max(1, n - 1))
        on = i == active
        ctx.new_path(); ctx.arc(x, y, 26 if on else 16, 0, 6.283); rgb(ctx, ALERT if on else WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, yv, x, y + 70, 52 if on else 38, OUT, ARCHIVO)

def plane(ctx, x, y, s, rot=0.0, col=WHITE):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-160, -14); ctx.curve_to(60, -22, 150, -20, 175, 0); ctx.curve_to(150, 20, 60, 22, -160, 14); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    for sgn in (-1, 1):
        ctx.new_path(); ctx.move_to(20, 0); ctx.line_to(-40, sgn * 120); ctx.line_to(-80, sgn * 120); ctx.line_to(-30, 0); ctx.close_path()
        rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-130, 0); ctx.line_to(-165, -50); ctx.line_to(-150, 0); ctx.close_path(); rgb(ctx, (0.30, 0.45, 0.75)); ctx.fill_preserve(); ctx.stroke()
    ctx.restore()

def boxed(ctx, x, y, w, h, col, t, t0, lines, sizes=(80, 34), font=ARCHIVO):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 22); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -h / 2, w, h, col, r=22)
    draw_text(ctx, lines[0], 0, -h * 0.12 if len(lines) > 1 else 0, sizes[0], OUT, font)
    if len(lines) > 1: draw_text(ctx, lines[1], 0, h * 0.28, sizes[1], OUT, RUBIK)
    ctx.restore()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 960, 1420, 700, t)
    sats = [(520, 200), (1420, 170)]
    for i, (sx, sy) in enumerate(sats):
        satellite(ctx, sx + 30 * math.sin(t * 0.6 + i), sy + 14 * math.cos(t * 0.8 + i), 0.8, rot=0.2 * math.sin(t * 0.4 + i))
    # "flechas" del mito: del teléfono hacia arriba
    p = prog(t, T * 0.4, T * 0.7)
    if p > 0:
        for sx, sy in sats: draw_poly(ctx, [(960, 640), (sx, sy + 70)], ease(p), col=PEACH, lw=6, dash=[16, 12])
    phone_map(ctx, 960, 690, 0.95, t)
    GUIA.draw(ctx, 380, 800, 0.7, t, mood="think", look=(1, -0.5), arm_r=-140)
    tag(ctx, "en un par de segundos", 1450, 640, t, 1.2, size=40)
    sticker(ctx, "¿te está viendo?", 960, 380, t, T * 0.55, style="orange", size=76, rot=-0.03)

def s02(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 960, 1420, 700, t)
    sats = [(520, 200), (1420, 170)]
    for i, (sx, sy) in enumerate(sats):
        x, y = sx + 30 * math.sin(t * 0.6 + i), sy + 14 * math.cos(t * 0.8 + i)
        satellite(ctx, x, y, 0.8, rot=0.2 * math.sin(t * 0.4 + i))
        beam(ctx, x, y + 60, 960, 560, t, n=4)
    # flecha tachada (del teléfono al satélite)
    if t > 0.6:
        a = ease(prog(t, 0.6, 1.0))
        draw_poly(ctx, [(1080, 600), (1300, 300)], a, col=PEACH, lw=8)
        if t > 1.1:
            ctx.move_to(1150, 400); ctx.line_to(1250, 500); ctx.move_to(1250, 400); ctx.line_to(1150, 500); ctx.set_line_width(14); rgb(ctx, ALERT); ctx.stroke()
    phone_map(ctx, 960, 690, 0.95, t)
    stamp(ctx, "SOLO TRANSMITEN", 960, 110, t, T * 0.3, size=70, rot=-0.06, color=ALERT)
    GUIA.draw(ctx, 380, 800, 0.7, t, mood="surprised", look=(1, -0.3), arm_r=-60)
    sticker(ctx, "calcula tu teléfono", 1520, 860, t, T * 0.65, style="orange", size=62, rot=0.03)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC)
    # retrato de papel de Einstein (silueta simple, sin rasgos): pelo blanco y bigote
    s = pop(t, 0.3)
    ctx.save(); ctx.translate(560, 520); ctx.scale(s, s)
    outline_box(ctx, -260, -320, 520, 640, PAPER, r=18)
    ctx.arc(0, -40, 130, 0, 6.283); rgb(ctx, SKIN); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rnd = random.Random(4)
    for k in range(16):
        a = math.pi + k * math.pi / 15
        ctx.arc(150 * math.cos(a) * 1.0, -80 + 110 * math.sin(a), 46 + rnd.uniform(-8, 8), 0, 6.283); rgb(ctx, (0.96, 0.96, 0.96)); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(0, 10); ctx.scale(1, 0.45); ctx.arc(0, 0, 60, 0, math.pi * 2); ctx.restore(); rgb(ctx, (0.92, 0.92, 0.92)); ctx.fill()
    for sx in (-45, 45): ctx.arc(sx, -60, 9, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.rectangle(-200, 130, 400, 150); rgb(ctx, (0.40, 0.40, 0.46)); ctx.fill()
    draw_text(ctx, "E = mc²", 0, 220, 62, WHITE, ARCHIVO)
    ctx.restore()
    tag(ctx, "Albert Einstein", 560, 900, t, 0.8, size=44)
    v = 10 * ease(prog(t, T * 0.35, T * 0.85))
    boxed(ctx, 1380, 430, 560, 260, YEL, t, T * 0.3, [f"+{v:0.0f} km", "de error cada día"], sizes=(120, 40))
    sticker(ctx, "quédate hasta el final", 1380, 780, t, T * 0.15, style="orange", size=60, rot=0.03)
    if t > T * 0.75: crack(ctx, 1380 + 230, 330, 1.2, ease(prog(t, T * 0.75, T * 0.8)))

def s04(ctx, t, T):
    space_bg(ctx, t)
    orbit_system(ctx, 960, 560, 230, t, show=ease(prog(t, 0.2, 2.0)))
    sticker(ctx, "pieza por pieza", 960, 980, t, 0.5, style="orange", size=80, rot=-0.02)

def s05(ctx, t, T):
    sky(ctx); ground(ctx, 820, (0.62, 0.80, 0.48))
    # persona que grita a la izquierda, explicador a la derecha
    GUIA.draw(ctx, 320, 760, 0.7, t, mood="angry", look=(1, 0), arm_l=-150, arm_r=150)
    GUIA.draw(ctx, 1600, 760, 0.7, t, mood="think", look=(-1, 0), flip=True)
    # ondas de sonido
    for k in range(5):
        f = (t * 0.45 + k / 5) % 1
        x = 420 + f * 1050
        ctx.new_path(); ctx.arc(x, 560, 60 + 20 * k % 3, -0.6, 0.6); ctx.set_line_width(8); rgb(ctx, OUT, 1 - f); ctx.stroke()
    draw_text(ctx, "¡HOLA!", 320, 330, 80, OUT, LILITA)
    tag(ctx, "salió: 12:00:00", 320, 200, t, 0.8, size=38)
    tag(ctx, "llegó: 12:00:02", 1600, 200, t, 1.6, size=38)
    if t > T * 0.45:
        measure(ctx, 420, 900, 1500, 900, "tiempo × velocidad = distancia", t, T * 0.45)
    sticker(ctx, "con ondas de radio", 960, 110, t, T * 0.75, style="orange", size=66, rot=-0.02)

def s06(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 1250, 620, 380, t)
    satellite(ctx, 520, 360 + 20 * math.sin(t), 1.3, rot=0.15 * math.sin(t * 0.5))
    rings(ctx, 520, 440, t, rmax=320)
    boxed(ctx, 560, 820, 760, 190, PAPER, t, 0.5, ["GPS", "Sistema de Posicionamiento Global"], sizes=(100, 34))
    tag(ctx, "Fuerza Espacial de EE. UU.", 1250, 140, t, 1.2, size=40)
    sticker(ctx, "gratis para todos", 1250, 1000, t, T * 0.6, style="orange", size=66, rot=0.03)

def s07(ctx, t, T):
    space_bg(ctx, t)
    orbit_system(ctx, 700, 560, 200, t, show=ease(prog(t, 0.2, 2.5)))
    v = int(lerp(24, 31, ease(prog(t, T * 0.55, T * 0.85)))) if t > T * 0.55 else int(24 * ease(prog(t, 0.3, T * 0.4)))
    boxed(ctx, 1480, 380, 560, 240, YEL, t, 0.3, [f"{v}", "satélites en operación"], sizes=(150, 36))
    boxed(ctx, 1480, 700, 560, 170, MINT, t, 1.4, ["6 órbitas"], sizes=(84, 30))
    tag(ctx, "mínimo de diseño: 24", 1480, 900, t, T * 0.5, size=38)
    sticker(ctx, "hoy unos 31", 1480, 1010, t, T * 0.7, style="orange", size=56, rot=-0.03)

def s08(ctx, t, T):
    space_bg(ctx, t, n=60)
    # Tierra abajo, escala vertical
    globe(ctx, 960, 2050, 1150, t)
    base = 900; top = 150
    issy = base - (top - base) * -0.0 - (base - top) / 50  # 1/50 de la altura
    p = ease(prog(t, 0.3, 1.6))
    yy = lerp(base, top, p)
    ctx.move_to(960, base); ctx.line_to(960, yy); ctx.set_line_width(6); ctx.set_dash([18, 12]); rgb(ctx, WHITE, 0.8); ctx.stroke(); ctx.set_dash([])
    satellite(ctx, 960, yy - 40, 0.55)
    # EEI muy cerca del suelo
    ctx.rectangle(860, issy - 6, 200, 12); rgb(ctx, (0.85, 0.85, 0.9)); ctx.fill()
    tag(ctx, "Estación Espacial ~400 km", 560, issy - 10, t, 1.2, size=36)
    v = int(20200 * p)
    boxed(ctx, 1440, 330, 700, 230, YEL, t, 0.4, [f"{v:,} km".replace(",", "."), "de altura"], sizes=(96, 38))
    sticker(ctx, "×50 más alto", 1460, 580, t, T * 0.45, style="orange", size=70, rot=0.03)
    if t > T * 0.65:
        boxed(ctx, 480, 330, 520, 200, MINT, t, T * 0.65, ["2 vueltas", "a la Tierra cada día"], sizes=(80, 34))

def s09(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 960, 1350, 640, t)
    # observador y cúpula de horizonte
    ox, oy = 960, 720
    ctx.save(); ctx.translate(ox, oy); ctx.scale(1, 0.85); ctx.arc(0, 0, 560, math.pi, 2 * math.pi); ctx.restore()
    ctx.set_line_width(4); ctx.set_dash([12, 12]); rgb(ctx, WHITE, 0.5); ctx.stroke(); ctx.set_dash([])
    for k in range(7):
        a = math.pi + ((t * 0.05 + k / 7) % 1) * math.pi
        x, y = ox + 600 * math.cos(a), oy + 520 * math.sin(a)
        if y < oy - 40:
            satellite(ctx, x, y, 0.32, rot=0.2)
            beam(ctx, x, y + 25, ox, oy - 40, t, n=2, r=6, lw=2)
    phone_map(ctx, ox, oy - 10, 0.45, t)
    tag(ctx, "siempre varios a la vista", 960, 120, t, 0.8, size=46)
    sticker(ctx, "van pasando", 1600, 900, t, T * 0.5, style="orange", size=64, rot=0.03)

def s10(ctx, t, T):
    bg_warm(ctx, SKYB)
    satellite(ctx, 420, 520 + 15 * math.sin(t), 1.5, rot=0.1 * math.sin(t * 0.6))
    atomic_clock(ctx, 420, 520, 0.0001 + 0.45 * pop(t, 0.6), t)
    callout(ctx, 420, 600, 420, 900, "relojes atómicos", t, 0.9, size=42)
    msgs = [("¿quién soy?", "satélite 07"), ("¿dónde estoy?", "órbita exacta"), ("¿qué hora es?", "12:00:00,000000")]
    for i, (a, b) in enumerate(msgs):
        t0 = T * 0.35 + i * 0.6
        s = pop(t, t0)
        if t < t0: continue
        ctx.save(); ctx.translate(1300, 260 + i * 240); ctx.scale(s, s)
        outline_box(ctx, -380, -90, 760, 180, [YEL, MINT, PEACH][i], r=22)
        draw_text(ctx, a, 0, -30, 44, OUT, LILITA); draw_text(ctx, b, 0, 34, 46, OUT, ARCHIVO)
        ctx.restore()
    pulses(ctx, [(640, 520), (900, 520)], t, n=3, r=8, col=TEAL)

def s11(ctx, t, T):
    bg_warm(ctx, YEL)
    boxed(ctx, 960, 200, 900, 200, WHITE, t, 0.3, ["300.000 km/s", "la velocidad de la señal"], sizes=(100, 36))
    # error 1 µs -> 300 m
    p = ease(prog(t, T * 0.4, T * 0.8))
    boxed(ctx, 480, 560, 520, 200, PEACH, t, T * 0.35, ["1 µs", "una millonésima de segundo"], sizes=(110, 30))
    draw_poly(ctx, [(760, 560), (1060, 560)], ease(prog(t, T * 0.45, T * 0.55)), col=OUT, lw=12)
    if t > T * 0.55:
        ctx.move_to(1060, 530); ctx.line_to(1100, 560); ctx.line_to(1060, 590); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    boxed(ctx, 1420, 560, 520, 200, ALERT, t, T * 0.55, ["≈ 300 m", "de error en tu posición"], sizes=(110, 30))
    # punto azul que se aleja
    phone_map(ctx, 960, 900, 0.5, t, jitter=p * 1.4, rot=0)
    sticker(ctx, "precisión extrema", 1600, 930, t, T * 0.7, style="orange", size=56, rot=0.03)

def s12(ctx, t, T):
    space_bg(ctx, t)
    satellite(ctx, 300, 200, 0.8, rot=0.3)
    phone_map(ctx, 1600, 820, 0.7, t)
    f = (t * 0.35) % 1
    x, y = lerp(360, 1560, f), lerp(260, 740, f)
    draw_poly(ctx, [(360, 260), (1560, 740)], 1, col=SIG, lw=3, dash=[10, 10])
    ctx.arc(x, y, 30, 0, 6.283); rgb(ctx, SIG, 0.3); ctx.fill(); ctx.arc(x, y, 14, 0, 6.283); rgb(ctx, SIG); ctx.fill()
    ms = int(f * 70)
    boxed(ctx, 560, 820, 560, 220, WHITE, t, 0.5, [f"{ms} ms", "en camino"], sizes=(110, 36))
    tag(ctx, "salida − llegada = tiempo de viaje", 1150, 120, t, T * 0.4, size=40)
    sticker(ctx, "menos de 0,1 s", 1150, 420, t, T * 0.3, style="orange", size=64, rot=-0.03)

def s13(ctx, t, T):
    bg_dark(ctx, t)
    # gráfico de ruido con señal escondida
    x0, x1, y0 = 180, 1740, 520
    rnd = random.Random(int(t * 12))
    ctx.new_path(); ctx.move_to(x0, y0)
    for i in range(160):
        x = x0 + (x1 - x0) * i / 159
        ctx.line_to(x, y0 + rnd.uniform(-90, 90))
    ctx.set_line_width(3); rgb(ctx, GRAY); ctx.stroke()
    ctx.move_to(x0, y0 - 100); ctx.line_to(x1, y0 - 100); ctx.set_line_width(3); ctx.set_dash([10, 8]); rgb(ctx, WHITE, 0.5); ctx.stroke(); ctx.set_dash([])
    tag(ctx, "ruido de fondo", 1600, y0 - 150, t, 0.6, size=36)
    # señal debajo
    ctx.new_path()
    for i in range(160):
        x = x0 + (x1 - x0) * i / 159
        yv = y0 + 25 * (1 if math.sin(i * 0.9 + t * 3) > 0 else -1)
        (ctx.move_to if i == 0 else ctx.line_to)(x, yv)
    ctx.set_line_width(5); rgb(ctx, SIG, 0.35 + 0.6 * ease(prog(t, T * 0.5, T * 0.7))); ctx.stroke()
    tag(ctx, "la señal del GPS", 420, y0 + 160, t, T * 0.5, size=38)
    # lupa
    mx = lerp(300, 1300, ease(prog(t, T * 0.5, T * 0.9)))
    ctx.arc(mx, y0, 120, 0, 6.283); ctx.set_line_width(14); rgb(ctx, WHITE); ctx.stroke()
    ctx.move_to(mx + 85, y0 + 85); ctx.line_to(mx + 180, y0 + 180); ctx.set_line_width(26); ctx.stroke()
    sticker(ctx, "más débil que el ruido", 960, 140, t, 0.4, style="orange", size=70, rot=-0.02)
    sticker(ctx, "patrón conocido", 1400, 900, t, T * 0.65, style="paper", size=58, rot=0.03)

def tri_scene(ctx, t, T, nsat, stage_t0=0.3, show_pts=False):
    bg_warm(ctx, MINT)
    ox, oy = 980, 600
    S = [(560, 300, 430), (1430, 260, 560), (1250, 930, 360), (420, 860, 560)]
    cols = [ALERT, BLUE, (0.85, 0.55, 0.10), (0.55, 0.30, 0.70)]
    for i in range(nsat):
        sx, sy, r = S[i]
        rr = math.dist((sx, sy), (ox, oy))
        p = ease(prog(t, stage_t0 + i * 0.9, stage_t0 + i * 0.9 + 0.8))
        ctx.new_path(); ctx.arc(sx, sy, rr * p, 0, 6.283); rgb(ctx, cols[i], 0.08); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, cols[i], 0.9); ctx.stroke()
        satellite(ctx, sx, sy, 0.38, rot=0.2)
    return ox, oy, S

def s14(ctx, t, T):
    ox, oy, S = tri_scene(ctx, t, T, 1)
    sx, sy, _ = S[0]
    measure(ctx, sx, sy, ox, oy, "distancia conocida", t, 1.2, color=PAPER)
    for k in range(10):
        a = k * 0.63 + t * 0.2; rr = math.dist((sx, sy), (ox, oy))
        x, y = sx + rr * math.cos(a), sy + rr * math.sin(a)
        ctx.arc(x, y, 12, 0, 6.283); rgb(ctx, ALERT, 0.8); ctx.fill()
    GUIA.draw(ctx, 1600, 820, 0.6, t, mood="think", look=(-1, -0.3))
    sticker(ctx, "¿en qué punto?", 1550, 160, t, T * 0.5, style="orange", size=68, rot=0.03)

def s15(ctx, t, T):
    n = 2 if t < T * 0.5 else 3
    ox, oy, S = tri_scene(ctx, t, T, n)
    if t > 1.8 and n == 2:
        tag(ctx, "se cruzan: un círculo", 1550, 120, t, 1.8, size=40)
    if n == 3:
        ctx.arc(ox, oy, 26, 0, 6.283); rgb(ctx, BLUE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, WHITE); ctx.stroke()
        tag(ctx, "tú", ox, oy - 70, t, T * 0.55, size=44)
        # el otro punto, tachado
        fx, fy = 1690, 120
        stamp(ctx, "DESCARTADO", fx - 60, fy + 50, t, T * 0.75, size=44, rot=0.08, color=ALERT)
        tag(ctx, "otro punto: en el espacio", fx - 60, fy + 150, t, T * 0.7, size=32)
    sticker(ctx, "3 satélites = 2 puntos", 520, 1000, t, T * 0.55, style="orange", size=60, rot=-0.02)

def s16(ctx, t, T):
    bg_warm(ctx, PEACH)
    phone_map(ctx, 480, 560, 1.2, t)
    # reloj del teléfono que se desajusta
    ctx.save(); ctx.translate(480, 150)
    outline_box(ctx, -170, -60, 340, 120, WHITE, r=20)
    off = 0.000003 * math.sin(t * 1.5)
    draw_text(ctx, f"12:00:0{abs(off) * 1e6:0.0f}…", 0, 4, 54, ALERT, ARCHIVO)
    ctx.restore()
    tag(ctx, "reloj común (no atómico)", 480, 260, t, 0.6, size=34)
    for i in range(4):
        satellite(ctx, 1050 + i * 220, 260 + 30 * math.sin(t + i), 0.42, rot=0.2)
        draw_text(ctx, str(i + 1), 1050 + i * 220, 380, 60, OUT, ARCHIVO)
    if t > T * 0.5:
        ctx.arc(1710, 260, 110, 0, 6.283); ctx.set_line_width(10); rgb(ctx, ALERT); ctx.stroke()
        callout(ctx, 1710, 370, 1450, 620, "corrige el reloj", t, T * 0.5, size=42)
    boxed(ctx, 1380, 860, 700, 180, YEL, t, T * 0.65, ["mínimo 4", "satélites a la vista"], sizes=(96, 36))

def s17(ctx, t, T):
    ox, oy, S = tri_scene(ctx, t, T, 4, stage_t0=0.0)
    ctx.arc(ox, oy, 26 + 6 * math.sin(t * 5), 0, 6.283); rgb(ctx, BLUE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, WHITE); ctx.stroke()
    items = [("latitud", YEL), ("longitud", MINT), ("altura", SKYB), ("hora exacta", PEACH)]
    for i, (s, c) in enumerate(items):
        card_box(ctx, 1650, 330 + i * 150, 380, 120, s, c, t, T * 0.25 + i * 0.4, size=52)
    phone_map(ctx, 260, 820, 0.55, t, jitter=0.0)
    sticker(ctx, "una y otra vez", 400, 120, t, T * 0.65, style="orange", size=60, rot=-0.03)

def s18(ctx, t, T):
    bg_warm(ctx, SKYB)
    # vista de mapa grande con círculo de precisión
    ctx.save(); map_screen(ctx, 160, 140, 1000, 800, t, dot=True, acc_r=70 + 8 * math.sin(t * 2)); ctx.restore()
    ctx.rectangle(160, 140, 1000, 800); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    boxed(ctx, 1520, 320, 600, 240, YEL, t, 0.5, ["≈ 5 m", "cielo despejado"], sizes=(130, 38))
    tag(ctx, "GPS.gov", 1520, 500, t, 1.2, size=34)
    sticker(ctx, "edificios, puentes, árboles", 1500, 800, t, T * 0.6, style="orange", size=48, rot=0.03)

def s19(ctx, t, T):
    sky(ctx); ground(ctx, 960, (0.55, 0.56, 0.60))
    tower_block(ctx, 120, 960, 360, 760, seed=1)
    tower_block(ctx, 1380, 960, 420, 820, seed=2)
    satellite(ctx, 1000, 120, 0.5, rot=0.2)
    p = ease(prog(t, 0.6, 2.0))
    path = [(1000, 170), (1380, 520), (960, 880)]
    draw_poly(ctx, path, p, col=SIG, lw=8)
    draw_poly(ctx, [(1000, 170), (900, 880)], ease(prog(t, 0.3, 0.8)), col=(0.4, 0.4, 0.45), lw=6, dash=[12, 12])
    if t > 0.8: crack(ctx, 960, 560, 1.4, 1)
    tag(ctx, "edificio bloquea", 900, 500, t, 0.9, size=34)
    tag(ctx, "rebote", 1300, 460, t, 1.6, size=40)
    GUIA.draw(ctx, 920, 880, 0.45, t, mood="scared", look=(1, -1))
    phone_map(ctx, 1080, 300 + 0 * t, 0.0001, t)
    sticker(ctx, "camino más largo", 700, 1010, t, T * 0.5, style="orange", size=56, rot=-0.02)
    # punto que salta de calle
    if t > T * 0.6:
        phone_map(ctx, 1730, 1000, 0.0001, t)
        ctx.save(); ctx.translate(780, 240); map_screen(ctx, -130, -100, 260, 200, t, jitter=1.0); ctx.restore()
        ctx.rectangle(650, 140, 260, 200); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def s20(ctx, t, T):
    proj = world_map(ctx, t, MapProj(cx=960, cy=560, s=4.6))
    # estaciones aproximadas de la red de control (ejemplos conocidos)
    st = [(-104.5, 38.8, "Colorado"), (-157.9, 21.3, "Hawái"), (-14.4, -7.9, "Ascensión"), (72.4, -7.3, "Diego García"), (167.7, 8.7, "Kwajalein"), (-80.6, 28.4, "Cabo Cañaveral")]
    for i, (lo, la, name) in enumerate(st):
        x, y = proj(lo, la)
        t0 = 0.4 + i * 0.35
        if t > t0:
            dish(ctx, x, y + 20, 0.35, t)
            rings(ctx, x, y - 30, t + i, col=TEAL, n=2, rmax=90, lw=4)
            tag(ctx, name, x, y + 70, t, t0, size=28)
    tag(ctx, "Base de la Fuerza Espacial en Colorado", 520, 120, t, 0.6, size=36)
    sticker(ctx, "control en tierra", 1300, 980, t, T * 0.4, style="orange", size=70, rot=-0.02)

def s21(ctx, t, T):
    bg_warm(ctx, LILAC)
    satellite(ctx, 360, 220, 0.7, rot=0.2)
    phone_map(ctx, 960, 620, 1.0, t, dot=t > T * 0.6)
    # camino lento (satélite) vs rápido (antena celular)
    draw_poly(ctx, [(420, 290), (880, 470)], 1, col=GRAY, lw=5, dash=[8, 14])
    if t < T * 0.55:
        boxed(ctx, 420, 600, 380, 150, PAPER, t, 0.5, ["minutos…"], sizes=(70, 30))
    # torre celular
    tx, ty = 1520, 900
    ctx.move_to(tx - 90, ty); ctx.line_to(tx, ty - 520); ctx.line_to(tx + 90, ty); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    for k in range(5): ctx.move_to(tx - 90 + k * 18, ty - k * 104); ctx.line_to(tx + 90 - k * 18, ty - k * 104 - 104)
    ctx.set_line_width(4); ctx.stroke()
    rings(ctx, tx, ty - 540, t, col=ORANGE, n=3, rmax=160)
    if t > T * 0.35: beam(ctx, tx - 40, ty - 520, 1060, 560, t, col=ORANGE, n=5, speed=0.9)
    tag(ctx, "red móvil", tx, ty + 60, t, T * 0.35, size=40)
    sticker(ctx, "GPS asistido", 960, 120, t, 0.4, style="orange", size=76, rot=-0.02)
    if t > T * 0.6: boxed(ctx, 420, 600, 380, 150, MINT, t, T * 0.6, ["segundos"], sizes=(70, 30))

def s22(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 960, 620, 280, t)
    systems = [("GPS", "EE. UU.", BLUE), ("GLONASS", "Rusia", ALERT), ("Galileo", "Unión Europea", (0.95, 0.80, 0.20)), ("BeiDou", "China", (0.95, 0.45, 0.25))]
    for i, (n, c, col) in enumerate(systems):
        a = -math.pi * 0.75 + i * math.pi / 2 + t * 0.05
        x, y = 960 + 620 * math.cos(a), 600 + 380 * math.sin(a)
        t0 = 0.4 + i * 0.6
        if t < t0: continue
        s = pop(t, t0)
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        outline_box(ctx, -200, -80, 400, 160, col, r=20)
        draw_text(ctx, n, 0, -18, 60, OUT, LILITA); draw_text(ctx, c, 0, 42, 32, OUT, RUBIK)
        ctx.restore()
        beam(ctx, x, y, 960, 620, t, col=col, n=3, r=6, lw=2)
    phone_map(ctx, 960, 620, 0.35, t)
    sticker(ctx, "varios a la vez", 1600, 1000, t, T * 0.7, style="orange", size=60, rot=0.03)

def s23(ctx, t, T):
    bg_warm(ctx, SAND)
    timeline(ctx, ["1978", "1983", "1995", "2000"], 0, t)
    satellite(ctx, 960, 400 + 10 * math.sin(t), 1.1, rot=0.1)
    tag(ctx, "Navstar · bloque I", 960, 620, t, 0.8, size=40)
    stamp(ctx, "PROYECTO MILITAR", 1500, 180, t, T * 0.25, size=54, rot=0.08, color=ALERT)
    tag(ctx, "Departamento de Defensa de EE. UU.", 520, 160, t, 0.5, size=34)
    sticker(ctx, "primer lanzamiento", 520, 400, t, T * 0.55, style="orange", size=54, rot=-0.03)

def s24(ctx, t, T):
    bg_warm(ctx, (0.80, 0.84, 0.92))
    timeline(ctx, ["1978", "1983", "1995", "2000"], 1, t)
    # mapa simplificado: ruta prevista vs ruta desviada (sobrio)
    ctx.save(); ctx.translate(0, -40)
    outline_box(ctx, 200, 130, 1000, 560, MAPSEA, r=20)
    ctx.new_path(); smooth_path(ctx, [(820, 140), (1190, 140), (1190, 640), (1000, 560), (900, 380)]); rgb(ctx, LAND); ctx.fill()
    draw_text(ctx, "URSS", 1060, 260, 40, OUT, ARCHIVO)
    draw_poly(ctx, [(260, 640), (560, 480), (760, 330), (900, 240)], 1, col=OUT, lw=4, dash=[10, 10])
    p = ease(prog(t, 0.6, 2.4))
    draw_poly(ctx, [(260, 640), (560, 460), (800, 330), (930, 300), (1020, 360)], p, col=ALERT, lw=7)
    x, y = polyline_at([(260, 640), (560, 460), (800, 330), (930, 300), (1020, 360)], p)
    if t < T * 0.5: plane(ctx, x, y, 0.22, rot=-0.5)
    ctx.restore()
    tag(ctx, "1 de septiembre de 1983", 700, 720, t, 0.5, size=38)
    boxed(ctx, 1560, 300, 480, 220, PAPER, t, T * 0.4, ["269", "personas murieron"], sizes=(120, 34))
    tag(ctx, "vuelo 007 de Korean Air Lines", 1560, 470, t, T * 0.4, size=30)
    sticker(ctx, "GPS para uso civil", 1560, 600, t, T * 0.75, style="orange", size=54, rot=0.03)
    if t > T * 0.75: tag(ctx, "anuncio de Ronald Reagan", 1560, 700, t, T * 0.78, size=32)

def s25(ctx, t, T):
    bg_warm(ctx, SKYB)
    timeline(ctx, ["1978", "1983", "1995", "2000"], 2, t)
    stamp(ctx, "OPERATIVO", 520, 200, t, 0.6, size=70, rot=-0.08, color=GREEN_D)
    ctx.save(); map_screen(ctx, 1050, 120, 700, 520, t, dot=True, jitter=0.6, acc_r=200 * ease(prog(t, T * 0.4, T * 0.6))); ctx.restore()
    ctx.rectangle(1050, 120, 700, 520); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    boxed(ctx, 560, 480, 560, 200, PEACH, t, T * 0.45, ["≈ 100 m", "precisión para civiles"], sizes=(110, 32))
    sticker(ctx, "disponibilidad selectiva", 1400, 700, t, T * 0.5, style="orange", size=54, rot=0.02)

def s26(ctx, t, T):
    bg_warm(ctx, MINT)
    timeline(ctx, ["1978", "1983", "1995", "2000"], 3, t)
    p = ease(prog(t, T * 0.25, T * 0.4))
    acc = lerp(200, 30, p)
    ctx.save(); map_screen(ctx, 1050, 120, 700, 520, t, dot=True, jitter=0.6 * (1 - p), acc_r=acc); ctx.restore()
    ctx.rectangle(1050, 120, 700, 520); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    # interruptor
    ctx.save(); ctx.translate(520, 360)
    outline_box(ctx, -170, -80, 340, 160, WHITE, r=80)
    kx = lerp(80, -80, p)
    ctx.arc(kx, 0, 62, 0, 6.283); rgb(ctx, ALERT if p < 0.5 else GREEN); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    tag(ctx, "mayo de 2000 · orden de Bill Clinton", 520, 160, t, 0.5, size=34)
    tag(ctx, "error apagado", 520, 520, t, T * 0.35, size=40)
    sticker(ctx, "navegadores y mapas", 1400, 720, t, T * 0.65, style="orange", size=56, rot=0.03)

def s27(ctx, t, T):
    bg_warm(ctx, PEACH)
    sky_y = 0
    phone_map(ctx, 700, 560, 1.15, t)
    # icono de "sin datos"
    ctx.save(); ctx.translate(700, 130)
    for k in range(4):
        rrect(ctx, -60 + k * 34, 30 - k * 22, 24, 30 + k * 22, 4); rgb(ctx, GRAY, 0.6); ctx.fill()
    ctx.move_to(-80, -60); ctx.line_to(80, 80); ctx.set_line_width(12); rgb(ctx, ALERT); ctx.stroke()
    ctx.restore()
    stamp(ctx, "MITO", 1400, 200, t, 0.5, size=110, rot=-0.12, color=ALERT)
    boxed(ctx, 1400, 520, 680, 170, MINT, t, T * 0.3, ["ubicación: SIN datos"], sizes=(60, 30), font=LILITA)
    boxed(ctx, 1400, 740, 680, 170, YEL, t, T * 0.55, ["mapa: descárgalo antes"], sizes=(58, 30), font=LILITA)
    GUIA.draw(ctx, 1150, 900, 0.45, t, mood="happy", look=(1, -0.2), arm_r=-130)

def s28(ctx, t, T):
    bg_dark(ctx, t)
    satellite(ctx, 960, 140, 0.6, rot=0.2)
    atomic_clock(ctx, 960, 150, 0.0001 + 0.0 * t, t)
    items = [("telefonía", SKYB), ("bancos", YEL), ("redes eléctricas", MINT)]
    for i, (s, c) in enumerate(items):
        x = 420 + i * 540
        card_box(ctx, x, 760, 440, 170, s, c, t, 0.6 + i * 0.5, size=56)
        if t > 0.6 + i * 0.5: beam(ctx, 960, 200, x, 670, t, col=YEL, n=3, r=7, lw=3)
    boxed(ctx, 960, 440, 620, 150, PAPER, t, 0.4, ["la hora del GPS"], sizes=(70, 30), font=LILITA)
    sticker(ctx, "no solo mapas", 1620, 980, t, T * 0.6, style="orange", size=58, rot=0.03)

def rel_clocks(ctx, t, T, sat_delta, show_net=False):
    """reloj en la Tierra vs reloj en el satélite"""
    space_bg(ctx, t, n=50)
    globe(ctx, 480, 1250, 520, t)
    ctx.save(); ctx.translate(480, 620); outline_box(ctx, -170, -90, 340, 180, WHITE, r=20)
    draw_text(ctx, "Tierra", 0, -40, 40, OUT, LILITA); draw_text(ctx, "0 µs", 0, 30, 64, OUT, ARCHIVO); ctx.restore()
    satellite(ctx, 1440, 240, 0.7, rot=0.2)
    ctx.save(); ctx.translate(1440, 500); outline_box(ctx, -210, -90, 420, 180, YEL, r=20)
    draw_text(ctx, "satélite", 0, -40, 40, OUT, LILITA); draw_text(ctx, sat_delta, 0, 30, 64, OUT, ARCHIVO); ctx.restore()

def s29(ctx, t, T):
    v = 7 * ease(prog(t, T * 0.5, T * 0.9))
    rel_clocks(ctx, t, T, f"−{v:0.0f} µs" if v >= 0.5 else "0 µs")
    for k in range(5):
        x = 1100 + ((t * 600 + k * 160) % 700)
        ctx.move_to(x, 240 + k * 6); ctx.line_to(x - 140, 240 + k * 6); ctx.set_line_width(4); rgb(ctx, WHITE, 0.5); ctx.stroke()
    boxed(ctx, 960, 860, 700, 170, PEACH, t, T * 0.25, ["≈ 4 km/s", "más velocidad: reloj más lento"], sizes=(80, 30))
    sticker(ctx, "relatividad especial", 960, 110, t, 0.4, style="orange", size=66, rot=-0.02)

def s30(ctx, t, T):
    v = 45 * ease(prog(t, 0.4, T * 0.45))
    net = 38 * ease(prog(t, T * 0.6, T * 0.9))
    rel_clocks(ctx, t, T, f"+{v:0.0f} µs" if t < T * 0.55 else f"+{net:0.0f} µs")
    # gravedad más débil arriba (flechas que se achican)
    for k in range(4):
        y = 980 - k * 200; L = 70 - k * 15
        ctx.move_to(1000, y - L); ctx.line_to(1000, y); ctx.set_line_width(8 - k); rgb(ctx, MINT, 0.9); ctx.stroke()
    tag(ctx, "menos gravedad", 1000, 280, t, 0.8, size=34)
    if t > T * 0.55:
        boxed(ctx, 1440, 830, 640, 220, ALERT, t, T * 0.55, ["−7 + 45 = +38", "microsegundos al día"], sizes=(80, 32))
    sticker(ctx, "relatividad general", 960, 110, t, 0.3, style="orange", size=66, rot=-0.02)

def s31(ctx, t, T):
    bg_warm(ctx, YEL)
    boxed(ctx, 480, 250, 560, 200, WHITE, t, 0.3, ["1 µs ≈ 300 m"], sizes=(62, 30))
    boxed(ctx, 480, 520, 560, 200, PEACH, t, T * 0.25, ["38 µs ≈ 11 km"], sizes=(62, 30))
    # mapa con punto que se aleja día a día
    day = 1 + int(2 * ease(prog(t, T * 0.5, T * 0.95)))
    ctx.save(); map_screen(ctx, 1000, 140, 780, 640, t, dot=False); ctx.restore()
    ctx.rectangle(1000, 140, 780, 640); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    real = (1390, 460)
    ctx.arc(*real, 20, 0, 6.283); rgb(ctx, GREEN); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, WHITE); ctx.stroke()
    tag(ctx, "donde estás", real[0], real[1] + 60, t, 0.8, size=30)
    d = ease(prog(t, T * 0.35, T * 0.95)) * 330
    fx, fy = real[0] - d * 0.9, real[1] - d * 0.6
    draw_poly(ctx, [real, (fx, fy)], 1 if d > 2 else 0, col=ALERT, lw=6, dash=[10, 8])
    ctx.arc(fx, fy, 22, 0, 6.283); rgb(ctx, BLUE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, WHITE); ctx.stroke()
    boxed(ctx, 1390, 920, 520, 170, ALERT, t, T * 0.45, [f"día {day}: ~{10 * day} km"], sizes=(64, 30))
    sticker(ctx, "y no deja de crecer", 480, 820, t, T * 0.7, style="orange", size=56, rot=-0.03)

def s32(ctx, t, T):
    bg_warm(ctx, SKYB, floor=860)
    # satélite en la fábrica, con reloj ajustado
    satellite(ctx, 600, 520, 1.2, rot=0.0)
    atomic_clock(ctx, 600, 520, 0.0001 + 0.4 * pop(t, 0.4), t)
    GUIA.draw(ctx, 1000, 820, 0.6, t, mood="think", look=(-1, -0.4), arm_l=-120)
    boxed(ctx, 1420, 330, 780, 230, YEL, t, T * 0.25, ["10,22999999543 MHz", "en vez de 10,23 MHz"], sizes=(50, 32))
    tag(ctx, "ajuste antes del lanzamiento", 1420, 540, t, T * 0.3, size=36)
    if t > T * 0.6:
        phone_map(ctx, 1500, 800, 0.0001 + 0.5 * pop(t, T * 0.6), t)
    sticker(ctx, "Einstein en tu bolsillo", 960, 120, t, T * 0.7, style="orange", size=70, rot=-0.02)

def s33(ctx, t, T):
    space_bg(ctx, t)
    globe(ctx, 960, 1420, 700, t)
    sats = [(400, 220), (960, 140), (1520, 220), (1300, 420)]
    for i, (sx, sy) in enumerate(sats):
        x, y = sx + 25 * math.sin(t * 0.6 + i), sy + 12 * math.cos(t * 0.8 + i)
        satellite(ctx, x, y, 0.55, rot=0.2 * math.sin(t * 0.4 + i))
        beam(ctx, x, y + 40, 960, 600, t, n=3, r=7, lw=3)
    phone_map(ctx, 960, 700, 0.95, t)
    tag(ctx, "20.200 km", 400, 380, t, 0.6, size=40)
    sticker(ctx, "sin decirle nada a nadie", 1400, 860, t, T * 0.6, style="orange", size=56, rot=0.03)

def s34(ctx, t, T):
    bg_warm(ctx, LILAC)
    GUIA.draw(ctx, 560, 800, 0.8, t, mood="happy", look=(1, -0.2), arm_r=-140)
    for i, (a, c) in enumerate((("¿te llevó por el camino equivocado?", PEACH), ("¿o te salvó de perderte?", MINT))):
        card_box(ctx, 1260, 380 + i * 230, 960, 170, a, c, t, 0.4 + i * 0.6, size=46)
    phone_map(ctx, 1260, 880, 0.0001 + 0.4 * pop(t, 1.2), t, jitter=0.4)
    sticker(ctx, "cuéntame en comentarios", 1260, 120, t, T * 0.45, style="orange", size=60, rot=-0.02)

def s35(ctx, t, T):
    space_bg(ctx, t)
    orbit_system(ctx, 600, 560, 180, t)
    for i, (s, c) in enumerate((("👍 like", YEL), ("suscríbete", ALERT), ("compártelo", MINT))):
        card_box(ctx, 1450, 300 + i * 200, 520, 150, s.replace("👍 ", ""), c, t, 0.4 + i * 0.4, size=62)
    sticker(ctx, "nos vemos en el próximo video", 960, 1000, t, T * 0.6, style="orange", size=56, rot=-0.02)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 36)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
