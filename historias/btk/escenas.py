# Cómo atraparon a BTK (casos reales, acabado cinemático: kit/cine.py)
# Sobriedad: nada de escenas del crimen ni caras reales; siluetas genéricas; la investigación es la protagonista.
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *
from miniatura import silueta

# subtítulos palabra a palabra abajo: pegatinas y etiquetas nunca por debajo de y≈880
_sticker, _tag = sticker, tag
def sticker(ctx, s, x, y, *a, **k): return _sticker(ctx, s, x, min(y, 850), *a, **k)
def tag(ctx, s, x, y, *a, **k): return _tag(ctx, s, x, min(y, 900), *a, **k)

INK = (0.03, 0.03, 0.06); PURPLE = (0.42, 0.24, 0.66); PAPERC = (0.95, 0.93, 0.86); RED = (0.92, 0.20, 0.18)
WARM = (1.0, 0.72, 0.35)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def title(ctx, s, t, t0=0.1, y=110, size=64, col=WHITE):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(0, (1 - p) * -30); label(ctx, s, 960, y, size, col, font=LILITA); ctx.restore()

# ------------------------------------------------------------------ fondos
def noche(ctx, t, lluvia=True, seed=7):
    night_sky(ctx, t, seed=seed)
    skyline(ctx, t, seed=seed)
    if lluvia: rain(ctx, t, n=160, alpha=0.22)

def mesa(ctx, t, foco=(960, 420)):
    vgrad(ctx, (0.10, 0.08, 0.10), (0.03, 0.03, 0.05))
    glow(ctx, foco[0], foco[1], 700, WARM, 0.18)
    ctx.rectangle(0, 700, 1920, 380); ctx.set_source_rgba(0.16, 0.10, 0.07, 0.9); ctx.fill()
    for k in range(9):
        ctx.move_to(0, 720 + k * 42); ctx.line_to(1920, 712 + k * 44); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3); ctx.stroke()

def archivo(ctx, t):
    vgrad(ctx, (0.05, 0.07, 0.12), (0.01, 0.02, 0.04))
    blueprint(ctx, t, grid=80, col=(0.3, 0.5, 0.8))

# ------------------------------------------------------------------ objetos
def floppy(ctx, x, y, L, rot=0.0, body=PURPLE, label_txt=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); h = L / 2
    rrect(ctx, -h + 10, -h + 16, L, L, 18); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    ctx.move_to(-h, -h); ctx.line_to(h - L * 0.14, -h); ctx.line_to(h, -h + L * 0.14); ctx.line_to(h, h); ctx.line_to(-h, h); ctx.close_path()
    g = cairo.LinearGradient(0, -h, 0, h); g.add_color_stop_rgb(0, *[min(1, v * 1.5) for v in body]); g.add_color_stop_rgb(1, *[v * 0.6 for v in body])
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(max(3, L * 0.025)); ctx.set_source_rgb(*INK); ctx.stroke()
    rrect(ctx, -h * 0.55, -h, h * 1.1, h * 0.72, 8)
    gm = cairo.LinearGradient(-h, 0, h, 0); gm.add_color_stop_rgb(0, 0.62, 0.66, 0.72); gm.add_color_stop_rgb(0.5, 0.92, 0.94, 0.97); gm.add_color_stop_rgb(1, 0.55, 0.59, 0.66)
    ctx.set_source(gm); ctx.fill()
    rrect(ctx, h * 0.12, -h * 0.9, h * 0.25, h * 0.5, 5); ctx.set_source_rgb(0.18, 0.20, 0.24); ctx.fill()
    rrect(ctx, -h * 0.72, h * 0.02, h * 1.44, h * 0.86, 10); ctx.set_source_rgb(*PAPERC); ctx.fill()
    if label_txt: label(ctx, label_txt, 0, h * 0.45, L * 0.09, INK, font=LILITA, shadow=False)
    ctx.restore()

def envelope(ctx, x, y, w, rot=0.0, open_=0.0):
    h = w * 0.62
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 10); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.set_source_rgb(0.80, 0.68, 0.45); ctx.fill()
    ctx.move_to(-w / 2, -h / 2); ctx.line_to(0, -h / 2 + h * 0.55 * (1 - 2 * open_)); ctx.line_to(w / 2, -h / 2)
    ctx.set_source_rgba(0.55, 0.42, 0.25, 0.9); ctx.set_line_width(4); ctx.stroke()
    for k in range(3):
        ctx.rectangle(-w * 0.1, h * 0.05 + k * h * 0.1, w * 0.4, 5); ctx.set_source_rgba(0.2, 0.15, 0.1, 0.6); ctx.fill()
    ctx.restore()

def letter(ctx, x, y, w, rot=0.0, lines=9, p=1.0, seed=1):
    h = w * 1.3; rnd = random.Random(seed)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-w / 2 + 8, -h / 2 + 12, w, h); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgb(*PAPERC); ctx.fill()
    n = int(lines * p)
    for k in range(n):
        ctx.rectangle(-w * 0.4, -h * 0.4 + k * h * 0.085, w * rnd.uniform(0.5, 0.8), 6); ctx.set_source_rgba(0.1, 0.1, 0.15, 0.75); ctx.fill()
    ctx.restore()

