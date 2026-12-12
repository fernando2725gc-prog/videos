# Escenas: Ada Blackjack (isla Wrangel, 1921-1923). Reutiliza el hielo, mar y nieve de Shackleton.
import sys, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from comun import *
_spec = importlib.util.spec_from_file_location("shk_escenas", os.path.join(HERE, "..", "shackleton", "escenas.py"))
shk = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(shk)
polar_bg, snow, sea, tent, floe, iceberg, polar_char, mountains, shake, cracks = (
    shk.polar_bg, shk.snow, shk.sea, shk.tent, shk.floe, shk.iceberg, shk.polar_char, shk.mountains, shk.shake, shk.cracks)
ICE, ICE_D, ICE_B, SEA, SEA_D = shk.ICE, shk.ICE_D, shk.ICE_B, shk.SEA, shk.SEA_D
CAP_RED, CAP_TEAL, CAP_GRAY, CAP_GOLD = shk.CAP_RED, shk.CAP_TEAL, shk.CAP_GRAY, shk.CAP_GOLD

ASKIN = (0.80, 0.60, 0.45)
PARKA = (0.55, 0.38, 0.24); FUR = (0.90, 0.86, 0.78)
ADA = Char("ada", outfit=PARKA, hair=HAIR_DARK, style="long", skin=ASKIN, scarf=FUR, shoes=(0.30, 0.20, 0.12))
ADA_H = Char("ada_h", outfit=PARKA, hair=HAIR_DARK, style="long", skin=ASKIN, cap=(0.62, 0.46, 0.30), scarf=FUR, shoes=(0.30, 0.20, 0.12))
BEN = Char("ben", outfit=(0.30, 0.45, 0.62), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False)
CRAW = polar_char("craw", (0.26, 0.32, 0.44), CAP_RED)
KNIGHT = polar_char("knight", (0.42, 0.34, 0.26), CAP_TEAL, beard=HAIR_BROWN)
MAURER = polar_char("maurer", (0.30, 0.36, 0.30), CAP_GOLD, beard=HAIR_DARK)
GALLE = polar_char("galle", (0.45, 0.28, 0.26), CAP_GRAY)
MEN = [CRAW, KNIGHT, MAURER, GALLE]
STEF = Char("stef", outfit=(0.22, 0.24, 0.30), hair=HAIR_GRAY, style="short", skirt=False, shoes=(0.1, 0.1, 0.1))
NOICE = polar_char("noice", (0.20, 0.25, 0.36), (0.15, 0.17, 0.22), beard=HAIR_BROWN)
OFFICIAL = Char("ofi", outfit=(0.16, 0.20, 0.32), hair=HAIR_BROWN, style="short", skirt=False, hat=(0.14, 0.16, 0.26))

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

# ------------------------------------------------------------ objetos
def tower():
    def d(c):
        for x in (-70, 70):
            c.move_to(x * 0.6, -260); c.line_to(x, 0); c.set_line_width(16); rgb(c, WOOD_D); c.stroke()
        for y in (-80, -170):
            w = 60 + (y + 260) * 0.05
            c.move_to(-w, y); c.line_to(w, y - 40); c.move_to(-w, y - 40); c.line_to(w, y); c.set_line_width(8); rgb(c, WOOD_D); c.stroke()
        c.rectangle(-80, -280, 160, 26); rgb(c, WOOD); c.fill()
    return sprite("tower", d, 240, 320)

def schooner(name="", col=(0.18, 0.18, 0.22)):
    def d(c):
        for mx, mh in ((-80, 260), (80, 220)):
            c.rectangle(mx - 6, -mh, 12, mh); rgb(c, WOOD_D); c.fill()
            c.move_to(mx + 8, -mh + 10); c.line_to(mx + 8, -40); c.line_to(mx + 120, -40); c.close_path(); rgb(c, PAPER); c.fill()
        c.move_to(-230, -40); c.line_to(220, -40); c.line_to(180, 40); c.line_to(-200, 40); c.close_path(); rgb(c, col); c.fill()
        c.rectangle(-230, -44, 450, 10); rgb(c, RED); c.fill()
        if name: draw_text(c, name, -10, 6, 26, PAPER, ARCHIVO)
    return sprite(("schooner", name, col), d, 500, 340)

def polar_bear():
    def d(c):
        c.save(); c.scale(1, 0.62); c.arc(0, 0, 150, 0, 6.283); c.restore(); rgb(c, (0.95, 0.93, 0.86)); c.fill()
        c.arc(150, -50, 62, 0, 6.283); c.fill()
        c.arc(205, -38, 26, 0, 6.283); c.fill()
        for x in (-110, -50, 50, 110): rrect(c, x - 26, 40, 52, 90, 22); c.fill()
        c.arc(135, -102, 18, 0, 6.283); c.fill()
        c.arc(228, -42, 9, 0, 6.283); rgb(c, INK); c.fill()
        c.arc(170, -62, 7, 0, 6.283); c.fill()
    return sprite("bear", d, 520, 320)

def fox():
    def d(c):
        c.save(); c.scale(1, 0.55); c.arc(0, 0, 70, 0, 6.283); c.restore(); rgb(c, (0.96, 0.96, 0.94)); c.fill()
        c.move_to(60, -20); c.line_to(130, -40); c.line_to(80, 20); c.close_path(); c.fill()
        c.move_to(80, -30); c.line_to(90, -70); c.line_to(105, -35); c.close_path(); c.fill()
        c.move_to(-60, 0); c.curve_to(-120, -40, -160, 0, -120, 30); c.close_path(); c.fill()
        for x in (-35, 35): c.rectangle(x - 8, 20, 16, 50); c.fill()
        c.arc(128, -40, 6, 0, 6.283); rgb(c, INK); c.fill()
    return sprite("fox", d, 320, 180)

def seal():
    def d(c):
        c.move_to(-150, 20); c.curve_to(-120, -60, 100, -70, 150, -20); c.curve_to(160, 20, 100, 40, -150, 20); c.close_path(); rgb(c, (0.45, 0.45, 0.48)); c.fill()
        c.arc(125, -30, 6, 0, 6.283); rgb(c, INK); c.fill()
        c.move_to(-150, 20); c.line_to(-190, -10); c.line_to(-185, 40); c.close_path(); rgb(c, (0.40, 0.40, 0.43)); c.fill()
    return sprite("seal", d, 400, 140)

