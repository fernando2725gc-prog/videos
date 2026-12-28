# El código del Zodiaco (casos reales K02, acabado cine + kit 3D Fluent Emoji MIT)
# Sobriedad: nada de los ataques; velas y nombres de las víctimas adultas; la criptografía es la protagonista.
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *
from miniatura import silueta
from estilo3d import icon, pop_icon, float_icon, rol, Guia

_sticker, _tag = sticker, tag
def sticker(ctx, s, x, y, *a, **k): return _sticker(ctx, s, x, min(y, 850), *a, **k)
def tag(ctx, s, x, y, *a, **k): return _tag(ctx, s, x, min(y, 900), *a, **k)

INK = (0.03, 0.03, 0.06); PAPERC = (0.95, 0.93, 0.86); RED = (0.92, 0.20, 0.18)
WARM = (1.0, 0.72, 0.35); GREEN = (0.30, 0.85, 0.45); VIOLET = (0.6, 0.45, 1.0)
G = Guia()

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def title(ctx, s, t, t0=0.1, y=110, size=64, col=WHITE):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(0, (1 - p) * -30); label(ctx, s, 960, y, size, col, font=LILITA); ctx.restore()

def cam(ctx, t, T, z0=1.0, z1=1.06, cx=960, cy=540):
    z = lerp(z0, z1, ease(prog(t, 0, T)))
    ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)

# ------------------------------------------------------------------ fondos
def noche(ctx, t, lluvia=False, seed=7):
    night_sky(ctx, t, seed=seed); skyline(ctx, t, seed=seed)
    if lluvia: rain(ctx, t, n=150, alpha=0.2)

def archivo(ctx, t, col=(0.3, 0.5, 0.8)):
    vgrad(ctx, (0.05, 0.07, 0.13), (0.01, 0.02, 0.04)); blueprint(ctx, t, grid=80, col=col)

def mesa(ctx, t, foco=(960, 420)):
    vgrad(ctx, (0.10, 0.08, 0.10), (0.03, 0.03, 0.05)); glow(ctx, foco[0], foco[1], 700, WARM, 0.18)
    ctx.rectangle(0, 700, 1920, 380); ctx.set_source_rgba(0.16, 0.10, 0.07, 0.9); ctx.fill()
    for k in range(9):
        ctx.move_to(0, 720 + k * 42); ctx.line_to(1920, 712 + k * 44); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3); ctx.stroke()

def calido(ctx, t):
    vgrad(ctx, (0.16, 0.12, 0.22), (0.04, 0.03, 0.07)); glow(ctx, 960, 420, 800, WARM, 0.12)

# ------------------------------------------------------------------ símbolos y códigos (genéricos, no copia del original)
def zsym(ctx, k, x, y, s, col=INK, lw=None):
    ctx.save(); ctx.new_path(); ctx.translate(x, y); ctx.set_source_rgb(*col); ctx.set_line_width(lw or max(2, s * 0.12))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); k %= 18; h = s * 0.42
    if k == 0: ctx.move_to(-h, h); ctx.line_to(0, -h); ctx.line_to(h, h); ctx.close_path(); ctx.stroke()
    elif k == 1: ctx.arc(0, 0, h, 0, 2 * math.pi); ctx.stroke()
    elif k == 2: ctx.arc(0, 0, h, 0, 2 * math.pi); ctx.stroke(); ctx.move_to(-h, 0); ctx.line_to(h, 0); ctx.move_to(0, -h); ctx.line_to(0, h); ctx.stroke()
    elif k == 3: ctx.rectangle(-h, -h, 2 * h, 2 * h); ctx.stroke()
    elif k == 4: ctx.rectangle(-h, -h, 2 * h, 2 * h); ctx.fill()
    elif k == 5: ctx.move_to(-h, -h); ctx.line_to(0, h); ctx.line_to(h, -h); ctx.close_path(); ctx.fill()
    elif k == 6: ctx.arc(0, 0, h * 0.7, 0, 2 * math.pi); ctx.fill()
    elif k == 7: ctx.move_to(-h, -h); ctx.line_to(h, h); ctx.move_to(h, -h); ctx.line_to(-h, h); ctx.stroke()
    elif k == 8: ctx.move_to(-h, -h); ctx.line_to(-h, h); ctx.line_to(h, h); ctx.stroke()
    elif k == 9: ctx.move_to(-h, h); ctx.line_to(-h, -h); ctx.line_to(h, -h); ctx.line_to(h, h); ctx.stroke()
    elif k == 10: ctx.arc(0, 0, h, 0.3, 2 * math.pi - 0.3); ctx.stroke()
    elif k == 11: ctx.move_to(0, -h); ctx.line_to(h, 0); ctx.line_to(0, h); ctx.line_to(-h, 0); ctx.close_path(); ctx.stroke()
    elif k == 12: ctx.move_to(-h, 0); ctx.line_to(h, 0); ctx.move_to(-h * 0.6, -h); ctx.line_to(-h * 0.6, h); ctx.move_to(h * 0.6, -h); ctx.line_to(h * 0.6, h); ctx.stroke()
    else:
        ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(s)
        ch = "AKREPLZNBFDJ"[k - 13]; ext = ctx.text_extents(ch)
        if k % 2: ctx.scale(-1, 1)
        ctx.move_to(-ext.width / 2 - ext.x_bearing, ext.height / 2); ctx.show_text(ch)
    ctx.restore()

def cipher_grid(ctx, x, y, cols, rows, cell, t, seed=1, p=1.0, paper=True, col=INK, hl=None, hl_col=RED, plain=None):
    rnd = random.Random(seed); n = int(cols * rows * p)
    if paper:
        rrect(ctx, x - 24 + 10, y - 24 + 14, cols * cell + 48, rows * cell + 48, 8); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
        rrect(ctx, x - 24, y - 24, cols * cell + 48, rows * cell + 48, 8); ctx.set_source_rgb(*PAPERC); ctx.fill()
    for i in range(cols * rows):
        k = rnd.randrange(30)
        if i >= n: continue
        cx = x + (i % cols) * cell + cell / 2; cy = y + (i // cols) * cell + cell / 2
        if hl and i in hl:
            rrect(ctx, cx - cell * 0.48, cy - cell * 0.48, cell * 0.96, cell * 0.96, 4); ctx.set_source_rgba(*hl_col, 0.35); ctx.fill()
        if plain and i in plain:
            label(ctx, plain[i], cx, cy + cell * 0.28, cell * 0.8, (0.1, 0.45, 0.2), font=LILITA, shadow=False)
        else:
            zsym(ctx, k, cx, cy, cell * 0.62, col)

def zodiac_mark(ctx, x, y, r, col=WHITE, a=1.0, lw=10):
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*col, a); ctx.set_line_width(lw)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(x - r * 1.25, y); ctx.line_to(x + r * 1.25, y); ctx.move_to(x, y - r * 1.25); ctx.line_to(x, y + r * 1.25); ctx.stroke()
    ctx.restore()