def newspaper(ctx, x, y, w, head, sub="", rot=0.0, s=1.0):
    h = w * 0.68
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgb(0.92, 0.90, 0.84); ctx.fill()
    label(ctx, "DIARIO DE WICHITA", 0, -h / 2 + 50, 36, INK, font=LILITA, shadow=False)
    ctx.rectangle(-w * 0.45, -h / 2 + 78, w * 0.9, 4); ctx.set_source_rgb(*INK); ctx.fill()
    label(ctx, head, 0, -h / 2 + 140, 50, INK, font=LILITA, shadow=False)
    if sub: label(ctx, sub, 0, -h / 2 + 200, 30, (0.3, 0.3, 0.3), shadow=False)
    for col in range(3):
        for k in range(8):
            ctx.rectangle(-w * 0.45 + col * w * 0.31, -h / 2 + 240 + k * 26, w * 0.27, 8); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.35); ctx.fill()
    ctx.restore()

def tv_station(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-180, -160, 360, 160); ctx.set_source_rgb(0.10, 0.12, 0.18); ctx.fill()
    for i in range(5):
        ctx.rectangle(-150 + i * 64, -120, 40, 30); ctx.set_source_rgba(*WARM, 0.7); ctx.fill()
    ctx.move_to(80, -160); ctx.line_to(110, -520); ctx.line_to(140, -160); ctx.set_source_rgb(0.14, 0.16, 0.22); ctx.set_line_width(8); ctx.stroke()
    for k in range(6):
        ctx.move_to(85 + k * 4, -200 - k * 55); ctx.line_to(135 - k * 4, -200 - k * 55); ctx.stroke()
    a = 0.5 + 0.5 * math.sin(t * 4)
    ctx.arc(110, -525, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.2, 0.2, a); ctx.fill()
    glow(ctx, 110, -525, 50, (1, 0.2, 0.2), 0.3 * a)
    ctx.restore()

def church(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-200, -220, 400, 220); ctx.set_source_rgb(0.12, 0.13, 0.20); ctx.fill()
    ctx.move_to(-220, -220); ctx.line_to(0, -360); ctx.line_to(220, -220); ctx.close_path(); ctx.fill()
    ctx.rectangle(-45, -560, 90, 220); ctx.fill()
    ctx.move_to(-60, -560); ctx.line_to(0, -660); ctx.line_to(60, -560); ctx.close_path(); ctx.fill()
    ctx.rectangle(-6, -730, 12, 80); ctx.rectangle(-28, -705, 56, 12); ctx.set_source_rgb(*WARM); ctx.fill()
    rrect(ctx, -40, -120, 80, 120, 30); ctx.set_source_rgba(*WARM, 0.8); ctx.fill()
    for xx in (-140, 100):
        rrect(ctx, xx, -170, 40, 80, 18); ctx.set_source_rgba(*WARM, 0.6); ctx.fill()
    ctx.restore()

def monitor(ctx, x, y, w, h):
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 18); ctx.set_source_rgb(0.12, 0.13, 0.16); ctx.fill()
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(0.86, 0.89, 0.94); ctx.fill()
    ctx.rectangle(x + w / 2 - 40, y + h + 14, 80, 60); ctx.set_source_rgb(0.12, 0.13, 0.16); ctx.fill()
    rrect(ctx, x + w / 2 - 150, y + h + 70, 300, 24, 8); ctx.fill()

def props_window(ctx, x, y, t, t0, hi=0.0):
    """ventana de propiedades con los metadatos (recreación)"""
    p = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    rrect(ctx, -420, -260, 840, 520, 12); ctx.set_source_rgb(0.95, 0.96, 0.98); ctx.fill()
    rrect(ctx, -420, -260, 840, 60, 12); ctx.set_source_rgb(0.20, 0.36, 0.66); ctx.fill()
    label(ctx, "Propiedades del documento", -390, -230, 30, WHITE, align="l", font=LILITA, shadow=False)
    rows = [("Título:", "(documento borrado)"), ("Organización:", "Christ Lutheran Church"), ("Modificado por:", "Dennis"), ("Guardado:", "2005")]
    for i, (k, v) in enumerate(rows):
        yy = -150 + i * 95
        if i in (1, 2) and hi > 0:
            rrect(ctx, -400, yy - 38, 800, 76, 10); ctx.set_source_rgba(1, 0.85, 0.2, 0.55 * hi); ctx.fill()
        label(ctx, k, -380, yy, 34, (0.35, 0.38, 0.45), align="l", shadow=False)
        label(ctx, v, -60, yy, 38, INK, align="l", font=LILITA, shadow=False)
    ctx.restore()

def helix(ctx, x, y, h, t, col1=CYAN, col2=GOLD, w=120, p=1.0):
    n = 36
    for i in range(int(n * p)):
        yy = y - h / 2 + i * h / n
        a = t * 1.5 + i * 0.45
        x1 = x + w * math.sin(a); x2 = x - w * math.sin(a)
        ctx.move_to(x1, yy); ctx.line_to(x2, yy); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(3); ctx.stroke()
        for xx, c in ((x1, col1), (x2, col2)):
            ctx.arc(xx, yy, 9, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()

def fingerprint(ctx, x, y, r, col=(0.15, 0.15, 0.2), a=0.8):
    for k in range(9):
        ctx.save(); ctx.translate(x, y); ctx.scale(0.8, 1)
        ctx.arc(0, r * 0.1, r * (0.12 + k * 0.1), math.pi * 1.05, math.pi * 1.95 + 0.6 * (k % 2))
        ctx.restore(); ctx.set_source_rgba(*col, a); ctx.set_line_width(4); ctx.stroke()

def fp_card(ctx, x, y, rot, seed):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-150, -100, 300, 200); ctx.set_source_rgb(*PAPERC); ctx.fill()
    ctx.rectangle(-150, -100, 300, 200); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(2); ctx.stroke()
    for i in range(3):
        ctx.rectangle(-135 + i * 95, -40, 80, 100); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.stroke()
        fingerprint(ctx, -95 + i * 95, 12, 40)
    ctx.restore()

