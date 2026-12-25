# Cómo funciona un inodoro (cómo funciona, acabado cinemático: kit/cine.py)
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

WATER = (0.25, 0.62, 1.00); WATER_D = (0.10, 0.32, 0.70); GAS = (0.55, 0.85, 0.30); LASER = (0.35, 1.0, 0.45)
PORC = (0.86, 0.93, 1.0)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def dark(ctx, t, col=CYAN, at=(960, 500), a=0.12):
    vgrad(ctx, BP_T, BP_B); blueprint(ctx, t); glow(ctx, at[0], at[1], 950, col, a)

def title(ctx, s, t, t0=0.1, y=110, size=64, col=WHITE):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(0, (1 - p) * -30); label(ctx, s, 960, y, size, col, font=LILITA); ctx.restore()

def path_pts(ctx, pts):
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)

def partial(pts, p):
    """primer tramo de una polilínea (p de 0 a 1)"""
    segs = list(zip(pts, pts[1:])); lens = [math.dist(a, b) for a, b in segs]; L = sum(lens) * clamp(p)
    out = [pts[0]]
    for (a, b), l in zip(segs, lens):
        if L >= l: out.append(b); L -= l
        else:
            f = L / l if l else 0; out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); break
    return out

# ------------------------------------------------------------------ el inodoro en corte (coordenadas locales, suelo en y=0)
TRAP = [(95, -190), (40, -205), (0, -240), (-35, -282), (-70, -290), (-100, -262), (-112, -200), (-115, -110), (-115, 40)]
BOWL = [(-45, -390), (-20, -320), (20, -250), (70, -205), (95, -190), (150, -196), (220, -230), (275, -300), (300, -390)]
WEIR = -282  # nivel del agua quieta (punto más alto del sifón)