def walrus():
    def d(c):
        c.save(); c.scale(1.3, 0.8); c.arc(0, 0, 100, 0, 6.283); c.restore(); rgb(c, (0.62, 0.45, 0.36)); c.fill()
        c.arc(110, -30, 55, 0, 6.283); c.fill()
        for dx in (-12, 12): c.move_to(120 + dx, 0); c.line_to(125 + dx, 80); c.set_line_width(9); rgb(c, PAPER); c.stroke()
        c.arc(125, -50, 6, 0, 6.283); rgb(c, INK); c.fill()
    return sprite("walrus", d, 340, 260)

def dog():
    def d(c):
        rrect(c, -60, -30, 120, 50, 22); rgb(c, (0.50, 0.44, 0.38)); c.fill()
        c.arc(60, -40, 24, 0, 6.283); c.fill()
        c.move_to(52, -60); c.line_to(58, -84); c.line_to(70, -60); c.close_path(); c.fill()
        for x in (-45, -20, 25, 45): c.rectangle(x - 6, 10, 12, 40); c.fill()
        c.move_to(-58, -20); c.line_to(-90, -50); c.set_line_width(8); c.stroke()
    return sprite("dog", d, 220, 150)

def cat():
    def d(c):
        c.arc(0, 0, 40, 0, 6.283); rgb(c, (0.30, 0.28, 0.26)); c.fill()
        c.arc(30, -40, 24, 0, 6.283); c.fill()
        for dx in (-14, 14): c.move_to(30 + dx - 8, -56); c.line_to(30 + dx, -76); c.line_to(30 + dx + 8, -56); c.close_path(); c.fill()
        c.move_to(-36, 10); c.curve_to(-80, 0, -70, -50, -50, -60); c.set_line_width(9); c.stroke()
        for dx in (-8, 8): c.arc(30 + dx, -42, 4, 0, 6.283); rgb(c, (0.95, 0.85, 0.30)); c.fill()
    return sprite("cat", d, 180, 180)

def crate(label=""):
    def d(c):
        c.rectangle(-70, -60, 140, 120); rgb(c, WOOD); c.fill()
        c.rectangle(-70, -60, 140, 14); rgb(c, WOOD_D); c.fill(); c.rectangle(-70, 46, 140, 14); c.fill()
        c.move_to(-70, -46); c.line_to(70, 46); c.set_line_width(8); c.stroke()
        if label: draw_text(c, label, 0, 4, 24, PAPER, ARCHIVO)
    return sprite(("crate", label), d, 170, 150)

def rifle():
    def d(c):
        c.move_to(-200, -6); c.line_to(120, -6); c.line_to(120, 6); c.line_to(-200, 6); c.close_path(); rgb(c, (0.25, 0.25, 0.28)); c.fill()
        c.move_to(60, -10); c.line_to(200, -14); c.line_to(220, 30); c.line_to(150, 34); c.line_to(60, 12); c.close_path(); rgb(c, WOOD); c.fill()
    return sprite("rifle", d, 460, 100)

def trap():
    def d(c):
        c.arc(0, 0, 46, math.pi, 2 * math.pi); c.set_line_width(8); rgb(c, (0.30, 0.30, 0.34)); c.stroke()
        for k in range(7): c.move_to(-40 + k * 13, 0); c.line_to(-40 + k * 13, -12); c.stroke()
        c.rectangle(-60, 0, 120, 10); c.fill()
        c.move_to(50, 4); c.line_to(110, 30); c.set_line_width(4); c.stroke()
    return sprite("trap", d, 260, 120)

def diary_page(lines, title):
    def d(c):
        rrect(c, -330, -230, 660, 460, 10); rgb(c, (0.96, 0.93, 0.84)); c.fill()
        for k in range(9): c.rectangle(-300, -150 + k * 40, 600, 2); rgb(c, (0.60, 0.70, 0.85), 0.6); c.fill()
        c.rectangle(-250, -220, 3, 440); rgb(c, RED, 0.5); c.fill()
        draw_text(c, title, 40, -185, 34, INK, RUBIK)
        for k, ln in enumerate(lines): draw_text(c, ln, 40, -128 + k * 40, 30, (0.15, 0.20, 0.45), RUBIK)
    return sprite(("diary", title, tuple(lines)), d, 700, 500)

def newspaper(head, sub):
    def d(c):
        rrect(c, -330, -230, 660, 460, 6); rgb(c, (0.94, 0.92, 0.86)); c.fill()
        draw_text(c, "THE DAILY NEWS · 1923", 0, -190, 26, INK, ARCHIVO)
        c.rectangle(-300, -168, 600, 4); rgb(c, INK); c.fill()
        draw_text(c, head, 0, -110, 40 if len(head) > 16 else 52, INK, ARCHIVO)
        draw_text(c, sub, 0, -50, 30, INK, RUBIK)
        c.rectangle(-300, -10, 280, 200); rgb(c, (0.72, 0.72, 0.70)); c.fill()
        for k in range(8): c.rectangle(10, -5 + k * 25, 290, 10); rgb(c, (0.55, 0.55, 0.55)); c.fill()
    return sprite(("news", head, sub), d, 700, 500)

def gravestone():
    def d(c):
        c.move_to(-180, 220); c.line_to(-180, -100); c.curve_to(-180, -260, 180, -260, 180, -100); c.line_to(180, 220); c.close_path()
        rgb(c, (0.62, 0.64, 0.66)); c.fill()
        rrect(c, -140, -80, 280, 170, 10); rgb(c, (0.78, 0.62, 0.32)); c.fill()
        draw_text(c, "ADA BLACKJACK", 0, -120, 30, INK, ARCHIVO)
        draw_text(c, "HEROÍNA", 0, -36, 38, INK, ARCHIVO)
        draw_text(c, "expedición a la", 0, 12, 24, INK, RUBIK)
        draw_text(c, "isla Wrangel", 0, 50, 28, INK, RUBIK)
    return sprite("grave", d, 400, 520)

def flag_uk():
    def d(c):
        c.rectangle(-6, -200, 10, 200); rgb(c, WOOD_D); c.fill()
        c.rectangle(4, -200, 150, 90); rgb(c, (0.15, 0.22, 0.50)); c.fill()
        c.move_to(4, -200); c.line_to(154, -110); c.move_to(154, -200); c.line_to(4, -110); c.set_line_width(14); rgb(c, PAPER); c.stroke()
        c.move_to(79, -200); c.line_to(79, -110); c.move_to(4, -155); c.line_to(154, -155); c.set_line_width(20); c.stroke()
        c.set_line_width(10); rgb(c, RED); c.stroke()
    return sprite("flaguk", d, 200, 240)