def newspaper(ctx, x, y, w, name, head="", rot=0.0, s=1.0, grid=False):
    h = w * 0.72
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-w / 2 + 10, -h / 2 + 14, w, h); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgb(0.92, 0.90, 0.84); ctx.fill()
    label(ctx, name, 0, -h / 2 + w * 0.08, w * 0.06, INK, font=LILITA, shadow=False)
    ctx.rectangle(-w * 0.45, -h / 2 + w * 0.11, w * 0.9, 4); ctx.set_source_rgb(*INK); ctx.fill()
    if head: label(ctx, head, 0, -h / 2 + w * 0.2, w * 0.07, INK, font=LILITA, shadow=False)
    if grid: cipher_grid(ctx, -w * 0.4, -h / 2 + w * 0.26, 17, 5, w * 0.8 / 17, 0, seed=hash(name) % 99, paper=False)
    else:
        for c2 in range(3):
            for k in range(7):
                ctx.rectangle(-w * 0.45 + c2 * w * 0.31, -h / 2 + w * 0.3 + k * w * 0.04, w * 0.27, w * 0.012); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.35); ctx.fill()
    ctx.restore()

def letter(ctx, x, y, w, rot=0.0, lines=9, p=1.0, seed=1, sym=False):
    h = w * 1.3; rnd = random.Random(seed)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-w / 2 + 8, -h / 2 + 12, w, h); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgb(*PAPERC); ctx.fill()
    if sym: cipher_grid(ctx, -w * 0.42, -h * 0.42, 8, 11, w * 0.84 / 8, 0, seed=seed, p=p, paper=False)
    else:
        for k in range(int(lines * p)):
            ctx.rectangle(-w * 0.4, -h * 0.4 + k * h * 0.085, w * rnd.uniform(0.5, 0.8), 6); ctx.set_source_rgba(0.1, 0.1, 0.15, 0.75); ctx.fill()
    ctx.restore()

def calendar_card(ctx, x, y, t, t0, day, month, year, col=RED, s=1.0):
    p = pop(t, t0) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    rrect(ctx, -170, -190, 340, 380, 20); ctx.set_source_rgb(*PAPERC); ctx.fill()
    rrect(ctx, -170, -190, 340, 100, 20); ctx.set_source_rgb(*col); ctx.fill()
    label(ctx, month, 0, -140, 50, WHITE, font=LILITA, shadow=False)
    label(ctx, day, 0, 10, 150, INK, font=LILITA, shadow=False)
    label(ctx, year, 0, 130, 44, (0.35, 0.35, 0.4), font=LILITA, shadow=False)
    ctx.restore()

def card_box(ctx, x, y, w, h, col=CYAN, a=0.12):
    rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*col, a); ctx.fill(); neon_rect(ctx, x, y, w, h, col, lw=3)

def caja(ctx, cx, cy, w, h, t, t0, txt, col=CYAN, size=48, ic=None):
    p = pop(t, t0)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(p, p)
    card_box(ctx, -w / 2, -h / 2, w, h, col, 0.15)
    if ic: icon(ctx, ic, -w / 2 + 70, 0, 90); label(ctx, txt, 40, size * 0.35, size, WHITE, font=LILITA)
    else: label(ctx, txt, 0, size * 0.35, size, WHITE, font=LILITA)
    ctx.restore()

