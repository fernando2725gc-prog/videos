# Cómo se sostiene un avión de 400 toneladas (formato explicativo, kit/explicar.py)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char, HAIR_DARK, HAIR_BROWN

YEL = (0.99, 0.83, 0.42); TEALBG = (0.55, 0.82, 0.84); PEACH = (0.98, 0.72, 0.58)
MINT = (0.70, 0.88, 0.74); LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96)
SKYD = (0.40, 0.62, 0.86); DUSK = (0.98, 0.62, 0.42)
LIFT_C = ORANGE; WEIGHT_C = (0.45, 0.30, 0.60); THRUST_C = (0.25, 0.65, 0.40); DRAG_C = (0.80, 0.26, 0.21)
BODY = (0.97, 0.97, 0.96); BELLY = (0.78, 0.80, 0.84); LIVERY = (0.20, 0.45, 0.78)
GUIA = Explicador(acc=ORANGE)
PILOT = (0.16, 0.20, 0.32)
PEARSON = Char("pearson", outfit=PILOT, hair=HAIR_BROWN, style="short", skirt=False, shoes=(0.1, 0.1, 0.12))
QUINTAL = Char("quintal", outfit=PILOT, hair=HAIR_DARK, style="short", skirt=False, shoes=(0.1, 0.1, 0.12))

# ------------------------------------------------------------ utilidades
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

def force(ctx, x, y, dx, dy, col, label=None, p=1.0, w=26, lab_off=(0, 0), size=40):
    """flecha gruesa de fuerza desde (x,y) en direccion (dx,dy) escalada por p"""
    if p <= 0.01: return
    L = math.hypot(dx, dy) * p
    if L < 5: return
    a = math.atan2(dy, dx)
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    hl = min(70, L * 0.5)
    ctx.new_path(); ctx.move_to(0, -w / 2); ctx.line_to(L - hl, -w / 2); ctx.line_to(L - hl, -w * 1.25); ctx.line_to(L, 0)
    ctx.line_to(L - hl, w * 1.25); ctx.line_to(L - hl, w / 2); ctx.line_to(0, w / 2); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    if label and p > 0.6:
        ex, ey = x + dx * p, y + dy * p
        tag(ctx, label, ex + lab_off[0], ey + lab_off[1], 1, 0, size=size)

def sky(ctx, t, top=SKYD, bot=SKYB):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    ctx.set_source(g); ctx.paint()

def cloud(ctx, x, y, s, a=1.0, col=WHITE):
    ctx.new_path()
    for dx, dy, r in ((-60, 10, 50), (-10, -20, 65), (50, 0, 55), (95, 18, 40), (-100, 25, 35)):
        ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 6.283)
    rgb(ctx, col, a); ctx.fill()

def clouds(ctx, t, speed=60, y0=0, n=5, s=1.0, a=0.9):
    for k in range(n):
        x = (k * 520 + 200 - t * speed * (0.6 + 0.15 * (k % 3))) % 2500 - 300
        cloud(ctx, x, y0 + 120 + (k * 173) % 500, s * (0.8 + 0.25 * (k % 3)), a)

def runway(ctx, t, y=880, speed=0.0, grass=(0.48, 0.70, 0.40)):
    rgb(ctx, grass); ctx.rectangle(0, y - 40, W, H - y + 40); ctx.fill()
    rgb(ctx, (0.30, 0.31, 0.34)); ctx.rectangle(0, y, W, 140); ctx.fill()
    ctx.new_path(); ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    off = (t * speed) % 260
    for k in range(-1, 9):
        ctx.new_path(); ctx.rectangle(k * 260 - off, y + 62, 140, 14); rgb(ctx, WHITE); ctx.fill()