def house(col=(0.80, 0.74, 0.62), label=""):
    def d(c):
        c.rectangle(-180, -170, 360, 170); rgb(c, col); c.fill()
        c.move_to(-200, -170); c.line_to(0, -270); c.line_to(200, -170); c.close_path(); rgb(c, (0.45, 0.30, 0.26)); c.fill()
        for x in (-110, 110): c.rectangle(x - 35, -130, 70, 60); rgb(c, (0.98, 0.86, 0.50)); c.fill()
        c.rectangle(-30, -100, 60, 100); rgb(c, WOOD_D); c.fill()
        if label: draw_text(c, label, 0, -205, 24, PAPER, ARCHIVO)
    return sprite(("house", col, label), d, 440, 320)

def lemon():
    def d(c):
        c.save(); c.scale(1.2, 0.9); c.arc(0, 0, 50, 0, 6.283); c.restore(); rgb(c, (0.98, 0.85, 0.25)); c.fill()
        c.arc(58, 0, 10, 0, 6.283); c.fill()
    return sprite("lemon", d, 160, 120)

# ------------------------------------------------------------ fondos y piezas
def tundra(ctx, t, camx=0.0, night=False, horizon=650):
    polar_bg(ctx, t, night=night, camx=camx, bergs=False, horizon=horizon)
    mountains(3, (0.70, 0.75, 0.82)).blit(ctx, 960 - camx * 0.2, horizon - 60, scale=0.6)
    ctx.rectangle(0, horizon, W, H - horizon); rgb(ctx, (0.84, 0.88, 0.90) if not night else (0.45, 0.52, 0.64)); ctx.fill()

def shore(ctx, t, night=False, horizon=560, beach_y=820):
    polar_bg(ctx, t, night=night, bergs=True, ground=False, horizon=horizon)
    sea(ctx, t, y=horizon, rough=0.6)
    ctx.move_to(0, beach_y);
    for x in range(0, W + 60, 60): ctx.line_to(x, beach_y + 12 * math.sin(x / 140))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, (0.62, 0.58, 0.52) if not night else (0.35, 0.36, 0.42)); ctx.fill()
    for k in range(5):
        floe(260, 70, k + 30).blit(ctx, (k * 430 + t * 12) % (W + 300) - 150, horizon + 120 + (k % 2) * 60, scale=0.7)

def ada_on_tower(ctx, t, x=1300, base=900, s=1.0, expr="neutral", look=(-1, -0.2)):
    tower().blit(ctx, x, base - 160 * s, scale=s * 1.2)
    ADA_H.draw(ctx, x, base - 520 * s, 0.55 * s, t, expr, look=look, arm_r=-150 + 10 * math.sin(t))

def alaska_map(ctx, t, x0=960, y0=540, s=1.0, pins=(), thread=None, tp=1.0):
    """tablero: Chukotka (izq.), estrecho de Bering, Alaska (der.), isla Wrangel arriba a la izquierda"""
    ctx.save(); ctx.translate(x0, y0); ctx.scale(s, s)
    rrect(ctx, -620, -380, 1240, 760, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -595, -355, 1190, 710, 8); rgb(ctx, (0.62, 0.76, 0.86)); ctx.fill()
    ctx.save(); rrect(ctx, -595, -355, 1190, 710, 8); ctx.clip()
    sib = [(-600, -130), (-480, -150), (-350, -120), (-220, -90), (-120, -40), (-60, 40), (-130, 80), (-240, 140), (-380, 200), (-600, 260)]
    ala = [(600, -200), (300, -230), (160, -190), (90, -110), (40, -20), (110, 60), (60, 140), (120, 230), (300, 300), (600, 360)]
    for poly, name, nx, ny in ((sib, "SIBERIA", -380, 60), (ala, "ALASKA", 360, 80)):
        ctx.move_to(*poly[0])
        for p in poly[1:]: ctx.line_to(*p)
        ctx.line_to(poly[-1][0], 400); ctx.line_to(poly[0][0], 400) if False else None
        ctx.line_to(poly[0][0], 400) if poly is sib else ctx.line_to(600, 400)
        ctx.close_path(); rgb(ctx, (0.88, 0.85, 0.74)); ctx.fill()
        draw_text(ctx, name, nx, ny, 40, (0.55, 0.50, 0.40), ARCHIVO)
    ctx.save(); ctx.translate(-300, -270); ctx.scale(1.6, 0.7); ctx.arc(0, 0, 55, 0, 6.283); ctx.restore(); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, RED); ctx.stroke()
    draw_text(ctx, "isla Wrangel", -300, -330, 30, INK, RUBIK)
    draw_text(ctx, "océano Ártico", 120, -300, 30, (0.30, 0.42, 0.55), RUBIK)
    draw_text(ctx, "mar de Chukchi", -40, -180, 26, (0.30, 0.42, 0.55), RUBIK)
    ctx.restore()
    P = {"wrangel": (-300, -270), "nome": (170, 120), "solomon": (230, 105), "siberia": (-300, -125)}
    for k in pins:
        px, py = P[k]; pin(ctx, px, py)
    if thread:
        a, b = P[thread[0]], P[thread[1]]; string(ctx, a[0], a[1], b[0], b[1], tp)
    ctx.restore()
    return {k: (x0 + v[0] * s, y0 + v[1] * s) for k, v in P.items()}

def counter_box(ctx, x, y, value, label, t, t0, w=420, col=PAPER, size=90):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -80 + 10, w, 170, 18); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -w / 2, -80, w, 170, 18); rgb(ctx, col); ctx.fill()
    draw_text(ctx, value, 0, -16, size, INK, ARCHIVO)
    draw_text(ctx, label, 0, 52, 30, INK, RUBIK)
    ctx.restore()

def bubble(ctx, x, y, text, t, t0, w=760, size=40):
    s = pop(t, t0)
    if t < t0: return
    lines = text.split("\n")
    h = 60 + len(lines) * size * 1.25
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2, -h / 2, w, h, 30); rgb(ctx, PAPER); ctx.fill()
    ctx.move_to(-w / 4, h / 2 - 2); ctx.line_to(-w / 4 - 40, h / 2 + 60); ctx.line_to(-w / 4 + 40, h / 2 - 2); ctx.close_path(); ctx.fill()
    for i, ln in enumerate(lines): draw_text(ctx, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.25 + 4, size, INK, LILITA)
    ctx.restore()