def toilet(ctx, x, y, s, t, tank=1.0, bowl=None, trap=0.0, flap=0.0, jets=0.0, refill=0.0, hi=None, air=0.0,
           floatv=None, gas=0.0, seal=1.0, lid=None, plume=0.0):
    """corte lateral: tanque atrás (izq), taza al frente (der), sifón en S escondido.
    tank 0-1 nivel del tanque; bowl nivel de la taza en y local (None = WEIR); trap 0-1 llenado de la bajada;
    flap 0-1 tapón abierto; jets 0-1 chorros; hi = pieza resaltada ('tank','bowl','trap','flap','float','over','refill','seal')"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    C = lambda k: GOLD if hi == k else CYAN
    # --- silueta exterior de porcelana (para que se lea como inodoro)
    body = [(-60, -432), (330, -432), (332, -398), (300, -300), (240, -200), (175, -130), (165, -40), (195, 40),
            (-185, 40), (-165, -60), (-150, -200), (-110, -330), (-60, -432)]
    path_pts(ctx, body); ctx.close_path(); ctx.set_source_rgba(*PORC, 0.10); ctx.fill_preserve()
    ctx.set_line_width(3); ctx.set_source_rgba(*PORC, 0.45); ctx.stroke()
    rrect(ctx, -345, -790, 305, 375, 18); ctx.set_source_rgba(*PORC, 0.07); ctx.fill_preserve(); ctx.set_source_rgba(*PORC, 0.35); ctx.set_line_width(3); ctx.stroke()
    # --- tanque
    tx0, tx1, ty0, ty1 = -330, -55, -770, -430
    if tank > 0:
        lv = ty1 - (ty1 - ty0 - 40) * clamp(tank)
        ctx.rectangle(tx0 + 6, lv, tx1 - tx0 - 12, ty1 - lv - 4); g = cairo.LinearGradient(0, lv, 0, ty1)
        g.add_color_stop_rgba(0, WATER[0], WATER[1], WATER[2], 0.55); g.add_color_stop_rgba(1, WATER_D[0], WATER_D[1], WATER_D[2], 0.75)
        ctx.set_source(g); ctx.fill()
        ctx.move_to(tx0 + 6, lv)
        for i in range(0, 30): ctx.line_to(tx0 + 6 + i * (tx1 - tx0 - 12) / 29, lv + 3 * math.sin(t * 4 + i * 0.7))
        ctx.set_line_width(3); ctx.set_source_rgba(0.7, 0.9, 1, 0.8); ctx.stroke()
    if hi == "tank": glow(ctx, (tx0 + tx1) / 2, (ty0 + ty1) / 2, 260, GOLD, 0.25)
    neon_rect(ctx, tx0, ty0, tx1 - tx0, ty1 - ty0, C("tank"), lw=5)
    ctx.rectangle(tx0 - 14, ty0 - 22, tx1 - tx0 + 28, 22); ctx.set_source_rgba(*CYAN, 0.25); ctx.fill()
    # palanca y cadena
    ang = -0.35 * flap
    ctx.save(); ctx.translate(tx0 + 10, ty0 + 60); ctx.rotate(ang)
    neon_line(ctx, [(-40, 0), (0, 0), (150, 0)], C("flap"), lw=4); ctx.restore()
    hx, hy = tx0 + 10 + 150 * math.cos(ang), ty0 + 60 + 150 * math.sin(ang)
    fx, fy = -190, ty1 - 6
    neon_line(ctx, [(hx, hy), (fx, fy - 30 - 40 * flap)], C("flap"), lw=2, glow_w=6)
    # tapón (sapito)
    if hi == "flap": glow(ctx, fx, fy, 90, GOLD, 0.4)
    ctx.save(); ctx.translate(fx - 40, fy); ctx.rotate(-1.0 * flap)
    ctx.rectangle(0, -10, 80, 12); ctx.set_source_rgb(*(GOLD if hi == "flap" else (0.95, 0.35, 0.30))); ctx.fill(); ctx.restore()
    # rebosadero
    ox = -125
    neon_line(ctx, [(ox, ty1 - 2), (ox, ty0 + 90)], C("over"), lw=5)
    neon_line(ctx, [(ox - 14, ty1 - 2), (ox - 14, ty0 + 90)], C("over"), lw=5)
    if hi == "over": glow(ctx, ox - 7, (ty0 + ty1) / 2, 120, GOLD, 0.35)
    # válvula de llenado y flotador
    vx = -285
    neon_line(ctx, [(vx, ty1 + 60), (vx, ty0 + 70)], C("float"), lw=6)
    fl = floatv if floatv is not None else tank
    fyy = ty1 - 40 - (ty1 - ty0 - 120) * clamp(fl)
    if hi == "float": glow(ctx, vx, fyy, 90, GOLD, 0.4)
    rrect(ctx, vx - 26, fyy - 26, 52, 52, 10); ctx.set_source_rgba(*(GOLD if hi == "float" else (0.95, 0.95, 1.0)), 0.9); ctx.fill()
    # tubito de rellenado hacia el rebosadero
    neon_line(ctx, [(vx, ty0 + 70), (vx + 40, ty0 + 60), (ox - 7, ty0 + 60), (ox - 7, ty0 + 95)], C("refill"), lw=3, glow_w=6)
    if refill > 0:
        flow(ctx, [(vx, ty0 + 70), (vx + 40, ty0 + 60), (ox - 7, ty0 + 60), (ox - 7, ty1)], t, color=WATER, n=6, speed=0.6, r=6, tube=False, alpha=refill)
    # --- conducto tanque -> borde
    neon_line(ctx, [(fx, ty1), (fx, -410), (-45, -410), (300, -410)], C("rim"), lw=4)
    if flap > 0.3:
        flow(ctx, [(fx, ty1), (fx, -410), (120, -410), (300, -405)], t, color=WATER, n=10, speed=0.9, r=8, tube=False, alpha=clamp(flap))
    # --- taza
    lvl = WEIR if bowl is None else bowl
    ctx.save(); path_pts(ctx, BOWL); ctx.close_path(); ctx.clip()
    if lvl < -185:
        ctx.rectangle(-60, lvl, 380, 300); ctx.set_source_rgba(WATER[0], WATER[1], WATER[2], 0.6 * seal + 0.0); ctx.fill()
        ctx.move_to(-60, lvl)
        for i in range(30): ctx.line_to(-60 + i * 13, lvl + 3 * math.sin(t * 5 + i))
        ctx.set_line_width(3); ctx.set_source_rgba(0.7, 0.9, 1, 0.8 * seal); ctx.stroke()
    ctx.restore()
    if hi == "bowl": glow(ctx, 130, -290, 220, GOLD, 0.25)
    neon_line(ctx, BOWL, C("bowl"), lw=6)
    neon_line(ctx, [(-45, -390), (-60, -420), (320, -420), (300, -390)], C("bowl"), lw=4)
    if jets > 0:
        for k in range(6):
            jx = -20 + k * 55; ph = (t * 3 + k * 0.3) % 1
            ctx.move_to(jx, -405); ctx.line_to(jx + 20 + 25 * ph, -360 + 40 * ph); ctx.set_line_width(4)
            ctx.set_source_rgba(0.7, 0.9, 1, jets * (1 - ph)); ctx.stroke()
    # tapa
    if lid is not None:
        a = -1.35 * (1 - lid)
        ctx.save(); ctx.translate(-60, -435); ctx.rotate(a)
        neon_line(ctx, [(0, 0), (385, 0)], (0.9, 0.95, 1), lw=7); ctx.restore()
    # --- sifón (S escondida)
    if hi in ("trap", "seal"): glow(ctx, -40, -200, 220, GOLD, 0.3)
    in_w = 20
    ctx.save(); path_pts(ctx, TRAP); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(in_w * 2 + 14); ctx.set_source_rgba(*(GOLD if hi in ("trap", "seal") else CYAN), 0.35); ctx.stroke_preserve()
    ctx.set_line_width(in_w * 2); ctx.set_source_rgb(0.04, 0.10, 0.18); ctx.stroke(); ctx.restore()
    # agua del sello (hasta la presa)
    if seal > 0:
        ctx.save(); path_pts(ctx, TRAP[:5]); ctx.set_line_width(in_w * 2 - 6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*(GOLD if hi == "seal" else WATER), 0.75 * seal); ctx.stroke(); ctx.restore()
    if trap > 0:
        ctx.save(); path_pts(ctx, partial(TRAP[3:], trap)); ctx.set_line_width(in_w * 2 - 6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*WATER, 0.85); ctx.stroke(); ctx.restore()
        if trap >= 1:
            flow(ctx, TRAP, t, color=(0.8, 0.95, 1), n=14, speed=1.1, r=6, tube=False, alpha=0.9)
    if air > 0:
        for k in range(5):
            ph = (t * 1.6 + k * 0.2) % 1
            bx, by = partial(TRAP, ph)[-1]
            ctx.arc(bx + 6 * math.sin(k + t * 6), by, 9 * air, 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.8 * air); ctx.fill()
    # gases del drenaje
    if gas > 0:
        rnd = random.Random(4)
        for k in range(10):
            ph = (t * 0.25 + k / 10) % 1
            gx = -115 + 30 * math.sin(k * 2 + t); gy = 40 - ph * 240
            if seal > 0.5: gy = max(gy, -190 + 20 * math.sin(k))
            ctx.arc(gx + rnd.uniform(-20, 20), gy, 16 + 8 * ph, 0, 6.283); ctx.set_source_rgba(*GAS, 0.35 * gas * (1 - ph * 0.5)); ctx.fill()
    # suelo y drenaje
    neon_line(ctx, [(-420, 40), (420, 40)], (0.5, 0.6, 0.7), lw=3, glow_w=6)
    if plume > 0:
        rnd = random.Random(9)
        for k in range(160):
            ph = (plume * 1.3 + rnd.random()) % 1 if plume < 1 else rnd.random()
            px = 130 + rnd.gauss(0, 60 + 200 * ph); py = -400 - ph * 560 * min(1, plume * 1.4)
            ctx.arc(px, py, rnd.uniform(1.5, 4), 0, 6.283); ctx.set_source_rgba(*LASER, 0.7 * (1 - ph * 0.6)); ctx.fill()
    ctx.restore()

def flush_state(u):
    """estado del inodoro a lo largo de una descarga (u 0-1)"""
    flap = 1.0 if 0.05 < u < 0.45 else 0.0
    tank = 1 - ease(prog(u, 0.05, 0.35)) + ease(prog(u, 0.55, 1.0)) * 1.0
    bowl = WEIR - 60 * math.sin(math.pi * clamp(prog(u, 0.08, 0.32))) if u < 0.32 else lerp(WEIR, -200, ease(prog(u, 0.32, 0.5)))
    if u > 0.55: bowl = lerp(-200, WEIR, ease(prog(u, 0.6, 0.95)))
    trap = ease(prog(u, 0.18, 0.3)) if u < 0.5 else 0.0
    air = prog(u, 0.42, 0.48) * (1 - prog(u, 0.5, 0.56))
    seal = 1.0 if (u < 0.3 or u > 0.6) else 0.4
    return dict(tank=clamp(tank), bowl=bowl, trap=trap, flap=flap, jets=1.0 if 0.08 < u < 0.4 else 0.0, air=air,
                refill=1.0 if 0.55 < u < 0.95 else 0.0, seal=seal)

# ------------------------------------------------------------------ objetos sueltos
def glass(ctx, x, y, s, lvl=1.0, over=0.0, t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -180); ctx.line_to(-45, 0); ctx.line_to(45, 0); ctx.line_to(60, -180)
    ctx.save(); ctx.close_path(); ctx.clip(); ctx.rectangle(-70, -180 * lvl, 140, 200); ctx.set_source_rgba(*WATER, 0.6); ctx.fill(); ctx.restore()
    neon_line(ctx, [(-60, -180), (-45, 0), (45, 0), (60, -180)], CYAN, lw=4)
    if over > 0:
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            ctx.arc(66 + 8 * ph, -180 + ph * 180, 5, 0, 6.283); ctx.set_source_rgba(*WATER, over); ctx.fill()
    ctx.restore()

def drop(ctx, x, y, r, col=WATER, a=1.0):
    ctx.move_to(x, y - r * 1.8); ctx.curve_to(x + r * 1.1, y - r * 0.4, x + r, y + r, x, y + r)
    ctx.curve_to(x - r, y + r, x - r * 1.1, y - r * 0.4, x, y - r * 1.8); ctx.set_source_rgba(*col, a); ctx.fill()

def timer(ctx, x, y, r, frac, txt, col=GOLD):
    ctx.arc(x, y, r, 0, 6.283); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.set_line_width(10); ctx.set_source_rgba(*col, 0.25); ctx.arc(x, y, r - 8, 0, 6.283); ctx.stroke()
    ctx.set_source_rgb(*col); ctx.arc(x, y, r - 8, -math.pi / 2, -math.pi / 2 + 6.283 * clamp(frac)); ctx.stroke()
    label(ctx, txt, x, y + 4, int(r * 0.55), WHITE, font=LILITA)

def card_box(ctx, x, y, w, h, col=CYAN, a=0.12):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 22); ctx.set_source_rgba(*col, a); ctx.fill()
    neon_rect(ctx, x - w / 2, y - h / 2, w, h, col, lw=3)

def bars(ctx, items, x0, base, t, t0, maxv, w=180, gap=90, hmax=430):
    for i, (v, lab, col, txt) in enumerate(items):
        p = ease(prog(t, t0 + i * 0.5, t0 + i * 0.5 + 0.8))
        if p <= 0: continue
        h = hmax * v / maxv * p; x = x0 + i * (w + gap)
        glow(ctx, x + w / 2, base - h / 2, w, col, 0.15)
        ctx.rectangle(x, base - h, w, h); ctx.set_source_rgba(*col, 0.85); ctx.fill()
        label(ctx, txt, x + w / 2, base - h - 40, 54, col, font=LILITA)
        label(ctx, lab, x + w / 2, base + 50, 34)

def globe(ctx, x, y, r, t, col=CYAN):
    glow(ctx, x, y, r * 1.6, col, 0.15)
    ctx.arc(x, y, r, 0, 6.283); ctx.set_source_rgba(0.05, 0.18, 0.32, 0.9); ctx.fill()
    for k in range(-2, 3):
        ctx.save(); ctx.translate(x, y); ctx.scale(abs(math.cos(t * 0.5 + k * 0.6)) + 0.05, 1)
        ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.set_line_width(1.5); ctx.set_source_rgba(*col, 0.4); ctx.stroke()
    for k in (-0.5, 0, 0.5):
        ctx.move_to(x - r * math.cos(math.asin(k)), y + r * k); ctx.line_to(x + r * math.cos(math.asin(k)), y + r * k)
        ctx.set_source_rgba(*col, 0.4); ctx.stroke()
    neon_line(ctx, [(x + r * math.cos(a), y + r * math.sin(a)) for a in [i * 6.283 / 60 for i in range(61)]], col, lw=3)

def swirl(ctx, x, y, r, t, d=1, col=WATER):
    for k in range(4):
        a0 = d * t * 2.5 + k * math.pi / 2
        pts = [(x + (r - i * 3) * math.cos(a0 + d * i * 0.08), y + (r - i * 3) * 0.45 * math.sin(a0 + d * i * 0.08)) for i in range(25)]
        neon_line(ctx, pts, col, lw=4, glow_w=8)

def cross(ctx, x, y, r, col=WARN, p=1.0):
    neon_line(ctx, [(x - r, y - r), (x + r, y + r)], col, lw=12, p=p); neon_line(ctx, [(x + r, y - r), (x - r, y + r)], col, lw=12, p=p)

def wipe_icon(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(t * 2)); ctx.scale(s, s)
    rrect(ctx, -60, -45, 120, 90, 10); ctx.set_source_rgba(0.92, 0.95, 1, 0.9); ctx.fill()
    for i in range(5):
        ctx.move_to(-50, -30 + i * 15); ctx.line_to(50, -30 + i * 15); ctx.set_source_rgba(0.6, 0.7, 0.8, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()

def book(ctx, x, y, s, col=AMBER, txt=""):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -150, 220, 300, 10); ctx.set_source_rgb(*[c * 0.6 for c in col]); ctx.fill()
    rrect(ctx, -100, -140, 200, 280, 8); ctx.set_source_rgb(*col); ctx.fill()
    ctx.rectangle(-100, -140, 18, 280); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    draw_text(ctx, txt, 8, -10, 40, (0.2, 0.12, 0.05), LILITA)
    ctx.restore()

def sink(ctx, x, y, s, t, seal=1.0, gas=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    neon_line(ctx, [(-160, -220), (-130, -140), (130, -140), (160, -220)], CYAN, lw=5)
    P = [(0, -140), (0, -60), (10, -20), (40, -5), (70, -20), (80, -60), (85, -80), (200, -80)]
    ctx.save(); path_pts(ctx, P); ctx.set_line_width(34); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*CYAN, 0.35); ctx.stroke_preserve()
    ctx.set_line_width(24); ctx.set_source_rgb(0.04, 0.10, 0.18); ctx.stroke(); ctx.restore()
    if seal > 0:
        ctx.save(); path_pts(ctx, P[1:6]); ctx.set_line_width(20); ctx.set_source_rgba(*WATER, 0.8 * seal); ctx.stroke(); ctx.restore()
    if gas > 0:
        for k in range(6):
            ph = (t * 0.3 + k / 6) % 1
            gy = -80 - ph * (40 if seal > 0.5 else 260); gx = 200 - ph * (120 if seal > 0.5 else 200)
            ctx.arc(gx, gy, 14 + 8 * ph, 0, 6.283); ctx.set_source_rgba(*GAS, 0.4 * gas); ctx.fill()
    ctx.restore()

def buttons2(ctx, x, y, s, t, press=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, -110, 460, 220, 40); ctx.set_source_rgba(0.85, 0.9, 1, 0.15); ctx.fill()
    neon_rect(ctx, -230, -110, 460, 220, CYAN, lw=4)
    for i, (bx, bw) in enumerate(((-205, 140), (-50, 255))):
        d = 8 if press == i else 0
        rrect(ctx, bx, -85 + d, bw, 170 - d, 26); ctx.set_source_rgba(*(GOLD if press == i else (0.9, 0.95, 1.0)), 0.9); ctx.fill()
    ctx.restore()

def lid_icon(ctx, x, y, s, t, closed=0.0):
    toilet(ctx, x, y, s, t, lid=closed)

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    dark(ctx, t)
    u = prog(t, 0.6, T - 0.6)
    toilet(ctx, 1080, 930, 1.05, t, **flush_state(u * 0.75))
    timer(ctx, 330, 300, 100, prog(t, 1.0, 4.0), f"{min(3, int(prog(t, 1.0, 4.0) * 3 + 0.01))} s")
    if t > T * 0.6:
        neon_arrow(ctx, 760, 650, 860, 820, GOLD, p=ease(prog(t, T * 0.6, T * 0.6 + 0.6)))
        sticker(ctx, "NO EMPUJA: JALA", 520, 560, t, T * 0.62, style="orange", size=72)
    sticker(ctx, "3 SEGUNDOS", 330, 470, t, 1.2, size=56)

def s02(ctx, t, T):
    dark(ctx, t, GOLD)
    z = 1.0 + 0.5 * ease(prog(t, 0.3, 2.5))
    toilet(ctx, 1000 + 250 * (z - 1), 930 + 260 * (z - 1), 1.0 * z, t, hi="trap", trap=0.6 + 0.4 * math.sin(t * 1.5) ** 2)
    big_number(ctx, "0", 360, 420, t, T * 0.55, size=220, col=GOLD, sub="piezas que se mueven", sub_size=40)
    sticker(ctx, "EL SIFÓN", 360, 200, t, 1.0, style="orange", size=70)

def s03(ctx, t, T):
    dark(ctx, t, AMBER)
    toilet(ctx, 620, 920, 0.9, t, lid=0.5 + 0.5 * math.sin(t * 1.4))
    for i, ch in enumerate("¿?"):
        label(ctx, ch, 1250 + i * 160, 380 + 20 * math.sin(t * 3 + i), 220, GOLD, font=LILITA)
    sticker(ctx, "¿LA TAPA?", 1320, 640, t, 0.8, size=70)
    sticker(ctx, "IN-ODORO = ?", 1320, 790, t, T * 0.5, style="orange", size=70)

def s04(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1320, 950, 0.95, t, hi=["tank", "flap", "trap", "seal"][int(t * 1.2) % 4])
    p = ease(prog(t, 0.2, 0.8))
    label(ctx, "CÓMO FUNCIONA", 520, 380, 80, WHITE, font=LILITA)
    label(ctx, "UN INODORO", 520, 500, 130, GOLD, font=LILITA)
    neon_line(ctx, [(180, 580), (860, 580)], CYAN, lw=4, p=p)
    label(ctx, "pieza por pieza · segundo a segundo", 520, 640, 36)

def s05(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1000, 950, 1.0, t, hi="tank" if t < T * 0.45 else "bowl")
    callout(ctx, 808, 350, 420, 280, "TANQUE", t, 0.8, size=46)
    callout(ctx, 1130, 690, 1560, 520, "TAZA", t, T * 0.45, size=46)
    sticker(ctx, "+100 AÑOS", 1550, 220, t, T * 0.75, size=60)

def s06(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1150, 1500, 1.55, t, hi=["flap", "float", "over", "refill"][int(t / max(1, T / 4)) % 4])
    callout(ctx, 1150 - 190 * 1.55, 1500 - 436 * 1.55, 560, 760, "TAPÓN", t, 1.0)
    callout(ctx, 1150 - 285 * 1.55, 1500 - 560 * 1.55, 380, 300, "FLOTADOR", t, 2.0)
    callout(ctx, 1150 - 132 * 1.55, 1500 - 600 * 1.55, 1550, 300, "REBOSADERO", t, 3.0)
    callout(ctx, 1150 - 240 * 1.55, 1500 - 700 * 1.55, 1550, 160, "CADENA", t, 4.0)
    sticker(ctx, "SIN ELECTRICIDAD", 1550, 760, t, T * 0.7, style="orange", size=56)

def s07(ctx, t, T):
    dark(ctx, t)
    u = prog(t, T * 0.25, T * 0.85)
    st = flush_state(0.05 + u * 0.3); st["hi"] = "flap"
    toilet(ctx, 1150, 1450, 1.45, t, **st)
    timer(ctx, 400, 330, 110, prog(t, T * 0.3, T * 0.3 + 2.0), "2 s")
    sticker(ctx, "SAPITO", 400, 560, t, 1.0, style="orange", size=72)
    sticker(ctx, "TODA DE GOLPE", 420, 720, t, T * 0.6, size=56)

def s08(ctx, t, T):
    dark(ctx, t)
    title(ctx, "VISTA DESDE ARRIBA", t)
    cx, cy = 960, 560
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.62)
    ctx.arc(0, 0, 380, 0, 6.283); ctx.set_source_rgba(*CYAN, 0.08); ctx.fill()
    neon_line(ctx, [(380 * math.cos(a), 380 * math.sin(a)) for a in [i * 6.283 / 80 for i in range(81)]], CYAN, lw=5)
    ctx.arc(0, 0, 250, 0, 6.283); ctx.set_source_rgba(*WATER, 0.35); ctx.fill()
    for k in range(16):
        a = k * 6.283 / 16
        ctx.arc(355 * math.cos(a), 355 * math.sin(a), 8, 0, 6.283); ctx.set_source_rgb(*GOLD); ctx.fill()
        ph = (t * 2 + k * 0.1) % 1
        ctx.move_to(355 * math.cos(a), 355 * math.sin(a)); ctx.line_to((355 - 90 * ph) * math.cos(a + 0.5 * ph), (355 - 90 * ph) * math.sin(a + 0.5 * ph))
        ctx.set_line_width(5); ctx.set_source_rgba(0.7, 0.9, 1, 1 - ph); ctx.stroke()
    ctx.restore()
    swirl(ctx, cx, cy, 220, t)
    if t > T * 0.6:
        ctx.arc(cx, cy, 40 + 10 * math.sin(t * 6), 0, 6.283); ctx.set_source_rgba(*GOLD, 0.7); ctx.fill()
        sticker(ctx, "CHORRO AL SIFÓN", 1500, 820, t, T * 0.62, style="orange", size=54)
    sticker(ctx, "AGUJERITOS DEL BORDE", 420, 820, t, 1.0, size=54)

def s09(ctx, t, T):
    dark(ctx, t, GOLD)
    toilet(ctx, 1150, 960, 1.1, t, hi="trap", seal=0.6)
    p = ease(prog(t, T * 0.35, T * 0.75))
    ctx.save(); ctx.translate(1150, 960); ctx.scale(1.1, 1.1); neon_line(ctx, partial(TRAP, p), GOLD, lw=6); ctx.restore()
    label(ctx, "S", 420, 520, 380, GOLD, font=LILITA)
    sticker(ctx, "SUBE Y BAJA", 430, 780, t, T * 0.5, style="orange", size=60)

def s10(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1250, 960, 1.1, t, hi="seal", bowl=WEIR - 6 * math.sin(t * 2))
    ctx.save(); ctx.translate(1250, 960); ctx.scale(1.1, 1.1)
    ctx.set_dash([14, 10]); ctx.move_to(-150, WEIR); ctx.line_to(340, WEIR); ctx.set_line_width(3); ctx.set_source_rgba(*GOLD, 0.9); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    glass(ctx, 360, 760, 1.6, lvl=1.0, over=prog(t, T * 0.5, T * 0.6), t=t)
    sticker(ctx, "SIEMPRE AL MISMO NIVEL", 500, 220, t, 1.0, size=56)

def s11(ctx, t, T):
    dark(ctx, t)
    u = prog(t, 0.5, T - 0.5)
    toilet(ctx, 1200, 960, 1.1, t, flap=1.0, tank=1 - u, jets=1.0, bowl=WEIR - 80 * ease(u), trap=ease(prog(u, 0.4, 1.0)), hi="trap")
    neon_arrow(ctx, 420, 700, 420, 420, WATER, p=ease(prog(t, 1.0, 2.0)))
    sticker(ctx, "SE LLENA LA BAJADA", 450, 820, t, T * 0.55, style="orange", size=56)
    sticker(ctx, "SIN AIRE", 450, 300, t, T * 0.8, size=60)

def s12(ctx, t, T):
    dark(ctx, t, WATER)
    u = 0.3 + 0.18 * prog(t, 0.5, T - 0.5)
    toilet(ctx, 1300, 960, 1.1, t, **flush_state(u))
    # analogía de la manguera
    ctx.save(); ctx.translate(380, 620)
    neon_rect(ctx, -250, -160, 200, 220, CYAN, lw=4, fill=None); neon_rect(ctx, 80, 40, 200, 180, CYAN, lw=4)
    lv = lerp(-100, 0, prog(t, 1, T)); ctx.rectangle(-246, lv, 192, 56 - lv); ctx.set_source_rgba(*WATER, 0.5); ctx.fill()
    ctx.rectangle(84, 216 - 120 * prog(t, 1, T), 192, 120 * prog(t, 1, T)); ctx.set_source_rgba(*WATER, 0.5); ctx.fill()
    hose = [(-150, 40), (-150, -210), (180, -210), (180, 180)]
    neon_line(ctx, hose, GOLD, lw=6); flow(ctx, hose, t, color=WATER, n=10, speed=0.7, r=7, tube=False)
    ctx.restore()
    sticker(ctx, "COMO UNA MANGUERA", 380, 230, t, 1.0, size=56)
    sticker(ctx, "SIFÓN", 1500, 160, t, T * 0.45, style="orange", size=80)

def s13(ctx, t, T):
    dark(ctx, t)
    u = 0.44 + 0.08 * prog(t, 0.3, T * 0.5)
    toilet(ctx, 1200, 960, 1.1, t, **flush_state(u))
    for i, w_ in enumerate(("GLU", "GLU")):
        a = prog(t, 1.0 + i * 0.5, 1.4 + i * 0.5)
        if a > 0: label(ctx, w_, 1450 + i * 150, 300 - i * 60 + 10 * math.sin(t * 6), 110, WHITE, font=LILITA)
    items = ["SIN MOTORES", "SIN BOMBAS", "AGUA + GRAVEDAD"]
    for i, s_ in enumerate(items):
        sticker(ctx, s_, 380, 330 + i * 170, t, T * 0.5 + i * 0.6, style="orange" if i == 2 else "paper", size=54)

def s14(ctx, t, T):
    dark(ctx, t)
    label(ctx, "DE ARRASTRE", 500, 160, 60, WHITE, font=LILITA); label(ctx, "SIFÓNICO", 1420, 160, 60, GOLD, font=LILITA)
    neon_line(ctx, [(960, 220), (960, 860)], (0.5, 0.6, 0.7), lw=2)
    u = (t * 0.25) % 1
    st = flush_state(u); st2 = dict(st); st2["trap"] = 0.0
    toilet(ctx, 560, 840, 0.75, t, **st2)
    toilet(ctx, 1480, 840, 0.75, t, **st)
    for k in range(5):
        ph = (t * 1.5 + k / 5) % 1
        ctx.arc(600 + 40 * k, 520 + 20 * math.sin(t * 8 + k), 10 * (1 - ph), 0, 6.283); ctx.set_source_rgba(0.8, 0.95, 1, 0.8); ctx.fill()
    sticker(ctx, "EMPUJA", 560, 300, t, 1.2, size=52); sticker(ctx, "JALA", 1480, 300, t, 1.8, style="orange", size=52)

def s15(ctx, t, T):
    dark(ctx, t)
    u = prog(t, 0.5, T - 0.5)
    toilet(ctx, 1150, 1450, 1.45, t, tank=0.02, flap=1 - ease(prog(u, 0.2, 0.5)), hi="flap", bowl=-200)
    neon_arrow(ctx, 600, 300, 600, 620, GOLD, p=ease(prog(t, T * 0.3, T * 0.5)))
    sticker(ctx, "CAE Y TAPA", 400, 760, t, T * 0.35, style="orange", size=60)
    sticker(ctx, "2.ª PARTE: RELLENAR", 1500, 160, t, T * 0.65, size=56)

def s16(ctx, t, T):
    dark(ctx, t)
    lv = 0.5 - 0.5 * math.cos(t * 0.9)
    toilet(ctx, 1150, 1450, 1.45, t, tank=lv, floatv=lv, hi="float", refill=1.0 if lv < 0.97 else 0)
    label(ctx, "ABIERTA" if lv < 0.95 else "CERRADA", 420, 360, 80, WATER if lv < 0.95 else GOLD, font=LILITA)
    neon_arrow(ctx, 420, 600 if lv < 0.5 else 480, 420, 480 if lv < 0.5 else 600, GOLD)
    sticker(ctx, "FLOTADOR", 420, 760, t, 1.0, style="orange", size=60)
    sticker(ctx, "COMO UN BEBEDERO", 1500, 160, t, T * 0.7, size=52)

def s17(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1150, 1450, 1.45, t, tank=0.6 + 0.3 * prog(t, 0, T), hi="refill", refill=1.0, bowl=lerp(-215, WEIR, prog(t, 0.5, T)))
    sticker(ctx, "TUBITO DE RELLENO", 420, 300, t, 0.8, style="orange", size=56)
    sticker(ctx, "LLENA LA CURVA", 420, 760, t, T * 0.55, size=56)

def s18(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1150, 1450, 1.45, t, tank=1.0, hi="over")
    ox, oy = 1150 - 132 * 1.45, 1450 - 690 * 1.45
    if t > T * 0.35:
        flow(ctx, [(ox, oy), (ox, 1450 - 430 * 1.45), (ox, 1450 - 410 * 1.45), (1150 + 200 * 1.45, 1450 - 405 * 1.45)], t, color=WATER, n=8, speed=0.8, r=7, tube=False)
    sticker(ctx, "REBOSADERO", 420, 300, t, 0.8, style="orange", size=60)
    sticker(ctx, "ADIÓS INUNDACIÓN", 420, 760, t, T * 0.55, size=54)

def s19(ctx, t, T):
    dark(ctx, t, AMBER, a=0.18)
    card_box(ctx, 960, 470, 1400, 560, AMBER, 0.10)
    label(ctx, "CUÉNTAME EN LOS COMENTARIOS", 960, 290, 56, GOLD, font=LILITA)
    label(ctx, "¿Abriste el tanque", 960, 430, 76, WHITE, font=LILITA)
    label(ctx, "para arreglarlo tú?", 960, 530, 76, WHITE, font=LILITA)
    sticker(ctx, "FUNCIONÓ", 700, 680, t, T * 0.5, size=58); sticker(ctx, "QUEDÓ PEOR", 1220, 680, t, T * 0.5 + 0.4, style="orange", size=58)

def s20(ctx, t, T):
    dark(ctx, t, GAS, a=0.10)
    toilet(ctx, 1200, 960, 1.1, t, hi="seal", gas=1.0, seal=1.0)
    cross(ctx, 1200 - 115 * 1.1, 960 - 230 * 1.1, 40, WARN, p=ease(prog(t, T * 0.5, T * 0.7)))
    sticker(ctx, "TAPÓN DE AGUA", 420, 300, t, 1.0, style="orange", size=62)
    sticker(ctx, "EL OLOR NO SUBE", 420, 760, t, T * 0.55, size=56)

def s21(ctx, t, T):
    dark(ctx, t, GAS, a=0.10)
    ev = prog(t, 0.5, T * 0.45)
    toilet(ctx, 560, 900, 0.8, t, seal=1 - ev, gas=1.0, bowl=lerp(WEIR, -185, ev))
    sink(ctx, 1400, 640, 1.1, t, seal=1.0, gas=1.0)
    sticker(ctx, "SE EVAPORA = OLOR", 560, 160, t, 1.2, style="orange", size=52)
    sticker(ctx, "LAVABOS Y REGADERAS TAMBIÉN", 1380, 840, t, T * 0.55, size=46)

def s22(ctx, t, T):
    dark(ctx, t, AMBER, a=0.15)
    big_number(ctx, "1596", 520, 300, t, 0.4, size=170, col=GOLD)
    book(ctx, 520, 650, 1.0, AMBER, "AJAX")
    toilet(ctx, 1380, 900, 0.85, t, seal=0.0, gas=1.0)
    tag(ctx, "Sir John Harington · Inglaterra", 1380, 140, t, 1.0, size=36)
    sticker(ctx, "EL OLOR SUBÍA", 1380, 300, t, T * 0.6, style="orange", size=56)

def s23(ctx, t, T):
    dark(ctx, t, GOLD)
    big_number(ctx, "1775", 480, 260, t, 0.4, size=170, col=GOLD)
    tag(ctx, "Alexander Cumming · relojero escocés", 480, 420, t, 1.0, size=34)
    p = ease(prog(t, 1.5, T * 0.6))
    ctx.save(); ctx.translate(1350, 840); ctx.scale(1.5, 1.5)
    path_pts(ctx, TRAP); ctx.set_line_width(48); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*GOLD, 0.25); ctx.stroke()
    neon_line(ctx, partial(TRAP, p), GOLD, lw=8)
    if p >= 1:
        path_pts(ctx, TRAP[:5]); ctx.set_line_width(30); ctx.set_source_rgba(*WATER, 0.8); ctx.stroke()
    ctx.restore()
    stamp(ctx, "PATENTE 1775", 480, 640, t, T * 0.55, size=80)
    sticker(ctx, "SELLO DE AGUA", 1250, 160, t, T * 0.7, style="orange", size=62)

def s24(ctx, t, T):
    dark(ctx, t, AMBER, a=0.15)
    label(ctx, "THOMAS CRAPPER", 960, 250, 100, WHITE, font=LILITA)
    label(ctx, "¿inventó el inodoro?", 960, 360, 56, GOLD)
    stamp(ctx, "MITO", 960, 540, t, T * 0.25, size=150)
    tag(ctx, "plomero de Londres · siglo XIX", 960, 730, t, T * 0.5, size=40)
    sticker(ctx, "INSTALABA Y VENDÍA", 520, 820, t, T * 0.65, size=48); sticker(ctx, "NO LO INVENTÓ", 1400, 820, t, T * 0.75, style="orange", size=48)

def s25(ctx, t, T):
    dark(ctx, t, WATER)
    cx, cy, r = 560, 540, 300
    p = ease(prog(t, 0.6, 2.2))
    ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 * 0.3 * p); ctx.close_path(); ctx.set_source_rgba(*GOLD, 0.9); ctx.fill()
    ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2 + 6.283 * 0.3 * p, 1.5 * math.pi); ctx.close_path(); ctx.set_source_rgba(*CYAN_D, 0.8); ctx.fill()
    neon_line(ctx, [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in [i * 6.283 / 80 for i in range(81)]], CYAN, lw=3)
    big_number(ctx, "~30 %", 1380, 430, t, 1.5, size=170, col=GOLD, sub="del agua dentro de casa", sub_size=42)
    tag(ctx, "Agencia de Protección Ambiental (EPA), EE. UU.", 1400, 720, t, 2.2, size=30)
    sticker(ctx, "MÁS QUE LA REGADERA", 1380, 160, t, T * 0.6, style="orange", size=52)

def s26(ctx, t, T):
    dark(ctx, t, WATER)
    title(ctx, "LITROS POR DESCARGA", t)
    bars(ctx, [(26, "antiguos", WARN, "13-26"), (6, "ley de 1992", AMBER, "6"), (4.8, "ahorradores", LASER, "4,8")], 470, 800, t, 0.8, 26, w=220, gap=150, hmax=520)
    sticker(ctx, "5 VECES MENOS", 1560, 330, t, T * 0.7, style="orange", size=56)

def s27(ctx, t, T):
    dark(ctx, t)
    toilet(ctx, 1200, 1300, 1.5, t, jets=1.0, hi="bowl")
    cx, cy = 420, 500
    for k, rr in enumerate((180, 120, 60)):
        ctx.arc(cx, cy, rr, 0, 6.283); ctx.set_line_width(8); ctx.set_source_rgba(*(WARN if k != 1 else WHITE), 0.85); ctx.stroke()
    p = ease(prog(t, 1.0, 2.0)); neon_arrow(ctx, cx - 320 + 300 * p, cy - 200 + 200 * p, cx + 300 * p - 300 + 290, cy, GOLD, p=p)
    sticker(ctx, "PUNTERÍA", 420, 800, t, T * 0.6, style="orange", size=64)

def s28(ctx, t, T):
    dark(ctx, t, GOLD)
    press = 0 if (t % 3) < 1.5 else 1
    buttons2(ctx, 620, 520, 1.3, t, press=press if t > 1.5 else None)
    label(ctx, "5,5 L", 470, 800, 70, GOLD if press == 0 else WHITE, font=LILITA); label(ctx, "11 L", 770, 800, 70, GOLD if press == 1 else WHITE, font=LILITA)
    big_number(ctx, "1980", 1400, 380, t, 0.6, size=170, col=GOLD)
    tag(ctx, "Caroma · Australia", 1400, 560, t, 1.2, size=40)
    sticker(ctx, "UN BOTÓN PARA CADA COSA", 1400, 760, t, T * 0.6, style="orange", size=48)

def s29(ctx, t, T):
    dark(ctx, t, WARN, a=0.10)
    toilet(ctx, 1150, 1450, 1.45, t, tank=0.85 + 0.1 * math.sin(t), hi="flap", flap=0.06, refill=0.8)
    fx, fy = 1150 - 190 * 1.45, 1450 - 430 * 1.45
    for k in range(4):
        ph = (t * 1.2 + k / 4) % 1
        drop(ctx, fx + 40, fy + 20 + ph * 120, 9, WATER, 1 - ph)
    stamp(ctx, "FUGA", 420, 380, t, T * 0.4, size=110)
    sticker(ctx, "SE RELLENA SOLO", 420, 640, t, 1.0, style="orange", size=56)

def s30(ctx, t, T):
    dark(ctx, t)
    c = prog(t, T * 0.45, T * 0.8)
    toilet(ctx, 1200, 1400, 1.45, t, flap=0.06, hi="flap")
    ctx.save(); ctx.translate(1200, 1400); ctx.scale(1.45, 1.45)
    ctx.rectangle(-320, -700, 260, 260); ctx.set_source_rgba(0.85, 0.2, 0.75, 0.35 * prog(t, 0.8, 1.6)); ctx.fill()
    ctx.save(); path_pts(ctx, BOWL); ctx.close_path(); ctx.clip(); ctx.rectangle(-60, WEIR, 380, 300); ctx.set_source_rgba(0.85, 0.2, 0.75, 0.6 * c); ctx.fill(); ctx.restore()
    ctx.restore()
    for k in range(3):
        drop(ctx, 1200 - 190 * 1.45 + k * 30, 200 + ((t * 1.5 + k * 0.3) % 1) * 150, 12, (0.9, 0.25, 0.8), 1 - prog(t, 1.6, 2.2))
    timer(ctx, 420, 380, 120, prog(t, 1.5, T * 0.8), "15 min")
    sticker(ctx, "COLORANTE", 420, 620, t, 0.8, style="orange", size=60)
    sticker(ctx, "¿SALE EN LA TAZA?", 420, 780, t, T * 0.6, size=50)

def s31(ctx, t, T):
    dark(ctx, t, AMBER, a=0.12)
    wipe_icon(ctx, 380, 300, 1.3, t); cross(ctx, 380, 300, 90, WARN, p=ease(prog(t, 1.0, 1.6)))
    label(ctx, "«desechables»", 380, 450, 40, GOLD)
    # alcantarilla con la masa
    ctx.save(); ctx.translate(1250, 560)
    ctx.rectangle(-600, -170, 1200, 340); ctx.set_source_rgba(0.08, 0.12, 0.16, 0.9); ctx.fill()
    neon_line(ctx, [(-600, -170), (600, -170)], CYAN, lw=4); neon_line(ctx, [(-600, 170), (600, 170)], CYAN, lw=4)
    g = ease(prog(t, 1.5, T * 0.6))
    rnd = random.Random(2)
    for k in range(60):
        bx = -560 + rnd.random() * 1120 * g; by = rnd.uniform(-130, 140)
        ctx.arc(bx, by, rnd.uniform(25, 60), 0, 6.283); ctx.set_source_rgba(0.78, 0.72, 0.52, 0.55); ctx.fill()
    ctx.restore()
    big_number(ctx, "130 t", 1250, 270, t, T * 0.5, size=120, col=GOLD)
    measure(ctx, 650, 790, 1850, 790, "250 m", t, T * 0.6)
    tag(ctx, "Londres, 2017", 1700, 200, t, T * 0.4, size=36)

def s32(ctx, t, T):
    dark(ctx, t)
    globe(ctx, 520, 540, 260, t)
    swirl(ctx, 520, 380, 70, t, 1, GOLD); swirl(ctx, 520, 700, 70, t, -1, GOLD)
    stamp(ctx, "MITO", 520, 540, t, T * 0.35, size=110)
    ctx.save(); ctx.translate(1400, 560); ctx.scale(1, 0.62)
    neon_line(ctx, [(300 * math.cos(a), 300 * math.sin(a)) for a in [i * 6.283 / 60 for i in range(61)]], CYAN, lw=4)
    for k in range(12):
        a = k * 6.283 / 12; ctx.arc(280 * math.cos(a), 280 * math.sin(a), 7, 0, 6.283); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.restore()
    swirl(ctx, 1400, 560, 200, t, 1 if (t // 4) % 2 == 0 else -1)
    sticker(ctx, "LO DECIDEN LOS CHORROS", 1400, 820, t, T * 0.6, style="orange", size=50)

def s33(ctx, t, T):
    vgrad(ctx, (0.01, 0.02, 0.03), (0.03, 0.05, 0.06))
    u = prog(t, 1.0, T - 0.5)
    for k in range(3):
        ctx.move_to(0, 200 + k * 30); ctx.line_to(1920, 220 + k * 30); ctx.set_line_width(2); ctx.set_source_rgba(*LASER, 0.25); ctx.stroke()
    glow(ctx, 1150, 500, 600, LASER, 0.06)
    toilet(ctx, 1150, 1000, 1.0, t, plume=u, **{k: v for k, v in flush_state(0.2).items() if k in ("tank", "jets", "bowl")})
    measure(ctx, 1600, 600, 1600, 40, "1,5 m", t, T * 0.5)
    timer(ctx, 380, 360, 120, u, f"{int(u * 8)} s", LASER)
    tag(ctx, "Universidad de Colorado · 2022", 380, 600, t, 1.0, size=34)
    sticker(ctx, "LÁSER VERDE", 380, 760, t, T * 0.3, style="orange", size=56)

def s34(ctx, t, T):
    dark(ctx, t, LASER, a=0.08)
    cl = ease(prog(t, T * 0.4, T * 0.55))
    toilet(ctx, 1150, 1000, 1.0, t, lid=cl, plume=0.4 * (1 - cl) + 0.08)
    sticker(ctx, "NO MIDIERON MICROBIOS", 420, 300, t, 1.0, size=48)
    sticker(ctx, "1.º LA TAPA", 420, 560, t, T * 0.55, style="orange", size=70)
    sticker(ctx, "2.º LA PALANCA", 420, 740, t, T * 0.65, size=60)

def s35(ctx, t, T):
    dark(ctx, t, GOLD)
    p1 = ease(prog(t, 0.5, 1.2)); p2 = ease(prog(t, T * 0.35, T * 0.35 + 0.7))
    label(ctx, "IN", 560 - 200 * p1, 300, 160, GOLD, font=LILITA)
    label(ctx, "ODORO", 960 + 120 * p1, 300, 160, WHITE, font=LILITA)
    if p1 > 0.5:
        label(ctx, "sin", 360, 440, 70, GOLD); label(ctx, "olor", 1080, 440, 70, WHITE)
    tag(ctx, "latín: inodorus", 960, 560, t, 1.6, size=40)
    ctx.save(); ctx.translate(1500, 790); ctx.scale(1.0 * p2 + 0.001, 1.0 * p2 + 0.001)
    path_pts(ctx, TRAP); ctx.set_line_width(48); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*GOLD, 0.25); ctx.stroke()
    path_pts(ctx, TRAP[:5]); ctx.set_line_width(30); ctx.set_source_rgba(*WATER, 0.9); ctx.stroke()
    ctx.restore()
    sticker(ctx, "EL NOMBRE ES EL INVENTO", 700, 800, t, T * 0.7, style="orange", size=48)

def s36(ctx, t, T):
    dark(ctx, t, WARN, a=0.08)
    globe(ctx, 520, 540, 280, t)
    big_number(ctx, "3.500", 1360, 360, t, 1.0, size=180, col=GOLD, sub="millones de personas", sub_size=46)
    label(ctx, "sin saneamiento seguro", 1360, 560, 44)
    tag(ctx, "OMS / UNICEF", 1360, 650, t, 1.8, size=34)
    sticker(ctx, "19 DE NOVIEMBRE", 1360, 800, t, T * 0.65, style="orange", size=56)

def s37(ctx, t, T):
    dark(ctx, t)
    u = (t / max(1.0, T - 0.5)) % 1
    toilet(ctx, 1400, 980, 0.95, t, **flush_state(u))
    steps = ["TAPÓN", "CASCADA", "CURVA", "SIFÓN", "SELLO"]
    for i, s_ in enumerate(steps):
        on_ = prog(t, 0.5 + i * T * 0.15, 0.9 + i * T * 0.15)
        if on_ <= 0: continue
        y = 220 + i * 130
        ctx.arc(250, y, 40, 0, 6.283); ctx.set_source_rgba(*GOLD, 0.9 * on_); ctx.fill()
        label(ctx, str(i + 1), 250, y + 4, 44, (0.05, 0.08, 0.12), font=LILITA, shadow=False)
        label(ctx, s_, 320, y + 4, 60, WHITE, align="l", font=LILITA)

def s38(ctx, t, T):
    dark(ctx, t, AMBER, a=0.15)
    label(ctx, "EN TU CASA, EL PAPEL VA…", 960, 170, 64, WHITE, font=LILITA)
    for i, (txt, col) in enumerate((("AL INODORO", CYAN), ("AL BOTE", AMBER))):
        x = 560 + i * 800; s = pop(t, 0.8 + i * 0.4)
        ctx.save(); ctx.translate(x, 520); ctx.scale(s, s)
        card_box(ctx, 0, 0, 620, 420, col, 0.12 + 0.06 * math.sin(t * 3 + i))
        label(ctx, txt, 0, 10, 80, col, font=LILITA)
        ctx.restore()
    label(ctx, "VS", 960, 530, 90, GOLD, font=LILITA)
    sticker(ctx, "¿Y DE QUÉ PAÍS ERES?", 960, 820, t, T * 0.55, style="orange", size=54)

def s39(ctx, t, T):
    dark(ctx, t, GOLD)
    toilet(ctx, 1450, 950, 0.8, t, **flush_state((t * 0.2) % 1))
    for i, (s_, col) in enumerate((("👍 LIKE", GOLD), ("SUSCRÍBETE", WARN), ("COMPÁRTELO", CYAN))):
        sc = pop(t, 0.5 + i * 0.5)
        ctx.save(); ctx.translate(520, 300 + i * 190); ctx.scale(sc, sc)
        rrect(ctx, -300, -70, 600, 140, 30); ctx.set_source_rgba(*col, 0.9); ctx.fill()
        label(ctx, s_.replace("👍 ", ""), 0, 8, 64, WHITE, font=LILITA)
        ctx.restore()

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