def plane(ctx, x, y, s, t, rot=0.0, flaps=0.0, gear=True, eng=True, flip=False, col=LIVERY, hump=True):
    """avion de pasajeros visto de lado (nariz a la derecha), centrado en el ala"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * (-1 if flip else 1), s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # ala lejana
    ctx.new_path(); ctx.move_to(-20, -10); ctx.line_to(-170, -70); ctx.line_to(-120, -70); ctx.line_to(60, -10); ctx.close_path()
    rgb(ctx, BELLY); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # estabilizador vertical
    ctx.new_path(); ctx.move_to(-330, -30); ctx.line_to(-410, -190); ctx.line_to(-350, -190); ctx.line_to(-250, -30); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    # fuselaje
    ctx.new_path(); ctx.move_to(-420, -30); ctx.line_to(-400, -45); ctx.line_to(220, -45)
    if hump:
        ctx.line_to(160, -45); ctx.curve_to(200, -95, 300, -90, 340, -50)
    ctx.curve_to(400, -42, 430, -10, 420, 15); ctx.curve_to(400, 40, 360, 45, 300, 45); ctx.line_to(-300, 45)
    ctx.curve_to(-360, 40, -400, 10, -420, -30); ctx.close_path()
    rgb(ctx, BODY); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    # franja
    ctx.new_path(); ctx.move_to(-400, 8); ctx.line_to(400, 8); ctx.set_line_width(10); rgb(ctx, col); ctx.stroke()
    # ventanas
    for k in range(18):
        ctx.new_path(); ctx.arc(-300 + k * 33, -14, 6, 0, 6.283); rgb(ctx, OUT, 0.8); ctx.fill()
    ctx.new_path(); ctx.move_to(372, -30); ctx.line_to(400, -24); ctx.line_to(398, -10); ctx.line_to(368, -12); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    # estabilizador horizontal
    ctx.new_path(); ctx.move_to(-300, 0); ctx.line_to(-410, 20); ctx.line_to(-380, 30); ctx.line_to(-280, 15); ctx.close_path()
    rgb(ctx, BELLY); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # tren de aterrizaje
    if gear:
        for gx in (-60, 20, 300):
            ctx.new_path(); ctx.move_to(gx, 40); ctx.line_to(gx, 82); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
            ctx.new_path(); ctx.arc(gx, 92, 16, 0, 6.283); rgb(ctx, (0.15, 0.15, 0.17)); ctx.fill()
    # ala cercana
    ctx.new_path(); ctx.move_to(-40, 20); ctx.line_to(-180, 120); ctx.line_to(-130, 125); ctx.line_to(80, 25); ctx.close_path()
    rgb(ctx, (0.88, 0.89, 0.92)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    if flaps > 0:
        ctx.new_path(); ctx.move_to(-180, 120); ctx.line_to(-200 - 20 * flaps, 125 + 40 * flaps); ctx.line_to(-145 - 15 * flaps, 135 + 30 * flaps); ctx.line_to(-130, 125); ctx.close_path()
        rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    # motores
    for ex, ey in ((40, 62), (-70, 100)):
        outline_box(ctx, ex - 45, ey - 20, 90, 40, (0.80, 0.82, 0.86), r=18, lw=5)
        ctx.new_path(); ctx.arc(ex + 45, ey, 16, 0, 6.283); rgb(ctx, (0.25, 0.27, 0.30)); ctx.fill()
        if eng:
            for k in range(3):
                ph = (t * 3 + k / 3) % 1
                ctx.new_path(); ctx.move_to(ex - 50 - ph * 120, ey - 8 + k * 8); ctx.line_to(ex - 80 - ph * 160, ey - 8 + k * 8)
                ctx.set_line_width(4); rgb(ctx, WHITE, 0.7 * (1 - ph)); ctx.stroke()
    ctx.restore()

def airfoil_pts(L, n=40):
    """perfil alar en coordenadas locales: borde de ataque en (-L,0), salida en (L,0)"""
    up, lo = [], []
    for i in range(n + 1):
        u = i / n
        xx = -L + 2 * L * u
        th = 0.13 * 5 * (0.2969 * math.sqrt(u) - 0.126 * u - 0.3516 * u ** 2 + 0.2843 * u ** 3 - 0.1015 * u ** 4)
        cam = 0.05 * (1 - (2 * u - 1) ** 2)
        up.append((xx, -(cam + th) * 2 * L)); lo.append((xx, -(cam - th * 0.75) * 2 * L))
    return up, lo

def airfoil(ctx, x, y, L, aoa=0.0, col=(0.88, 0.89, 0.92), flap=0.0, slat=0.0, lw=7):
    """dibuja perfil inclinado aoa (radianes, nariz arriba)"""
    up, lo = airfoil_pts(L)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-aoa)
    ctx.new_path(); ctx.move_to(*up[0])
    for p in up[1:]: ctx.line_to(*p)
    for p in reversed(lo): ctx.line_to(*p)
    ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(lw); rgb(ctx, OUT); ctx.stroke()
    if flap > 0:
        ctx.save(); ctx.translate(L * 0.95, 0); ctx.rotate(0.6 * flap)
        ctx.new_path(); ctx.move_to(-10 + 40 * flap, -8); ctx.curve_to(L * 0.2, -12, L * 0.45, -4, L * 0.5, 4); ctx.line_to(-10 + 40 * flap, 14); ctx.close_path()
        rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
    if slat > 0:
        ctx.save(); ctx.translate(-L - 30 * slat, 12 * slat); ctx.rotate(-0.5 * slat)
        ctx.new_path(); ctx.arc(0, 0, L * 0.12, math.pi * 0.6, math.pi * 1.6); ctx.line_to(L * 0.25, -L * 0.1); ctx.close_path()
        rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
    ctx.restore()

def stream_y(xx, y0, L, aoa, down=1.0):
    """posicion vertical (local, sin rotar) de una linea de corriente"""
    f = ease_io(clamp((xx + L * 1.3) / (2.8 * L)))
    g = math.exp(-abs(y0) / (1.6 * L))
    wash = down * math.sin(aoa + 0.12) * 2.2 * L * g * f
    bump = 0
    if y0 < 0:
        bump = -0.30 * L * math.exp(-((xx + 0.2 * L) / (0.9 * L)) ** 2) * math.exp(-abs(y0) / (0.8 * L))
    else:
        bump = 0.05 * L * math.exp(-(xx / L) ** 2) * math.exp(-abs(y0) / L)
    return y0 + wash + bump

def streamlines(ctx, x, y, L, aoa, t, n=9, spread=1.5, alpha=1.0, stall=0.0, speed=1.0, dots=True, col=COLD, down=1.0):
    """lineas de corriente alrededor de un perfil centrado en x,y"""
    ctx.save(); ctx.translate(x, y)
    for k in range(n):
        y0 = (k - (n - 1) / 2) / ((n - 1) / 2) * spread * L
        if abs(y0) < 0.12 * L: y0 = 0.12 * L * (1 if y0 >= 0 else -1) * 1.5
        pts = []
        for i in range(61):
            xx = -2.4 * L + i * 5.0 * L / 60
            yy = stream_y(xx, y0, L, aoa, down)
            if stall > 0 and y0 < 0 and abs(y0) < 1.0 * L and xx > -0.2 * L:
                yy += stall * 0.25 * L * math.sin(xx / L * 9 + t * 8 + k) * clamp((xx + 0.2 * L) / L)
            pts.append((xx, yy))
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_line_width(4); rgb(ctx, col, 0.45 * alpha); ctx.stroke()
        if dots:
            fast = 1.5 if y0 < 0 and abs(y0) < 0.8 * L else 1.0
            for j in range(3):
                u = (t * 0.22 * speed * fast + j / 3 + k * 0.13) % 1
                i = int(u * 60)
                px, py = pts[i]
                ctx.new_path(); ctx.arc(px, py, 9, 0, 6.283); rgb(ctx, col, alpha); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT, alpha); ctx.stroke()
    if stall > 0:
        for k in range(4):
            cx = (0.2 + k * 0.45) * L + (t * 80) % (0.45 * L)
            cy = -0.35 * L - 0.1 * L * k
            ctx.new_path()
            for i in range(30):
                a = i * 0.45 + t * 6; r = 4 + i * 1.6
                ctx.line_to(cx + r * math.cos(a), cy + r * math.sin(a))
            ctx.set_line_width(4); rgb(ctx, DRAG_C, stall * 0.8); ctx.stroke()
    ctx.restore()

def angle_arc(ctx, x, y, r, aoa, label, t, t0):
    ctx.new_path(); ctx.move_to(x - r * 1.3, y); ctx.line_to(x + r * 1.3, y); ctx.set_dash([14, 10]); ctx.set_line_width(4); rgb(ctx, OUT, 0.7); ctx.stroke(); ctx.set_dash([])
    ctx.new_path(); ctx.arc_negative(x, y, r, math.pi, math.pi - aoa); ctx.set_line_width(7); rgb(ctx, ORANGE); ctx.stroke()
    if label: tag(ctx, label, x - r - 60, y - r * 0.5 - 40, t, t0, size=38)

def car(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-60, 0); ctx.line_to(-60, -22); ctx.line_to(-35, -24); ctx.line_to(-20, -46); ctx.line_to(25, -46); ctx.line_to(42, -24); ctx.line_to(60, -20); ctx.line_to(60, 0); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-15, -40); ctx.line_to(0, -40); ctx.line_to(0, -26); ctx.line_to(-28, -26); ctx.close_path(); rgb(ctx, SKY); ctx.fill()
    for wx in (-35, 35):
        ctx.new_path(); ctx.arc(wx, 2, 12, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.restore()

def blackboard(ctx, x, y, w, h):
    outline_box(ctx, x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40, WOOD, r=12)
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.17, 0.30, 0.25), r=6, lw=4)

def chalk_dot(ctx, x, y, r=14, col=WHITE):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, col); ctx.fill()

def turbofan(ctx, x, y, s, t, p=1.0):
    """corte de un motor a reaccion: ventilador, compresor, camara, turbina"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -420, -180, 840, 360, (0.80, 0.82, 0.86), r=140)
    outline_box(ctx, -380, -140, 780, 280, (0.93, 0.94, 0.96), r=110, lw=5)
    # nucleo
    outline_box(ctx, -200, -70, 520, 140, (0.62, 0.64, 0.70), r=60, lw=5)
    # aire entrando
    flow(ctx, [(-600, -100), (-380, -100), (420, -110), (640, -110)], t, COLD, n=10, speed=0.4, r=10, width=0, tube=False, alpha=p)
    flow(ctx, [(-600, 100), (-380, 100), (420, 110), (640, 110)], t, COLD, n=10, speed=0.4, r=10, width=0, tube=False, alpha=p)
    flow(ctx, [(-600, 0), (-200, 0), (60, 0), (420, 0), (680, 0)], t, lambda u: lerp_c(COLD, HEAT, clamp((u - 0.35) * 3)), n=12, speed=0.4, r=12, width=0, tube=False, alpha=p)
    # ventilador
    a0 = t * 12
    for k in range(9):
        yy = -150 + k * 37.5
        ctx.new_path(); ctx.move_to(-320, yy); ctx.line_to(-300 + 14 * math.sin(a0 + k), yy + 18); ctx.set_line_width(10); rgb(ctx, (0.30, 0.32, 0.38)); ctx.stroke()
    # compresor (laminas)
    for k in range(6):
        xx = -170 + k * 30
        ctx.new_path(); ctx.move_to(xx, -55 + k * 4); ctx.line_to(xx, 55 - k * 4); ctx.set_line_width(7); rgb(ctx, (0.35, 0.37, 0.42)); ctx.stroke()
    # camara de combustion
    for k in range(5):
        fx = 60 + k * 18
        hgt = 34 + 10 * math.sin(t * 20 + k)
        ctx.new_path(); ctx.move_to(fx, 20); ctx.curve_to(fx - 10, 0, fx + 10, -hgt + 20, fx, -hgt); ctx.curve_to(fx + 14, -hgt + 20, fx + 20, 0, fx + 10, 20); ctx.close_path()
        rgb(ctx, (1.0, 0.65, 0.15)); ctx.fill()
    # turbina
    for k in range(3):
        xx = 210 + k * 28
        ctx.new_path(); ctx.move_to(xx, -50); ctx.line_to(xx, 50); ctx.set_line_width(7); rgb(ctx, (0.35, 0.37, 0.42)); ctx.stroke()
    ctx.restore()