# mapa esquemático de la bahía de San Francisco (no a escala)
PLACES = {"SAN FRANCISCO": (560, 700), "VALLEJO": (820, 420), "BENICIA": (960, 470), "LAGO BERRYESSA": (900, 170), "SALINAS": (720, 1000)}
def bay_map(ctx, x, y, s, t, pins=(), p=1.0, line=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(300, -50); ctx.line_to(420, 300); ctx.line_to(470, 560); ctx.line_to(520, 760); ctx.line_to(600, 1000); ctx.line_to(250, 1100); ctx.line_to(0, 1100); ctx.line_to(0, -50); ctx.close_path()
    ctx.set_source_rgba(0.10, 0.25, 0.45, 0.85); ctx.fill()
    ctx.move_to(520, 640); ctx.curve_to(700, 600, 640, 500, 760, 470); ctx.curve_to(900, 440, 1000, 520, 1100, 470)
    ctx.curve_to(980, 560, 760, 560, 700, 760); ctx.curve_to(650, 820, 560, 740, 520, 640)
    ctx.set_source_rgba(0.10, 0.25, 0.45, 0.85); ctx.fill()
    ctx.restore()
    for i, nm in enumerate(pins):
        px, py = PLACES[nm]; X, Y = x + px * s, y + py * s
        q = pop(t, 0.4 + i * 0.5)
        icon(ctx, "round_pushpin", X, Y - 30 * q, 70 * q)
        if q > 0.5: label(ctx, nm, X, Y + 46, 30, WHITE, font=LILITA)
    if line:
        pts = [(x + PLACES[n][0] * s, y + PLACES[n][1] * s) for n in line]
        neon_line(ctx, pts, RED, lw=4, p=p)

def candle_row(ctx, t, names, y=520):
    n = len(names)
    for i, (nm, sub) in enumerate(names):
        a = ease(prog(t, 0.5 + i * 0.5, 1.2 + i * 0.5)); x = 960 + (i - (n - 1) / 2) * 420
        glow(ctx, x, y - 30, 160, WARM, 0.25 * a)
        icon(ctx, "candle", x, y, 170, alpha=a)
        if a > 0.3:
            label(ctx, nm, x, y + 150, 40, WHITE, font=LILITA); label(ctx, sub, x, y + 196, 28, (0.8, 0.8, 0.85))

def freq_chart(ctx, x, y, t, t0, letters="ETAOINSHRDLU", vals=(12.7, 9.1, 8.2, 7.5, 7.0, 6.7, 6.3, 6.1, 6.0, 4.3, 4.0, 2.8), hl=0, w=70, H=380):
    for i, (L, v) in enumerate(zip(letters, vals)):
        p = ease(prog(t, t0 + i * 0.08, t0 + 0.6 + i * 0.08)); h = H * v / 12.7 * p
        col = GOLD if i == hl else CYAN
        rrect(ctx, x + i * (w + 14), y - h, w, h, 8); ctx.set_source_rgba(*col, 0.85); ctx.fill()
        label(ctx, L, x + i * (w + 14) + w / 2, y + 50, 40, WHITE, font=LILITA)

def world(ctx, t, pins):
    archivo(ctx, t, col=(0.25, 0.45, 0.7))
    icon(ctx, "world_map", 960, 390, 720, alpha=0.95, shadow=False)
    for i, (x, y, nm, ic, who) in enumerate(pins):
        q = pop(t, 0.6 + i * 0.7)
        icon(ctx, "round_pushpin", x, y - 20 * q, 70 * q)
        X = 420 + i * 540
        if q > 0.4:
            neon_line(ctx, [(x, y), (X, 690)], GOLD, lw=2, p=ease(prog(t, 0.8 + i * 0.7, 1.4 + i * 0.7)))
            icon(ctx, ic, X - 150, 760, 120 * q); label(ctx, who, X + 40, 760, 38, WHITE, font=LILITA); label(ctx, nm, X + 40, 806, 30, GOLD, font=LILITA)

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    noche(ctx, t)
    for i, nm in enumerate(("CHRONICLE", "EXAMINER", "TIMES-HERALD")):
        p = ease(prog(t, 0.5 + i * 0.8, 1.6 + i * 0.8))
        x = lerp(-300, 520 + i * 440, p); y = lerp(200, 520 + (i % 2) * 60, p)
        icon(ctx, "envelope", x, y, 260, rot=lerp(-0.6, (i - 1) * 0.08, p))
        if p > 0.95: label(ctx, nm, x, y + 160, 36, GOLD, font=LILITA)
    if t > T * 0.62:
        q = pop(t, T * 0.62, 0.6)
        ctx.save(); ctx.translate(960, 600); ctx.scale(q, q); ctx.rotate(-0.04)
        cipher_grid(ctx, -300, -140, 12, 5, 50, t, seed=3); ctx.restore()
    tag(ctx, "1 AGO 1969 · SAN FRANCISCO", 400, 140, t, 0.3, size=34)
    letterbox(ctx, 60)

def s02(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.08)
    for i in range(3):
        p = pop(t, 0.3 + i * 0.4)
        ctx.save(); ctx.translate(380 + i * 330, 470); ctx.scale(p, p); ctx.rotate((i - 1) * 0.05)
        cipher_grid(ctx, -140, -150, 6, 7, 46, t, seed=10 + i); ctx.restore()
    big_number(ctx, "408", 1500, 400, t, 1.4, size=200, col=GOLD, sub="símbolos", sub_size=44)
    if t > T * 0.6:
        pop_icon(ctx, "desktop_computer", 1500, 720, 200, t, T * 0.6, glow=CYAN)
        sticker(ctx, "51 AÑOS", 1240, 780, t, T * 0.7, style="orange", size=66)

def s03(ctx, t, T):
    archivo(ctx, t)
    cipher_grid(ctx, 180, 260, 9, 9, 52, t, seed=40, hl={i for i in range(81) if (i % 9 + i // 9) % 5 == 0})
    pop_icon(ctx, "magnifying_glass_tilted_left", 1300, 420, 330, t, 0.8, glow=GOLD)
    float_icon(ctx, "locked", 1560, 720, 160, t)
    sticker(ctx, "EL TRUCO", 1300, 760, t, T * 0.4, style="orange", size=70)
    if t > T * 0.7: stamp(ctx, "ABIERTO", 1560, 300, t, T * 0.7, size=70)

def s04(ctx, t, T):
    archivo(ctx, t)
    title(ctx, "EL CÓDIGO DEL ZODIACO", t, 0.1, y=170, size=96, col=GOLD)
    zodiac_mark(ctx, 960, 560, 150 * pop(t, 0.6), WHITE, 0.85, lw=14)
    caja(ctx, 500, 560, 420, 140, t, 1.4, "CRIPTOGRAFÍA", CYAN, 50, None)
    caja(ctx, 1420, 560, 420, 140, t, 2.2, "INVESTIGACIÓN", GOLD, 50, None)
    pop_icon(ctx, "key", 500, 400, 120, t, 1.6); pop_icon(ctx, "detective", 1420, 400, 130, t, 2.4)

def s05(ctx, t, T):
    vgrad(ctx, (0.04, 0.04, 0.07), (0.0, 0.0, 0.02))
    for i in range(7):
        a = ease(prog(t, 0.6 + i * 0.3, 1.3 + i * 0.3)); x = 420 + i * 180
        glow(ctx, x, 470, 110, WARM, 0.22 * a); icon(ctx, "candle", x, 500, 130 if i < 5 else 110, alpha=a)
    if t > 3: label(ctx, "5 VIDAS · 2 SOBREVIVIENTES", 960, 720, 54, WHITE, font=LILITA)
    sticker(ctx, "CON RESPETO", 960, 230, t, T * 0.5, style="paper", size=62)

def s06(ctx, t, T):
    noche(ctx, t, seed=4)
    bay_map(ctx, 200, 120, 0.72, t, pins=("BENICIA",))
    calendar_card(ctx, 1450, 450, t, 0.8, "20", "DICIEMBRE", "1968")
    if t > T * 0.5:
        glow(ctx, 1000, 760, 140, WARM, 0.25); icon(ctx, "candle", 1000, 780, 120)
    tag(ctx, "LAGO HERMAN · BENICIA", 420, 140, t, 0.3, size=34)

def s07(ctx, t, T):
    vgrad(ctx, (0.06, 0.05, 0.10), (0.01, 0.01, 0.03))
    tag(ctx, "4 JUL 1969 · BLUE ROCK SPRINGS, VALLEJO", 520, 140, t, 0.3, size=34)
    candle_row(ctx, t, [("Darlene Ferrin", "22 años"), ("Michael Mageau", "19 años · sobrevivió")], y=520)

def s08(ctx, t, T):
    noche(ctx, t, seed=9); cam(ctx, t, T, 1.0, 1.06)
    pop_icon(ctx, "telephone_receiver", 640, 460, 300, t, 0.4, glow=RED)
    for k in range(3):
        r = 120 + ((t * 120 + k * 60) % 180); a = max(0, 1 - (r - 120) / 180)
        ctx.arc(640, 460, r, -0.8, 0.8); ctx.set_source_rgba(1, 0.4, 0.3, 0.6 * a); ctx.set_line_width(6); ctx.stroke()
    pop_icon(ctx, "police_car_light", 1350, 380, 200, t, 1.2, glow=RED)
    if t > T * 0.55: label(ctx, "UNA VOZ… SIN NOMBRE", 1350, 640, 56, WHITE, font=LILITA)
    tag(ctx, "POLICÍA DE VALLEJO", 1350, 160, t, 0.6, size=34)

def s09(ctx, t, T):
    mesa(ctx, t)
    for i, nm in enumerate(("CHRONICLE", "EXAMINER", "TIMES-HERALD")):
        p = pop(t, 0.4 + i * 0.6)
        ctx.save(); ctx.translate(430 + i * 530, 460); ctx.scale(p, p)
        newspaper(ctx, 0, 0, 440, nm, rot=(i - 1) * 0.05, grid=True); ctx.restore()
    if t > T * 0.6: stamp(ctx, "EN PORTADA", 960, 780, t, T * 0.6, size=80)

def s10(ctx, t, T):
    calido(ctx, t)
    newspaper(ctx, 640, 470, 640, "SAN FRANCISCO CHRONICLE", "2 DE AGOSTO DE 1969", rot=-0.04, grid=True)
    for i in range(6):
        float_icon(ctx, ("pencil", "memo", "thinking_face", "spiral_notepad", "face_with_monocle", "pencil")[i], 1180 + (i % 3) * 220, 330 + (i // 3) * 260, 140, t, phase=i)
    if t > T * 0.6: pop_icon(ctx, "shield", 1700, 760, 140, t, T * 0.6); tag(ctx, "FBI", 1700, 870, t, T * 0.65, size=34)
    sticker(ctx, "MILES LO INTENTAN", 640, 820, t, T * 0.35, style="orange", size=56)

def s11(ctx, t, T):
    archivo(ctx, t)
    G.draw(ctx, 300, 640, 1.0, t, mood="think", arm_r=60 + 15 * math.sin(t * 3))
    for i, L in enumerate("ABCDEF"):
        p = pop(t, 0.6 + i * 0.35); x = 700 + i * 190
        ctx.save(); ctx.translate(x, 0); ctx.scale(p, p)
        card_box(ctx, -70, 300, 140, 120, CYAN, 0.12); label(ctx, L, 0, 385, 80, WHITE, font=LILITA)
        neon_arrow(ctx, 0, 440, 0, 520, GOLD, lw=4, p=ease(prog(t, 1.2 + i * 0.35, 1.6 + i * 0.35)))
        card_box(ctx, -70, 540, 140, 120, GOLD, 0.12); zsym(ctx, i * 3, 0, 600, 70, WHITE, lw=7)
        ctx.restore()
    sticker(ctx, "SUSTITUCIÓN", 1170, 230, t, T * 0.5, style="orange", size=62)

def s12(ctx, t, T):
    archivo(ctx, t)
    title(ctx, "LETRAS MÁS USADAS EN INGLÉS", t, 0.1, y=150, size=60, col=WHITE)
    freq_chart(ctx, 420, 720, t, 0.6)
    if t > T * 0.55: pop_icon(ctx, "magnifying_glass_tilted_left", 470, 300, 160, t, T * 0.55, glow=GOLD)
    sticker(ctx, "LA E DELATA", 1450, 300, t, T * 0.6, style="orange", size=60)

def s13(ctx, t, T):
    archivo(ctx, t)
    G.draw(ctx, 1600, 640, 1.0, t, mood="surprised", arm_l=-60, arm_r=30, flip=True)
    p = pop(t, 0.4); ctx.save(); ctx.translate(380, 520); ctx.scale(p, p)
    card_box(ctx, -110, -110, 220, 220, GOLD, 0.15); label(ctx, "E", 0, 50, 160, GOLD, font=LILITA); ctx.restore()
    for i in range(5):
        q = ease(prog(t, 1.0 + i * 0.3, 1.5 + i * 0.3)); y = 260 + i * 130
        neon_line(ctx, [(500, 520), (860, y)], GOLD, lw=3, p=q)
        if q > 0.9: ctx.save(); card_box(ctx, 870, y - 50, 100, 100, CYAN, 0.12); zsym(ctx, (1, 4, 7, 11, 15)[i], 920, y, 64, WHITE, lw=6); ctx.restore()
    sticker(ctx, "HOMOFÓNICA", 1180, 820, t, T * 0.55, style="orange", size=60)

def s14(ctx, t, T):
    calido(ctx, t)
    bay_map(ctx, 100, 40, 0.75, t, pins=("SAN FRANCISCO", "SALINAS"))
    p = pop(t, 1.0); ctx.save(); ctx.translate(1350, 470); ctx.scale(p, p)
    rrect(ctx, -330, -230, 660, 460, 30); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
    icon(ctx, "man", -130, -30, 260); icon(ctx, "woman", 130, -30, 260)
    label(ctx, "Donald y Bettye Harden", 0, 190, 44, GOLD, font=LILITA); ctx.restore()
    sticker(ctx, "NO ERAN EXPERTOS", 1350, 820, t, T * 0.55, style="orange", size=56)

def s15(ctx, t, T):
    archivo(ctx, t)
    float_icon(ctx, "light_bulb", 1600, 250, 200, t, glow=GOLD)
    cipher_grid(ctx, 260, 300, 12, 6, 70, t, seed=21, hl={30, 31, 32, 33} if t > T * 0.45 else None)
    if t > T * 0.6:
        for i, L in enumerate("KILL"):
            card_box(ctx, 260 + (30 + i) % 12 * 70, 300 + 2 * 70 - 130, 70, 70, GREEN, 0.25)
            label(ctx, L, 260 + (30 + i) % 12 * 70 + 35, 300 + 2 * 70 - 72, 56, GREEN, font=LILITA)
    sticker(ctx, "LA PALABRA CLAVE", 1500, 760, t, T * 0.4, style="orange", size=56)

def s16(ctx, t, T):
    archivo(ctx, t)
    plain = {i: "THEWORDSAPPEAR"[i % 14] for i in range(int(72 * ease(prog(t, 0.8, T * 0.7))))}
    cipher_grid(ctx, 260, 280, 12, 6, 70, t, seed=21, plain=plain)
    calendar_card(ctx, 1550, 450, t, 0.4, "< 7", "DÍAS", "AGOSTO 1969", col=GREEN)
    if t > T * 0.65: stamp(ctx, "RESUELTO", 700, 820, t, T * 0.65, size=80, color=GREEN)

def s17(ctx, t, T):
    mesa(ctx, t)
    letter(ctx, 640, 420, 420, rot=-0.05, lines=11)
    for i, w in enumerate(("FORREST", "ANAMAL", "EXPERENCE")):
        p = pop(t, 1.0 + i * 0.5); ctx.save(); ctx.translate(1300, 250 + i * 150); ctx.scale(p, p)
        card_box(ctx, -200, -50, 400, 100, RED, 0.18); label(ctx, w, 0, 18, 50, WHITE, font=LILITA); ctx.restore()
    if t > T * 0.6: pop_icon(ctx, "prohibited", 640, 420, 260, t, T * 0.6); sticker(ctx, "SIN NOMBRE", 640, 800, t, T * 0.65, style="orange", size=66)

def s18(ctx, t, T):
    archivo(ctx, t)
    p = pop(t, 0.3); zodiac_mark(ctx, 600, 480, 170 * p, WHITE, 0.95, lw=16)
    glow(ctx, 600, 480, 300, VIOLET, 0.25)
    float_icon(ctx, "thinking_face", 1350, 330, 200, t)
    if t > T * 0.5:
        label(ctx, "\"EL ZODIACO\"", 1350, 620, 90, GOLD, font=LILITA)
    tag(ctx, "AGOSTO 1969 · NUEVA CARTA", 600, 160, t, 0.5, size=34)

def s19(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.10), (0.01, 0.01, 0.03))
    tag(ctx, "27 SEP 1969 · LAGO BERRYESSA, NAPA", 520, 140, t, 0.3, size=34)
    candle_row(ctx, t, [("Cecelia Shepard", "22 años"), ("Bryan Hartnell", "20 años · sobrevivió")], y=520)

def s20(ctx, t, T):
    noche(ctx, t, seed=12, lluvia=True)
    tag(ctx, "11 OCT 1969 · PRESIDIO HEIGHTS, S. F.", 520, 140, t, 0.3, size=34)
    glow(ctx, 600, 520, 180, WARM, 0.25); icon(ctx, "candle", 600, 540, 170)
    label(ctx, "Paul Stine", 600, 690, 44, WHITE, font=LILITA); label(ctx, "29 años · taxista", 600, 736, 30, (0.85, 0.85, 0.9))
    pop_icon(ctx, "incoming_envelope", 1350, 460, 260, t, T * 0.4)
    if t > T * 0.65: stamp(ctx, "MISMO AUTOR", 1350, 720, t, T * 0.65, size=70)

def s21(ctx, t, T):
    archivo(ctx, t)
    bay_map(ctx, 60, 60, 0.82, t, pins=("SAN FRANCISCO", "VALLEJO", "BENICIA", "LAGO BERRYESSA"))
    p = pop(t, 0.6); ctx.save(); ctx.translate(1450, 420); ctx.scale(p, p)
    rrect(ctx, -190, -230, 380, 460, 20); ctx.set_source_rgb(*PAPERC); ctx.fill()
    silueta(ctx, 0, 230, 420, col=(0.25, 0.25, 0.3), rim_a=0.0); label(ctx, "RETRATO HABLADO", 0, -190, 30, INK, font=LILITA, shadow=False)
    ctx.restore()
    sticker(ctx, "4 POLICÍAS", 1450, 790, t, T * 0.55, style="orange", size=62)

def s22(ctx, t, T):
    mesa(ctx, t); cam(ctx, t, T, 1.0, 1.08, 960, 460)
    p = ease(prog(t, 0.3, 1.4))
    ctx.save(); ctx.translate(960, lerp(-400, 440, p)); ctx.rotate(lerp(0.3, -0.02, p))
    cipher_grid(ctx, -17 * 19, -20 * 19 / 2 - 20, 17, 20, 38, t, seed=340, p=1.0); ctx.restore()
    big_number(ctx, "340", 1620, 400, t, 1.6, size=170, col=GOLD, sub="símbolos", sub_size=40)
    tag(ctx, "8 NOV 1969 · TARJETA AL CHRONICLE", 470, 140, t, 0.4, size=32)

def s23(ctx, t, T):
    archivo(ctx, t)
    cipher_grid(ctx, 200, 230, 12, 9, 54, t, seed=340)
    pop_icon(ctx, "key", 1250, 330, 170, t, 0.5)
    if t > T * 0.35: pop_icon(ctx, "cross_mark", 1250, 330, 150, t, T * 0.35)
    yrs = int(lerp(1969, 2020, ease(prog(t, T * 0.45, T * 0.95))))
    if t > T * 0.45: label(ctx, str(yrs), 1450, 640, 150, GOLD, font=LILITA)
    pop_icon(ctx, "hourglass_not_done", 1700, 330, 140, t, 1.2)

def s24(ctx, t, T):
    archivo(ctx, t)
    G.draw(ctx, 300, 640, 1.0, t, mood="doubt", arm_r=70)
    caja(ctx, 900, 330, 520, 120, t, 0.6, "1. SUSTITUIR", CYAN, 54)
    caja(ctx, 900, 520, 520, 120, t, 1.6, "2. DESORDENAR", GOLD, 54)
    if t > T * 0.5:
        for i in range(6):
            a = t * 1.5 + i
            zsym(ctx, i * 2, 1500 + 160 * math.cos(a), 450 + 140 * math.sin(a * 1.3), 70, WHITE, lw=7)
    sticker(ctx, "DOS CAPAS", 900, 760, t, T * 0.6, style="orange", size=62)

def s25(ctx, t, T):
    archivo(ctx, t)
    N, cell, x0, y0 = 6, 100, 300, 220
    word = "ESPEROQUETEESTESDIVIRTIENDO"[:36].ljust(36, "X")
    for i in range(36):
        cx = x0 + (i % N) * cell + 50; cy = y0 + (i // N) * cell + 50
        card_box(ctx, cx - 46, cy - 46, 92, 92, CYAN, 0.08); label(ctx, word[i], cx, cy + 22, 60, WHITE, font=LILITA)
    pts = []; d = int(36 * ease(prog(t, 1.0, T * 0.8)))
    order = sorted(range(36), key=lambda i: ((i % N) - (i // N)) % N * 10 + i // N)
    for i in order[:d]: pts.append((x0 + (i % N) * cell + 50, y0 + (i // N) * cell + 50))
    if len(pts) > 1: neon_line(ctx, pts, GOLD, lw=5)
    out = "".join(word[i] for i in order[:d])
    label(ctx, out[:14], 1400, 420, 56, GOLD, font=LILITA); label(ctx, out[14:28], 1400, 500, 56, GOLD, font=LILITA)
    sticker(ctx, "SOPA DE LETRAS", 1400, 720, t, T * 0.55, style="orange", size=60)

def s26(ctx, t, T):
    mesa(ctx, t)
    p = pop(t, 0.4); ctx.save(); ctx.translate(560, 420); ctx.scale(p, p)
    rrect(ctx, -330, -120, 660, 240, 12); ctx.set_source_rgb(*PAPERC); ctx.fill()
    label(ctx, "MY NAME IS —", -140, -40, 46, INK, font=LILITA, shadow=False)
    for i in range(13): zsym(ctx, i + 2, -280 + i * 47, 50, 38, INK)
    ctx.restore()
    tag(ctx, "20 ABR 1970", 560, 640, t, 0.8, size=34)
    q = pop(t, T * 0.5); ctx.save(); ctx.translate(1380, 430); ctx.scale(q, q)
    icon(ctx, "mountain", 0, -40, 300); label(ctx, "MONTE DIABLO", 0, 150, 46, GOLD, font=LILITA)
    for i in range(16): zsym(ctx, i, -240 + (i % 8) * 68, 230 + (i // 8) * 60, 44, WHITE, lw=5)
    ctx.restore()
    sticker(ctx, "13 + 32", 960, 800, t, T * 0.6, style="orange", size=62)

def s27(ctx, t, T):
    archivo(ctx, t)
    for i in range(13): zsym(ctx, i + 2, 330 + i * 105, 330, 74, WHITE, lw=7)
    names = ("¿?", "¿?", "¿?")
    for i in range(12):
        a = ease(prog(t, 0.8 + i * 0.12, 1.2 + i * 0.12))
        ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.12 * a); rrect(ctx, 260 + (i % 6) * 240, 470 + (i // 6) * 110, 210, 80, 12); ctx.fill(); ctx.restore()
        label(ctx, "NOMBRE " + str(i + 1), 365 + (i % 6) * 240, 522 + (i // 6) * 110, 30, (0.75, 0.8, 0.9))
    pop_icon(ctx, "red_question_mark", 1650, 330, 150, t, T * 0.5)
    sticker(ctx, "SIN RESOLVER", 960, 800, t, T * 0.5, style="orange", size=62)

def s28(ctx, t, T):
    calido(ctx, t)
    newspaper(ctx, 600, 470, 600, "SAN FRANCISCO CHRONICLE", "PAUL AVERY · REPORTERO", rot=-0.03)
    pop_icon(ctx, "envelope", 1300, 400, 220, t, 0.8)
    if t > T * 0.4: pop_icon(ctx, "warning", 1450, 300, 110, t, T * 0.4)
    if t > T * 0.6: pop_icon(ctx, "writing_hand", 1350, 680, 200, t, T * 0.6)
    tag(ctx, "OCT 1970", 1300, 160, t, 0.4, size=34)

def s29(ctx, t, T):
    archivo(ctx, t)
    rol(ctx, "detective", 420, 520, 360, t, 0.3)
    label(ctx, "Dave Toschi · policía de S. F.", 420, 780, 38, GOLD, font=LILITA)
    for i, ic in enumerate(("file_folder", "writing_hand", "magnifying_glass_tilted_right", "card_file_box", "busts_in_silhouette")):
        pop_icon(ctx, ic, 1050 + (i % 3) * 280, 320 + (i // 3) * 300, 170, t, 0.8 + i * 0.35)
    if t > T * 0.7: pop_icon(ctx, "cross_mark", 1330, 470, 220, t, T * 0.7)

def s30(ctx, t, T):
    vgrad(ctx, (0.05, 0.04, 0.08), (0.01, 0.01, 0.03))
    glow(ctx, 600, 500, 500, WARM, 0.15); silueta(ctx, 600, 1100, 860)
    caja(ctx, 1350, 300, 560, 110, t, 0.8, "NUNCA FUE ACUSADO", GOLD, 48)
    caja(ctx, 1350, 470, 560, 110, t, 1.8, "MURIÓ EN 1992", CYAN, 48)
    if t > T * 0.55: pop_icon(ctx, "dna", 1240, 660, 160, t, T * 0.55); pop_icon(ctx, "cross_mark", 1460, 660, 140, t, T * 0.62)
    tag(ctx, "ARTHUR LEIGH ALLEN", 1350, 150, t, 0.4, size=34)

def s31(ctx, t, T):
    archivo(ctx, t)
    title(ctx, "1969: NO EXISTÍA…", t, 0.1, y=170, size=80, col=GOLD)
    for i, (ic, s) in enumerate((("dna", "BASES DE ADN"), ("video_camera", "CÁMARAS"), ("desktop_computer", "REGISTROS DIGITALES"))):
        x = 420 + i * 540; pop_icon(ctx, ic, x, 450, 220, t, 0.6 + i * 0.6)
        if t > 0.9 + i * 0.6:
            icon(ctx, "prohibited", x, 450, 260, alpha=0.75); label(ctx, s, x, 660, 40, WHITE, font=LILITA)
    sticker(ctx, "PISTAS REPARTIDAS", 960, 820, t, T * 0.6, style="orange", size=56)

def s32(ctx, t, T):
    noche(ctx, t, seed=15)
    for i, ic in enumerate(("books", "notebook", "video_camera")):
        pop_icon(ctx, ic, 500 + i * 460, 470, 240, t, 0.5 + i * 0.9, glow=GOLD if i == 2 else None)
    label(ctx, "Robert Graysmith", 960, 680, 44, WHITE, font=LILITA)
    if t > T * 0.55: label(ctx, "ZODIAC (2007) · DAVID FINCHER", 1420, 760, 40, GOLD, font=LILITA)
    tag(ctx, "LIBROS Y CINE", 500, 160, t, 0.3, size=34)

def s33(ctx, t, T):
    archivo(ctx, t)
    rol(ctx, "scientist", 420, 520, 340, t, 0.3)
    pop_icon(ctx, "envelope", 960, 420, 230, t, 0.8)
    pop_icon(ctx, "microscope", 1350, 430, 230, t, 1.4)
    float_icon(ctx, "dna", 1650, 380, 200, t, glow=CYAN)
    if t > T * 0.6: sticker(ctx, "¿ES SUYO?", 1300, 720, t, T * 0.6, style="orange", size=66)
    tag(ctx, "2002 · LABORATORIO DE S. F.", 960, 160, t, 0.3, size=34)

def s34(ctx, t, T):
    archivo(ctx, t)
    float_icon(ctx, "dna", 400, 450, 260, t, glow=CYAN)
    rnd = random.Random(4)
    for i in range(14):
        x = 900 + (i % 7) * 140; y = 330 + (i // 7) * 220; q = pop(t, 0.6 + i * 0.1)
        icon(ctx, "bust_in_silhouette", x, y, 110 * q)
        if i < 13: neon_line(ctx, [(x, y + 55), (x + 140 * (1 if i % 7 < 6 else 0), y + 55)], (0.4, 0.6, 0.9), lw=2, p=q)
    if t > T * 0.55:
        label(ctx, "SIN RESULTADO DEFINITIVO", 1320, 820, 46, GOLD, font=LILITA)
    tag(ctx, "2018 · POLICÍA DE VALLEJO", 420, 160, t, 0.3, size=34)
    sticker(ctx, "GENEALOGÍA", 400, 740, t, T * 0.35, style="orange", size=56)

def s35(ctx, t, T):
    world(ctx, t, [(760, 300, "EE. UU.", "technologist", "David Oranchak"), (1000, 280, "BÉLGICA", "technologist", "Jarl Van Eycke"), (1240, 500, "AUSTRALIA", "scientist", "Sam Blake")])
    tag(ctx, "DICIEMBRE 2020", 400, 120, t, 0.3, size=36)

def s36(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "laptop", 620, 470, 380, t, 0.3, glow=CYAN)
    label(ctx, "AZdecrypt", 620, 720, 60, CYAN, font=LILITA)
    for i in range(5):
        p = ease(prog(t, 1.0 + i * 0.25, 1.4 + i * 0.25)); y = 300 + i * 90
        rrect(ctx, 1150, y, 520 * p * (0.3 + 0.14 * i), 54, 10); ctx.set_source_rgba(*GOLD, 0.8); ctx.fill()
    label(ctx, "¿SE PARECE AL INGLÉS?", 1450, 790, 46, WHITE, font=LILITA)

def s37(ctx, t, T):
    archivo(ctx, t)
    n = int(lerp(0, 650000, ease(prog(t, 0.4, T * 0.8))))
    label(ctx, f"{n:,}".replace(",", "."), 960, 420, 190, GOLD, font=LILITA)
    label(ctx, "formas de reordenar", 960, 520, 50, WHITE, font=LILITA)
    for i in range(7):
        ctx.save(); ctx.translate(300 + i * 220, 760); ctx.scale(0.5, 0.5)
        cipher_grid(ctx, -130, -90, 5, 3, 52, t, seed=int(t * 6) + i, paper=True); ctx.restore()

def s38(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.0, 1.08, 960, 480)
    rrect(ctx, 260, 160, 1400, 640, 24); ctx.set_source_rgb(0.03, 0.05, 0.08); ctx.fill(); neon_rect(ctx, 260, 160, 1400, 640, CYAN, lw=3)
    rnd = random.Random(int(t * 8))
    if t < T * 0.4:
        for k in range(8): label(ctx, "".join(rnd.choice("XQZKJVWPMB") for _ in range(26)), 960, 250 + k * 66, 40, (0.4, 0.5, 0.6), font=RUBIK, shadow=False)
    else:
        q = ease(prog(t, T * 0.4, T * 0.6))
        for k, s in enumerate(("I HOPE YOU ARE", "HAVING LOTS OF FUN", "IN TRYING TO", "CATCH ME")):
            label(ctx, s, 960, 300 + k * 110, 80, (0.4 * (1 - q) + 0.3 * q, 0.5 + 0.45 * q, 0.6 - 0.2 * q), font=LILITA, shadow=False)
    tag(ctx, "3 DIC 2020", 400, 120, t, 0.3, size=34)

def s39(ctx, t, T):
    archivo(ctx, t)
    for b, (y0, rows, col) in enumerate(((140, 4, CYAN), (420, 4, GOLD), (700, 1, GREEN))):
        p = pop(t, 0.4 + b * 0.5)
        ctx.save(); ctx.translate(560, y0); ctx.scale(p, p)
        card_box(ctx, -330, -20, 660, rows * 54 + 40, col, 0.1)
        for i in range(rows * 11): zsym(ctx, i * 7 + b, -300 + (i % 11) * 56 + 28, 20 + (i // 11) * 54, 36, WHITE, lw=4)
        ctx.restore()
        if t > 1.5 + b * 0.5: neon_line(ctx, [(240 + k * 56, y0 + 20 + (k % (rows + 1 if rows > 1 else 1)) * 54) for k in range(11)], col, lw=4, p=ease(prog(t, 1.5 + b * 0.5, 2.5 + b * 0.5)))
    label(ctx, "3 BLOQUES", 1450, 380, 90, GOLD, font=LILITA); label(ctx, "LECTURA EN DIAGONAL", 1450, 470, 48, WHITE, font=LILITA)
    if t > T * 0.6: pop_icon(ctx, "warning", 1450, 640, 140, t, T * 0.6); label(ctx, "+ UN ERROR DEL AUTOR", 1450, 770, 40, (0.9, 0.9, 0.95), font=LILITA)

def s40(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "envelope_with_arrow", 520, 450, 260, t, 0.3)
    neon_arrow(ctx, 700, 450, 1050, 450, GOLD, lw=8, p=ease(prog(t, 0.8, 1.6)))
    pop_icon(ctx, "shield", 1250, 430, 300, t, 1.5, glow=CYAN)
    label(ctx, "FBI", 1250, 450, 70, WHITE, font=LILITA)
    if t > T * 0.45: stamp(ctx, "CONFIRMADO", 1250, 700, t, T * 0.45, size=70, color=GREEN)
    if t > T * 0.7: sticker(ctx, "CASO ABIERTO", 520, 740, t, T * 0.7, style="orange", size=62)
    tag(ctx, "5 DIC 2020", 400, 140, t, 0.2, size=34)

def s41(ctx, t, T):
    mesa(ctx, t)
    letter(ctx, 600, 420, 440, rot=0.04, lines=12)
    for i, (ic, s) in enumerate((("television", "\"NO ERA YO EN LA TV\""), ("speech_balloon", "SE BURLA"), ("prohibited", "SIN NOMBRE"))):
        p = pop(t, 0.8 + i * 0.7); ctx.save(); ctx.translate(1380, 250 + i * 190); ctx.scale(p, p)
        card_box(ctx, -300, -70, 600, 140, RED if i == 2 else CYAN, 0.14); icon(ctx, ic, -220, 0, 100); label(ctx, s, 50, 16, 44, WHITE, font=LILITA); ctx.restore()

def s42(ctx, t, T):
    archivo(ctx, t)
    G.draw(ctx, 330, 640, 1.0, t, mood="worried", arm_r=40)
    caja(ctx, 1150, 350, 640, 130, t, 0.5, "ACERTIJO: RESUELTO", GREEN, 56)
    caja(ctx, 1150, 560, 640, 130, t, 1.8, "CASO: ABIERTO", RED, 56)
    pop_icon(ctx, "unlocked", 1580, 350, 110, t, 0.9); pop_icon(ctx, "locked", 1580, 560, 110, t, 2.2)

def s43(ctx, t, T):
    vgrad(ctx, (0.05, 0.04, 0.08), (0.01, 0.01, 0.03))
    for i in range(18):
        a = t * 0.4 + i * 0.35; r = 330 + 40 * math.sin(t + i)
        zsym(ctx, i, 960 + r * math.cos(a), 500 + r * 0.7 * math.sin(a), 60, (0.7, 0.75, 0.9), lw=6)
    zodiac_mark(ctx, 960, 500, 110, WHITE, 0.4, lw=10)
    if t > T * 0.55: pop_icon(ctx, "identification_card", 960, 500, 200, t, T * 0.55); icon(ctx, "prohibited", 960, 500, 240, alpha=0.8 * ease(prog(t, T * 0.7, T * 0.8)))
    sticker(ctx, "LA PARADOJA", 960, 140, t, 0.3, style="orange", size=66)

def s44(ctx, t, T):
    archivo(ctx, t)
    for i, (ic, s) in enumerate((("shield", "FBI"), ("balance_scale", "CALIFORNIA"), ("police_car", "POLICÍAS LOCALES"))):
        pop_icon(ctx, ic, 400 + i * 360, 400, 180, t, 0.4 + i * 0.4); label(ctx, s, 400 + i * 360, 560, 36, WHITE, font=LILITA)
    pop_icon(ctx, "dna", 1600, 450, 300, t, T * 0.5, glow=CYAN)
    if t > T * 0.6: sticker(ctx, "¿EL ADN?", 1600, 760, t, T * 0.6, style="orange", size=66)

def s45(ctx, t, T):
    noche(ctx, t); cam(ctx, t, T, 1.08, 1.0)
    for i in range(3): icon(ctx, "envelope", 560 + i * 400, 400, 200, rot=(i - 1) * 0.08)
    p = ease(prog(t, T * 0.4, T * 0.6))
    label(ctx, "1969 → días", 640, 700, 60, GREEN, font=LILITA, shadow=True) if p > 0.3 else None
    if t > T * 0.65: label(ctx, "2020 → 51 años", 1300, 700, 60, GOLD, font=LILITA)
    tag(ctx, "1 AGO 1969", 400, 140, t, 0.2, size=34)

def s46(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    newspaper(ctx, 560, 470, 600, "SAN FRANCISCO CHRONICLE", rot=-0.04, grid=True)
    G.draw(ctx, 1080, 640, 0.95, t, mood="think", arm_r=50 + 20 * math.sin(t * 3))
    for i, (s, c) in enumerate((("BIEN", GREEN), ("MAL", RED))):
        p = pop(t, 1.5 + i * 0.8); ctx.save(); ctx.translate(1560, 330 + i * 200); ctx.scale(p, p)
        card_box(ctx, -160, -60, 320, 120, c, 0.15); label(ctx, s, 0, 22, 64, c, font=LILITA); ctx.restore()
    sticker(ctx, "¿TÚ QUÉ OPINAS?", 960, 820, t, T * 0.5, style="orange", size=62)

def s47(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    G.draw(ctx, 520, 640, 1.05, t, mood="happy", arm_r=60 + 25 * math.sin(t * 4))
    for i, (s, ic) in enumerate((("LIKE", "thumbs_up"), ("SUSCRÍBETE", "bell"), ("COMPARTE", "link"))):
        p = pop(t, 0.5 + i * 0.6); ctx.save(); ctx.translate(1300, 300 + i * 190); ctx.scale(p, p)
        card_box(ctx, -280, -65, 560, 130, GOLD if i == 1 else CYAN, 0.15); icon(ctx, ic, -200, 0, 90); label(ctx, s, 40, 20, 60, WHITE, font=LILITA); ctx.restore()


SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine")
