# Cómo funcionan las vacunas (formato explicativo, kit/explicar.py)
import sys, os, math, random, importlib.util
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from props import calendar

def _load(name, folder):
    sp = importlib.util.spec_from_file_location(name, os.path.join(_HERE, "..", folder, "escenas.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
AV = _load("alv_escenas", "alvarenga")
IM = _load("ibm_escenas", "internet-bajo-el-mar")

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74); ROSE = (0.97, 0.76, 0.80)
ALERT = (0.92, 0.22, 0.18); OKG = (0.15, 0.60, 0.30)
VIR = (0.88, 0.30, 0.36); VIR_D = (0.62, 0.16, 0.22); ANT = (0.99, 0.78, 0.20)
BCELL = (0.42, 0.62, 0.96); TH = (0.45, 0.80, 0.52); TK = (0.66, 0.44, 0.84); MAC = (0.99, 0.82, 0.50)
AB = (0.99, 0.86, 0.30); MEM = (0.40, 0.82, 0.86); CELL = (0.99, 0.90, 0.84); NUC = (0.80, 0.62, 0.82)
SEPIA = (0.86, 0.76, 0.58)
GUIA = Explicador(acc=ORANGE)
JENNER = Char("jenner", outfit=(0.30, 0.30, 0.40), hair=HAIR_GRAY, style="short", skirt=False)
SARAH = Char("sarah", outfit=(0.55, 0.40, 0.35), outfit2=(0.95, 0.92, 0.85), hair=HAIR_BROWN, style="bun", skirt=True)
JAMES = Char("james", outfit=(0.40, 0.55, 0.40), hair=HAIR_BLOND, style="short", skirt=False)
MARY = Char("mary", outfit=(0.55, 0.30, 0.45), hair=HAIR_DARK, style="bun", skirt=True, hat=(0.40, 0.20, 0.32))
BALMIS = Char("balmis", outfit=(0.22, 0.26, 0.40), hair=HAIR_DARK, style="short", skirt=False)
ZENDAL = Char("zendal", outfit=(0.35, 0.42, 0.55), outfit2=(0.92, 0.90, 0.86), hair=HAIR_BROWN, style="bun", skirt=True, scarf=(0.90, 0.88, 0.80))
KIDS = [Char(f"kid{i}", outfit=c, hair=h, style="short", skirt=False) for i, (c, h) in enumerate((
    ((0.70, 0.45, 0.30), HAIR_BROWN), ((0.40, 0.50, 0.70), HAIR_DARK), ((0.55, 0.65, 0.40), HAIR_BLOND),
    ((0.75, 0.62, 0.40), HAIR_DARK), ((0.45, 0.40, 0.60), HAIR_BROWN), ((0.65, 0.35, 0.35), HAIR_BLOND)))]
SALK = Char("salk", outfit=(0.95, 0.95, 0.95), outfit2=(0.80, 0.82, 0.86), hair=HAIR_DARK, style="short", skirt=False, glasses=True)
MURROW = Char("murrow", outfit=(0.28, 0.30, 0.36), hair=HAIR_DARK, style="short", skirt=False)
PASTEUR = Char("pasteur", outfit=(0.25, 0.25, 0.30), hair=HAIR_GRAY, style="short", beard=HAIR_GRAY, skirt=False)

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def counter_box(ctx, x, y, value, label, t, t0, w=440, col=PAPER, size=96):
    if t < t0: return
    s = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -84 + 10, w, 180, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -84, w, 180, col, r=20)
    draw_text(ctx, value, 0, -14, size, OUT, ARCHIVO)
    draw_text(ctx, label, 0, 58, 32, OUT, RUBIK)
    ctx.restore()

def card(ctx, x, y, w, h, title, col, t, t0, size=52, sub=None):
    if t < t0: return
    s = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -h / 2, w, h, col, r=20)
    lines = title.split("\n")
    yo = -18 if sub else 0
    for i, ln in enumerate(lines):
        draw_text(ctx, ln, 0, yo + (i - (len(lines) - 1) / 2) * size * 1.1 + 4, size, OUT, LILITA)
    if sub: draw_text(ctx, sub, 0, h / 2 - 34, 30, OUT, RUBIK)
    ctx.restore()

def arrow(ctx, x1, y1, x2, y2, col=OUT, lw=10, p=1.0):
    if p <= 0: return
    x2, y2 = lerp(x1, x2, p), lerp(y1, y2, p)
    a = math.atan2(y2 - y1, x2 - x1)
    ctx.move_to(x1, y1); ctx.line_to(x2 - 20 * math.cos(a), y2 - 20 * math.sin(a)); ctx.set_line_width(lw); rgb(ctx, col); ctx.stroke()
    ctx.move_to(x2, y2); ctx.line_to(x2 - 34 * math.cos(a - 0.45), y2 - 34 * math.sin(a - 0.45)); ctx.line_to(x2 - 34 * math.cos(a + 0.45), y2 - 34 * math.sin(a + 0.45)); ctx.close_path(); ctx.fill()