def walkers(ctx, t, chars, x0, y, gap, s, speed, dogs=0, look=(1, 0)):
    for i, ch in enumerate(chars):
        ch.draw(ctx, x0 + i * gap, y, s, t + i, "determined", look=look, walk=t * 0.8)
    for k in range(dogs):
        dog().blit(ctx, x0 + len(chars) * gap + 40 + k * 70 * s * 1.6, y + 120 * s, scale=s * 0.9 + 0.03 * math.sin(t * 6 + k))

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    shore(ctx, t)
    camx = 30 * math.sin(t * 0.3)
    ada_on_tower(ctx, t, 1350 + camx, 1000, 1.0, "neutral", look=(-1, -0.1))
    snow(ctx, t, 40, 0.5)
    tag(ctx, "isla Wrangel · agosto de 1923", 560, 110, t, 0.4, size=46)
    sticker(ctx, "sola", 520, 300, t, T * 0.6, style="orange", size=110, rot=-0.05)

def s02(ctx, t, T):
    tundra(ctx, t, camx=t * 6)
    tent().blit(ctx, 520, 700, scale=1.4)
    for i, x in enumerate((900, 1050)): trap().blit(ctx, x, 860 + i * 40, scale=0.9)
    rifle().blit(ctx, 1500, 900, rot=-0.08, scale=0.9)
    for k in range(8):
        a = clamp(1 - prog(t, 0.5 + k * 0.25, 1.5 + k * 0.25) * 0.8)
        ctx.save(); ctx.translate(700 + k * 140, 760 - k * 12); ctx.scale(1, 0.5); ctx.arc(0, 0, 16, 0, 6.283); ctx.restore(); rgb(ctx, ICE_B, 0.6 * a); ctx.fill()
    ADA_H.draw(ctx, 300, 820, 0.7, t, "sad", look=(1, 0))
    snow(ctx, t, 60, 0.6)
    sticker(ctx, "los 4 hombres ya no están", 1200, 230, t, T * 0.35, style="orange", size=62, rot=-0.03)

def s03(ctx, t, T):
    shore(ctx, t)
    p = ease(prog(t, 0.3, T * 0.9))
    schooner().blit(ctx, lerp(2100, 1400, p), 600, scale=0.6, alpha=0.85)
    ADA_H.draw(ctx, 450, 900, 0.85, t, "surprised", look=(1, -0.3))
    draw_text(ctx, "?", 960, 380, 260 + 20 * math.sin(t * 3), PAPER, LILITA)
    sticker(ctx, "su primera pregunta", 960, 120, t, T * 0.4, style="orange", size=70, rot=-0.03)

def s04(ctx, t, T):
    bg_plain(ctx, t * 8, 0, NAVY); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    rrect(ctx, 610, 170, 700, 700, 20); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 640, 200, 640, 640, 10); rgb(ctx, (0.78, 0.84, 0.88)); ctx.fill()
    ctx.save(); rrect(ctx, 640, 200, 640, 640, 10); ctx.clip()
    ADA.draw(ctx, 960, 560, 1.7, t, "neutral", look=(0.3, 0))
    ctx.restore()
    tag(ctx, "Ada Blackjack", 960, 900, t, 0.5, size=60)
    sticker(ctx, "historia real", 1560, 260, t, 1.0, style="orange", size=70, rot=0.05)

def s05(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    P = alaska_map(ctx, t, 960, 560, 1.0 * pop(t, 0.1), pins=("solomon", "nome") if t > 0.8 else ())
    if t > 1.0:
        tag(ctx, "1898 o 1899 · cerca de Solomon", P["solomon"][0] + 180, P["solomon"][1] + 120, t, 1.0, size=34)
        tag(ctx, "Nome", P["nome"][0] - 60, P["nome"][1] - 70, t, 1.3, size=34)
    sticker(ctx, "inupiat", 1550, 140, t, T * 0.45, style="orange", size=80, rot=0.04)

def s06(ctx, t, T):
    tundra(ctx, t, camx=t * 60)
    ADA.draw(ctx, 820, 830, 0.75, t, "determined", look=(1, 0), walk=t * 0.8)
    BEN.draw(ctx, 980, 880, 0.42, t, "neutral", look=(1, 0), walk=t * 0.8)
    km = int(64 * ease(prog(t, 0.6, T * 0.85)))
    counter_box(ctx, 1500, 240, f"{km} km", "hasta Nome", t, 0.4)
    tag(ctx, "Bennett", 980, 980, t, 0.8, size=34)
    sticker(ctx, "más de 60 km", 420, 250, t, T * 0.5, style="orange", size=72, rot=-0.04)

def s07(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.30, 0.36, 0.48))
    ctx.rectangle(0, 860, W, 220); rgb(ctx, ICE_D); ctx.fill()
    house((0.82, 0.78, 0.66), "HOGAR PARA NIÑOS").blit(ctx, 1300, 860, scale=1.3)
    BEN.draw(ctx, 1300, 860, 0.45, t, "sad", look=(-1, 0))
    d = ease(prog(t, 0.5, T * 0.7))
    ADA.draw(ctx, lerp(1050, 560, d), 860, 0.75, t, "sad", look=(1, 0), walk=t * 0.6 if d < 0.99 else 0)
    snow(ctx, t, 50, 0.5)
    sticker(ctx, "tuberculosis", 560, 220, t, 0.6, style="orange", size=80, rot=-0.04)

def s08(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.24, 0.20, 0.18)); spotlight(ctx, 760, 0, width=700, length=900, alpha=0.18)
    ctx.rectangle(0, 860, W, 220); rgb(ctx, WOOD_D); ctx.fill()
    STEF.draw(ctx, 520, 860, 0.85, t, "determined", look=(1, -0.1), arm_r=-90)
    alaska_map(ctx, t, 1250, 470, 0.62 * pop(t, 0.3), pins=("wrangel",) if t > 1.0 else ())
    tag(ctx, "Vilhjalmur Stefansson · 1921", 520, 120, t, 0.4, size=40)
    stamp(ctx, "Canadá: NO", 1500, 880, t, T * 0.65, size=70, rot=-0.08)
    sticker(ctx, "reclamar la isla", 1250, 100, t, T * 0.3, style="orange", size=64, rot=0.03)