def gauge_kmh(ctx, x, y, r, value, vmax, label, col=ORANGE):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    for k in range(11):
        a = math.pi * 0.75 + k * math.pi * 1.5 / 10
        ctx.new_path(); ctx.move_to(x + r * 0.82 * math.cos(a), y + r * 0.82 * math.sin(a)); ctx.line_to(x + r * 0.95 * math.cos(a), y + r * 0.95 * math.sin(a))
        ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    a = math.pi * 0.75 + clamp(value / vmax) * math.pi * 1.5
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + r * 0.78 * math.cos(a), y + r * 0.78 * math.sin(a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 16, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    draw_text(ctx, f"{int(value)}", x, y + r * 0.45, r * 0.32, OUT, ARCHIVO)
    draw_text(ctx, label, x, y + r + 50, 40, OUT, LILITA)

def window_frame(ctx, x, y, w, h):
    ctx.new_path(); ctx.rectangle(0, 0, W, H)
    rrect(ctx, x - w / 2, y - h / 2, w, h, w * 0.4)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(ctx, (0.88, 0.87, 0.84)); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    rrect(ctx, x - w / 2, y - h / 2, w, h, w * 0.4); ctx.set_line_width(26); rgb(ctx, (0.74, 0.73, 0.70)); ctx.stroke()
    rrect(ctx, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, w * 0.42); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def plane_top(ctx, x, y, s, col=LIVERY):
    """avion visto desde arriba (nariz arriba)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, -360); ctx.curve_to(40, -340, 42, -280, 42, -220); ctx.line_to(42, 300); ctx.line_to(0, 360); ctx.line_to(-42, 300); ctx.line_to(-42, -220); ctx.curve_to(-42, -280, -40, -340, 0, -360); ctx.close_path()
    wing = [(42, -40), (400, 140), (400, 175), (42, 90)]
    for sg in (1, -1):
        ctx.move_to(sg * wing[0][0], wing[0][1])
        for px, py in wing[1:]: ctx.line_to(sg * px, py)
        ctx.close_path()
        ctx.move_to(sg * 30, 260); ctx.line_to(sg * 150, 330); ctx.line_to(sg * 150, 350); ctx.line_to(sg * 30, 320); ctx.close_path()
    rgb(ctx, BODY); ctx.fill_preserve(); ctx.set_line_width(7 / s); rgb(ctx, OUT); ctx.stroke()
    for sg in (1, -1):
        for ex, ey in ((150, 70), (280, 125)):
            outline_box(ctx, sg * ex - 18, ey - 50, 36, 80, (0.80, 0.82, 0.86), r=14, lw=5 / s)
    ctx.new_path(); ctx.move_to(0, -300); ctx.line_to(0, 330); ctx.set_line_width(10); rgb(ctx, col); ctx.stroke()
    ctx.restore()

def tennis_court(ctx, x, y, w, h):
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.30, 0.58, 0.45), r=4, lw=5)
    ctx.new_path(); ctx.rectangle(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20)
    ctx.move_to(x, y - h / 2 + 10); ctx.line_to(x, y + h / 2 - 10)
    ctx.move_to(x - w * 0.27, y - h * 0.38); ctx.line_to(x - w * 0.27, y + h * 0.38); ctx.move_to(x + w * 0.27, y - h * 0.38); ctx.line_to(x + w * 0.27, y + h * 0.38)
    ctx.move_to(x - w * 0.27, y); ctx.line_to(x + w * 0.27, y)
    ctx.set_line_width(4); rgb(ctx, WHITE); ctx.stroke()

def acro_plane(ctx, x, y, s, rot, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, -10); ctx.line_to(100, -18); ctx.curve_to(140, -16, 150, 0, 140, 12); ctx.line_to(-150, 8); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-150, -8); ctx.line_to(-185, -60); ctx.line_to(-160, -60); ctx.line_to(-120, -10); ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.stroke()
    outline_box(ctx, -40, -6, 120, 16, WHITE, r=8, lw=4)
    ctx.new_path(); ctx.arc(40, -24, 18, math.pi, 0); rgb(ctx, SKY); ctx.fill_preserve(); ctx.stroke()
    ctx.new_path(); ctx.move_to(150, -40); ctx.line_to(150, 40); ctx.set_line_width(6); rgb(ctx, OUT, 0.6); ctx.stroke()
    ctx.restore()

def wright(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for yy in (-40, 20):
        outline_box(ctx, -200, yy - 8, 400, 16, (0.95, 0.90, 0.75), r=6, lw=4)
    ctx.new_path()
    for k in range(7):
        xx = -180 + k * 60; ctx.move_to(xx, -32); ctx.line_to(xx, 12)
    ctx.move_to(200, -10); ctx.line_to(300, -10); ctx.move_to(-200, -10); ctx.line_to(-300, -10)
    ctx.set_line_width(4); rgb(ctx, WOOD_D); ctx.stroke()
    outline_box(ctx, 290, -40, 20, 70, (0.95, 0.90, 0.75), r=4, lw=4)
    outline_box(ctx, -330, -45, 14, 70, (0.95, 0.90, 0.75), r=4, lw=4)
    for px in (-60, 60):
        a = t * 30
        ctx.new_path(); ctx.move_to(px - 10, -10 + 30 * math.sin(a)); ctx.line_to(px - 10, -10 - 30 * math.sin(a)); ctx.set_line_width(6); rgb(ctx, OUT, 0.7); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -20, 12, 0, 6.283); rgb(ctx, (0.25, 0.2, 0.18)); ctx.fill()
    ctx.restore()

def canada_map(ctx, x, y, s, t):
    """silueta simplificada (no a escala) para situar ciudades"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pts = [(-700, -150), (-560, -260), (-300, -300), (-80, -250), (100, -330), (300, -280), (520, -300), (700, -160), (650, 40), (520, 120), (300, 140), (100, 160), (-200, 160), (-500, 160), (-680, 60)]
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); rgb(ctx, (0.92, 0.88, 0.72)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def fuel_gauge(ctx, x, y, r, v):
    ctx.new_path(); ctx.arc(x, y, r, math.pi, 0); ctx.close_path(); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "E", x - r * 0.75, y - 22, 44, RED, ARCHIVO); draw_text(ctx, "F", x + r * 0.75, y - 22, 44, OUT, ARCHIVO)
    a = math.pi + v * math.pi
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, ORANGE); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 14, 0, 6.283); rgb(ctx, OUT); ctx.fill()