# ------------------------------------------------------------ microbios y células
def eyes(ctx, x, y, r, t, mood="neutral", look=(0, 0), seed=0):
    bl = ((t + seed * 0.7) % 3.6) < 0.12
    for ex in (-1, 1):
        cx = x + ex * r * 0.9
        if mood == "sleep" or bl:
            ctx.move_to(cx - r * 0.6, y); ctx.curve_to(cx - r * 0.3, y + r * 0.4, cx + r * 0.3, y + r * 0.4, cx + r * 0.6, y); ctx.set_line_width(max(3, r * 0.22)); rgb(ctx, OUT); ctx.stroke(); continue
        if mood == "dead":
            for d in (-1, 1):
                ctx.move_to(cx - r * 0.5, y - r * 0.5 * d); ctx.line_to(cx + r * 0.5, y + r * 0.5 * d)
            ctx.set_line_width(max(3, r * 0.25)); rgb(ctx, OUT); ctx.stroke(); continue
        ctx.arc(cx, y, r * 0.7, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(max(2, r * 0.15)); rgb(ctx, OUT); ctx.stroke()
        ctx.arc(cx + look[0] * r * 0.3, y + look[1] * r * 0.3, r * 0.35, 0, 6.283); rgb(ctx, OUT); ctx.fill()
        if mood == "angry":
            ctx.move_to(cx - ex * r * 0.8, y - r * 1.05); ctx.line_to(cx + ex * r * 0.6, y - r * 0.6); ctx.set_line_width(max(3, r * 0.25)); rgb(ctx, OUT); ctx.stroke()
        if mood == "happy":
            pass

def virus(ctx, x, y, r, t, col=VIR, mood="angry", spikes=10, ant=ANT, alpha=1.0, rot=None, covered=0, shape="tri", face=True, seed=0):
    ctx.save(); ctx.translate(x, y)
    ctx.push_group()
    ro = t * 0.4 + seed if rot is None else rot
    for k in range(spikes):
        a = ro + k * 6.283 / spikes
        ca, sa = math.cos(a), math.sin(a)
        ctx.move_to(ca * r * 0.9, sa * r * 0.9); ctx.line_to(ca * r * 1.32, sa * r * 1.32); ctx.set_line_width(max(3, r * 0.10)); rgb(ctx, OUT); ctx.stroke()
        kx, ky = ca * r * 1.42, sa * r * 1.42; kr = r * 0.17
        ctx.save(); ctx.translate(kx, ky); ctx.rotate(a + math.pi / 2)
        ctx.new_path()
        if shape == "tri":
            ctx.move_to(0, -kr * 1.2); ctx.line_to(kr * 1.1, kr * 0.8); ctx.line_to(-kr * 1.1, kr * 0.8); ctx.close_path()
        elif shape == "sq":
            ctx.rectangle(-kr, -kr, 2 * kr, 2 * kr)
        else:
            ctx.arc(0, 0, kr, 0, 6.283)
        rgb(ctx, ant); ctx.fill_preserve(); ctx.set_line_width(max(2, r * 0.06)); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
        if k < covered:
            antibody(ctx, ca * r * 1.85, sa * r * 1.85, r / 120, a - math.pi / 2)
    ctx.arc(0, 0, r, 0, 6.283); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(max(3, r * 0.08)); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(-r * 0.3, -r * 0.35, r * 0.28, 0, 6.283); rgb(ctx, WHITE, 0.18); ctx.fill()
    if face:
        eyes(ctx, 0, -r * 0.05, r * 0.24, t, mood, seed=seed)
        if mood == "angry":
            ctx.move_to(-r * 0.25, r * 0.42); ctx.curve_to(-r * 0.1, r * 0.3, r * 0.1, r * 0.3, r * 0.25, r * 0.42); ctx.set_line_width(max(3, r * 0.07)); rgb(ctx, OUT); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

def bacterium(ctx, x, y, s, t, col=(0.55, 0.78, 0.40), rot=0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k in range(3):
        ctx.move_to(-110, -20 + k * 20)
        for i in range(1, 7): ctx.line_to(-110 - i * 18, -20 + k * 20 + 12 * math.sin(i + t * 6 + k))
        ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -120, -55, 240, 110, 55); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    eyes(ctx, 40, -8, 15, t, "angry", seed=3)
    ctx.restore()

def blob(ctx, r, t, seed=0, n=10, amp=0.06):
    ctx.new_path()
    for i in range(n * 4 + 1):
        a = i * 6.283 / (n * 4)
        rr = r * (1 + amp * math.sin(a * 3 + t * 2 + seed) + amp * 0.6 * math.sin(a * 5 - t * 1.6 + seed))
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path()

def macro(ctx, x, y, r, t, mouth=0.5, look=(1, 0), seed=0):
    """célula devoradora (macrófago)"""
    ctx.save(); ctx.translate(x, y)
    blob(ctx, r, t, seed); ctx.save(); ctx.translate(6, 10); rgb(ctx, (0, 0, 0), 0.2); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, MAC); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    eyes(ctx, -r * 0.1, -r * 0.32, r * 0.16, t, "neutral", look, seed)
    m = mouth * (0.5 + 0.5 * abs(math.sin(t * 5)))
    ctx.move_to(-r * 0.45, r * 0.2); ctx.curve_to(-r * 0.2, r * (0.2 + 0.6 * m), r * 0.2, r * (0.2 + 0.6 * m), r * 0.45, r * 0.2)
    ctx.curve_to(r * 0.2, r * 0.25, -r * 0.2, r * 0.25, -r * 0.45, r * 0.2); rgb(ctx, (0.45, 0.15, 0.15)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def shape_icon(ctx, x, y, r, shape, col=ANT):
    ctx.new_path()
    if shape == "tri":
        ctx.move_to(x, y - r * 1.1); ctx.line_to(x + r, y + r * 0.7); ctx.line_to(x - r, y + r * 0.7); ctx.close_path()
    elif shape == "sq":
        ctx.rectangle(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6)
    elif shape == "star":
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
            (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
        ctx.close_path()
    elif shape == "hex":
        for k in range(6):
            a = k * math.pi / 3; (ctx.move_to if k == 0 else ctx.line_to)(x + r * math.cos(a), y + r * math.sin(a))
        ctx.close_path()
    else:
        ctx.arc(x, y, r * 0.85, 0, 6.283)
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()

def antibody(ctx, x, y, s, rot=0.0, col=AB):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, c in ((30, OUT), (18, col)):
        ctx.move_to(0, 60); ctx.line_to(0, 0); ctx.line_to(-38, -48); ctx.move_to(0, 0); ctx.line_to(38, -48)
        ctx.set_line_width(w); rgb(ctx, c); ctx.stroke()
    ctx.restore()

def bcell(ctx, x, y, r, t, shape="tri", awake=False, col=BCELL, seed=0, face=True, glasses=False):
    ctx.save(); ctx.translate(x, y)
    for k in range(8):
        a = k * 6.283 / 8 + 0.2
        antibody(ctx, math.cos(a) * r * 1.12, math.sin(a) * r * 1.12, r / 260, a + math.pi / 2, col=(0.80, 0.88, 1.0))
    blob(ctx, r, t, seed, amp=0.03)
    ctx.save(); ctx.translate(5, 8); rgb(ctx, (0, 0, 0), 0.2); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    if face:
        eyes(ctx, 0, -r * 0.15, r * 0.17, t, "neutral" if awake else "sleep", seed=seed)
        if glasses:
            for ex in (-1, 1):
                ctx.arc(ex * r * 0.17 * 0.9, -r * 0.15, r * 0.17, 0, 6.283); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    shape_icon(ctx, 0, r * 0.42, r * 0.22, shape, WHITE)
    if awake:
        for k in range(3):
            f = (t * 1.2 + k / 3) % 1
            ctx.new_path(); ctx.arc(0, 0, r * (1.4 + f * 0.6), 0, 6.283); ctx.set_line_width(4); rgb(ctx, col, 0.6 * (1 - f)); ctx.stroke()
    ctx.restore()

def tcell(ctx, x, y, r, t, kind="helper", seed=0, look=(0, 0)):
    ctx.save(); ctx.translate(x, y)
    col = TH if kind == "helper" else TK
    if kind == "killer":
        for k in range(12):
            a = k * 6.283 / 12 + t * 0.3
            ctx.move_to(math.cos(a) * r * 0.9, math.sin(a) * r * 0.9); ctx.line_to(math.cos(a + 0.13) * r * 1.3, math.sin(a + 0.13) * r * 1.3); ctx.line_to(math.cos(a + 0.26) * r * 0.9, math.sin(a + 0.26) * r * 0.9)
        rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    blob(ctx, r, t, seed, amp=0.04)
    ctx.save(); ctx.translate(5, 8); rgb(ctx, (0, 0, 0), 0.2); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    eyes(ctx, 0, -r * 0.1, r * 0.18, t, "angry" if kind == "killer" else "neutral", look, seed)
    if kind == "helper":
        # gorra de director
        ctx.move_to(-r * 0.55, -r * 0.62); ctx.line_to(r * 0.55, -r * 0.62); ctx.line_to(r * 0.4, -r * 0.95); ctx.line_to(-r * 0.4, -r * 0.95); ctx.close_path()
        rgb(ctx, (0.20, 0.30, 0.45)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def body_cell(ctx, x, y, r, t, infected=0.0, seed=0, door=True):
    ctx.save(); ctx.translate(x, y)
    blob(ctx, r, t, seed, amp=0.03)
    ctx.save(); ctx.translate(6, 10); rgb(ctx, (0, 0, 0), 0.2); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, lerp_c(CELL, (0.95, 0.70, 0.70), infected)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(-r * 0.15, -r * 0.1, r * 0.33, 0, 6.283); rgb(ctx, NUC); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    if infected > 0:
        rnd = random.Random(seed)
        for k in range(int(2 + 7 * infected)):
            virus(ctx, rnd.uniform(-r * 0.55, r * 0.6), rnd.uniform(-r * 0.6, r * 0.6), r * 0.09, t, face=False, spikes=7, seed=k)
    ctx.restore()

def wanted(ctx, x, y, s, t, t0=0.0, rot=-0.04, shape="tri", title="SE BUSCA", col=VIR):
    if t < t0: return
    sc = pop(t, t0) * s
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -170 + 10, -230 + 12, 340, 460, 6); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -170, -230, 340, 460, 6); rgb(ctx, (0.96, 0.90, 0.74)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, title, 0, -170, 54, VIR_D, ARCHIVO)
    rrect(ctx, -120, -120, 240, 230, 6); rgb(ctx, (0.92, 0.84, 0.66)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    virus(ctx, 0, -5, 62, t, col=col, shape=shape)
    for k in range(3):
        yy = 145 + k * 26; ctx.move_to(-120, yy); ctx.line_to(120, yy); ctx.set_line_width(5); rgb(ctx, OUT, 0.35); ctx.stroke()
    pin(ctx, 0, -215)
    ctx.restore()

def syringe(ctx, x, y, s, p, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -60, -260, 120, 360, 14); rgb(ctx, (0.85, 0.94, 1.0), 0.9); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    py = lerp(-200, 40, p)
    ctx.rectangle(-54, py + 20, 108, 80 - (py + 20) + 20); rgb(ctx, (0.75, 0.90, 0.75), 0.8); ctx.fill()
    for k in range(5):
        ctx.move_to(-60, -200 + k * 60); ctx.line_to(-30, -200 + k * 60); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -54, py, 108, 30, 6); rgb(ctx, (0.45, 0.48, 0.54)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(0, py); ctx.line_to(0, -380); ctx.set_line_width(16); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(-60, -380); ctx.line_to(60, -380); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(0, 100); ctx.line_to(0, 210); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def vial(ctx, x, y, s, label="vacuna", col=(0.75, 0.90, 0.75)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70 + 8, -150 + 10, 140, 260, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -70, -150, 140, 260, 20); rgb(ctx, (0.88, 0.95, 1.0)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -66, -40, 132, 146, 16); rgb(ctx, col); ctx.fill()
    rrect(ctx, -52, -200, 104, 56, 10); rgb(ctx, (0.60, 0.62, 0.70)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -60, -10, 120, 60, 6); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, label, 0, 22, 28, OUT, LILITA)
    ctx.restore()

# ------------------------------------------------------------ objetos de la historia
def cow(ctx, x, y, s, t, flip=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (-1 if flip else 1), s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for lx in (-150, -95, 105, 160):
        rrect(ctx, lx - 18, 40, 36, 150, 12); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        rrect(ctx, lx - 20, 170, 40, 26, 6); rgb(ctx, OUT); ctx.fill()
    ta = 0.3 * math.sin(t * 2.5)
    ctx.move_to(-210, -40); ctx.curve_to(-260, 0, -250 + 20 * ta, 80, -240 + 40 * ta, 120); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -220, -100, 420, 190, 80); rgb(ctx, (0, 0, 0), 0.18); ctx.fill()
    rrect(ctx, -230, -110, 420, 190, 80); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); rrect(ctx, -230, -110, 420, 190, 80); ctx.clip()
    for (px, py, pr) in ((-120, -60, 55), (30, -10, 70), (140, -80, 40), (-40, 60, 40)):
        ctx.save(); ctx.translate(px, py); blob(ctx, pr, 0, px, amp=0.15); rgb(ctx, (0.50, 0.32, 0.20)); ctx.fill(); ctx.restore()
    ctx.restore()
    ctx.arc(30, 70, 34, 0, 3.14); rgb(ctx, (0.98, 0.75, 0.78)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    hb = 6 * math.sin(t * 1.3)
    ctx.save(); ctx.translate(230, -110 + hb)
    for hx in (-45, 45):
        ctx.move_to(hx * 0.6, -60); ctx.curve_to(hx * 1.2, -90, hx * 1.5, -110, hx * 1.2, -130); ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke()
        ctx.move_to(hx * 0.6, -60); ctx.curve_to(hx * 1.2, -90, hx * 1.5, -110, hx * 1.2, -128); ctx.set_line_width(6); rgb(ctx, (0.95, 0.90, 0.75)); ctx.stroke()
    for ex in (-1, 1):
        ctx.save(); ctx.translate(ex * 80, -40); ctx.rotate(ex * 0.5); ctx.scale(1, 0.5)
        ctx.arc(0, 0, 34, 0, 6.283); ctx.restore(); rgb(ctx, (0.50, 0.32, 0.20)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -70, -80, 140, 150, 60); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); ctx.translate(-30, -50); blob(ctx, 28, 0, 7, amp=0.2); rgb(ctx, (0.50, 0.32, 0.20)); ctx.fill(); ctx.restore()
    eyes(ctx, 0, -25, 13, t, "neutral", seed=2)
    rrect(ctx, -60, 20, 120, 70, 34); rgb(ctx, (0.98, 0.75, 0.78)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    for nx in (-22, 22): ctx.arc(nx, 50, 8, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.restore()
    ctx.restore()

def hide(ctx, x, y, s):
    """piel de vaca enmarcada"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -230, -170, 460, 340, (0.45, 0.28, 0.16), r=8, lw=7)
    outline_box(ctx, -200, -140, 400, 280, (0.93, 0.89, 0.80), r=4, lw=4)
    ctx.new_path()
    pts = [(-150, -100), (-60, -120), (0, -95), (70, -120), (150, -95), (165, -20), (145, 60), (160, 110), (60, 100), (0, 120), (-70, 100), (-160, 115), (-145, 40), (-165, -30)]
    IM.smooth_path(ctx, pts); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for (px, py, pr) in ((-80, -40, 40), (50, 10, 50), (-20, 70, 26), (110, -70, 26)):
        ctx.save(); ctx.translate(px, py); blob(ctx, pr, 0, px, amp=0.18); rgb(ctx, (0.50, 0.32, 0.20)); ctx.fill(); ctx.restore()
    ctx.restore()

def sailship(ctx, x, y, s, t, name="María Pita", kids=0):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 1.4)); ctx.rotate(0.02 * math.sin(t * 1.1)); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for mx, mh in ((-120, 430), (90, 380)):
        ctx.move_to(mx, -40); ctx.line_to(mx, -40 - mh); ctx.set_line_width(14); rgb(ctx, WOOD_D); ctx.stroke()
        for k, (w, hh) in enumerate(((200, 130), (160, 110))):
            yy = -40 - mh + 30 + k * 150
            bul = 18 * math.sin(t * 1.6 + k)
            ctx.move_to(mx - w / 2, yy); ctx.line_to(mx + w / 2, yy); ctx.curve_to(mx + w / 2 + bul, yy + hh / 2, mx + w / 2 + bul, yy + hh / 2, mx + w / 2 - 10, yy + hh)
            ctx.line_to(mx - w / 2 + 10, yy + hh); ctx.curve_to(mx - w / 2 + bul, yy + hh / 2, mx - w / 2 + bul, yy + hh / 2, mx - w / 2, yy); ctx.close_path()
            rgb(ctx, (0.97, 0.94, 0.86)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(90, -460); ctx.line_to(130, -445); ctx.line_to(90, -430); rgb(ctx, RED); ctx.fill()
    for i in range(kids):
        kx = -230 + i * 52
        ctx.arc(kx, -70, 17, 0, 6.283); rgb(ctx, SKIN); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        rrect(ctx, kx - 14, -55, 28, 20, 6); rgb(ctx, KIDS[i % 6].outfit); ctx.fill()
    ctx.move_to(-330, -50); ctx.line_to(330, -60); ctx.line_to(260, 70); ctx.line_to(-280, 70); ctx.close_path()
    rgb(ctx, (0.55, 0.32, 0.18)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(-320, -20); ctx.line_to(315, -28); ctx.set_line_width(10); rgb(ctx, (0.92, 0.80, 0.40)); ctx.stroke()
    if name: draw_text(ctx, name, 0, 30, 40, PAPER, LILITA)
    ctx.restore()

def sea(ctx, t, hz=640):
    AV.sky(ctx, (0.55, 0.76, 0.92), (0.92, 0.90, 0.84), hz)
    AV.ocean(ctx, t, hz)

def tv(ctx, x, y, s, t, inner):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330 + 10, -250 + 12, 660, 500, 40); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -330, -250, 660, 500, (0.55, 0.36, 0.22), r=40)
    rrect(ctx, -280, -205, 430, 410, 50); rgb(ctx, (0.70, 0.72, 0.70)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); rrect(ctx, -280, -205, 430, 410, 50); ctx.clip(); ctx.translate(-65, 0); inner(ctx); ctx.restore()
    for k in range(10):
        yy = -205 + ((k * 41 + t * 60) % 410); ctx.rectangle(-280, yy, 430, 3); rgb(ctx, WHITE, 0.10); ctx.fill()
    for k in range(2):
        ctx.arc(240, -120 + k * 110, 34, 0, 6.283); rgb(ctx, (0.30, 0.30, 0.32)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def sunface(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.2)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(math.cos(a) * r * 1.1, math.sin(a) * r * 1.1); ctx.line_to(math.cos(a) * r * 1.5, math.sin(a) * r * 1.5); ctx.set_line_width(12); rgb(ctx, (0.98, 0.70, 0.20)); ctx.stroke()
    ctx.restore()
    ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (1.0, 0.86, 0.35)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    eyes(ctx, x, y - r * 0.1, r * 0.16, t, "neutral", seed=5)
    ctx.move_to(x - r * 0.3, y + r * 0.3); ctx.curve_to(x - r * 0.1, y + r * 0.5, x + r * 0.1, y + r * 0.5, x + r * 0.3, y + r * 0.3); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()

def medal(ctx, x, y, s, t, text="2023"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 1.5))
    ctx.move_to(-60, -260); ctx.line_to(-20, -100); ctx.line_to(20, -100); ctx.line_to(60, -260); ctx.close_path(); rgb(ctx, (0.25, 0.40, 0.75)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, 120, 0, 6.283); rgb(ctx, (0.95, 0.76, 0.28)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, 92, 0, 6.283); ctx.set_line_width(4); rgb(ctx, (0.75, 0.55, 0.15)); ctx.stroke()
    draw_text(ctx, "NOBEL", 0, -16, 44, OUT, ARCHIVO)
    draw_text(ctx, text, 0, 36, 40, OUT, LILITA)
    ctx.restore()

def fridge(ctx, x, y, s, cold=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150 + 8, -300 + 10, 300, 600, 24); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -150, -300, 300, 600, (0.92, 0.95, 0.98), r=24)
    ctx.move_to(-150, -90); ctx.line_to(150, -90); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    for yy in (-200, 40): rrect(ctx, 100, yy, 22, 90, 8); rgb(ctx, (0.55, 0.58, 0.66)); ctx.fill()
    ctx.restore()

def lymph_arm(ctx, x, y, s, t, p=1.0, glow=0.0):
    """torso y brazo de perfil con el deltoides y los ganglios de la axila"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col = (0.96, 0.80, 0.66)
    ctx.move_to(-260, 420); ctx.line_to(-250, -120); ctx.curve_to(-240, -260, -120, -300, 0, -300); ctx.curve_to(120, -300, 200, -240, 210, -120)
    ctx.line_to(230, 420); ctx.close_path(); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(-10, -400, 100, 0, 6.283); rgb(ctx, col); ctx.fill_preserve(); ctx.stroke()
    rrect(ctx, -50, -320, 80, 60, 20); rgb(ctx, col); ctx.fill()
    # brazo
    ctx.move_to(180, -230); ctx.curve_to(300, -240, 340, -150, 330, -40); ctx.line_to(320, 380); ctx.line_to(220, 380); ctx.line_to(215, -60); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    # deltoides
    ctx.move_to(200, -220); ctx.curve_to(300, -235, 335, -150, 320, -60); ctx.curve_to(280, -20, 240, -60, 215, -110); ctx.close_path()
    rgb(ctx, (0.88, 0.42, 0.40), 0.85); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # vasos y ganglios
    pts = [(270, -130), (240, -40), (190, 10), (150, 40)]
    flow(ctx, pts, t, color=(0.55, 0.80, 0.55), n=5, speed=0.35, r=8, width=8, alpha=p, tube=True)
    for k, (gx, gy) in enumerate(((150, 40), (120, 80), (165, 95))):
        g = 1 + 0.15 * glow * math.sin(t * 5 + k)
        ctx.arc(gx, gy, 20 * g, 0, 6.283); rgb(ctx, (0.55, 0.85, 0.55)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def person_icon(ctx, x, y, s, col, shield=False, sick=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -40, 18, 0, 6.283); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, -22, -18, 44, 50, 16); rgb(ctx, col); ctx.fill_preserve(); ctx.stroke()
    if shield:
        ctx.move_to(14, -6); ctx.line_to(34, -12); ctx.line_to(34, 8); ctx.curve_to(34, 20, 24, 26, 24, 26); ctx.curve_to(24, 26, 14, 20, 14, 8); ctx.close_path()
        rgb(ctx, OKG); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def dumbbell(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.line_to(80, 0); ctx.set_line_width(16); rgb(ctx, OUT); ctx.stroke()
    for bx in (-90, 90): rrect(ctx, bx - 24, -50, 48, 100, 10); rgb(ctx, (0.35, 0.38, 0.45)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def bell(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.35 * math.sin(t * 14)); ctx.scale(s, s)
    ctx.move_to(-80, 60); ctx.curve_to(-80, -80, -50, -120, 0, -120); ctx.curve_to(50, -120, 80, -80, 80, 60); ctx.line_to(100, 80); ctx.line_to(-100, 80); ctx.close_path()
    rgb(ctx, (0.98, 0.78, 0.25)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 95, 20, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.restore()
    for k in range(3):
        f = (t * 2 + k / 3) % 1
        for d in (-1, 1):
            ctx.new_path(); ctx.arc(x, y, s * (140 + f * 90), -math.pi / 2 + d * 0.9 - 0.3, -math.pi / 2 + d * 0.9 + 0.3); ctx.set_line_width(6); rgb(ctx, OUT, 1 - f); ctx.stroke()

def silhouettes(ctx, x0, y0, cols, rows, n, t, t0, gap=58, col=(0.45, 0.40, 0.36)):
    k = 0
    for r in range(rows):
        for c in range(cols):
            if k >= n: return
            tt = t0 + k * 0.012
            if t > tt:
                human_silhouette(ctx, x0 + c * gap, y0 + r * 110, 90 * min(1, pop(t, tt, 0.25)), col)
            k += 1

def mapproj(): return IM.MapProj(cx=960, cy=560, s=5.0, lon0=0.0, lat0=5.0)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    bg_warm(ctx, PEACH)
    # mejora del día: la frase del gancho aparece desde el primer fotograma
    sticker(ctx, "NO MATA NI UN VIRUS", 960, 130, t, 0.0, style="orange", size=84)
    vial(ctx, 520, 640, 1.25, "vacuna")
    virus(ctx, 900, 560 + 14 * math.sin(t * 2), 90, t, mood="neutral")
    draw_text(ctx, "?", 900, 380 + 8 * math.sin(t * 3), 90, OUT, ARCHIVO)
    counter_box(ctx, 1460, 520, f"{int(154 * ease(prog(t, T * 0.35, T * 0.6)))} millones", "de vidas en 50 años", t, T * 0.35, w=600, size=80)
    if t > T * 0.62: tag(ctx, "OMS · The Lancet, 2024", 1460, 690, t, T * 0.62, size=34)
    if t > T * 0.78: sticker(ctx, "6 por minuto", 1460, 860, t, T * 0.78, size=64)

def s02(ctx, t, T):
    bg_warm(ctx, SKYB)
    wanted(ctx, 520, 520, 1.15, t, 0.3)
    GUIA.draw(ctx, 1180, 620, 0.85, t, mood="think" if t < T * 0.5 else "happy", look=(-1, -0.2), arm_r=-120)
    if t > T * 0.25: sticker(ctx, "un entrenamiento", 1500, 170, t, T * 0.25, style="orange", size=66)
    if t > T * 0.65: tag(ctx, "el trabajo lo hace tu cuerpo", 1400, 980, t, T * 0.65, size=40)

def s03(ctx, t, T):
    sea(ctx, t, 700)
    sailship(ctx, 900 + 20 * math.sin(t * 0.4), 820, 0.9, t, kids=6)
    calendar("NOV", 30, 1803, RED).blit(ctx, 260, 260, rot=-0.06, scale=0.7 * pop(t, 0.4))
    if t > T * 0.35:
        fridge(ctx, 1620, 420, 0.55)
        p = ease(prog(t, T * 0.4, T * 0.55))
        for d in (-1, 1):
            ctx.move_to(1620 - 120 * d, 420 - 160); ctx.line_to(1620 - 120 * d + 240 * d * p, 420 - 160 + 320 * p); ctx.set_line_width(16); rgb(ctx, ALERT); ctx.stroke()
    sticker(ctx, "quédate hasta el final", 960, 1000, t, T * 0.6, style="orange", size=62)

def s04(ctx, t, T):
    bg_dark(ctx, t)
    p = ease(prog(t, 0.3, 1.6))
    lymph_arm(ctx, 760, 620, 0.9 + 0.5 * ease(prog(t, 2.0, 4.0)), t, p=ease(prog(t, 2.0, 3.5)))
    syringe(ctx, lerp(1500, 1120, p), lerp(200, 330, p), 0.55, ease(prog(t, 1.6, 2.6)), rot=-0.9)
    sticker(ctx, "por dentro", 1500, 900, t, 0.4, style="orange", size=80)

def s05(ctx, t, T):
    bg_warm(ctx, MINT)
    # cabeza de alfiler
    ctx.save(); ctx.translate(330, 560)
    ctx.move_to(0, 40); ctx.line_to(0, 480); ctx.set_line_width(14); rgb(ctx, (0.55, 0.58, 0.66)); ctx.stroke()
    ctx.arc(0, 0, 90, 0, 6.283); rgb(ctx, ALERT); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    rnd = random.Random(4)
    for k in range(90):
        a = rnd.uniform(0, 6.283); r = 80 * math.sqrt(rnd.random())
        ctx.arc(r * math.cos(a), r * math.sin(a), 2.2, 0, 6.283); rgb(ctx, WHITE, 0.85); ctx.fill()
    ctx.restore()
    tag(ctx, "millones en un alfiler", 330, 360, t, 0.5, size=38)
    s = pop(t, T * 0.2)
    if t > T * 0.2:
        ctx.save(); ctx.translate(1050, 560); ctx.scale(s, s); ctx.translate(-1050, -560)
        virus(ctx, 1050, 560, 210, t, mood="angry")
        ctx.restore()
    if t > T * 0.45:
        a = t * 0.4
        callout(ctx, 1050 + 1.42 * 210 * math.cos(a), 560 + 1.42 * 210 * math.sin(a), 1600, 330, "antígeno", t, T * 0.45, size=46)
    if t > T * 0.7: sticker(ctx, "su huella digital", 1560, 860, t, T * 0.7, style="orange", size=60)

def s06(ctx, t, T):
    bg_warm(ctx, ROSE)
    # piel
    ctx.rectangle(0, 0, W, 230); rgb(ctx, (0.96, 0.80, 0.66)); ctx.fill()
    for k in range(12):
        rrect(ctx, k * 165, 180, 165, 70, 12); rgb(ctx, (0.92, 0.70, 0.56)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    tag(ctx, "piel y mucosas", 260, 110, t, 0.3, size=40)
    rnd = random.Random(2)
    for k in range(6):
        ph = (t * 0.12 + k / 6) % 1
        x = 300 + k * 260; y = lerp(80, 900, ph)
        if k in (1, 4) or y < 160:
            blocked = k in (1, 4)
            yy = min(y, 140) if blocked else y
            virus(ctx, x, yy, 40, t, seed=k, alpha=1.0)
        else:
            if y < 700: virus(ctx, x, y, 40, t, seed=k)
    if t > T * 0.25:
        mx = 960 + 380 * math.sin(t * 0.6)
        macro(ctx, mx, 760, 140, t, mouth=0.9, look=(math.cos(t * 0.6), -0.5))
        callout(ctx, mx, 640, 1500, 430, "célula devoradora", t, T * 0.3, size=40)
    if t > T * 0.62: sticker(ctx, "rápida, pero no sabe a quién", 960, 1000, t, T * 0.62, style="orange", size=56)

SHAPES = ["tri", "sq", "circ", "star", "hex"]
def s07(ctx, t, T):
    bg_warm(ctx, LILAC)
    for i, sh in enumerate(SHAPES):
        x = 260 + i * 350
        if t > 0.3 + i * 0.3:
            s = pop(t, 0.3 + i * 0.3)
            ctx.save(); ctx.translate(x, 560); ctx.scale(s, s); ctx.translate(-x, -560)
            bcell(ctx, x, 560, 115, t, shape=sh, awake=False, seed=i)
            ctx.restore()
    tag(ctx, "linfocitos B", 260, 330, t, 0.5, size=42)
    if t > T * 0.3: sticker(ctx, "cada uno, una cerradura", 1100, 150, t, T * 0.3, style="orange", size=60)
    if t > T * 0.55:
        counter_box(ctx, 960, 900, "miles de millones", "de formas distintas (se calcula)", t, T * 0.55, w=760, size=70)

def s08(ctx, t, T):
    bg_warm(ctx, SKYB)
    p = prog(t, 0.6, T * 0.35)
    vx = lerp(1800, 470, ease(p))
    bcell(ctx, 330, 540, 120, t, shape="tri", awake=t > T * 0.35, seed=1)
    virus(ctx, vx, 540 + 40 * math.sin(t * 2) * (1 - p), 70, t, shape="tri")
    if t > T * 0.35:
        n = min(5, int(prog(t, T * 0.4, T * 0.75) * 6))
        tag(ctx, "¡encaja!", 330, 330, t, T * 0.35, size=44)
        cnt = [1, 2, 4, 8, 16, 32][n]
        for k in range(min(cnt, 32)):
            cx = 760 + (k % 8) * 120; cy = 340 + (k // 8) * 130
            bcell(ctx, cx, cy, 46, t, shape="tri", awake=True, seed=k, face=True)
        counter_box(ctx, 1640, 900, f"×{cnt}", "clones", t, T * 0.4, w=340, size=80)
    if t > T * 0.75:
        for k in range(14):
            f = (t * 0.6 + k / 14) % 1
            a = k * 2.4
            antibody(ctx, 1150 + (200 + 600 * f) * math.cos(a) * 0.9, 720 + (100 + 260 * f) * math.sin(a), 0.6, a + 1.57)
        sticker(ctx, "miles cada segundo", 820, 960, t, T * 0.78, style="orange", size=60)

def s09(ctx, t, T):
    bg_warm(ctx, YEL)
    s = pop(t, 0.3)
    antibody(ctx, 330, 560, 2.4 * s, 0)
    callout(ctx, 330 - 90, 560 - 115, 380, 200, "se pega aquí", t, 1.0, size=38)
    tag(ctx, "anticuerpo", 330, 820, t, 0.6, size=42)
    cov = int(10 * ease(prog(t, T * 0.25, T * 0.6)))
    vx = 1080 if t < T * 0.7 else lerp(1080, 1500, ease(prog(t, T * 0.7, T * 0.95)))
    if t < T * 0.95:
        virus(ctx, vx, 540, 120, t, covered=cov, mood="angry" if cov < 10 else "dead")
    body_cell(ctx, 1080, 1060, 260, t)
    if cov >= 10:
        tag(ctx, "llaves tapadas", 1080, 290, t, T * 0.6, size=40)
    if t > T * 0.68:
        macro(ctx, 1620, 560, 150, t, mouth=1.0, look=(-1, 0))
        sticker(ctx, "marcado", 1620, 300, t, T * 0.72, style="orange", size=60)

def s10(ctx, t, T):
    bg_warm(ctx, MINT)
    tcell(ctx, 360, 520, 130, t, "helper")
    tag(ctx, "linfocito T director", 360, 760, t, 0.4, size=38)
    for k in range(3):
        f = (t * 1.2 + k / 3) % 1
        ctx.new_path(); ctx.arc(360, 520, 150 + f * 180, -0.6, 0.6); ctx.set_line_width(8); rgb(ctx, OUT, 1 - f); ctx.stroke()
    if t > T * 0.35:
        p = ease(prog(t, T * 0.35, T * 0.7))
        body_cell(ctx, 1480, 560, 190, t, infected=1.0 - 0.9 * prog(t, T * 0.8, T * 0.95), seed=3)
        tcell(ctx, lerp(1900, 1180, p), 560, 120, t, "killer", look=(1, 0))
        tag(ctx, "linfocito T asesino", 1180, 340, t, T * 0.45, size=38)
        tag(ctx, "célula infectada", 1500, 820, t, T * 0.5, size=38)
    if t > T * 0.82: sticker(ctx, "fin de la fábrica de virus", 960, 990, t, T * 0.82, style="orange", size=56)

def race_graph(ctx, x, y, w, h, t, p, second=False, t0=0.0):
    outline_box(ctx, x, y, w, h, WHITE, r=18)
    ctx.move_to(x + 70, y + 40); ctx.line_to(x + 70, y + h - 60); ctx.line_to(x + w - 40, y + h - 60); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "días →", x + w - 120, y + h - 25, 30, OUT, RUBIK)
    def curve(fn, col, lw=10):
        ctx.new_path()
        for i in range(0, int(100 * p) + 1):
            u = i / 100; X = x + 70 + u * (w - 120); Y = y + h - 60 - fn(u) * (h - 120)
            (ctx.move_to if i == 0 else ctx.line_to)(X, Y)
        ctx.set_line_width(lw); rgb(ctx, col); ctx.stroke()
    if not second:
        curve(lambda u: min(1, (u / 0.45) ** 2) * (1 - clamp((u - 0.55) / 0.3)) if u > 0.55 else min(1, (u / 0.45) ** 2), VIR)
        curve(lambda u: clamp((u - 0.35) / 0.35) ** 1.5, (0.30, 0.50, 0.90))
    else:
        curve(lambda u: 0.25 * math.sin(math.pi * clamp(u / 0.25)) if u < 0.25 else 0, VIR)
        curve(lambda u: clamp(u / 0.12) * 1.0, (0.30, 0.50, 0.90))

def s11(ctx, t, T):
    bg_warm(ctx, PEACH)
    race_graph(ctx, 120, 220, 1080, 700, t, ease(prog(t, 0.5, T * 0.7)))
    tag(ctx, "virus", 330, 280, t, 0.8, size=38)
    tag(ctx, "anticuerpos", 1000, 280, t, T * 0.4, size=38)
    if t > T * 0.35: measure(ctx, 190, 950, 640, 950, "1 o 2 semanas", t, T * 0.35)
    GUIA.draw(ctx, 1450, 600, 0.8, t, mood="scared" if t > T * 0.5 else "think", sweat=t > T * 0.5, look=(-1, 0))
    if t > T * 0.6:
        thermometer(ctx, 1680, 560, 38.5 if t > T * 0.7 else 37, vmin=34, vmax=42, h=300)
    sticker(ctx, "una carrera", 960, 110, t, 0.3, style="orange", size=70)

def s12(ctx, t, T):
    bg_warm(ctx, SKYB)
    bcell(ctx, 330, 560, 130, t, shape="tri", awake=True, col=MEM, glasses=True, seed=2)
    wanted(ctx, 330, 230, 0.45, t, 0.3, rot=0.08)
    tag(ctx, "célula de memoria", 330, 820, t, 0.6, size=40)
    if t > T * 0.35:
        race_graph(ctx, 680, 200, 1100, 640, t, ease(prog(t, T * 0.4, T * 0.7)), second=True)
        tag(ctx, "la segunda vez", 1230, 160, t, T * 0.35, size=40)
    if t > T * 0.75: sticker(ctx, "inmunidad", 1230, 960, t, T * 0.75, style="orange", size=76)

def s13(ctx, t, T):
    bg_warm(ctx, YEL)
    wanted(ctx, 480, 520, 1.2, t, 0.3)
    draw_text(ctx, "=", 900, 540, 140, OUT, ARCHIVO)
    if t > T * 0.35:
        bell(ctx, 1380, 400, 0.9, t)
        GUIA.draw(ctx, 1380, 720, 0.6, t, mood="happy", arm_l=-140, arm_r=140)
        stamp(ctx, "SIN FUEGO", 1380, 980, t, T * 0.55, size=70, color=OKG)
    sticker(ctx, "simulacro", 960, 110, t, T * 0.25, style="orange", size=76)

def type_card(ctx, x, y, title, t, t0, col, draw_icon):
    if t < t0: return
    s = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -250 + 8, -320 + 10, 500, 640, 26); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -250, -320, 500, 640, col, r=26)
    draw_text(ctx, title, 0, 240, 46, OUT, LILITA)
    draw_icon(ctx)
    ctx.restore()

def s14(ctx, t, T):
    bg_warm(ctx, MINT)
    type_card(ctx, 520, 540, "vivo, debilitado", t, 0.3, WHITE, lambda c: virus(c, 0, -40, 130, t, mood="sleep", col=(0.95, 0.62, 0.62)))
    if t > 0.8:
        for k in range(3):
            f = (t * 0.5 + k / 3) % 1
            draw_text(ctx, "z", 700 + 40 * f, 300 - 120 * f, 40 + 20 * f, OUT, LILITA)
    if t > T * 0.4:
        for i, (w, c) in enumerate((("sarampión", PEACH), ("paperas", SKYB), ("rubéola", LILAC))):
            card(ctx, 1380, 300 + i * 200, 480, 140, w, c, t, T * 0.4 + i * 0.4, size=54)
        tag(ctx, "triple viral", 1380, 900, t, T * 0.55, size=44)

def s15(ctx, t, T):
    bg_warm(ctx, SAND)
    type_card(ctx, 330, 540, "muerto", t, 0.3, WHITE, lambda c: virus(c, 0, -40, 110, t, mood="dead", col=(0.75, 0.70, 0.72)))
    def piece(c):
        c.save(); c.translate(0, -40); c.scale(2.4, 2.4)
        c.move_to(0, 50); c.line_to(0, -10); c.set_line_width(8); rgb(c, OUT); c.stroke()
        shape_icon(c, 0, -30, 26, "tri", ANT); c.restore()
    type_card(ctx, 960, 540, "solo un pedazo", t, T * 0.25, WHITE, piece)
    def toxoid(c):
        rrect(c, -70, -150, 140, 200, 24); rgb(c, (0.55, 0.40, 0.70)); c.fill_preserve(); c.set_line_width(7); rgb(c, OUT); c.stroke()
        rrect(c, -36, -200, 72, 56, 10); rgb(c, OUT); c.fill()
        draw_text(c, "☠", 0, -40, 90, WHITE, RUBIK)
        c.move_to(-120, 60); c.line_to(120, -220); c.set_line_width(16); rgb(c, OKG); c.stroke()
    type_card(ctx, 1590, 540, "veneno apagado", t, T * 0.55, WHITE, toxoid)
    if t > T * 0.4: tag(ctx, "hepatitis B · papiloma humano", 960, 150, t, T * 0.4, size=38)
    if t > T * 0.7: tag(ctx, "tétanos", 1590, 150, t, T * 0.7, size=40)

def s16(ctx, t, T):
    bg_warm(ctx, LILAC)
    if t < T * 0.72:
        body_cell(ctx, 760, 560, 380, t, seed=6)
        # ADN protegido en el núcleo
        draw_text(ctx, "ADN", 760 - 57, 520, 40, OUT, LILITA)
        tag(ctx, "núcleo (tu ADN)", 520, 160, t, 0.5, size=36)
        p = ease(prog(t, 0.8, T * 0.25)); fade = 1 - prog(t, T * 0.52, T * 0.66)
        x0 = lerp(1700, 980, p)
        ctx.new_path()
        for i in range(40):
            xx = x0 + i * 14; yy = 700 + 18 * math.sin(i * 0.8 + t * 3)
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.set_line_width(10); rgb(ctx, (0.90, 0.40, 0.55), fade); ctx.stroke()
        if t > 0.8: tag(ctx, "receta (ARN mensajero)", 1500, 860, t, 0.9, size=36)
        if t > T * 0.25:
            n = int(6 * prog(t, T * 0.25, T * 0.5))
            for k in range(n):
                shape_icon(ctx, 900 + (k % 3) * 70, 360 + (k // 3) * 70, 22, "tri", ANT)
            tag(ctx, "pedacito inofensivo", 1050, 250, t, T * 0.3, size=36)
        if t > T * 0.5: sticker(ctx, "se deshace en días", 1450, 420, t, T * 0.5, style="orange", size=56)
    else:
        medal(ctx, 960, 620, 1.4, t)
        tag(ctx, "Katalin Karikó", 520, 520, t, T * 0.74, size=46)
        tag(ctx, "Drew Weissman", 1400, 520, t, T * 0.76, size=46)
        sticker(ctx, "premio Nobel de Medicina", 960, 130, t, T * 0.78, style="orange", size=62)

def s17(ctx, t, T):
    bg_warm(ctx, PEACH)
    wanted(ctx, 520, 540, 1.0, t, 0.2)
    bell(ctx, 960, 300, 0.7, t)
    tag(ctx, "adyuvante", 960, 470, t, 0.6, size=44)
    if t > T * 0.35:
        bcell(ctx, 1250, 760, 90, t, awake=True, seed=4)
        tcell(ctx, 1480, 760, 90, t, "helper", look=(-1, -0.5))
        macro(ctx, 1710, 760, 95, t, look=(-1, -0.5))
        sticker(ctx, "¡atención!", 1480, 450, t, T * 0.5, style="orange", size=66)
    if t > T * 0.7: tag(ctx, "por ejemplo, sales de aluminio", 960, 1010, t, T * 0.7, size=38)

def s18(ctx, t, T):
    bg_warm(ctx, SKYB)
    lymph_arm(ctx, 560, 620, 1.0, t, p=1.0, glow=1.0 if t > T * 0.45 else 0.0)
    callout(ctx, 560 + 290, 620 - 170, 1150, 230, "músculo del hombro", t, 0.6, size=40)
    if t > T * 0.35: callout(ctx, 560 + 140, 620 + 70, 1150, 470, "ganglios de la axila", t, T * 0.35, size=40)
    if t > T * 0.55:
        ctx.save(); ctx.translate(1500, 780)
        blob(ctx, 220, t, 3, amp=0.04); rgb(ctx, (0.80, 0.94, 0.80)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
        bcell(ctx, 1420, 780, 60, t, awake=True, seed=1); tcell(ctx, 1590, 780, 60, t, "helper", look=(-1, 0))
        tag(ctx, "el cuartel", 1500, 580, t, T * 0.58, size=40)

def s19(ctx, t, T):
    bg_warm(ctx, ROSE)
    GUIA.draw(ctx, 560, 600, 0.85, t, mood="think", arm_l=-60, arm_r=20, sweat=True)
    for k in range(3):
        f = (t * 1.5 + k / 3) % 1
        ctx.new_path(); ctx.arc(470, 430, 40 + 50 * f, 0, 6.283); ctx.set_line_width(6); rgb(ctx, ALERT, 1 - f); ctx.stroke()
    tag(ctx, "brazo adolorido", 560, 200, t, 0.4, size=42)
    if t > T * 0.3: card(ctx, 560, 960, 420, 120, "1 o 2 días", WHITE, t, T * 0.3, size=56)
    if t > T * 0.5:
        dumbbell(ctx, 1380, 520, 1.6, 0.4 * math.sin(t * 2))
        tag(ctx, "como después de entrenar", 1380, 760, t, T * 0.55, size=40)
    if t > T * 0.75: sticker(ctx, "el simulacro en marcha", 1380, 950, t, T * 0.75, style="orange", size=56)

def s20(ctx, t, T):
    bg_warm(ctx, SAND)
    card(ctx, 400, 380, 520, 300, "tétanos", WHITE, t, 0.4, size=64, sub="refuerzo cada 10 años")
    if t > T * 0.35:
        f = clamp((t - T * 0.45) / (T * 0.25))
        wanted(ctx, 1080, 520, 0.85, t, T * 0.35, col=VIR, shape="tri")
        virus(ctx, 1560, 520, 110, t, col=lerp_c(VIR, (0.40, 0.55, 0.90), f), shape="tri" if f < 0.5 else "sq")
        tag(ctx, "gripe: cambia de cara", 1320, 240, t, T * 0.4, size=42)
        if f > 0.6: stamp(ctx, "NO COINCIDE", 1080, 830, t, T * 0.62, size=56, color=ALERT)
    if t > T * 0.78: sticker(ctx, "tus dudas: con tu médico", 960, 990, t, T * 0.78, style="orange", size=56)

def s21(ctx, t, T):
    bg_warm(ctx, PEACH)
    cx, cy = 960, 560
    person_icon(ctx, cx, cy + 20, 2.0, VIR)
    virus(ctx, cx + 60, cy - 110, 30, t)
    tag(ctx, "sarampión", 260, 150, t, 0.4, size=44)
    for k in range(10):
        a = -math.pi / 2 + k * 6.283 / 10
        px, py = cx + 380 * math.cos(a), cy + 330 * math.sin(a)
        tt = T * 0.3 + k * 0.25
        inf = k != 6 and t > tt + 0.4
        if t > tt: arrow(ctx, cx + 120 * math.cos(a), cy + 110 * math.sin(a), px - 70 * math.cos(a), py - 60 * math.sin(a), col=VIR if k != 6 else GRAY, lw=7, p=ease(prog(t, tt, tt + 0.4)))
        person_icon(ctx, px, py + 20, 1.4, VIR if inf else (0.75, 0.75, 0.78))
    if t > T * 0.75: counter_box(ctx, 1640, 880, "9 de 10", "sin protección, cercanos", t, T * 0.75, w=420, size=80)
    tag(ctx, "CDC de EE. UU.", 260, 980, t, T * 0.8, size=36)

def s22(ctx, t, T):
    bg_warm(ctx, MINT)
    cols, rows = 20, 8; gx, gy = 70, 100; x0, y0 = 300, 230
    rnd = random.Random(9); unv = set(rnd.sample(range(cols * rows), 8))
    baby = 4 * cols + 9
    p = prog(t, 0.3, T * 0.4)
    for i in range(cols * rows):
        c, r = i % cols, i // cols
        sh = i not in unv and i != baby and (i / (cols * rows)) < p
        col = (0.55, 0.80, 0.60) if sh else (0.80, 0.80, 0.82)
        if i == baby: col = (0.98, 0.85, 0.55)
        person_icon(ctx, x0 + c * gx, y0 + r * gy, 0.9 if i != baby else 0.7, col, shield=sh)
    if t > T * 0.35:
        counter_box(ctx, 1700, 300, "95 %", "vacunados", t, T * 0.35, w=340, size=90)
    if t > T * 0.5:
        f = prog(t, T * 0.5, T * 0.8)
        vx = x0 + lerp(0, 9 * gx, f); vy = y0 + 4 * gy - 70
        virus(ctx, vx, vy, 32, t)
        if f > 0.95: stamp(ctx, "SIN CAMINO", 1000, 1010, t, T * 0.8, size=60, color=OKG)
        tag(ctx, "bebé protegido", x0 + 9 * gx, y0 + 4 * gy + 70, t, T * 0.6, size=32)
    if t > T * 0.85: sticker(ctx, "inmunidad de grupo", 1650, 650, t, T * 0.85, style="orange", size=52)

def s23(ctx, t, T):
    bg_warm(ctx, YEL)
    if t < T * 0.42:
        GUIA.draw(ctx, 560, 620, 0.85, t, mood="angry", look=(1, 0), arm_r=-130)
        bubble_x = 1240
        outline_box(ctx, bubble_x - 420, 260, 840, 200, WHITE, r=40)
        draw_text(ctx, "«la vacuna de la gripe", bubble_x, 330, 50, OUT, LILITA)
        draw_text(ctx, "me dio gripe»", bubble_x, 400, 50, OUT, LILITA)
        if t > T * 0.2: stamp(ctx, "NO PUEDE", 1240, 700, t, T * 0.2, size=100, color=ALERT)
        if t > T * 0.28: tag(ctx, "virus inactivado o solo una proteína", 1240, 900, t, T * 0.28, size=40)
    else:
        sticker(ctx, "lo que sí puede pasar", 960, 130, t, T * 0.42, style="orange", size=64)
        items = [("dolor de cuerpo\nun día", PEACH), ("otro virus\ndel resfriado", SKYB), ("la gripe llegó\nantes de 2 semanas", LILAC)]
        for i, (w, c) in enumerate(items):
            card(ctx, 380 + i * 580, 560, 520, 300, w, c, t, T * 0.48 + i * T * 0.12, size=50)
        tag(ctx, "CDC de EE. UU.", 960, 900, t, T * 0.8, size=36)

def s24(ctx, t, T):
    bg_warm(ctx, SKYB)
    fridge(ctx, 330, 600, 1.0)
    vial(ctx, 330, 700, 0.5, "")
    thermometer(ctx, 620, 560, 2 + 6 * (0.5 + 0.5 * math.sin(t)), vmin=-80, vmax=30, h=420)
    tag(ctx, "entre 2 y 8 °C", 460, 180, t, 0.5, size=44)
    if t > T * 0.3:
        thermometer(ctx, 1000, 560, lerp(8, -70, ease(prog(t, T * 0.3, T * 0.5))), vmin=-80, vmax=30, h=420)
        cold_flakes(ctx, 1000, 560, t, n=8, spread=170)
        tag(ctx, "algunas de ARN: -70 °C", 1000, 180, t, T * 0.35, size=40)
    if t > T * 0.55:
        steps = ["camión", "avión", "refri"]
        step_cards(ctx, steps, 1180, 840, t, T * 0.55, gap=260, w=230, h=130)
        sticker(ctx, "cadena de frío", 1600, 560, t, T * 0.75, style="orange", size=60)

def s25(ctx, t, T):
    bg_warm(ctx, SEPIA)
    sticker(ctx, "viruela", 330, 150, t, 0.3, size=76)
    silhouettes(ctx, 260, 330, 24, 5, int(120 * prog(t, 0.6, T * 0.6)), t, 0.6, gap=60)
    if t > T * 0.45: counter_box(ctx, 1460, 930, "≈ 300 millones", "de muertes en el siglo XX (OMS)", t, T * 0.45, w=760, size=72)

def s26(ctx, t, T):
    proj = mapproj()
    IM.world_map(ctx, t, proj)
    for i, (lon, lat, lab, dy) in enumerate(((105, 35, "China", -60), (78, 22, "India", 60), (32, 40, "Imperio otomano", 60))):
        x, y = proj(lon, lat)
        IM.pinpoint(ctx, x, y, lab, t, 0.5 + i * 0.5, dy=dy, size=36)
    if t > T * 0.45:
        x, y = proj(-1, 52)
        IM.pinpoint(ctx, x, y, "Inglaterra, 1721", t, T * 0.45, dy=-70, size=40)
        MARY.draw(ctx, 300, 690, 0.95, t, expr="determined", look=(1, 0), arm_r=-60)
        tag(ctx, "Lady Mary Wortley Montagu", 330, 1020, t, T * 0.5, size=36)
    if t > T * 0.72: stamp(ctx, "ARRIESGADO", 1450, 900, t, T * 0.72, size=70, color=ALERT)

def countryside(ctx, t):
    AV.sky(ctx, (0.62, 0.82, 0.95), (0.95, 0.93, 0.86), 640)
    for k, (y, c) in enumerate(((620, (0.55, 0.75, 0.48)), (700, (0.48, 0.70, 0.42)))):
        ctx.move_to(0, H); ctx.line_to(0, y)
        for i in range(8): ctx.curve_to(i * 260 + 90, y - 80 + k * 20, i * 260 + 170, y - 80 + k * 20, (i + 1) * 260, y)
        ctx.line_to(W, H); ctx.close_path(); rgb(ctx, c); ctx.fill()
    for k in range(7):
        x = 80 + k * 300
        ctx.move_to(x, 820); ctx.line_to(x, 900); ctx.set_line_width(10); rgb(ctx, WOOD_D); ctx.stroke()
    ctx.move_to(0, 840); ctx.line_to(W, 840); ctx.move_to(0, 875); ctx.line_to(W, 875); ctx.set_line_width(7); rgb(ctx, WOOD); ctx.stroke()

def s27(ctx, t, T):
    countryside(ctx, t)
    cow(ctx, 520, 700, 0.95, t)
    SARAH.draw(ctx, 900, 640, 0.9, t, expr="happy", look=(-1, 0), arm_l=-40)
    if t > 0.6:
        outline_box(ctx, 960, 200, 520, 170, WHITE, r=40)
        draw_text(ctx, "«las lecheras no", 1220, 260, 42, OUT, LILITA)
        draw_text(ctx, "se enferman de viruela»", 1220, 320, 42, OUT, LILITA)
    if t > T * 0.5:
        JENNER.draw(ctx, lerp(2050, 1500, ease(prog(t, T * 0.5, T * 0.75))), 640, 0.95, t, expr="determined", look=(-1, 0), walk=t if t < T * 0.75 else 0)
        tag(ctx, "Edward Jenner, médico rural", 1500, 1010, t, T * 0.7, size=38)

def s28(ctx, t, T):
    countryside(ctx, t)
    calendar("MAYO", 14, 1796, RED).blit(ctx, 260, 230, rot=-0.05, scale=0.7 * pop(t, 0.3))
    cow(ctx, 560, 690, 0.7, t)
    tag(ctx, "Blossom", 560, 470, t, 0.8, size=40)
    SARAH.draw(ctx, 940, 640, 0.9, t, expr="neutral", look=(1, 0), arm_r=-60)
    tag(ctx, "Sarah Nelmes", 940, 1010, t, 1.2, size=36)
    if t > T * 0.4:
        JENNER.draw(ctx, 1300, 640, 0.95, t, expr="neutral", look=(1, 0), arm_r=-80)
        JAMES.draw(ctx, 1620, 760, 0.6, t, expr="scared" if t < T * 0.75 else "neutral", look=(-1, 0))
        tag(ctx, "James Phipps, 8 años", 1600, 1010, t, T * 0.5, size=36)
        p = ease(prog(t, T * 0.55, T * 0.8))
        if p > 0: string(ctx, 990, 560, lerp(990, 1580, p), lerp(560, 690, p), 1.0)

def s29(ctx, t, T):
    bg_warm(ctx, SAND)
    if t < T * 0.5:
        card(ctx, 330, 230, 380, 140, "julio 1796", WHITE, t, 0.3, size=54)
        JAMES.draw(ctx, 820, 560, 1.15, t, expr="happy", look=(1, 0), arm_l=-140, arm_r=140)
        if t > T * 0.18: stamp(ctx, "NO ENFERMÓ", 1380, 520, t, T * 0.18, size=90, color=OKG)
        if t > T * 0.3: tag(ctx, "hoy sería impensable", 1380, 780, t, T * 0.3, size=40)
    else:
        f = ease(prog(t, T * 0.52, T * 0.66))
        cow(ctx, 430, 520, 0.6, t)
        card(ctx, 960, 340, 360, 140, "vacca", PAPER, t, T * 0.5, size=72)
        arrow(ctx, 1160, 340, 1360, 340, p=f)
        if f > 0.9: card(ctx, 1600, 340, 420, 150, "vacuna", YEL, t, T * 0.66, size=80)
        if t > T * 0.75:
            PASTEUR.draw(ctx, 1200, 700, 0.75, t, expr="neutral", look=(-1, 0))
            tag(ctx, "Louis Pasteur", 1200, 990, t, T * 0.75, size=38)
            sticker(ctx, "en honor a Jenner", 700, 860, t, T * 0.8, style="orange", size=56)

def hourglass(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    f = (t * 0.2) % 1
    ctx.move_to(-80, -120); ctx.line_to(80, -120); ctx.line_to(10, 0); ctx.line_to(80, 120); ctx.line_to(-80, 120); ctx.line_to(-10, 0); ctx.close_path()
    rgb(ctx, (0.90, 0.95, 1.0)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(-80 * (1 - f) * 0.8, -120 + 110 * f); ctx.line_to(80 * (1 - f) * 0.8, -120 + 110 * f); ctx.line_to(0, -8); ctx.close_path(); rgb(ctx, (0.95, 0.80, 0.40)); ctx.fill()
    ctx.move_to(-70 * f, 118); ctx.line_to(70 * f, 118); ctx.line_to(0, 118 - 90 * f); ctx.close_path(); ctx.fill()
    for yy in (-130, 130): rrect(ctx, -100, yy - 12, 200, 24, 8); rgb(ctx, WOOD_D); ctx.fill()
    ctx.restore()

def s30(ctx, t, T):
    bg_warm(ctx, PEACH)
    vial(ctx, 300, 560, 0.9, "linfa")
    hourglass(ctx, 560, 560, 0.9, t)
    tag(ctx, "dura pocos días", 430, 860, t, 0.5, size=40)
    if t > T * 0.25:
        fridge(ctx, 960, 560, 0.7)
        p = ease(prog(t, T * 0.28, T * 0.4))
        for d in (-1, 1):
            ctx.move_to(960 - 130 * d, 340); ctx.line_to(960 - 130 * d + 260 * d * p, 340 + 440 * p); ctx.set_line_width(16); rgb(ctx, ALERT); ctx.stroke()
    if t > T * 0.5:
        BALMIS.draw(ctx, 1480, 560, 1.0, t, expr="surprised" if t < T * 0.75 else "happy", look=(-1, -0.3), arm_r=-150 if t > T * 0.75 else 20)
        tag(ctx, "Francisco Javier de Balmis", 1480, 1000, t, T * 0.55, size=38)
        if t > T * 0.75:
            ctx.arc(1600, 190, 60, 0, 6.283); rgb(ctx, (1.0, 0.92, 0.45)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
            sticker(ctx, "llevarla viva", 1220, 200, t, T * 0.78, style="orange", size=60)

def s31(ctx, t, T):
    sea(ctx, t, 640)
    sailship(ctx, lerp(700, 1100, prog(t, 0, T)), 790, 0.85, t, kids=6)
    calendar("NOV", 30, 1803, RED).blit(ctx, 230, 230, rot=-0.06, scale=0.65 * pop(t, 0.3))
    tag(ctx, "La Coruña, España", 230, 420, t, 0.6, size=38)
    counter_box(ctx, 1600, 220, "22 niños", "huérfanos, de 3 a 10 años", t, T * 0.25, w=520, size=80)
    if t > T * 0.5:
        # brazo a brazo
        ox, oy = 1600, 520
        for k in range(4):
            x = ox - 210 + k * 140
            ctx.arc(x, oy, 50, 0, 6.283); rgb(ctx, SKIN); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
            eyes(ctx, x, oy - 5, 10, t, "neutral", seed=k)
            if k < 3: arrow(ctx, x + 50, oy, x + 92, oy, col=ALERT, lw=7, p=ease(prog(t, T * 0.55 + k * 0.4, T * 0.55 + k * 0.4 + 0.4)))
        tag(ctx, "cada 9 o 10 días, 2 niños", 1600, 640, t, T * 0.6, size=34)
        sticker(ctx, "brazo a brazo", 1600, 400, t, T * 0.7, style="orange", size=54)

ROUTE = [(-8.4, 43.4, "La Coruña"), (-66.1, 18.4, "Puerto Rico"), (-66.9, 10.5, "Venezuela"), (-82.4, 23.1, "Cuba"), (-99.1, 19.4, "México"),
         (120.9, 14.6, "Filipinas"), (113.5, 22.2, "China")]
DYS = [-60, -55, 60, -110, 60]
def s32(ctx, t, T):
    if t < T * 0.6:
        proj = IM.MapProj(cx=960, cy=560, s=7.0, lon0=-50.0, lat0=20.0)
        IM.world_map(ctx, t, proj)
        P = proj.pts([(lon, lat) for lon, lat, _ in ROUTE[:5]])
        p = prog(t, 0.6, T * 0.5)
        IM.draw_poly(ctx, P, p, col=ALERT, lw=8)
        for i, (lon, lat, lab) in enumerate(ROUTE[:5]):
            t0 = 0.6 + i * (T * 0.5 - 0.6) / 4
            if t >= t0:
                x, y = proj(lon, lat); IM.pinpoint(ctx, x, y, lab, t, t0, dy=DYS[i], size=34)
        tag(ctx, "1804", 300, 160, t, 1.0, size=44)
    else:
        proj = IM.MapProj(cx=960, cy=560, s=4.6, lon0=10.0, lat0=12.0)
        IM.world_map(ctx, t, proj)
        q = ease(prog(t, T * 0.62, T * 0.8))
        x1, y1 = proj(-99.1, 19.4); x2, y2 = proj(120.9, 14.6)
        IM.pinpoint(ctx, x1, y1, "México", t, T * 0.6, dy=-55, size=34)
        ctx.save(); ctx.set_dash([18, 14])
        arrow(ctx, x1 - 20, y1 + 10, 20, y1 + 30, col=ALERT, lw=8, p=q)
        if q >= 1: arrow(ctx, 1900, y2 + 20, x2 + 22, y2 + 4, col=ALERT, lw=8, p=ease(prog(t, T * 0.8, T * 0.9)))
        ctx.restore()
        if t > T * 0.88:
            IM.pinpoint(ctx, x2, y2, "Filipinas", t, T * 0.88, dy=60, size=34)
            x3, y3 = proj(113.5, 22.2); IM.pinpoint(ctx, x3, y3, "China", t, T * 0.92, dy=-55, size=34)
        tag(ctx, "+25 niños mexicanos, por el Pacífico", 760, 980, t, T * 0.65, size=36)
    ZENDAL.draw(ctx, 1700, 690, 0.8, t, expr="happy", look=(-1, 0), arm_l=-30)
    KIDS[0].draw(ctx, 1560, 790, 0.5, t, expr="neutral", look=(1, 0))
    tag(ctx, "Isabel Zendal", 1680, 1010, t, 0.5, size=36)

def s33(ctx, t, T):
    bg_warm(ctx, YEL)
    stamp(ctx, "PRIMERA EXPEDICIÓN", 960, 230, t, 0.3, size=70, color=RED, rot=-0.05)
    tag(ctx, "sanitaria internacional de la historia", 960, 360, t, 0.8, size=40)
    if t > T * 0.4:
        card(ctx, 560, 680, 620, 260, "Operación\nBalmis", SKYB, t, T * 0.4, size=64, sub="2020")
        card(ctx, 1360, 680, 620, 260, "Hospital\nIsabel Zendal", MINT, t, T * 0.5, size=60, sub="Madrid, 2020")

def s34(ctx, t, T):
    if t < T * 0.5:
        proj = IM.MapProj(cx=960, cy=560, s=9.0, lon0=35.0, lat0=5.0)
        IM.world_map(ctx, t, proj)
        x, y = proj(44.9, 1.7)
        IM.pinpoint(ctx, x, y, "Merca, Somalia", t, 0.5, size=40)
        card(ctx, 360, 240, 460, 150, "octubre 1977", WHITE, t, 1.0, size=56)
        tag(ctx, "último caso natural: se curó", 1300, 960, t, T * 0.25, size=40)
    else:
        bg_warm(ctx, MINT)
        calendar("MAYO", 8, 1980, NAVY).blit(ctx, 420, 520, rot=-0.05, scale=0.95 * pop(t, T * 0.5))
        IM.globe(ctx, 1250, 520, 280, t)
        stamp(ctx, "ERRADICADA", 1250, 560, t, T * 0.62, size=100, color=OKG)
        sticker(ctx, "la única enfermedad humana borrada", 960, 960, t, T * 0.75, style="orange", size=52)

def s35(ctx, t, T):
    bg_warm(ctx, LILAC)
    if t < T * 0.62:
        calendar("ABRIL", 12, 1955, RED).blit(ctx, 230, 230, rot=-0.06, scale=0.6 * pop(t, 0.3))
        def inner(c):
            rgb(c, (0.75, 0.78, 0.76)); c.paint()
            SALK.draw(c, -70, 60, 0.6, t, expr="happy" if t > T * 0.35 else "neutral", look=(1, 0))
            MURROW.draw(c, 120, 60, 0.6, t, expr="neutral", look=(-1, 0), flip=False)
        tv(ctx, 860, 560, 1.15, t, inner)
        tag(ctx, "Jonas Salk", 720, 980, t, 0.8, size=38)
        tag(ctx, "Edward Murrow (CBS)", 1050, 140, t, T * 0.15, size=36)
        if t > T * 0.3:
            sunface(ctx, 1600, 420, 120, t)
            sticker(ctx, "¿patentar el sol?", 1600, 700, t, T * 0.35, style="orange", size=56)
    else:
        sticker(ctx, "polio salvaje desde 1988", 960, 130, t, T * 0.62, style="orange", size=60)
        f = ease(prog(t, T * 0.68, T * 0.85))
        outline_box(ctx, 300, 300, 1320, 620, WHITE, r=20)
        h1 = 520; h2 = lerp(520, 5, f)
        outline_box(ctx, 520, 880 - h1, 300, h1, VIR, r=10)
        outline_box(ctx, 1100, 880 - h2, 300, max(h2, 6), VIR, r=4)
        draw_text(ctx, "1988", 670, 960, 44, OUT, LILITA); draw_text(ctx, "hoy", 1250, 960, 44, OUT, LILITA)
        if f > 0.9: counter_box(ctx, 1250, 560, "−99 %", "de casos (OMS)", t, T * 0.86, w=380, size=90)

def library(ctx, t):
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.55, 0.38, 0.26)); ctx.fill()
    for k in range(2):
        x0 = 60 + k * 1420
        outline_box(ctx, x0, 120, 400, 860, (0.45, 0.28, 0.16), r=6)
        for r in range(5):
            y = 160 + r * 165
            for b in range(9):
                rrect(ctx, x0 + 20 + b * 41, y + 10 + (b % 3) * 6, 34, 130 - (b % 3) * 6, 4)
                rgb(ctx, [(0.70, 0.25, 0.20), (0.25, 0.40, 0.60), (0.80, 0.65, 0.30), (0.30, 0.50, 0.35)][(b + r) % 4]); ctx.fill()
            ctx.rectangle(x0 + 10, y + 145, 380, 14); rgb(ctx, (0.35, 0.22, 0.12)); ctx.fill()
    ctx.rectangle(0, 980, W, 100); rgb(ctx, (0.40, 0.26, 0.16)); ctx.fill()

def s36(ctx, t, T):
    if t < T * 0.55:
        library(ctx, t)
        hide(ctx, 960, 470, 1.25 * pop(t, 0.3))
        tag(ctx, "la piel de Blossom", 960, 120, t, 0.6, size=44)
        tag(ctx, "St George's, Londres", 960, 860, t, T * 0.2, size=40)
        sticker(ctx, "todavía existe", 1450, 860, t, T * 0.3, style="orange", size=56)
    else:
        bg_warm(ctx, PEACH)
        counter_box(ctx, 960, 470, f"{int(94 * ease(prog(t, T * 0.6, T * 0.85)))} millones", "de vidas, por la vacuna del sarampión", t, T * 0.57, w=900, size=96)
        tag(ctx, "OMS · The Lancet, 2024", 960, 700, t, T * 0.7, size=38)
        vial(ctx, 300, 620, 0.9, "sarampión", (0.98, 0.75, 0.70))

def s37(ctx, t, T):
    bg_warm(ctx, SKYB)
    sticker(ctx, "NO MATA NI UN VIRUS", 960, 120, t, 0.2, style="orange", size=72)
    wanted(ctx, 420, 560, 0.95, t, 0.6)
    if t > T * 0.3:
        bcell(ctx, 900, 520, 90, t, awake=True, seed=1)
        tcell(ctx, 1110, 520, 90, t, "helper", seed=2)
        tcell(ctx, 1320, 520, 90, t, "killer", seed=3)
        bcell(ctx, 1530, 520, 90, t, awake=True, col=MEM, glasses=True, seed=4)
    if t > T * 0.6:
        GUIA.draw(ctx, 1210, 800, 0.45, t, mood="happy", arm_l=-150, arm_r=150)
        sticker(ctx, "el trabajo lo haces tú", 1210, 1000, t, T * 0.65, size=56)

def s38(ctx, t, T):
    bg_warm(ctx, LILAC)
    card(ctx, 560, 520, 640, 340, "no mata\nningún virus", PEACH, t, 0.3, size=66)
    card(ctx, 1360, 520, 640, 340, "cruzó el mar\nen 22 niños", MINT, t, 0.7, size=66)
    draw_text(ctx, "¿o?", 960, 520 + 8 * math.sin(t * 3), 100, OUT, LILITA)
    sticker(ctx, "te leo en los comentarios", 960, 920, t, T * 0.4, style="orange", size=60)

def s39(ctx, t, T):
    bg_warm(ctx, YEL)
    GUIA.draw(ctx, 960, 600, 0.85, t, mood="happy", look=(0, 0), arm_l=-150, arm_r=150)
    for i, (w, c) in enumerate((("like", PEACH), ("suscríbete", MINT), ("compártelo", SKYB))):
        card(ctx, 420 + i * 540, 220, 400, 140, w, c, t, 0.4 + i * 0.4, size=56)
    sticker(ctx, "nos vemos en el próximo video", 960, 1000, t, T * 0.5, style="orange", size=54)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 40)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