def s09(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    P = alaska_map(ctx, t, 960, 540, 1.0, pins=("wrangel", "siberia"), thread=("wrangel", "siberia"), tp=ease(prog(t, 0.6, 1.8)))
    if t > 1.8: tag(ctx, "~140 km", P["wrangel"][0] + 140, (P["wrangel"][1] + P["siberia"][1]) / 2, t, 1.8, size=38)
    polar_bear().blit(ctx, 1560, 860, scale=0.55 * pop(t, T * 0.5))
    walrus().blit(ctx, 1240, 880, scale=0.55 * pop(t, T * 0.6))
    sticker(ctx, "Rusia: es mía", 400, 900, t, T * 0.3, style="orange", size=66, rot=-0.03)

def s10(ctx, t, T):
    tundra(ctx, t)
    names = ["Crawford", "Knight", "Maurer", "Galle"]
    for i, ch in enumerate(MEN):
        x = 360 + i * 400
        if t < 0.3 + i * 0.3: continue
        ch.draw(ctx, x, 820, 0.72, t + i, "happy" if i != 0 else "determined", look=(0, 0))
        tag(ctx, names[i], x, 960, t, 0.4 + i * 0.3, size=40)
    tag(ctx, "Crawford, al mando", 360, 120, t, 1.6, size=34)
    sticker(ctx, "Maurer: 8 meses en la isla (1914)", 1250, 130, t, T * 0.55, style="orange", size=52, rot=0.02)

def s11(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.36, 0.28, 0.24)); spotlight(ctx, 700, 0, width=700, length=900, alpha=0.2)
    ctx.rectangle(0, 860, W, 220); rgb(ctx, WOOD_D); ctx.fill()
    ADA.draw(ctx, 700, 860, 0.9, t, "determined", look=(1, 0.3), arm_r=-60 + 30 * math.sin(t * 5), arm_l=-40)
    nx, ny = 940 + 30 * math.sin(t * 5), 640
    ctx.move_to(nx, ny); ctx.line_to(nx + 60, ny - 30); ctx.set_line_width(4); rgb(ctx, (0.8, 0.8, 0.85)); ctx.stroke()
    rrect(ctx, 960, 600, 300, 200, 40); rgb(ctx, PARKA); ctx.fill()
    rrect(ctx, 960, 600, 300, 36, 18); rgb(ctx, FUR); ctx.fill()
    counter_box(ctx, 1500, 300, "50 $", "al mes (según se ha contado)", t, 1.0, w=520)
    sticker(ctx, "costurera", 400, 200, t, 0.5, style="orange", size=80, rot=-0.04)

def s12(ctx, t, T):
    shore(ctx, t)
    p = ease(prog(t, 0.2, 1.6))
    schooner().blit(ctx, lerp(1400, 1600, p), 560, scale=0.6)
    for i in range(3): crate(["COMIDA", "", "MUNICIÓN"][i]).blit(ctx, 1150 + i * 120, 880 - (i % 2) * 40, scale=0.8 * pop(t, 0.8 + i * 0.2))
    for i, ch in enumerate(MEN): ch.draw(ctx, 280 + i * 150, 900, 0.5, t + i, "neutral", look=(1, 0))
    ADA_H.draw(ctx, 900, 900, 0.5, t, "scared", look=(-1, 0))
    for k in range(2): dog().blit(ctx, 780 + k * 120, 960, scale=0.6)
    cat().blit(ctx, 1020, 960, scale=0.6)
    tag(ctx, "15 de septiembre de 1921", 960, 100, t, 0.4, size=44)
    tag(ctx, "Victoria, la gata", 1060, 1030, t, 1.4, size=30)
    sticker(ctx, "la única mujer", 600, 260, t, T * 0.55, style="orange", size=72, rot=-0.04)

def s13(ctx, t, T):
    tundra(ctx, t, night=True)
    tent().blit(ctx, 600, 740, scale=1.3)
    glow = 0.5 + 0.3 * math.sin(t * 3)
    ctx.arc(600, 760, 80, 0, 6.283); rgb(ctx, (1.0, 0.8, 0.4), 0.15 * glow); ctx.fill()
    bx = lerp(2000, 1350, ease(prog(t, 0.6, T * 0.7)))
    polar_bear().blit(ctx, bx, 790, scale=0.9)
    ADA_H.draw(ctx, 820, 860, 0.6, t, "scared", look=(1, 0))
    snow(ctx, t, 90, 0.7, wind=120)
    sticker(ctx, "oso polar", 1400, 220, t, T * 0.45, style="orange", size=90, rot=0.04)