def cockpit(ctx, t, dark=0.0):
    sky(ctx, t, (0.30, 0.42, 0.66), (0.86, 0.62, 0.52))
    clouds(ctx, t, speed=30, y0=350, n=4, s=0.8, a=0.6)
    rgb(ctx, (0.22, 0.23, 0.27)); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(W, 0); ctx.line_to(W, 120); ctx.line_to(1500, 160); ctx.line_to(960, 120); ctx.line_to(420, 160); ctx.line_to(0, 120); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.rectangle(940, 120, 40, 600); ctx.fill()
    outline_box(ctx, -20, 700, W + 40, 420, (0.25, 0.26, 0.30), r=0, lw=6)
    for k in range(6):
        sx = 360 + k * 230
        outline_box(ctx, sx - 80, 760, 160, 120, (0.08, 0.10, 0.12) if dark < 0.5 else (0.03, 0.03, 0.04), r=10, lw=4)
        if dark < 0.5 or k in (2, 3):
            ctx.new_path(); ctx.move_to(sx - 60, 830)
            for i in range(10): ctx.line_to(sx - 60 + i * 13, 830 - 20 * math.sin(i * 0.8 + t * 2 + k))
            ctx.set_line_width(3); rgb(ctx, (0.45, 0.85, 0.60)); ctx.stroke()
    if dark > 0: rgb(ctx, (0, 0, 0), 0.3 * dark); ctx.paint()

def alarm(ctx, t, a=0.16):
    if (t * 2.5) % 1 < 0.5:
        rgb(ctx, RED, a); ctx.paint()