def calendar_card(ctx, x, y, t, t0, day, month, year, col=RED):
    p = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    rrect(ctx, -170, -190, 340, 380, 20); ctx.set_source_rgb(*PAPERC); ctx.fill()
    rrect(ctx, -170, -190, 340, 100, 20); ctx.set_source_rgb(*col); ctx.fill()
    label(ctx, month, 0, -140, 50, WHITE, font=LILITA, shadow=False)
    label(ctx, day, 0, 10, 150, INK, font=LILITA, shadow=False)
    label(ctx, year, 0, 130, 44, (0.35, 0.35, 0.4), font=LILITA, shadow=False)
    ctx.restore()

def card_box(ctx, x, y, w, h, col=CYAN, a=0.12):
    rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*col, a); ctx.fill()
    neon_rect(ctx, x, y, w, h, col, lw=3)

def kansas_map(ctx, x, y, s, t, p=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-400, -200); ctx.line_to(330, -200); ctx.line_to(360, -170); ctx.line_to(400, -150); ctx.line_to(400, 200); ctx.line_to(-400, 200); ctx.close_path()
    ctx.set_source_rgba(0.2, 0.4, 0.7, 0.25); ctx.fill_preserve(); ctx.set_source_rgba(*CYAN, 0.9); ctx.set_line_width(4); ctx.stroke()
    label(ctx, "KANSAS", -250, -150, 40, CYAN, font=LILITA)
    wx, wy = 150, 90
    ctx.arc(wx, wy, 14, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    glow(ctx, wx, wy, 60, RED, 0.4 * (0.5 + 0.5 * math.sin(t * 4)))
    label(ctx, "Wichita", wx + 30, wy + 10, 36, WHITE, align="l", font=LILITA)
    if p > 0.5:
        ctx.arc(wx + 10, wy - 50, 10, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
        label(ctx, "Park City", wx + 30, wy - 45, 30, GOLD, align="l", font=LILITA)
    ctx.restore()

def gavel(ctx, x, y, s, t, hit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.5 + 0.5 * hit)
    ctx.rectangle(-12, -20, 24, 260); ctx.set_source_rgb(0.45, 0.28, 0.15); ctx.fill()
    rrect(ctx, -110, -80, 220, 90, 20); ctx.set_source_rgb(0.55, 0.34, 0.18); ctx.fill()
    ctx.restore()

def phone(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -330, 340, 660, 40); ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.fill()
    rrect(ctx, -150, -300, 300, 600, 26); vg = cairo.LinearGradient(0, -300, 0, 300)
    vg.add_color_stop_rgb(0, 0.35, 0.65, 0.95); vg.add_color_stop_rgb(1, 0.95, 0.65, 0.35); ctx.set_source(vg); ctx.fill()
    ctx.move_to(-150, 120); ctx.line_to(-60, 20); ctx.line_to(20, 90); ctx.line_to(80, 40); ctx.line_to(150, 120); ctx.line_to(150, 300); ctx.line_to(-150, 300); ctx.close_path()
    ctx.set_source_rgb(0.15, 0.3, 0.2); ctx.fill()
    ctx.restore()

def q_mark(ctx, x, y, t, size=200, col=GOLD):
    label(ctx, "?", x, y + 8 * math.sin(t * 3), size, col, font=LILITA)

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    noche(ctx, t)
    tv_station(ctx, 1450, 1000, 1.2, t)
    p = ease(prog(t, 0.6, 2.4))
    envelope(ctx, lerp(-300, 700, p), lerp(300, 560, p), 380, rot=lerp(-0.6, -0.08, p))
    if t > T * 0.55:
        q = pop(t, T * 0.55, 0.6)
        glow(ctx, 760, 520, 260 * q, (0.6, 0.4, 1.0), 0.35)
        floppy(ctx, 760, 470 - 80 * q, 220 * q, rot=-0.1)
    tag(ctx, "16 FEB 2005 · WICHITA, KANSAS", 420, 140, t, 0.3, size=34)
    letterbox(ctx, 60)

def s02(ctx, t, T):
    vgrad(ctx, (0.05, 0.04, 0.08), (0.01, 0.01, 0.03))
    glow(ctx, 1300, 500, 600, WARM, 0.15 + 0.03 * math.sin(t * 2))
    silueta(ctx, 1300, 1120, 960)
    big_number(ctx, "31 AÑOS", 560, 380, t, 0.4, size=170, col=GOLD, sub="burlándose de la policía", sub_size=40)
    if t > T * 0.55:
        floppy(ctx, 560, 700, 200 * pop(t, T * 0.55), rot=0.12)
        sticker(ctx, "9 DÍAS", 820, 640, t, T * 0.7, style="orange", size=70)

def s03(ctx, t, T):
    archivo(ctx, t)
    q_mark(ctx, 700, 560, t, 340)
    if t > T * 0.35:
        p = pop(t, T * 0.35)
        ctx.save(); ctx.translate(1250, 500); ctx.scale(p, p); newspaper(ctx, 0, 0, 640, "CLASIFICADOS", rot=0.04); ctx.restore()
    sticker(ctx, "UNA TRAMPA", 1250, 800, t, T * 0.7, style="orange", size=70)

def s04(ctx, t, T):
    archivo(ctx, t)
    title(ctx, "CÓMO ATRAPARON A BTK", t, 0.1, y=170, size=96, col=GOLD)
    p1, p2 = pop(t, 1.0), pop(t, 2.4)
    ctx.save(); ctx.translate(600, 560); ctx.scale(p1, p1)
    card_box(ctx, -260, -200, 520, 400, CYAN); floppy(ctx, 0, -20, 220, rot=-0.08); label(ctx, "METADATOS", 0, 150, 48, CYAN, font=LILITA)
    ctx.restore()
    ctx.save(); ctx.translate(1320, 560); ctx.scale(p2, p2)
    card_box(ctx, -260, -200, 520, 400, GOLD); helix(ctx, 0, -20, 260, t, w=70); label(ctx, "ADN", 0, 150, 48, GOLD, font=LILITA)
    ctx.restore()

def s05(ctx, t, T):
    vgrad(ctx, (0.04, 0.04, 0.07), (0.0, 0.0, 0.02))
    for i in range(10):
        a = ease(prog(t, 0.6 + i * 0.25, 1.2 + i * 0.25))
        x = 360 + (i % 5) * 300; y = 420 + (i // 5) * 260
        ctx.save(); ctx.translate(x, y)
        ctx.move_to(0, 60); ctx.line_to(-14, 60); ctx.line_to(-10, -10); ctx.line_to(10, -10); ctx.line_to(14, 60); ctx.close_path()
        ctx.set_source_rgba(0.9, 0.85, 0.75, 0.8 * a); ctx.fill()
        fl = 1 + 0.15 * math.sin(t * 8 + i)
        ctx.move_to(0, -14); ctx.curve_to(16, -30 * fl, 6, -55 * fl, 0, -62 * fl); ctx.curve_to(-6, -55 * fl, -16, -30 * fl, 0, -14)
        ctx.set_source_rgba(1, 0.75, 0.3, a); ctx.fill(); glow(ctx, 0, -40, 50, WARM, 0.35 * a)
        ctx.restore()
    title(ctx, "10 VÍCTIMAS · RESPETO", t, 0.2, y=170, size=72, col=WHITE)

def s06(ctx, t, T):
    noche(ctx, t, lluvia=False, seed=3)
    rrect(ctx, 260, 200, 1400, 200, 20); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    p = ease(prog(t, 0.5, T * 0.7))
    x0, x1 = 360, 1560
    ctx.move_to(x0, 300); ctx.line_to(lerp(x0, x1, p), 300); ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.stroke()
    for xx, yr in ((x0, "1974"), (x1, "1991")):
        ctx.arc(xx, 300, 16, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
        label(ctx, yr, xx, 360, 44, GOLD, font=LILITA)
    tag(ctx, "WICHITA Y ALREDEDORES", 960, 470, t, 1.0, size=34)

def s07(ctx, t, T):
    mesa(ctx, t, (700, 400))
    ctx.save(); ctx.translate(620, 560)
    rrect(ctx, -260, -180, 520, 360, 12); ctx.set_source_rgb(0.30, 0.15, 0.12); ctx.fill()
    ctx.rectangle(-250, -170, 500, 340); ctx.set_source_rgb(0.92, 0.9, 0.82); ctx.fill()
    ctx.move_to(0, -170); ctx.line_to(0, 170); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    p = ease(prog(t, 0.8, 2.2))
    letter(ctx, 620, lerp(560, 400, p), 220, rot=0.08, seed=3)
    tag(ctx, "OCT 1974 · BIBLIOTECA PÚBLICA", 620, 170, t, 0.4, size=32)
    if t > T * 0.55:
        tv_station(ctx, 1450, 900, 0.9, t)
        tag(ctx, "1978 · UNA TELEVISORA", 1450, 170, t, T * 0.55, size=32)

def s08(ctx, t, T):
    archivo(ctx, t)
    label(ctx, "AÑOS 70", 560, 220, 80, GOLD, font=LILITA)
    helix(ctx, 560, 580, 420, t, p=1.0)
    p = ease(prog(t, 1.0, 1.6))
    ctx.move_to(380, 400); ctx.line_to(740, 760); ctx.move_to(740, 400); ctx.line_to(380, 760)
    ctx.set_source_rgba(*RED, p); ctx.set_line_width(22); ctx.stroke()
    if t > T * 0.5:
        year_p = pop(t, T * 0.5)
        ctx.save(); ctx.translate(1350, 540); ctx.scale(year_p, year_p)
        card_box(ctx, -300, -180, 600, 360, CYAN); label(ctx, "1984", 0, -40, 120, CYAN, font=LILITA); label(ctx, "nace la huella genética", 0, 80, 40, WHITE)
        ctx.restore()

def s09(ctx, t, T):
    mesa(ctx, t)
    rnd = random.Random(5)
    for i in range(16):
        d = ease(prog(t, 0.2 + i * 0.08, 0.6 + i * 0.08))
        fp_card(ctx, rnd.uniform(250, 1650), rnd.uniform(250, 800) - (1 - d) * 400, rnd.uniform(-0.4, 0.4), i)
    if t > T * 0.5:
        sticker(ctx, "A MANO", 960, 200, t, T * 0.5, style="orange", size=80)

def s10(ctx, t, T):
    vgrad(ctx, (0.08, 0.12, 0.18), (0.02, 0.04, 0.08))
    for row in range(3):
        ctx.rectangle(260, 300 + row * 220, 1400, 14); ctx.set_source_rgb(0.4, 0.45, 0.55); ctx.fill()
        for k in range(7):
            p = pop(t, 0.3 + (row * 7 + k) * 0.06)
            ctx.save(); ctx.translate(340 + k * 200, 300 + row * 220 - 70); ctx.scale(p, p)
            rrect(ctx, -60, -70, 120, 140, 10); ctx.set_source_rgb(0.85, 0.78, 0.60); ctx.fill()
            ctx.rectangle(-40, -20, 80, 30); ctx.set_source_rgb(*PAPERC); ctx.fill()
            ctx.restore()
    glow(ctx, 960, 540, 500, CYAN, 0.08 + 0.05 * math.sin(t * 2))
    tag(ctx, "MUESTRAS GUARDADAS", 960, 150, t, 0.5, size=40)

def s11(ctx, t, T):
    noche(ctx, t, lluvia=True, seed=9)
    big_number(ctx, "1991", 960, 360, t, 0.3, size=180, col=(0.6, 0.65, 0.75), sub="silencio", sub_size=48)
    p = ease(prog(t, 1.0, T))
    ctx.rectangle(0, 0, 1920, 1080); ctx.set_source_rgba(0.02, 0.03, 0.06, 0.45 * p); ctx.fill()
    sticker(ctx, "CASO FRÍO", 960, 700, t, T * 0.5, style="paper", size=80)

def s12(ctx, t, T):
    mesa(ctx, t)
    p = pop(t, 0.4, 0.6)
    newspaper(ctx, 960, 470, 1100, "CASO BTK: SIN RESOLVER", "30 años después", rot=-0.03, s=p)
    tag(ctx, "ENERO 2004", 300, 140, t, 0.3, size=36)

def s13(ctx, t, T):
    mesa(ctx, t)
    newspaper(ctx, 600, 520, 700, "CASO BTK", rot=-0.06, s=0.8)
    p = ease(prog(t, 0.6, 2.0))
    envelope(ctx, lerp(2200, 1300, p), 460, 420, rot=lerp(0.5, 0.06, p), open_=prog(t, 2.2, 3.0))
    if t > 3.0: letter(ctx, 1300, lerp(460, 330, ease(prog(t, 3.0, 3.8))), 240, rot=-0.05, p=prog(t, 3.0, 5.0), seed=8)
    tag(ctx, "MARZO 2004", 300, 140, t, 0.3, size=36)
    if t > T * 0.7: sticker(ctx, "CASO DE 1986", 1300, 760, t, T * 0.7, style="orange", size=60)

def s14(ctx, t, T):
    noche(ctx, t, lluvia=False, seed=12)
    rnd = random.Random(14)
    for i in range(8):
        p = pop(t, 0.4 + i * 0.45)
        x, y = rnd.uniform(300, 1620), rnd.uniform(320, 760)
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
        if i % 2: envelope(ctx, 0, 0, 220, rot=rnd.uniform(-0.3, 0.3))
        else: letter(ctx, 0, 0, 140, rot=rnd.uniform(-0.3, 0.3), seed=i)
        ctx.restore()
    title(ctx, "BTK VUELVE A ESCRIBIR", t, 0.2, y=150, size=76, col=GOLD)

def s15(ctx, t, T):
    archivo(ctx, t)
    rnd = random.Random(2)
    pts = [(rnd.uniform(400, 1500), rnd.uniform(320, 800)) for _ in range(7)]
    for i in range(len(pts) - 1):
        p = ease(prog(t, 0.5 + i * 0.4, 0.9 + i * 0.4))
        neon_line(ctx, [pts[i], (lerp(pts[i][0], pts[i + 1][0], p), lerp(pts[i][1], pts[i + 1][1], p))], RED, lw=4)
    for i, (x, y) in enumerate(pts):
        letter(ctx, x, y, 110, rot=0.1 * (i % 3 - 1), seed=i)
        ctx.arc(x, y - 70, 10, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    tag(ctx, "MANTENERLO HABLANDO", 960, 160, t, 0.3, size=40)

def s16(ctx, t, T):
    mesa(ctx, t, (960, 380))
    letter(ctx, 640, 470, 360, rot=-0.04, p=prog(t, 0.3, 2.0), seed=21)
    p = pop(t, 2.2)
    ctx.save(); ctx.translate(1300, 470); ctx.scale(p, p); floppy(ctx, 0, 0, 260, rot=0.1); ctx.restore()
    if t > 3: q_mark(ctx, 1520, 300, t, 200, GOLD)
    sticker(ctx, "¿SE PUEDE RASTREAR?", 960, 820, t, T * 0.4, style="orange", size=64)

def s17(ctx, t, T):
    mesa(ctx, t)
    newspaper(ctx, 960, 470, 1100, "CLASIFICADOS", rot=0.02)
    p = pop(t, 1.0)
    ctx.save(); ctx.translate(960, 560); ctx.scale(p, p)
    ctx.rectangle(-330, -90, 660, 180); ctx.set_source_rgb(1, 1, 0.92); ctx.fill()
    ctx.rectangle(-330, -90, 660, 180); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    label(ctx, "Rex, it will be OK", 0, -20, 58, INK, font=LILITA, shadow=False)
    label(ctx, "(Rex, todo estará bien)", 0, 50, 34, (0.35, 0.35, 0.4), shadow=False)
    ctx.restore()
    if t > T * 0.65: sticker(ctx, "MENTIRA", 1450, 260, t, T * 0.65, style="orange", size=86)

def s18(ctx, t, T):
    archivo(ctx, t)
    floppy(ctx, 620, 540, 440, rot=-0.05 + 0.02 * math.sin(t))
    big_number(ctx, "1,44 MB", 1340, 420, t, 0.6, size=150, col=CYAN, sub="3,5 pulgadas", sub_size=40)
    if t > T * 0.5:
        phone(ctx, 1340, 760, 0.35, t)
        label(ctx, "una foto pesa más", 1340, 900 - 50, 32, WHITE)

def s19(ctx, t, T):
    mesa(ctx, t)
    p = ease(prog(t, 0.5, 2.0))
    letter(ctx, 660, 520, 300, rot=-0.05, seed=4)
    envelope(ctx, 1260, 520, 480, rot=0.04)
    ctx.save(); ctx.translate(1380, 420); ctx.rotate(-0.2)
    ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.set_source_rgba(*RED, 0.8 * p); ctx.set_line_width(6); ctx.stroke()
    label(ctx, "2005", 0, 12, 34, RED, font=LILITA, shadow=False)
    ctx.restore()
    for i, s in enumerate(("autor", "computadora", "organización", "fecha")):
        q = pop(t, 2.0 + i * 0.5)
        ctx.save(); ctx.translate(380 + i * 380, 200); ctx.scale(q, q); card_box(ctx, -160, -50, 320, 100, CYAN); label(ctx, s, 0, 12, 40, WHITE, font=LILITA); ctx.restore()
    sticker(ctx, "METADATOS", 960, 820, t, T * 0.6, style="orange", size=72)

def s20(ctx, t, T):
    archivo(ctx, t)
    monitor(ctx, 360, 200, 1200, 600)
    props_window(ctx, 960, 500, t, 0.8, hi=ease(prog(t, T * 0.5, T * 0.6)))
    if t > T * 0.62:
        neon_arrow(ctx, 1600, 640, 1380, 560, RED, lw=10, p=ease(prog(t, T * 0.62, T * 0.7)))
    tag(ctx, "RECREACIÓN", 300, 120, t, 0.3, size=30)

def s21(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    Explicador().draw(ctx, 520, 860, 1.05, t, mood="think" if t < T * 0.5 else "happy", arm_r=40 + 20 * math.sin(t * 3))
    phone(ctx, 1260, 520, 0.75, t)
    p = pop(t, 1.2)
    ctx.save(); ctx.translate(1260, 520); ctx.scale(p, p)
    rrect(ctx, -170, -120, 340, 240, 16); ctx.set_source_rgba(0, 0, 0, 0.75); ctx.fill()
    for i, s in enumerate(("Fecha", "Modelo", "Ubicación")):
        label(ctx, s, -140, -70 + i * 70, 34, CYAN if i == 2 else WHITE, align="l", font=LILITA)
    ctx.restore()
    sticker(ctx, "¿LOS REVISASTE?", 1260, 150, t, 0.6, style="orange", size=64)

def s22(ctx, t, T):
    archivo(ctx, t)
    kansas_map(ctx, 600, 520, 1.0, t, p=prog(t, T * 0.4, T * 0.5))
    p = pop(t, T * 0.45)
    ctx.save(); ctx.translate(1450, 760); ctx.scale(p, p); church(ctx, 0, 0, 0.8); ctx.restore()
    if t > T * 0.65:
        rrect(ctx, 1150, 160, 600, 120, 14); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
        label(ctx, "Presidente del consejo:", 1450, 200, 30, WHITE)
        label(ctx, "Dennis Rader", 1450, 255, 46, GOLD, font=LILITA)

def s23(ctx, t, T):
    vgrad(ctx, (0.12, 0.12, 0.16), (0.04, 0.04, 0.06))
    glow(ctx, 520, 480, 500, WARM, 0.18)
    silueta(ctx, 520, 1120, 900, rim=(0.9, 0.85, 0.7))
    items = ["59 años", "casado, dos hijos", "Fuerza Aérea", "líder scout", "inspector municipal"]
    for i, s in enumerate(items):
        p = pop(t, 0.6 + i * 0.8)
        ctx.save(); ctx.translate(1340, 250 + i * 120); ctx.scale(p, p); card_box(ctx, -300, -45, 600, 90, GOLD, 0.08); label(ctx, s, 0, 14, 42, WHITE, font=LILITA); ctx.restore()

def s24(ctx, t, T):
    archivo(ctx, t)
    props_window(ctx, 640, 480, t, 0.2, hi=1.0)
    p = ease(prog(t, 1.4, 2.0))
    ctx.move_to(260, 760); ctx.line_to(1020, 200); ctx.set_source_rgba(*RED, p); ctx.set_line_width(16); ctx.stroke()
    if t > T * 0.5:
        helix(ctx, 1450, 500, 520, t, w=100)
        label(ctx, "ADN", 1450, 840 - 30, 70, GOLD, font=LILITA)
    sticker(ctx, "NO ES PRUEBA", 640, 820, t, 1.6, style="orange", size=60)

def s25(ctx, t, T):
    archivo(ctx, t)
    rnd = random.Random(1)
    marks = [rnd.randint(0, 1) for _ in range(12)]
    for row, (name, col) in enumerate((("PADRE", GOLD), ("HIJO/A", CYAN))):
        y = 360 + row * 300
        label(ctx, name, 330, y + 10, 46, col, font=LILITA)
        for k in range(12):
            p = pop(t, 0.4 + row * 1.2 + k * 0.06)
            hh = 60 + 70 * ((marks[k] + (k * 7 + row * 3) % 3) % 3)
            shared = k % 2 == 0
            c = (0.95, 0.85, 0.25) if shared and t > T * 0.55 else col
            ctx.save(); ctx.translate(520 + k * 100, y + 60); ctx.scale(1, p)
            ctx.rectangle(-30, -hh if row == 0 or not shared else -hh, 60, hh); ctx.set_source_rgb(*c); ctx.fill(); ctx.restore()
    if t > T * 0.55: sticker(ctx, "LA MITAD COMPARTIDA", 960, 820, t, T * 0.55, style="orange", size=60)

def s26(ctx, t, T):
    mesa(ctx, t)
    p = pop(t, 0.3)
    ctx.save(); ctx.translate(520, 470); ctx.scale(p, p)
    ctx.rectangle(-220, -280, 440, 560); ctx.set_source_rgb(*PAPERC); ctx.fill()
    label(ctx, "ORDEN JUDICIAL", 0, -200, 44, INK, font=LILITA, shadow=False)
    for k in range(8):
        ctx.rectangle(-170, -120 + k * 40, 340, 8); ctx.set_source_rgba(0.2, 0.2, 0.25, 0.5); ctx.fill()
    ctx.arc(110, 200, 60, 0, 2 * math.pi); ctx.set_source_rgba(*RED, 0.7); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    for i, x in enumerate((1180, 1560)):
        q = pop(t, 1.5 + i * 0.6)
        ctx.save(); ctx.translate(x, 470); ctx.scale(q, q)
        rrect(ctx, -40, -170, 80, 300, 30); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.85); ctx.fill()
        rrect(ctx, -46, -200, 92, 50, 10); ctx.set_source_rgb(*(GOLD if i == 0 else CYAN)); ctx.fill()
        label(ctx, "1986" if i == 0 else "familiar", 0, 200, 34, WHITE, font=LILITA)
        ctx.restore()
    if t > T * 0.7:
        neon_line(ctx, [(1220, 470), (1520, 470)], GOLD, lw=6, p=ease(prog(t, T * 0.7, T * 0.8)))
        sticker(ctx, "PARENTESCO", 1370, 300, t, T * 0.78, style="orange", size=64)

def s27(ctx, t, T):
    noche(ctx, t, lluvia=False, seed=5)
    calendar_card(ctx, 520, 500, t, 0.3, "25", "FEBRERO", "2005")
    a = 0.5 + 0.5 * math.sin(t * 9)
    glow(ctx, 1250, 520, 260, (1, 0.15, 0.15), 0.35 * a)
    glow(ctx, 1550, 520, 260, (0.15, 0.35, 1), 0.35 * (1 - a))
    if t > T * 0.6:
        rrect(ctx, 1020, 700, 760, 120, 14); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.fill()
        label(ctx, "BTK HA SIDO DETENIDO", 1400, 775, 52, GOLD, font=LILITA)
    tag(ctx, "PARK CITY, KANSAS", 1400, 160, t, 0.5, size=36)

def s28(ctx, t, T):
    archivo(ctx, t)
    helix(ctx, 700, 520, 520, t, w=100)
    helix(ctx, 1220, 520, 520, t, w=100, col1=GOLD, col2=CYAN)
    if t > T * 0.45:
        label(ctx, "=", 960, 560, 160, WHITE, font=LILITA)
        sticker(ctx, "COINCIDE", 960, 820, t, T * 0.5, style="orange", size=80)

def s29(ctx, t, T):
    vgrad(ctx, (0.14, 0.10, 0.08), (0.04, 0.03, 0.03))
    ctx.rectangle(0, 680, 1920, 400); ctx.set_source_rgb(0.22, 0.13, 0.08); ctx.fill()
    hit = ease(prog(t, T * 0.55, T * 0.6)) * (1 - ease(prog(t, T * 0.6, T * 0.75)))
    gavel(ctx, 520, 560, 1.2, t, hit)
    big_number(ctx, "10", 1300, 300, t, 0.6, size=170, col=GOLD, sub="cadenas perpetuas consecutivas", sub_size=38)
    big_number(ctx, "175 AÑOS", 1300, 620, t, 2.6, size=120, col=WHITE, sub="mínimo, sin libertad condicional", sub_size=34)
    tag(ctx, "18 AGO 2005", 300, 140, t, 0.3, size=36)

def s30(ctx, t, T):
    vgrad(ctx, (0.08, 0.08, 0.10), (0.02, 0.02, 0.03))
    for i in range(6):
        a = ease(prog(t, 0.3 + i * 0.3, 1.0 + i * 0.3))
        x = 300 + i * 260
        ctx.save(); ctx.translate(x, 800)
        ctx.arc(0, -260, 55, 0, 2 * math.pi); ctx.rectangle(-80, -200, 160, 220)
        ctx.set_source_rgba(0.25, 0.26, 0.32, a); ctx.fill(); ctx.restore()
    glow(ctx, 960, 300, 600, WARM, 0.12)
    tag(ctx, "PRISIÓN DE EL DORADO, KANSAS", 960, 160, t, T * 0.6, size=36)

def s31(ctx, t, T):
    archivo(ctx, t)
    big_number(ctx, "31 AÑOS", 560, 400, t, 0.4, size=150, col=WHITE, sub="sin ser atrapado", sub_size=40)
    p = pop(t, T * 0.45)
    ctx.save(); ctx.translate(1350, 480); ctx.scale(p, p)
    glow(ctx, 0, 0, 300, (0.6, 0.4, 1.0), 0.35); floppy(ctx, 0, 0, 340, rot=0.08)
    ctx.restore()
    if t > T * 0.5: label(ctx, "vs", 960, 470, 90, GOLD, font=LILITA)
    sticker(ctx, "1 ARCHIVO BORRADO", 1350, 800, t, T * 0.6, style="orange", size=56)

def s32(ctx, t, T):
    vgrad(ctx, (0.08, 0.12, 0.18), (0.02, 0.04, 0.08))
    for k in range(7):
        ctx.save(); ctx.translate(380 + k * 200, 520)
        rrect(ctx, -60, -70, 120, 140, 10); ctx.set_source_rgb(0.85, 0.78, 0.60); ctx.fill(); ctx.restore()
    p = ease(prog(t, 1.0, 3.0))
    glow(ctx, 980, 520, 120 + 300 * p, CYAN, 0.35 * p)
    helix(ctx, 980, 520, 380 * p + 1, t, w=70, p=p)
    sticker(ctx, "LLEGÓ TARDE, PERO LLEGÓ", 960, 200, t, T * 0.55, style="orange", size=60)

def s33(ctx, t, T):
    noche(ctx, t)
    tv_station(ctx, 1500, 1000, 1.0, t)
    envelope(ctx, 700, 560, 380, rot=-0.08, open_=1)
    p = pop(t, 0.8)
    glow(ctx, 700, 420, 240 * p, (0.6, 0.4, 1.0), 0.35)
    floppy(ctx, 700, 400, 200 * p, rot=-0.1, label_txt="Dennis" if t > T * 0.5 else None)
    tag(ctx, "16 FEB 2005", 420, 140, t, 0.3, size=34)
    letterbox(ctx, 60)

def s34(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    phone(ctx, 600, 540, 1.0, t)
    for i, (k, v) in enumerate((("Fecha", "28/12/2026 · 14:32"), ("Modelo", "tu teléfono"), ("Ubicación", "lat., long."), ("Autor", "tu nombre"))):
        p = pop(t, 0.6 + i * 0.7)
        ctx.save(); ctx.translate(1350, 280 + i * 150); ctx.scale(p, p)
        card_box(ctx, -320, -55, 640, 110, CYAN if i != 2 else RED, 0.1)
        label(ctx, k, -290, 14, 38, WHITE, align="l", font=LILITA); label(ctx, v, 290, 14, 32, CYAN, align="r")
        ctx.restore()

def s35(ctx, t, T):
    archivo(ctx, t)
    monitor(ctx, 360, 200, 1200, 600)
    p = pop(t, 0.4)
    ctx.save(); ctx.translate(960, 500); ctx.scale(p, p)
    rrect(ctx, -380, -230, 760, 460, 12); ctx.set_source_rgb(0.95, 0.96, 0.98); ctx.fill()
    for i, s in enumerate(("Clic derecho", "Propiedades", "Detalles", "Quitar propiedades e información personal")):
        q = ease(prog(t, 1.0 + i * 0.8, 1.4 + i * 0.8))
        rrect(ctx, -350, -190 + i * 105, 700, 80, 10); ctx.set_source_rgba(0.2, 0.36, 0.66, 0.15 + 0.6 * q); ctx.fill()
        label(ctx, f"{i + 1}. {s}", -330, -140 + i * 105, 34 if i < 3 else 28, INK, align="l", font=LILITA, shadow=False)
    ctx.restore()
    tag(ctx, "WINDOWS", 300, 130, t, 0.3, size=34)

def s36(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    newspaper(ctx, 600, 480, 640, "CLASIFICADOS", rot=-0.04)
    label(ctx, "Rex, it will be OK", 600, 600, 40, INK, font=LILITA, shadow=False)
    Explicador().draw(ctx, 1400, 860, 1.05, t, mood="think", arm_r=50 + 20 * math.sin(t * 3))
    for i, (s, c) in enumerate((("BIEN HECHO", (0.3, 0.85, 0.45)), ("HAY LÍMITES", RED))):
        p = pop(t, 1.5 + i * 0.8)
        ctx.save(); ctx.translate(1420 + (i * 2 - 1) * 210, 220); ctx.scale(p, p)
        card_box(ctx, -190, -55, 380, 110, c, 0.15); label(ctx, s, 0, 16, 44, c, font=LILITA); ctx.restore()
    sticker(ctx, "¿TÚ QUÉ OPINAS?", 960, 820, t, T * 0.5, style="orange", size=62)

def s37(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    Explicador().draw(ctx, 520, 860, 1.05, t, mood="happy", arm_r=60 + 25 * math.sin(t * 4))
    for i, s in enumerate(("LIKE", "SUSCRÍBETE", "COMPARTE")):
        p = pop(t, 0.5 + i * 0.6)
        ctx.save(); ctx.translate(1300, 300 + i * 190); ctx.scale(p, p)
        card_box(ctx, -260, -65, 520, 130, GOLD if i == 1 else CYAN, 0.15); label(ctx, s, 0, 20, 60, WHITE, font=LILITA); ctx.restore()


SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