def s14(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.30, 0.34, 0.42))
    ctx.rectangle(0, 860, W, 220); rgb(ctx, ICE_D); ctx.fill()
    n = 9 - int(7 * ease(prog(t, 0.4, T * 0.8)))
    for i in range(n): crate("COMIDA").blit(ctx, 420 + (i % 3) * 160, 800 - (i // 3) * 130, scale=0.95)
    for i, ch in enumerate(MEN): ch.draw(ctx, 1080 + i * 170, 860, 0.55, t + i, "sad", look=(-1, 0.2))
    ADA_H.draw(ctx, 1760, 860, 0.55, t, "sad", look=(-1, 0.2))
    sticker(ctx, "se acaba la comida", 960, 160, t, T * 0.35, style="orange", size=74, rot=-0.03)

def s15(ctx, t, T):
    polar_bg(ctx, t, bergs=True, ground=False, horizon=560)
    sea(ctx, t, y=560, rough=0.8)
    ram = max(0, math.sin(t * 2.2)) ** 3
    sx, sy = shake(t, 8 * ram)
    ctx.save(); ctx.translate(sx, sy)
    schooner("TEDDY BEAR").blit(ctx, 760 + 60 * ram, 640, rot=-0.03 * ram, scale=0.9)
    for k in range(4): floe(380, 120, k + 40).blit(ctx, 1150 + k * 210, 700 + (k % 2) * 80, scale=0.9)
    cracks(ctx, 1100, 690, ram, 5)
    ctx.restore()
    tag(ctx, "20 de agosto de 1922 · sale de Nome", 640, 110, t, 0.3, size=38)
    stamp(ctx, "SE REGRESA", 1500, 260, t, T * 0.7, size=80, rot=-0.08)

def s16(ctx, t, T):
    shore(ctx, t, night=t > T * 0.5)
    for i, ch in enumerate(MEN): ch.draw(ctx, 300 + i * 140, 900, 0.5, t + i, "sad", look=(1, -0.1))
    ADA_H.draw(ctx, 900, 900, 0.5, t, "sad", look=(1, -0.1))
    snow(ctx, t, 30 + int(80 * prog(t, 0, T)), 0.7)
    sticker(ctx, "nadie llegó", 1300, 260, t, 0.5, style="orange", size=90, rot=-0.04)
    tag(ctx, "segundo invierno", 1300, 420, t, T * 0.5, size=40)

def s17(ctx, t, T):
    polar_bg(ctx, t, night=False, camx=t * 40, bergs=True)
    back_ = t > T * 0.55
    p = prog(t, 0.2, T * 0.5) if not back_ else 1 - prog(t, T * 0.55, T * 0.95)
    x = lerp(300, 1300, ease(p))
    walkers(ctx, t, [CRAW, KNIGHT], x, 830, 140, 0.55, 1, dogs=5)
    snow(ctx, t, 120, 0.8, wind=200)
    tag(ctx, "7 de enero de 1923", 420, 100, t, 0.3, size=44)
    counter_box(ctx, 1550, 250, f"{int(13 * clamp(prog(t, 0.4, T * 0.5)))} días", "y vuelven", t, 0.4)
    sticker(ctx, "congelaciones", 640, 300, t, T * 0.65, style="orange", size=66, rot=-0.03)

def s18(ctx, t, T):
    polar_bg(ctx, t, night=False, bergs=True)
    p = ease(prog(t, 0.3, T * 0.9))
    s = lerp(0.6, 0.18, p)
    walkers(ctx, t, [CRAW, MAURER, GALLE], lerp(500, 1450, p), lerp(880, 700, p), 140 * s / 0.6, s, 1, dogs=3)
    tent().blit(ctx, 260, 740, scale=1.0)
    ADA_H.draw(ctx, 380, 860, 0.6, t, "sad", look=(1, -0.2))
    snow(ctx, t, 100, 0.7, wind=150)
    tag(ctx, "28 de enero de 1923", 960, 100, t, 0.3, size=44)
    tag(ctx, "~140 km de mar helado", 1450, 520, t, 1.0, size=36)
    sticker(ctx, "nunca más se supo de ellos", 1100, 980, t, T * 0.7, style="orange", size=60, rot=-0.02)

def s19(ctx, t, T):
    bg_plain(ctx, t * 4, 0, (0.40, 0.34, 0.26)); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    ctx.move_to(0, 300); ctx.line_to(960, 60); ctx.line_to(W, 300); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, (0.62, 0.56, 0.40), 0.5); ctx.fill()
    rrect(ctx, 300, 800, 640, 110, 40); rgb(ctx, (0.45, 0.32, 0.26)); ctx.fill()
    ctx.save(); ctx.translate(520, 790); ctx.rotate(-1.5708); KNIGHT.draw(ctx, 0, 0, 0.62, t * 0.3, "eyes_closed"); ctx.restore()
    ADA.draw(ctx, 1200, 900, 0.75, t, "sad", look=(-1, 0.3), arm_l=-70 + 10 * math.sin(t * 2))
    lemon().blit(ctx, 1600, 300, scale=1.2 * pop(t, T * 0.4))
    if t > T * 0.5:
        ctx.move_to(1520, 230); ctx.line_to(1680, 370); ctx.set_line_width(14); rgb(ctx, RED); ctx.stroke()
    tag(ctx, "falta de vitamina C", 1600, 440, t, T * 0.5, size=34)
    sticker(ctx, "escorbuto", 640, 200, t, 0.5, style="orange", size=90, rot=-0.04)

def s20(ctx, t, T):
    tundra(ctx, t, camx=t * 10)
    det = t > T * 0.4
    ADA_H.draw(ctx, 560, 860, 0.9, t, "determined" if det else "scared", look=(1, -0.4), arm_r=-110 if det else -30, arm_l=-80 if det else 10)
    rifle().blit(ctx, 760, 560 if det else 760, rot=-0.35 if det else -1.2, scale=0.8)
    for k in range(4):
        x = (900 + k * 260 + t * 120) % 2100
        y = 300 + 60 * math.sin(t * 2 + k)
        ctx.move_to(x - 30, y); ctx.curve_to(x - 15, y - 20 + 10 * math.sin(t * 9 + k), x, y - 5, x, y); ctx.curve_to(x, y - 5, x + 15, y - 20 + 10 * math.sin(t * 9 + k), x + 30, y)
        ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    fox().blit(ctx, 1400, 900, scale=0.8); seal().blit(ctx, 1700, 960, scale=0.7)
    sticker(ctx, "le tenía miedo al rifle", 1300, 170, t, 0.4, size=62, rot=0.03)
    sticker(ctx, "aprendió a disparar", 1300, 330, t, T * 0.5, style="orange", size=66, rot=-0.03)

def s21(ctx, t, T):
    bg_plain(ctx, t * 4, 0, (0.30, 0.24, 0.20)); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    lines = ["If anything happen to me", "and my death is known,", "there is black stirp for", "Bennett school book bag..."]
    diary_page(lines, "April 2, 1923").blit(ctx, 960, 470, rot=-0.02, scale=1.25 * pop(t, 0.2))
    tag(ctx, "su diario, en inglés (con su ortografía)", 960, 830, t, 1.0, size=36)
    sticker(ctx, "por Bennett", 1550, 900, t, T * 0.6, style="orange", size=76, rot=0.04)

def s22(ctx, t, T):
    bg_plain(ctx, t * 3, 0, (0.10, 0.11, 0.16))
    fl = 0.8 + 0.2 * math.sin(t * 9) * math.sin(t * 5)
    g = cairo.RadialGradient(960, 600, 10, 960, 600, 600); g.add_color_stop_rgba(0, 1.0, 0.8, 0.45, 0.35 * fl); g.add_color_stop_rgba(1, 1.0, 0.8, 0.45, 0)
    ctx.set_source(g); ctx.paint()
    rrect(ctx, 945, 560, 30, 90, 6); rgb(ctx, PAPER); ctx.fill()
    ctx.save(); ctx.translate(960, 548); ctx.scale(1, 1.6 + 0.2 * math.sin(t * 11)); ctx.arc(0, 0, 12, 0, 6.283); ctx.restore(); rgb(ctx, (1.0, 0.75, 0.3)); ctx.fill()
    ADA.draw(ctx, 620, 900, 0.85, t, "eyes_closed" if t < T * 0.4 else "sad", look=(1, 0.3))
    tag(ctx, "23 de junio de 1923", 960, 120, t, 0.3, size=48)
    sticker(ctx, "completamente sola", 1360, 820, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s23(ctx, t, T):
    tundra(ctx, t, camx=t * 8)
    items = [("trampas", trap()), ("focas", seal()), ("pieles", fox())]
    for i, (lab, sp) in enumerate(items):
        x = 360 + i * 420; s = pop(t, 0.4 + i * 0.5)
        if t < 0.4 + i * 0.5: continue
        rrect(ctx, x - 170, 230, 340, 300, 24); rgb(ctx, PAPER); ctx.fill()
        sp.blit(ctx, x, 360, scale=0.75 * s)
        draw_text(ctx, lab, x, 480, 46, INK, LILITA)
    h = ease(prog(t, T * 0.45, T * 0.9))
    ctx.save(); ctx.rectangle(1450, 960 - 760 * h, 420, 760 * h); ctx.clip(); tower().blit(ctx, 1660, 830, scale=1.4); ctx.restore()
    ADA_H.draw(ctx, 1300, 880, 0.7, t, "determined", look=(1, -0.3), arm_r=-120 + 30 * math.sin(t * 6))
    sticker(ctx, "aprendió sola", 760, 760, t, T * 0.3, style="orange", size=80, rot=-0.03)

def s24(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, length=1000, alpha=0.18)
    tilt = 0.18 * ease(prog(t, 1.0, 2.2))
    ctx.save(); ctx.translate(960, 420); ctx.rotate(tilt)
    ctx.rectangle(-600, -10, 1200, 20); rgb(ctx, MUSTARD); ctx.fill()
    for sx in (-1, 1):
        ctx.move_to(sx * 560, 10); ctx.line_to(sx * 560, 160); ctx.set_line_width(4); rgb(ctx, MUSTARD); ctx.stroke()
        rrect(ctx, sx * 560 - 170, 160, 340, 24, 10); ctx.fill()
    ctx.restore()
    ctx.move_to(960, 420); ctx.line_to(900, 980); ctx.line_to(1020, 980); ctx.close_path(); rgb(ctx, MUSTARD); ctx.fill()
    ly = 420 - 560 * math.sin(tilt) + 160; ry = 420 + 560 * math.sin(tilt) + 160
    for i, ch in enumerate(MEN): ch.draw(ctx, 300 + i * 80, ly - 10, 0.32, t + i, "neutral")
    ADA_H.draw(ctx, 1520, ry - 10, 0.42, t, "determined")
    tag(ctx, "expertos del Ártico", 400, ly + 80, t, 0.5, size=34)
    tag(ctx, "la costurera", 1520, ry + 80, t, 0.8, size=34)
    sticker(ctx, "la única que sobrevivió", 960, 120, t, T * 0.45, style="orange", size=70, rot=-0.02)

def s25(ctx, t, T):
    shore(ctx, t)
    p = ease(prog(t, 0.2, T * 0.6))
    schooner("DONALDSON").blit(ctx, lerp(2100, 1450, p), 600, scale=0.75)
    if t < T * 0.35: walrus().blit(ctx, 900, 640, scale=0.4, alpha=1 - prog(t, T * 0.25, T * 0.35))
    run = prog(t, T * 0.55, T)
    ADA_H.draw(ctx, lerp(400, 1000, ease(run)), 900, 0.7, t, "surprised" if run < 0.05 else "happy", look=(1, -0.2), walk=t * 1.2 if 0 < run < 1 else 0, arm_r=-140)
    tag(ctx, "Harold Noice · agosto de 1923", 1450, 380, t, 1.0, size=36)
    sticker(ctx, "¿morsas?", 600, 300, t, 0.4, size=80, rot=-0.05)
    sticker(ctx, "¡un barco!", 600, 450, t, T * 0.45, style="orange", size=80, rot=0.04)

def s26(ctx, t, T):
    shore(ctx, t)
    schooner("DONALDSON").blit(ctx, 1550, 600, scale=0.6)
    ADA_H.draw(ctx, 650, 900, 0.85, t, "neutral" if t < T * 0.6 else "sad", look=(1, -0.1))
    NOICE.draw(ctx, 1150, 900, 0.85, t, "neutral" if t < T * 0.6 else "sad", look=(-1, -0.1))
    bubble(ctx, 760, 260, "¿Y el señor Galle, el señor\nCrawford y el señor Maurer?", t, 0.8, w=900, size=44)
    tag(ctx, "según contó Noice", 1500, 960, t, 1.2, size=34)
    sticker(ctx, "lo prometido", 1500, 160, t, 0.3, style="orange", size=70, rot=0.04)

def s27(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    bars = [("en la isla", "casi 2 años", 1.0, MUSTARD), ("desde que se fueron", "más de 6 meses", 0.29, ORANGE), ("completamente sola", "casi 2 meses", 0.08, RED)]
    for i, (lab, val, f, col) in enumerate(bars):
        y = 300 + i * 220; p = ease(prog(t, 0.4 + i * 0.6, 1.2 + i * 0.6))
        draw_text(ctx, lab, 330, y, 40, PAPER, LILITA, align="l") if False else draw_text(ctx, lab, 420, y - 70, 40, PAPER, LILITA)
        rrect(ctx, 200, y - 30, 1150 * f * p + 20, 70, 20); rgb(ctx, col); ctx.fill()
        if p > 0.9: draw_text(ctx, val, 200 + 1150 * f * p + 190, y + 6, 40, PAPER, ARCHIVO)
    ADA_H.draw(ctx, 1700, 960, 0.4, t, "neutral", look=(-1, -0.3))
    sticker(ctx, "de sept. 1921 a ago. 1923", 960, 960, t, T * 0.5, style="orange", size=56, rot=-0.02)

def s28(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.28, 0.26, 0.24)); spotlight(ctx, 1300, 0, width=700, length=900, alpha=0.2)
    newspaper("LA ROBINSON CRUSOE MUJER", "sobrevivió sola en el Ártico").blit(ctx, 600, 460, rot=-0.05, scale=0.95 * pop(t, 0.2))
    ctx.rectangle(0, 880, W, 200); rgb(ctx, WOOD_D); ctx.fill()
    OFFICIAL.draw(ctx, 1600, 880, 0.75, t, "neutral", look=(-1, 0), arm_l=-60)
    ADA.draw(ctx, 1250, 880, 0.75, t, "sad", look=(1, 0))
    tag(ctx, "según se ha contado", 1400, 980, t, T * 0.4, size=30)
    stamp(ctx, "INTERROGADA", 1420, 300, t, T * 0.45, size=80, rot=-0.08)

def s29(ctx, t, T):
    tundra(ctx, t)
    flag_uk().blit(ctx, 600, 820, scale=1.6, rot=0.02 * math.sin(t * 2))
    STEF.draw(ctx, 1350, 860, 0.8, t, "sad", look=(-1, 0))
    for k in range(3):
        newspaper("CRÍTICAS", "a Stefansson").blit(ctx, 1150 + k * 250, 280 + k * 40, rot=(-1) ** k * 0.08, scale=0.38 * pop(t, 0.6 + k * 0.4))
    stamp(ctx, "INCIDENTE INTERNACIONAL", 620, 220, t, T * 0.55, size=56, rot=-0.06)

def s30(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.26, 0.34, 0.40))
    ctx.rectangle(0, 860, W, 220); rgb(ctx, (0.40, 0.44, 0.50)); ctx.fill()
    for k in range(int(6 * ease(prog(t, 0.4, 1.6)))):
        ctx.save(); ctx.translate(420, 760 - k * 26); ctx.scale(1, 0.35); ctx.arc(0, 0, 70, 0, 6.283); ctx.restore(); rgb(ctx, (0.85, 0.70, 0.30)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, WOOD_D); ctx.stroke()
    tag(ctx, "sueldo + pieles de zorro", 420, 880, t, 0.8, size=34)
    p = ease(prog(t, T * 0.4, T))
    ADA.draw(ctx, lerp(900, 1400, p), 860, 0.7, t, "happy", look=(1, 0), walk=t * 0.8 if 0 < p < 1 else 0)
    BEN.draw(ctx, lerp(1060, 1560, p), 880, 0.45, t, "happy", look=(-1, 0), walk=t * 0.8 if 0 < p < 1 else 0)
    tag(ctx, "Seattle", 1600, 120, t, T * 0.5, size=44)
    sticker(ctx, "ni un centavo de los libros", 960, 250, t, 0.5, style="orange", size=56, rot=-0.03)

def s31(ctx, t, T):
    bg_plain(ctx, t * 4, 0, (0.40, 0.46, 0.52)); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    ctx.rectangle(0, 900, W, 180); rgb(ctx, (0.45, 0.55, 0.40)); ctx.fill()
    gravestone().blit(ctx, 960, 640, scale=1.1 * pop(t, 0.3))
    for k in range(3):
        ctx.arc(760 + k * 30, 900, 18, 0, 6.283); rgb(ctx, (0.95, 0.85, 0.30)); ctx.fill()
    tag(ctx, "1983 · Palmer, Alaska · 85 años", 960, 110, t, 0.8, size=42)
    sticker(ctx, "heroína", 1500, 420, t, T * 0.5, style="orange", size=90, rot=0.05)

def s32(ctx, t, T):
    shore(ctx, t)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1.0, 0.75, 0.40, 0.25); g.add_color_stop_rgba(1, 1.0, 0.75, 0.40, 0.0)
    ctx.set_source(g); ctx.paint()
    ada_on_tower(ctx, t, 1350, 1000, 1.0, "sad", look=(-1, -0.1))
    ctx.save(); ctx.translate(400, 330); ctx.scale(pop(t, T * 0.4), pop(t, T * 0.4))
    rrect(ctx, -170, -170, 340, 340, 20); rgb(ctx, PAPER); ctx.fill()
    ctx.save(); rrect(ctx, -150, -150, 300, 300, 10); ctx.clip(); rgb(ctx, (0.80, 0.86, 0.90)); ctx.paint(); BEN.draw(ctx, 0, 40, 0.75, t, "happy"); ctx.restore()
    ctx.restore()
    sticker(ctx, "esperaba volver con su hijo", 760, 620, t, T * 0.5, style="orange", size=60, rot=-0.03)