def lift_arrow_wing(ctx, x, y, size, t):
    force(ctx, x, y, 0, -size, LIFT_C)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    sky(ctx, t, (0.55, 0.75, 0.95), (0.95, 0.85, 0.70))
    clouds(ctx, t, speed=40, y0=0, n=4, s=0.9, a=0.7)
    runway(ctx, t, speed=900)
    p = ease_io(prog(t, T * 0.45, T))
    plane(ctx, 900, 800 - 330 * p, 1.05, t, rot=-0.18 * ease(prog(t, T * 0.4, T * 0.6)), gear=True)
    tag(ctx, "Boeing 747", 420, 280, t, 0.3, size=44)
    s = back(prog(t, 0.6, 1.1))
    if s > 0:
        ctx.save(); ctx.translate(1560, 300); ctx.scale(s, s)
        outline_box(ctx, -230, -110, 460, 220, PAPER, r=22)
        draw_text(ctx, "≈ 400 t", 0, -10, 110, OUT, ARCHIVO); draw_text(ctx, "cargado al tope", 0, 70, 38, OUT, RUBIK)
        ctx.restore()
    if t > T * 0.3:
        for k in range(min(10, int((t - T * 0.3) * 6))):
            car(ctx, 1420 + (k % 4) * 125, 530 + (k // 4) * 70, 0.85, [RED, MUSTARD, TEAL, ORANGE, GRAY][k % 5])
        tag(ctx, "≈ 300 autos", 1610, 760, t, T * 0.35, size=40)
    sticker(ctx, "¡y se levanta!", 600, 980, t, T * 0.6, style="orange", size=70, rot=-0.03)

def s02(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    blackboard(ctx, 820, 470, 1100, 620)
    airfoil(ctx, 820, 500, 300, 0.0, col=(0.17, 0.30, 0.25), lw=6)
    up, lo = airfoil_pts(300)
    ctx.save(); ctx.translate(820, 500); ctx.new_path(); ctx.move_to(*up[0])
    for p_ in up[1:]: ctx.line_to(*p_)
    for p_ in reversed(lo): ctx.line_to(*p_)
    ctx.close_path(); ctx.set_line_width(6); rgb(ctx, WHITE); ctx.stroke(); ctx.restore()
    u = (t * 0.25) % 1
    i = int(u * 40)
    chalk_dot(ctx, 820 + up[i][0], 500 + up[i][1] - 40, 16, YEL)
    chalk_dot(ctx, 820 + lo[i][0], 500 + lo[i][1] + 40, 16, (0.6, 0.85, 1.0))
    draw_text(ctx, "¿llegan juntos?", 820, 250, 60, WHITE, LILITA)
    stamp(ctx, "FALSO", 820, 720, t, T * 0.35, size=110, rot=-0.1)
    GUIA.draw(ctx, 1600, 680, 0.95, t, mood="angry" if t > T * 0.35 else "think", look=(-1, 0), arm_l=60, flip=True)
    tag(ctx, "NASA: explicación incorrecta", 1520, 300, t, T * 0.55, size=38)
    sticker(ctx, "mito escolar", 400, 960, t, T * 0.2, style="orange", size=66, rot=-0.04)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC, floor=940)
    card_box(ctx, 1150, 470, 640, 380, "¿Sin combustible\na 12.000 m?", PAPER, t, 0.3, size=70)
    for k, (qx, qy) in enumerate([(780, 250), (1530, 230), (1560, 720), (780, 720)]):
        if t > 0.6 + k * 0.2: qmark(ctx, qx, qy, 110, t, k)
    GUIA.draw(ctx, 380, 700, 1.05, t, mood="think", look=(1, -0.4), arm_r=-140)
    fuel_gauge(ctx, 1150, 210, 90, 0.02 + 0.03 * math.sin(t * 3))
    sticker(ctx, "quédate hasta el final", 1150, 860, t, T * 0.4, style="orange", size=66, rot=-0.03)

def s04(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    draw_text(ctx, "¿CÓMO VUELA?", 960, 230 + (1 - back(prog(t, 0.1, 0.6))) * -300, 120, OUT, ARCHIVO)
    step_cards(ctx, ["el ala", "velocidad", "motores", "flaps"], 465, 560, t, 0.6, gap=330, w=300)
    active = int((t * 1.2) % 4) if t > 2.0 else None
    for i in range(4):
        if active == i:
            ctx.new_path(); ctx.arc(465 + i * 330, 690, 14, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
    sticker(ctx, "pieza por pieza", 960, 870, t, T * 0.45, style="orange", size=78, rot=0.03)

def s05(ctx, t, T):
    sky(ctx, t)
    clouds(ctx, t, speed=120, n=5, a=0.6)
    plane(ctx, 960, 540 + bob(t, a=6), 0.95, t, gear=False)
    d = T / 5
    force(ctx, 960, 470, 0, -300, LIFT_C, "sustentación", ease(prog(t, d * 1.2, d * 1.6)), lab_off=(0, -40))
    force(ctx, 960, 610, 0, 300, WEIGHT_C, "peso", ease(prog(t, d * 0.6, d * 1.0)), lab_off=(0, 50))
    force(ctx, 1380, 540, 320, 0, THRUST_C, "empuje", ease(prog(t, d * 2.0, d * 2.4)), lab_off=(-60, -60))
    force(ctx, 540, 540, -320, 0, DRAG_C, "resistencia", ease(prog(t, d * 2.8, d * 3.2)), lab_off=(60, -60))
    sticker(ctx, "4 fuerzas", 1600, 140, t, 0.3, style="orange", size=80, rot=0.04)

def s06(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    tilt = 0.25 * (1 - ease(prog(t, 0.8, 2.6))) * math.cos(t * 3)
    ctx.save(); ctx.translate(960, 560); ctx.rotate(tilt)
    outline_box(ctx, -560, -14, 1120, 28, WOOD, r=10)
    ctx.save(); ctx.translate(-480, -14)
    outline_box(ctx, -170, -150, 340, 150, LIFT_C, r=20); draw_text(ctx, "SUSTENTACIÓN", 0, -75, 44, WHITE, LILITA); ctx.restore()
    ctx.save(); ctx.translate(480, -14)
    outline_box(ctx, -170, -150, 340, 150, WEIGHT_C, r=20); draw_text(ctx, "PESO", 0, -75, 56, WHITE, LILITA); ctx.restore()
    ctx.restore()
    ctx.new_path(); ctx.move_to(960, 575); ctx.line_to(900, 760); ctx.line_to(1020, 760); ctx.close_path(); rgb(ctx, WOOD_D); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "=", 960, 470, 120, OUT, ARCHIVO)
    counter(ctx, 1440, 880, "400 t", "hacia arriba", 110)
    tag(ctx, "empuje = resistencia", 420, 880, t, T * 0.3, size=40)
    sticker(ctx, "la parte difícil", 960, 170, t, T * 0.55, style="orange", size=76, rot=-0.03)

def s07(ctx, t, T):
    sky(ctx, t)
    p = ease_io(prog(t, 0.6, 2.2))
    if p < 1:
        ctx.save(); ctx.translate(960, 540); ctx.scale(1 + 2.5 * p, 1 + 2.5 * p); ctx.translate(-960, -540)
        plane(ctx, 960, 540, 1.0, t, gear=False); ctx.restore()
        rgb(ctx, SKYB, p); ctx.paint()
    if p > 0.6:
        a = prog(t, 1.6, 2.4)
        bg_warm(ctx, SKYB) if a >= 1 else None
        airfoil(ctx, 960, 560, 520 * ease(a), 0.0)
        callout(ctx, 450, 560, 330, 330, "redondeado", t, 2.6, size=40)
        callout(ctx, 1475, 560, 1600, 760, "afilado", t, 3.2, size=40)
        callout(ctx, 960, 470, 960, 250, "más curvo arriba", t, 3.8, size=40)
    sticker(ctx, "perfil del ala", 1550, 160, t, T * 0.25, style="orange", size=70, rot=0.04)

def s08(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    aoa = math.radians(8) * ease(prog(t, 0.8, 2.2))
    airfoil(ctx, 960, 560, 480, aoa)
    angle_arc(ctx, 960, 560, 380, aoa, None, t, 0)
    if t > 2.0: tag(ctx, "ángulo de ataque", 420, 380, t, 2.0, size=46)
    flow(ctx, [(60, 560), (440, 560)], t, COLD, n=5, speed=0.4, r=11, width=0, tube=False)
    tag(ctx, "aire", 200, 640, t, 0.4, size=38)
    sticker(ctx, "un poco inclinada", 1450, 900, t, T * 0.4, style="orange", size=70, rot=-0.03)

def s09(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    aoa = math.radians(8)
    streamlines(ctx, 960, 560, 300, aoa, t, n=11, spread=1.5, alpha=ease(prog(t, 0.3, 1.2)))
    airfoil(ctx, 960, 560, 300, aoa)
    force(ctx, 1500, 640, 0, 220, COLD, None, ease(prog(t, T * 0.4, T * 0.55)), w=30)
    tag(ctx, "aire desviado hacia abajo", 1500, 950, t, T * 0.5, size=40)
    sticker(ctx, "cada segundo", 420, 160, t, T * 0.7, style="orange", size=70, rot=-0.04)

def s10(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    aoa = math.radians(8)
    streamlines(ctx, 960, 560, 260, aoa, t, n=9, spread=1.4, alpha=0.6)
    airfoil(ctx, 960, 560, 260, aoa)
    p1 = ease(prog(t, 0.6, 1.2)); p2 = ease(prog(t, 1.6, 2.2))
    force(ctx, 1300, 650, 0, 260, COLD, "el ala empuja el aire", p1, w=30, lab_off=(0, 50))
    force(ctx, 960, 470, 0, -330, LIFT_C, "el aire empuja el ala", p2, w=34, lab_off=(0, -40))
    tag(ctx, "Newton: acción y reacción", 420, 950, t, T * 0.45, size=40)
    sticker(ctx, "acción = reacción", 1550, 170, t, T * 0.6, style="orange", size=66, rot=0.04)

def s11(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    aoa = math.radians(7)
    streamlines(ctx, 960, 560, 300, aoa, t, n=9, spread=1.3, alpha=0.7, speed=1.3)
    airfoil(ctx, 960, 560, 300, aoa)
    a = ease(prog(t, 1.0, 1.8))
    for k in range(5):
        draw_text(ctx, "−", 760 + k * 100, 360 + 8 * math.sin(t * 4 + k), 80 * a, HEAT, ARCHIVO)
    b = ease(prog(t, 2.0, 2.8))
    for k in range(5):
        draw_text(ctx, "+", 760 + k * 100, 760 + 8 * math.sin(t * 4 + k), 80 * b, COLD, ARCHIVO)
    if t > 1.2: tag(ctx, "más rápido · presión baja", 960, 230, t, 1.2, size=40)
    if t > 2.2: tag(ctx, "más lento · presión alta", 960, 900, t, 2.2, size=40)
    ctx.new_path(); gauge(ctx, 260, 320, 100, 0.25 * a, "arriba", HEAT)
    ctx.new_path(); gauge(ctx, 260, 760, 100, 0.75 * b, "abajo", COLD)
    sticker(ctx, "aspirada desde arriba", 1560, 160, t, T * 0.65, style="orange", size=58, rot=0.04)

def s12(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    card_box(ctx, 560, 470, 520, 300, "Aire empujado\nhacia abajo", PAPER, t, 0.3, size=56)
    card_box(ctx, 1360, 470, 520, 300, "Diferencia\nde presión", PAPER, t, 0.8, size=56)
    s = back(prog(t, 1.4, 1.9))
    if s > 0:
        draw_text(ctx, "+", 960, 480, 140 * s, ORANGE, ARCHIVO)
    GUIA.draw(ctx, 960, 820, 0.8, t, mood="happy", arm_l=-120, arm_r=-120)
    sticker(ctx, "la misma cosa", 960, 170, t, T * 0.45, style="orange", size=80, rot=-0.03)
    tag(ctx, "siempre juntos", 1540, 760, t, T * 0.6, size=40)

def s13(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    L = 380
    airfoil(ctx, 960, 560, L, math.radians(5))
    up, lo = airfoil_pts(L)
    p = prog(t, 0.6, T * 0.6)
    ia = min(40, int(p * 1.7 * 40)); ib = min(40, int(p * 40))
    ca, sa = math.cos(math.radians(5)), math.sin(math.radians(5))
    def rot(pt): return (960 + pt[0] * ca + pt[1] * sa, 560 - pt[0] * sa + pt[1] * ca)
    xa, ya = rot((up[ia][0], up[ia][1] - 40)); xb, yb = rot((lo[ib][0], lo[ib][1] + 40))
    ctx.new_path(); ctx.arc(xa, ya, 22, 0, 6.283); rgb(ctx, HEAT); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(xb, yb, 22, 0, 6.283); rgb(ctx, COLD); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    if ia >= 40: tag(ctx, "¡llega antes!", xa + 40, ya - 70, t, 0.6 + T * 0.6 / 1.7, size=42)
    stamp(ctx, "MITO", 420, 260, t, T * 0.65, size=100, rot=-0.1)
    sticker(ctx, "nadie lo espera", 1450, 920, t, T * 0.75, style="orange", size=64, rot=0.03)

def s14(ctx, t, T):
    sky(ctx, t, (0.45, 0.68, 0.95), (0.90, 0.92, 0.98))
    clouds(ctx, t, speed=50, n=4, a=0.7)
    p = (t / T)
    ang = math.pi * 2 * ease_io(clamp(p * 1.4))
    cx, cy, r = 960, 500, 280
    x = cx + r * math.sin(ang); y = cy + r * math.cos(ang)
    acro_plane(ctx, x, y, 1.3, -ang)
    # estela
    ctx.new_path()
    for i in range(30):
        a2 = ang - i * 0.06
        if a2 < 0: break
        ctx.line_to(cx + r * math.sin(a2), cy + r * math.cos(a2))
    ctx.set_line_width(8); rgb(ctx, WHITE, 0.7); ctx.stroke()
    sticker(ctx, "¡de cabeza!", 1550, 170, t, T * 0.25, style="orange", size=80, rot=0.04)
    tag(ctx, "solo cambia el ángulo", 420, 920, t, T * 0.5, size=42)

def s15(ctx, t, T):
    bg_warm(ctx, PEACH, floor=880)
    rows = [("velocidad ×1", 1, 1), ("velocidad ×2", 2, 4)]
    for i, (lab, v, l) in enumerate(rows):
        y = 380 + i * 300
        p = ease(prog(t, 0.6 + i * 1.2, 1.4 + i * 1.2))
        draw_text(ctx, lab, 360, y, 54, OUT, LILITA)
        for k in range(l):
            if p * l > k:
                force(ctx, 660 + k * 200, y + 60, 0, -150, LIFT_C, None, 1.0, w=30)
        if p > 0.9: draw_text(ctx, f"×{l} sustentación", 1620, y, 52, OUT, LILITA)
    sticker(ctx, "al cuadrado", 960, 980, t, T * 0.55, style="orange", size=76, rot=-0.03)

def s16(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    v1 = 300 * ease(prog(t, 0.5, 2.0)); v2 = 900 * ease(prog(t, 2.0, 3.8))
    gauge_kmh(ctx, 560, 470, 230, v1, 1000, "despegue · km/h")
    gauge_kmh(ctx, 1360, 470, 230, v2, 1000, "crucero · km/h", col=LIFT_C)
    car(ctx, 300 + (t * 120) % 1400, 960, 1.0)
    plane(ctx, 1700 - (t * 500) % 2400 + 600, 880, 0.3, t, gear=False)
    tag(ctx, "747 muy cargado", 560, 140, t, 0.4, size=40)
    sticker(ctx, "≈ 900 km/h", 1360, 140, t, T * 0.55, style="orange", size=70, rot=0.04)

def s17(ctx, t, T):
    bg_warm(ctx, (0.86, 0.88, 0.92), floor=None)
    turbofan(ctx, 960, 520, 1.25, t, p=ease(prog(t, 0.3, 1.0)))
    callout(ctx, 560, 480, 420, 180, "ventilador", t, T * 0.25, size=38, color=COLD)
    callout(ctx, 760, 500, 760, 880, "compresor", t, T * 0.4, size=38)
    callout(ctx, 1060, 480, 1150, 180, "combustión", t, T * 0.55, size=38, color=HEAT)
    callout(ctx, 1240, 520, 1480, 880, "salida", t, T * 0.7, size=38)
    sticker(ctx, "4 motores · +25 t c/u", 1520, 140, t, T * 0.15, style="orange", size=56, rot=0.03)

def s18(ctx, t, T):
    sky(ctx, t)
    clouds(ctx, t, speed=140, n=5, a=0.6)
    plane(ctx, 900, 560 + bob(t, a=5), 0.95, t, gear=False)
    force(ctx, 1340, 610, 330, 0, THRUST_C, "motores: adelante", ease(prog(t, 0.5, 1.1)), lab_off=(-80, 70))
    force(ctx, 880, 520, 0, -320, LIFT_C, "ala: arriba", ease(prog(t, T * 0.45, T * 0.6)), lab_off=(0, -40))
    sticker(ctx, "quien levanta es el ala", 900, 960, t, T * 0.6, style="orange", size=64, rot=-0.03)

def s19(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    p = ease_io(prog(t, 1.0, 3.0))
    streamlines(ctx, 960, 560, 300, math.radians(5 + 6 * p), t, n=9, spread=1.4, alpha=0.5, down=1 + 0.6 * p)
    airfoil(ctx, 960, 560, 300, math.radians(5), flap=p, slat=p)
    if p > 0.5:
        callout(ctx, 1320, 600, 1500, 820, "flaps", t, 2.2, size=44)
        callout(ctx, 640, 560, 420, 780, "slats", t, 2.6, size=44)
    sticker(ctx, "más grande y más curva", 960, 170, t, T * 0.45, style="orange", size=66, rot=-0.03)

def s20(ctx, t, T):
    sky(ctx, t, (0.55, 0.70, 0.90), (0.95, 0.80, 0.65))
    rgb(ctx, (0.48, 0.66, 0.42)); ctx.rectangle(0, 760, W, 320); ctx.fill()
    for k in range(8):
        x = (k * 300 - t * 120) % 2200 - 100
        ctx.new_path(); ctx.rectangle(x, 780 + (k % 3) * 60, 120, 40); rgb(ctx, (0.85, 0.80, 0.70)); ctx.fill()
    p = ease_io(prog(t, 1.0, 3.5))
    # ala vista desde la ventanilla
    ctx.new_path(); ctx.move_to(300, 560); ctx.line_to(1700, 640); ctx.line_to(1700, 700); ctx.line_to(300, 720); ctx.close_path()
    rgb(ctx, (0.90, 0.91, 0.93)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(300, 720); ctx.line_to(1700, 700); ctx.line_to(1700, 700 + 90 * p); ctx.line_to(300, 720 + 140 * p); ctx.close_path()
    rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    window_frame(ctx, 960, 560, 1100, 820)
    sticker(ctx, "como un abanico", 1580, 160, t, T * 0.5, style="orange", size=64, rot=0.04)
    tag(ctx, "antes de aterrizar", 340, 960, t, 0.5, size=40)

def s21(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    deg = lerp(6, 18, ease_io(prog(t, 0.6, T * 0.6)))
    st = clamp((deg - 14) / 3)
    streamlines(ctx, 960, 580, 280, math.radians(deg), t, n=9, spread=1.4, alpha=0.7, stall=st, down=1 - 0.6 * st)
    airfoil(ctx, 960, 580, 280, math.radians(deg))
    angle_arc(ctx, 960, 580, 360, math.radians(deg), None, t, 0)
    draw_text(ctx, f"{int(deg)}°", 300, 420, 110, RED if deg > 14.5 else OUT, ARCHIVO)
    tag(ctx, "≈ 15° en muchas alas", 300, 660, t, 0.5, size=38)
    if st > 0.3: sticker(ctx, "¡remolinos!", 1500, 200, t, T * 0.6, style="orange", size=72, rot=0.04)

def s22(ctx, t, T):
    bg_warm(ctx, (0.95, 0.80, 0.76), floor=None)
    airfoil(ctx, 960, 580, 280, math.radians(18))
    streamlines(ctx, 960, 580, 280, math.radians(18), t, n=9, spread=1.4, alpha=0.6, stall=1.0, down=0.4)
    sz = 320 * (1 - 0.7 * ease(prog(t, 0.6, 1.6)))
    force(ctx, 960, 500, 0, -sz, LIFT_C, None, 1.0)
    on = (t * 2.5) % 1 < 0.5
    ctx.new_path(); ctx.arc(1600, 300, 70, 0, 6.283); rgb(ctx, RED if on else (0.4, 0.15, 0.12)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "STALL", 1600, 420, 50, OUT, ARCHIVO)
    stamp(ctx, "PÉRDIDA", 420, 260, t, T * 0.15, size=96, rot=-0.08)
    tag(ctx, "no es el motor: es el ala", 960, 950, t, T * 0.4, size=42)
    sticker(ctx, "alarma", 1600, 560, t, T * 0.65, style="orange", size=56, rot=0.04)

def s23(ctx, t, T):
    bg_warm(ctx, (0.80, 0.86, 0.80), floor=None)
    plane_top(ctx, 640, 515, 1.05 * back(prog(t, 0.2, 0.8)))
    measure(ctx, 180, 1000, 1100, 1000, "64 m", t, 1.0)
    p = ease(prog(t, T * 0.45, T * 0.6))
    if p > 0:
        ctx.save(); ctx.translate(1480, 520); ctx.scale(p, p)
        tennis_court(ctx, 0, -150, 520, 240); tennis_court(ctx, 0, 110, 520, 240)
        ctx.restore()
        tag(ctx, "2 canchas de tenis", 1480, 860, t, T * 0.6, size=40)
    sticker(ctx, "525 m² de ala", 1480, 150, t, T * 0.3, style="orange", size=72, rot=0.03)

def s24(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    s = back(prog(t, 0.3, 0.9))
    ctx.save(); ctx.translate(760, 560); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-300, 120); ctx.line_to(300, 120); ctx.line_to(380, -60); ctx.line_to(-220, -60); ctx.close_path()
    rgb(ctx, (0.90, 0.91, 0.93)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "1 m²", 40, 60, 60, OUT, ARCHIVO)
    ctx.restore()
    d = ease(prog(t, 1.2, 2.0))
    car(ctx, 800, 500 - 300 * (1 - d), 2.0, TEAL)
    counter(ctx, 1500, 460, "≈ 750 kg", "por cada metro cuadrado", 120)
    sticker(ctx, "un auto por m²", 760, 900, t, T * 0.55, style="orange", size=70, rot=-0.03)

def s25(ctx, t, T):
    bg_warm(ctx, (0.86, 0.88, 0.92), floor=900)
    outline_box(ctx, 160, 520, 200, 380, GRAY, r=10)
    bend = 280 * ease_io(prog(t, 0.8, T * 0.7))
    ctx.new_path(); ctx.move_to(360, 600)
    ctx.curve_to(900, 600, 1250, 600 - bend * 0.5, 1640, 600 - bend)
    ctx.line_to(1640, 640 - bend); ctx.curve_to(1300, 650 - bend * 0.5, 900, 660, 360, 680); ctx.close_path()
    rgb(ctx, (0.90, 0.91, 0.93)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(5):
        xx = 700 + k * 250; u = (xx - 360) / 1400
        yy = 600 - bend * (u ** 2)
        ctx.new_path(); ctx.move_to(xx, yy); ctx.line_to(xx, 80); ctx.set_line_width(4); rgb(ctx, OUT, 0.6); ctx.stroke()
    if bend > 60:
        measure(ctx, 1740, 620, 1740, 620 - bend, "≈ 7 m", t, 1.5)
    tag(ctx, "1995 · ensayo del Boeing 777", 600, 960, t, 0.4, size=40)
    sticker(ctx, "se doblan", 1300, 940, t, T * 0.6, style="orange", size=70, rot=0.03)

def s26(ctx, t, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.12, 0.20, 0.42); g.add_color_stop_rgb(1, 0.62, 0.82, 0.96)
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(4)
    for k in range(260):
        y = rnd.random() ** 0.6 * 1000 + 40
        x = rnd.random() * 1100 + 60
        dens = (y / 1080) ** 2
        if rnd.random() < 0.25 + dens:
            ctx.new_path(); ctx.arc(x + 6 * math.sin(t * 2 + k), y, 7, 0, 6.283); rgb(ctx, WHITE, 0.7); ctx.fill()
    plane(ctx, 1500, 230, 0.4, t, gear=False)
    ctx.new_path(); ctx.move_to(1250, 1000); ctx.line_to(1250, 230); ctx.set_dash([12, 10]); ctx.set_line_width(5); rgb(ctx, WHITE); ctx.stroke(); ctx.set_dash([])
    tag(ctx, "11 km", 1250, 180, t, 0.4, size=44)
    tag(ctx, "nivel del mar", 1250, 1020, t, 0.6, size=36)
    sticker(ctx, "3 veces menos denso", 1550, 520, t, T * 0.35, style="orange", size=56, rot=0.04)
    sticker(ctx, "menos combustible", 1550, 760, t, T * 0.65, size=56, rot=-0.03)

def s27(ctx, t, T):
    sky(ctx, t)
    p = prog(t, 0.5, T * 0.5)
    plane(ctx, 560, 300 + 600 * p * p, 0.45, t, rot=0.5 * p, gear=False, eng=False)
    if p > 0.3: stamp(ctx, "FALSO", 560, 560, t, T * 0.4, size=100, rot=-0.1)
    q = prog(t, T * 0.4, T)
    plane(ctx, 1150 + 500 * q, 300 + 260 * q, 0.45, t, rot=0.08, gear=False, eng=False)
    ctx.new_path(); ctx.move_to(1150, 300); ctx.line_to(1150 + 500 * q, 300 + 260 * q); ctx.set_dash([16, 12]); ctx.set_line_width(5); rgb(ctx, WHITE); ctx.stroke(); ctx.set_dash([])
    if q > 0.2: tag(ctx, "planea", 1500, 700, t, T * 0.5, size=48)
    sticker(ctx, "¿cae como piedra?", 560, 140, t, 0.3, style="orange", size=64, rot=-0.03)

def s28(ctx, t, T):
    sky(ctx, t, (0.50, 0.70, 0.92), (0.90, 0.88, 0.80))
    clouds(ctx, t, speed=60, n=4, a=0.6)
    rgb(ctx, (0.48, 0.66, 0.42)); ctx.rectangle(0, 940, W, 140); ctx.fill()
    p = t / T
    x = 260 + 1300 * p; y = 260 + 420 * p
    ctx.new_path(); ctx.move_to(260, 260); ctx.line_to(x, y); ctx.set_dash([16, 12]); ctx.set_line_width(5); rgb(ctx, WHITE); ctx.stroke(); ctx.set_dash([])
    plane(ctx, x, y, 0.5, t, rot=0.1, gear=False, eng=False)
    altimeter(ctx, 1760, 540, 1 - 0.6 * p, h=600)
    tag(ctx, "altura → velocidad", 700, 900, t, T * 0.3, size=42)
    sticker(ctx, "decenas de km", 1300, 160, t, T * 0.55, style="orange", size=64, rot=0.04)

def s29(ctx, t, T):
    bg_warm(ctx, (0.72, 0.85, 0.95), floor=None)
    canada_map(ctx, 960, 560, 1.2, t)
    mtl, edm = (1520, 600), (420, 560)
    pin(ctx, *mtl); pin(ctx, *edm)
    draw_text(ctx, "Montreal", mtl[0], mtl[1] + 60, 40, OUT, LILITA); draw_text(ctx, "Edmonton", edm[0], edm[1] + 60, 40, OUT, LILITA)
    p = ease_io(prog(t, 1.0, T * 0.8))
    string(ctx, mtl[0], mtl[1], edm[0], edm[1], p)
    px = lerp(mtl[0], edm[0], p); py = lerp(mtl[1], edm[1], p) - 80 * math.sin(p * math.pi)
    plane(ctx, px, py - 40, 0.22, t, flip=True, gear=False, hump=False, col=RED)
    tag(ctx, "23 de julio de 1983", 480, 180, t, 0.3, size=46)
    tag(ctx, "Boeing 767 · Air Canada", 1420, 180, t, 0.6, size=42)
    sticker(ctx, "61 pasajeros + 8 tripulantes", 960, 960, t, T * 0.5, style="orange", size=60, rot=-0.02)

def s30(ctx, t, T):
    cockpit(ctx, t, dark=ease(prog(t, 1.0, 2.0)))
    alarm(ctx, t)
    fuel_gauge(ctx, 960, 560, 130, 0.0)
    tag(ctx, "12.500 m", 360, 260, t, 0.3, size=48)
    card_box(ctx, 1550, 430, 420, 200, "kilos vs. libras", PAPER, t, T * 0.45, size=56)
    stamp(ctx, "SIN COMBUSTIBLE", 960, 300, t, T * 0.2, size=78, rot=-0.06)
    sticker(ctx, "error de unidades", 1550, 620, t, T * 0.6, style="orange", size=56, rot=0.03)

def s31(ctx, t, T):
    cockpit(ctx, t, dark=0.6)
    PEARSON.draw(ctx, 620, 620, 1.05, t, "determined", arm_r=-50, arm_l=-40)
    QUINTAL.draw(ctx, 1300, 620, 1.05, t, "determined", arm_l=-50, arm_r=-40, flip=True)
    tag(ctx, "Robert Pearson · capitán", 560, 220, t, 0.4, size=40)
    tag(ctx, "Maurice Quintal · copiloto", 1360, 220, t, 1.0, size=40)
    sticker(ctx, "piloto de planeadores", 600, 960, t, T * 0.3, style="orange", size=56, rot=-0.03)
    sticker(ctx, "rumbo a Gimli, Manitoba", 1350, 960, t, T * 0.65, size=56, rot=0.03)

def s32(ctx, t, T):
    sky(ctx, t, (0.95, 0.60, 0.42), (0.98, 0.85, 0.62))
    runway(ctx, t, y=860, speed=0)
    p = ease_io(prog(t, 0.3, T * 0.55))
    x = lerp(200, 1100, p); y = lerp(380, 760, p)
    plane(ctx, x, y, 0.75, t, rot=lerp(0.25, 0.0, p) * (1 if p < 0.7 else 0.2), gear=True, eng=False, hump=False, col=RED)
    tag(ctx, "antigua base aérea de Gimli", 1450, 200, t, 0.4, size=40)
    if t > T * 0.6:
        counter(ctx, 1380, 420, "69", "a bordo: todos sobrevivieron", 140)
    sticker(ctx, "el planeador de Gimli", 700, 160, t, T * 0.75, style="orange", size=64, rot=-0.03)

def s33(ctx, t, T):
    bg_warm(ctx, (0.95, 0.88, 0.70), floor=820)
    rgb(ctx, (0.92, 0.84, 0.64)); ctx.rectangle(0, 820, W, 260); ctx.fill()
    p = prog(t, 0.6, T * 0.5)
    wright(ctx, 260 + 600 * p, 640 - 40 * math.sin(p * math.pi), 0.7, t)
    measure(ctx, 200, 880, 200 + 37 * 22, 880, "37 m", t, 1.0)
    measure(ctx, 200, 980, 200 + 64.4 * 22, 980, "64 m · alas del 747", t, T * 0.5)
    tag(ctx, "17 dic 1903 · Kitty Hawk", 480, 180, t, 0.3, size=44)
    sticker(ctx, "12 segundos", 1500, 300, t, T * 0.25, style="orange", size=72, rot=0.04)

def s34(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    p = ease_io(prog(t, 0.6, T * 0.6))
    ctx.new_path(); ctx.move_to(260, 600); ctx.line_to(260 + 1400 * p, 600); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
    wright(ctx, 300, 430, 0.5, t)
    draw_text(ctx, "1903", 300, 700, 70, OUT, ARCHIVO)
    if p > 0.95:
        plane(ctx, 1600, 430, 0.4, t, gear=False)
        draw_text(ctx, "1969", 1600, 700, 70, OUT, ARCHIVO)
    sticker(ctx, "66 años", 960, 820, t, T * 0.5, style="orange", size=80, rot=-0.03)
    tag(ctx, "la misma idea: desviar el aire", 960, 200, t, T * 0.65, size=42)

def s35(ctx, t, T):
    sky(ctx, t, (0.98, 0.55, 0.38), (0.99, 0.82, 0.55))
    ctx.new_path(); ctx.arc(1500, 760, 160, 0, 6.283); rgb(ctx, (1.0, 0.85, 0.40)); ctx.fill()
    runway(ctx, t, speed=0)
    p = ease_io(prog(t, 0.3, T))
    x = 300 + 1100 * p; y = 790 - 420 * p
    plane(ctx, x, y, 0.75, t, rot=-0.2, gear=p < 0.3)
    for k in range(4):
        ph = (t * 0.8 + k / 4) % 1
        force(ctx, x - 120 + k * 60, y + 120 + ph * 80, 0, 80, COLD, None, 1 - ph, w=14)
    sticker(ctx, "no es magia", 600, 200, t, T * 0.3, style="orange", size=76, rot=-0.04)

def s36(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    card_box(ctx, 560, 460, 480, 300, "¿Te enseñaron\nel mito?", PAPER, t, 0.3, size=56)
    card_box(ctx, 1360, 460, 480, 300, "¿Ventanilla\no pasillo?", PAPER, t, 1.0, size=56)
    GUIA.draw(ctx, 960, 800, 0.8, t, mood="think", arm_r=-140, look=(0, -0.5))
    sticker(ctx, "te leo en comentarios", 960, 140, t, T * 0.5, style="orange", size=64, rot=0.03)

def s37(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    GUIA.draw(ctx, 960, 700, 1.1, t, mood="happy", arm_r=-140 + 25 * math.sin(t * 6), arm_l=20)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártelo", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 38)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