def s33(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    for i, (lab, ch) in enumerate((("Stefansson", STEF), ("los jóvenes", CRAW))):
        x = 560 + i * 800; s = pop(t, 0.4 + i * 0.4)
        if t < 0.4 + i * 0.4: continue
        ctx.save(); ctx.translate(x, 540); ctx.scale(s, s)
        rrect(ctx, -300, -330, 600, 620, 24); rgb(ctx, PAPER); ctx.fill()
        ctx.save(); rrect(ctx, -280, -310, 560, 460, 14); ctx.clip(); rgb(ctx, (0.80, 0.86, 0.90)); ctx.paint(); ch.draw(ctx, 0, -30, 1.0, t, "neutral"); ctx.restore()
        draw_text(ctx, lab, 0, 220, 56, INK, LILITA)
        ctx.restore()
    draw_text(ctx, "vs", 960, 540, 110 + 10 * math.sin(t * 3), PAPER, LILITA)
    sticker(ctx, "¿quién fue responsable?", 960, 110, t, T * 0.3, style="orange", size=68, rot=-0.02)
    tag(ctx, "te leo en los comentarios", 960, 980, t, T * 0.6, size=40)

def s34(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY); spotlight(ctx, 960, 0, width=1200, length=1000, alpha=0.18)
    press = 1 - 0.08 * math.sin(clamp(prog(t, T * 0.4, T * 0.5)) * math.pi)
    sub = t > T * 0.47
    sticker(ctx, "SUSCRITO" if sub else "SUSCRÍBETE", 960, 420, t, 0.3, style="paper" if sub else "orange", size=110 * press)
    sticker(ctx, "like", 760, 600, t, T * 0.2, size=70, rot=-0.05)
    sticker(ctx, "comparte", 1160, 600, t, T * 0.28, size=70, rot=0.05)
    ADA.draw(ctx, 1600, 760, 0.8, t, "happy", arm_r=-140 + 25 * math.sin(t * 8))

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 35)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
