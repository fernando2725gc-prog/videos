# Hiroo Onoda (1944-1974): historia real. Tema delicado: hubo víctimas civiles; sin violencia gráfica.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from props import *
from explicar import outline_box, OUT, WHITE
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

KHAKI = (0.62, 0.58, 0.40); KHAKI_D = (0.48, 0.45, 0.30); OLIVE = (0.40, 0.42, 0.26)
PATCH = (0.55, 0.50, 0.36)
ONODA = Char("onoda", outfit=KHAKI, hair=HAIR_DARK, style="short", skirt=False, cap=OLIVE, shoes=(0.25, 0.2, 0.15))
AKATSU = Char("akatsu", outfit=KHAKI_D, hair=HAIR_DARK, style="short", skirt=False, cap=OLIVE, shoes=(0.25, 0.2, 0.15))
SHIMADA = Char("shimada", outfit=KHAKI, hair=HAIR_DARK, style="short", skirt=False, cap=KHAKI_D, shoes=(0.25, 0.2, 0.15))
KOZUKA = Char("kozuka", outfit=KHAKI_D, hair=HAIR_DARK, style="short", skirt=False, cap=KHAKI, shoes=(0.25, 0.2, 0.15))
TANIGUCHI = Char("taniguchi", outfit=KHAKI, hair=HAIR_DARK, style="short", skirt=False, cap=OLIVE, glasses=True, shoes=(0.2, 0.15, 0.1))
TANI_OLD = Char("tani_old", outfit=(0.35, 0.36, 0.42), hair=HAIR_GRAY, style="short", skirt=False, glasses=True, shoes=(0.2, 0.15, 0.1))
SUZUKI = Char("suzuki", outfit=(0.85, 0.35, 0.25), hair=HAIR_DARK, style="short", skirt=False, shoes=(0.35, 0.3, 0.28))
MARCOS = Char("marcos", outfit=(0.95, 0.94, 0.88), hair=HAIR_DARK, style="short", skirt=False, shoes=(0.15, 0.12, 0.1))
FARMER = Char("farmer", outfit=(0.92, 0.92, 0.88), hair=HAIR_DARK, style="short", skirt=False, hat=(0.85, 0.75, 0.45))
FARMER2 = Char("farmer2", outfit=(0.75, 0.55, 0.60), hair=HAIR_DARK, style="bun", skirt=True)
KID = Char("kid", outfit=(0.95, 0.75, 0.30), hair=HAIR_DARK, style="short", skirt=False, cap=(0.30, 0.55, 0.85))
SEA = (0.16, 0.38, 0.55)

# ------------------------------------------------------------ piezas
def sky(ctx, night=False, dawn=False, gray=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    if night: g.add_color_stop_rgb(0, 0.03, 0.04, 0.12); g.add_color_stop_rgb(1, 0.12, 0.16, 0.30)
    elif dawn: g.add_color_stop_rgb(0, 0.45, 0.55, 0.75); g.add_color_stop_rgb(1, 0.98, 0.78, 0.60)
    elif gray: g.add_color_stop_rgb(0, 0.40, 0.42, 0.48); g.add_color_stop_rgb(1, 0.66, 0.66, 0.68)
    else: g.add_color_stop_rgb(0, 0.45, 0.68, 0.88); g.add_color_stop_rgb(1, 0.85, 0.92, 0.96)
    ctx.set_source(g); ctx.paint()

def sea(ctx, t, y=760, col=SEA, rough=1.0):
    ctx.rectangle(0, y, W, H - y); rgb(ctx, col); ctx.fill()
    for row in range(4):
        yy = y + 30 + row * 80; ph = t * (1.2 + row * 0.3) * rough
        ctx.move_to(0, yy)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + 14 * rough * math.sin(x / 90 + ph + row))
        ctx.set_line_width(5); rgb(ctx, PAPER, 0.3); ctx.stroke()

def quote_card(ctx, s, x, y, t, t0, size=56, rot=-0.02):
    sp = bubble_sprite(s, size)
    p = back(prog(t, t0, t0 + 0.5))
    if p > 0: sp.blit(ctx, x, y, rot=rot, scale=p)

def counter(ctx, x, y, value, label, size=150, color=PAPER):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    draw_text(ctx, label, x, y + size * 0.7, size * 0.3, color, RUBIK)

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

def rifle(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, -8); ctx.line_to(-40, -10); ctx.line_to(-20, 14); ctx.line_to(-150, 18); ctx.close_path()
    rgb(ctx, WOOD); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.rectangle(-40, -10, 210, 10); rgb(ctx, (0.25, 0.25, 0.28)); ctx.fill()
    ctx.restore()

def tent(ctx, x, y, s=1.0, col=(0.85, 0.55, 0.25)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-170, 0); ctx.line_to(0, -190); ctx.line_to(170, 0); ctx.close_path()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-40, 0); ctx.line_to(0, -120); ctx.line_to(40, 0); ctx.close_path(); rgb(ctx, (0.2, 0.15, 0.1)); ctx.fill()
    ctx.restore()

def campfire(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for a in (-0.4, 0.4):
        ctx.save(); ctx.rotate(a); rrect(ctx, -60, -10, 120, 20, 8); rgb(ctx, WOOD_D); ctx.fill(); ctx.restore()
    for k, c in enumerate(((1.0, 0.45, 0.10), (1.0, 0.75, 0.20))):
        hh = (90 - k * 30) * (1 + 0.15 * math.sin(t * 12 + k))
        ctx.new_path(); ctx.move_to(-40 + k * 15, 0); ctx.curve_to(-40, -hh * 0.6, 0, -hh * 0.7, 0, -hh); ctx.curve_to(0, -hh * 0.7, 40, -hh * 0.6, 40 - k * 15, 0); ctx.close_path()
        rgb(ctx, c); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y - 40, 180 * s, 0, 6.283); rgb(ctx, (1, 0.7, 0.3), 0.10); ctx.fill()

def leaflet(ctx, x, y, s, rot, txt="LA GUERRA\nTERMINÓ"):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-60, -40, 120, 80); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT, 0.6); ctx.stroke()
    for i, ln in enumerate(txt.split("\n")):
        draw_text(ctx, ln, 0, -12 + i * 26, 20, INK, ARCHIVO)
    ctx.restore()

def falling_papers(ctx, t, n=14, txt="LA GUERRA\nTERMINÓ", seed=3, s=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.uniform(80, W - 80); sp = rnd.uniform(60, 120); ph = rnd.uniform(0, 1)
        y = ((t * sp + ph * 1200) % 1300) - 150
        leaflet(ctx, x0 + 40 * math.sin(t * 1.5 + k), y, s * rnd.uniform(0.8, 1.1), 0.4 * math.sin(t * 2 + k), txt)

def cave(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-420, 200); ctx.curve_to(-380, -260, 380, -260, 420, 200); ctx.close_path(); rgb(ctx, (0.32, 0.30, 0.28)); ctx.fill()
    ctx.new_path(); ctx.move_to(-220, 200); ctx.curve_to(-200, -120, 200, -120, 220, 200); ctx.close_path(); rgb(ctx, (0.08, 0.07, 0.07)); ctx.fill()
    ctx.restore()

def ship(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-220, -40); ctx.line_to(220, -40); ctx.line_to(170, 30); ctx.line_to(-190, 30); ctx.close_path()
    rgb(ctx, (0.45, 0.48, 0.52)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-60, -110, 120, 70); rgb(ctx, (0.55, 0.58, 0.62)); ctx.fill_preserve(); ctx.stroke()
    ctx.rectangle(-20, -160, 24, 50); rgb(ctx, (0.35, 0.37, 0.40)); ctx.fill()
    ctx.restore()

def island_map(ctx, x, y, s, t, p=1.0):
    """mapa esquematico (no a escala) de Luzon y Lubang"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -520, -330, 1040, 660, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, -495, -305, 990, 610, 8); rgb(ctx, (0.62, 0.78, 0.86)); ctx.fill()
    luz = [(-20, -280), (90, -250), (130, -120), (110, 0), (200, 90), (300, 200), (230, 240), (120, 160), (40, 60), (-40, 20), (-70, -120), (-60, -230)]
    ctx.new_path(); ctx.move_to(*luz[0])
    for q in luz[1:]: ctx.line_to(*q)
    ctx.close_path(); rgb(ctx, (0.86, 0.80, 0.62)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, WOOD_D, 0.6); ctx.stroke()
    ctx.save(); ctx.translate(-200, 150); ctx.rotate(-0.4); ctx.scale(1, 0.45); ctx.new_path(); ctx.arc(0, 0, 60, 0, 6.283); ctx.restore()
    rgb(ctx, (0.86, 0.80, 0.62)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, WOOD_D, 0.6); ctx.stroke()
    draw_text(ctx, "LUZÓN", 60, -180, 30, WOOD_D, ARCHIVO)
    draw_text(ctx, "FILIPINAS", -330, -240, 34, WOOD_D, ARCHIVO)
    ctx.restore()

def sword(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-20, -4); ctx.curve_to(80, -10, 160, -14, 220, -24); ctx.line_to(222, -16); ctx.curve_to(160, -4, 80, 4, -20, 6); ctx.close_path()
    rgb(ctx, (0.85, 0.87, 0.90)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(-24, 1, 14, 0, 6.283); rgb(ctx, MUSTARD); ctx.fill()
    rrect(ctx, -110, -8, 86, 18, 6); rgb(ctx, (0.15, 0.12, 0.10)); ctx.fill()
    ctx.restore()

def shelves(ctx, x, y, w, h):
    outline_box(ctx, x - w / 2, y - h / 2, w, h, WOOD_D, r=6)
    rnd = random.Random(5)
    for r_ in range(4):
        yy = y - h / 2 + 20 + r_ * (h - 40) / 4
        xx = x - w / 2 + 16
        while xx < x + w / 2 - 40:
            bw = rnd.uniform(18, 34); bh = rnd.uniform(0.6, 0.9) * (h - 40) / 4
            ctx.rectangle(xx, yy + (h - 40) / 4 - bh - 6, bw, bh); rgb(ctx, rnd.choice([RED, TEAL, MUSTARD, NAVY_L, GREEN, CREAM])); ctx.fill()
            xx += bw + 3
        ctx.rectangle(x - w / 2, yy + (h - 40) / 4 - 6, w, 8); rgb(ctx, WOOD); ctx.fill()

def candles(ctx, x0, y, n, t, gap=70):
    for k in range(n):
        x = x0 + k * gap
        rrect(ctx, x - 12, y - 60, 24, 60, 4); rgb(ctx, PAPER); ctx.fill()
        hh = 26 * (1 + 0.15 * math.sin(t * 9 + k * 1.7))
        ctx.new_path(); ctx.move_to(x - 8, y - 60); ctx.curve_to(x - 8, y - 60 - hh * 0.6, x, y - 60 - hh * 0.8, x, y - 60 - hh); ctx.curve_to(x, y - 60 - hh * 0.8, x + 8, y - 60 - hh * 0.6, x + 8, y - 60); ctx.close_path()
        rgb(ctx, (1.0, 0.75, 0.25)); ctx.fill()
        ctx.new_path(); ctx.arc(x, y - 75, 40, 0, 6.283); rgb(ctx, (1, 0.8, 0.4), 0.10); ctx.fill()

def village(ctx, t, dim=0.0):
    sky(ctx, dawn=True)
    rgb(ctx, (0.45, 0.62, 0.35)); ctx.rectangle(0, 760, W, 320); ctx.fill()
    for k, x in enumerate((300, 760, 1500)):
        hut_paper().blit(ctx, x, 760, scale=0.9 + 0.1 * (k % 2))
    for k in range(10):
        tree_paper(k % 2, (0.18, 0.42, 0.25)).blit(ctx, 80 + k * 200, 620, scale=0.6)
    if dim > 0: rgb(ctx, (0.05, 0.05, 0.10), 0.45 * dim); ctx.paint()

def year_counter(ctx, x, y, year, label=None, col=PAPER, size=120):
    draw_text(ctx, str(int(year)), x, y, size, col, ARCHIVO)
    if label: draw_text(ctx, label, x, y + size * 0.65, size * 0.3, col, RUBIK)

def photo(ctx, x, y, w, h, rot, t, p, draw_in):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(p, p)
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 6); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 6); rgb(ctx, PAPER); ctx.fill()
    ctx.save(); ctx.rectangle(-w / 2 + 24, -h / 2 + 24, w - 48, h - 110); ctx.clip()
    draw_in(ctx)
    ctx.restore(); ctx.restore()

def onoda_jungle(ctx, t, x=1250, y=700, s=1.0, expr="determined", aim=True, look=(-1, 0)):
    ONODA.draw(ctx, x, y, s, t, expr, look=look, arm_l=-70 if aim else 10, arm_r=-60 if aim else 15, flip=True)
    if aim: rifle(ctx, x - 110 * s, y - 40 * s, 1.1 * s, 0.05)
    else: rifle(ctx, x + 70 * s, y + 20 * s, 1.0 * s, 1.35)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    jungle_bg(ctx, t, dark=0.2)
    tent(ctx, 420, 880, 1.0)
    campfire(ctx, 700, 900, t, 0.8)
    SUZUKI.draw(ctx, 620, 720, 0.75, t, "surprised" if t > T * 0.5 else "neutral", look=(1, 0), arm_l=20, arm_r=30)
    p = ease(prog(t, T * 0.35, T * 0.6))
    onoda_jungle(ctx, t, x=lerp(2100, 1350, p), y=700, s=0.9, aim=True)
    jungle_fg(ctx, t)
    tag(ctx, "20 de febrero de 1974", 480, 110, t, 0.3, size=44)
    tag(ctx, "Isla de Lubang, Filipinas", 1400, 110, t, 0.8, size=40)
    sticker(ctx, "un soldado", 1350, 980, t, T * 0.7, style="orange", size=70, rot=-0.03)

def s02(ctx, t, T):
    jungle_bg(ctx, t, rays=True, dark=0.3)
    onoda_jungle(ctx, t, x=620, y=680, s=1.15, aim=False, look=(1, 0))
    jungle_fg(ctx, t)
    calendar("AGOSTO", 15, 1945, RED).blit(ctx, 1300, 380, rot=0.05, scale=0.9 * back(prog(t, 0.6, 1.1)))
    stamp(ctx, "FIN DE LA GUERRA", 1300, 620, t, T * 0.65, size=60, rot=-0.08)
    tag(ctx, "teniente Hiroo Onoda", 620, 160, t, 0.3, size=44)
    sticker(ctx, "casi 30 años escondido", 1300, 900, t, T * 0.4, style="orange", size=60, rot=0.03)

def s03(ctx, t, T):
    bg_plain(ctx, t * 8, 0, NAVY)
    spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.18)
    quote_card(ctx, "una sola frase", 960, 470, t, 0.4, size=90)
    for k, (qx, qy) in enumerate([(500, 280), (1420, 260), (1450, 720), (480, 720)]):
        if t > 0.8 + k * 0.2: draw_text(ctx, "?", qx, qy + 8 * math.sin(t * 3 + k), 110, ORANGE, ARCHIVO)
    sticker(ctx, "quédate hasta el final", 960, 860, t, T * 0.45, style="orange", size=70, rot=-0.03)

def s04(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY)
    spotlight(ctx, 620, 0, width=900, length=1000, alpha=0.2)
    p = back(prog(t, 0.1, 0.5))
    def inner(c):
        jungle_bg(c, t, rays=False)
        ONODA.draw(c, 0, 80, 1.05, t, "determined")
    ctx.save(); ctx.translate(620, 540); ctx.rotate(-0.05); ctx.scale(p, p)
    rrect(ctx, -250, -330, 500, 640, 10); rgb(ctx, PAPER); ctx.fill()
    ctx.rectangle(-215, -295, 430, 470); ctx.clip()
    ctx.translate(0, -60); ctx.scale(0.5, 0.5); ctx.translate(-960, -540)
    jungle_bg(ctx, t, rays=False)
    ctx.restore()
    if p > 0.5:
        ctx.save(); ctx.translate(620, 540); ctx.rotate(-0.05); ctx.rectangle(-215 * p, -295 * p, 430 * p, 470 * p); ctx.clip()
        ONODA.draw(ctx, 0, 40, 0.95 * p, t, "determined")
        ctx.restore()
        draw_text(ctx, "Hiroo Onoda, 1944", 610, 800, 40, INK, LILITA)
    sticker(ctx, "LA HISTORIA REAL DE", 1320, 380, t, 0.6, size=60)
    sticker(ctx, "HIROO ONODA", 1320, 520, t, 1.0, style="orange", size=100, rot=0.02)
    sticker(ctx, "lealtad extrema", 1320, 720, t, T * 0.45, size=56, rot=-0.03)

def s05(ctx, t, T):
    bg_room(ctx, 0, 880)
    spotlight(ctx, 520, 0, width=900, length=900, alpha=0.16)
    ONODA.draw(ctx, 480, 640, 1.0, t, "neutral", look=(0.6, 0), arm_r=-20)
    calendar("MARZO", 19, 1922, TEAL).blit(ctx, 1150, 360, rot=-0.04, scale=0.7 * back(prog(t, 0.4, 0.9)))
    tag(ctx, "Wakayama, Japón", 1150, 600, t, 0.8, size=42)
    note(3, MUSTARD, 300, 200, "CHINA").blit(ctx, 1550, 520, rot=0.05, scale=back(prog(t, T * 0.4, T * 0.5)))
    sticker(ctx, "llamado al ejército", 1300, 900, t, T * 0.7, style="orange", size=62, rot=-0.03)

def s06(ctx, t, T):
    bg_room(ctx, 0, 880, wall=NAVY_D)
    outline_box(ctx, 960, 160, 820, 440, (0.17, 0.30, 0.25), r=8)
    draw_text(ctx, "ESCUELA DE NAKANO", 1370, 240, 46, PAPER, ARCHIVO)
    for i, s_ in enumerate(["espiar", "sobrevivir solo", "guerrilla"]):
        if t > 0.8 + i * 0.7:
            draw_text(ctx, "· " + s_, 1370, 330 + i * 70, 48, PAPER, LILITA)
    ONODA.draw(ctx, 560, 650, 1.05, t, "determined", arm_r=-150, look=(0.5, -0.3))
    sticker(ctx, "oficial de inteligencia", 1370, 760, t, T * 0.5, style="orange", size=60, rot=0.03)

def s07(ctx, t, T):
    bg_room(ctx, 0, 900)
    island_map(ctx, 960, 520, 1.0, t)
    pin(ctx, 1040, 470); draw_text(ctx, "Manila", 1100, 440, 34, INK, LILITA)
    pin(ctx, 760, 670); draw_text(ctx, "Lubang", 700, 740, 40, INK, LILITA)
    string(ctx, 1040, 470, 760, 670, ease(prog(t, 1.0, 2.2)))
    tag(ctx, "diciembre de 1944", 480, 120, t, 0.3, size=46)
    sticker(ctx, "22 años", 1500, 900, t, T * 0.4, style="orange", size=70, rot=0.03)
    sticker(ctx, "misión: sabotaje", 1450, 160, t, T * 0.6, size=60, rot=-0.03)

def s08(ctx, t, T):
    bg_room(ctx, 0, 880)
    spotlight(ctx, 960, 0, width=1100, length=900, alpha=0.15)
    TANIGUCHI.draw(ctx, 520, 640, 1.0, t, "determined", arm_r=-95, look=(1, 0))
    ONODA.draw(ctx, 1400, 640, 1.0, t, "neutral", look=(-1, 0), flip=True)
    quote_card(ctx, "volveremos por ti", 960, 220, t, T * 0.55, size=60)
    stamp(ctx, "NO RENDIRSE", 960, 520, t, T * 0.2, size=64, rot=-0.08)
    tag(ctx, "mayor Yoshimi Taniguchi", 520, 960, t, 0.4, size=38)
    tag(ctx, "según sus memorias", 1400, 960, t, 0.9, size=36)

def s09(ctx, t, T):
    sky(ctx)
    sea(ctx, t, y=700)
    for k in range(3):
        ship(ctx, 400 + k * 330 + t * 20, 720 + (k % 2) * 30, 0.7 - 0.08 * k)
    ctx.new_path(); ctx.move_to(1250, 700); ctx.curve_to(1450, 380, 1700, 340, 1950, 420); ctx.line_to(1950, 700); ctx.close_path(); rgb(ctx, (0.20, 0.42, 0.26)); ctx.fill()
    for k in range(6): tree_paper(k % 2, (0.12, 0.32, 0.20)).blit(ctx, 1400 + k * 90, 560 - k * 15, scale=0.45)
    tag(ctx, "28 de febrero de 1945", 480, 120, t, 0.3, size=46)
    sticker(ctx, "a las montañas", 1600, 250, t, T * 0.6, style="orange", size=66, rot=0.03)

def s10(ctx, t, T):
    jungle_bg(ctx, t, t * 30)
    chars = [(ONODA, "Onoda"), (AKATSU, "Akatsu"), (SHIMADA, "Shimada"), (KOZUKA, "Kozuka")]
    for k, (ch, nm) in enumerate(chars):
        x = 420 + k * 360
        ch.draw(ctx, x, 690, 0.8, t + k, "determined", walk=t + k * 0.4, arm_l=10, arm_r=-10)
        tag(ctx, nm, x, 330, t, 0.4 + k * 0.4, size=40, rot=0.03 * (k % 2 * 2 - 1))
    jungle_fg(ctx, t)
    sticker(ctx, "cuatro hombres", 960, 1000, t, T * 0.6, style="orange", size=66, rot=-0.02)

def s11(ctx, t, T):
    jungle_bg(ctx, t, dark=0.1)
    falling_papers(ctx, t, n=12)
    jungle_fg(ctx, t)
    tag(ctx, "agosto de 1945: Japón se rinde", 960, 110, t, 0.3, size=46)
    sticker(ctx, "folletos", 1500, 900, t, T * 0.5, style="orange", size=70, rot=0.03)

def s12(ctx, t, T):
    jungle_bg(ctx, t, rays=False, dark=0.3)
    ONODA.draw(ctx, 600, 680, 1.15, t, "determined", look=(1, 0.3), arm_r=-80, arm_l=-60)
    leaflet(ctx, 800, 580, 1.8, -0.1)
    stamp(ctx, "¿FALSO?", 1350, 360, t, T * 0.35, size=110, rot=-0.08)
    sticker(ctx, "propaganda enemiga", 1350, 760, t, T * 0.6, style="orange", size=66, rot=0.03)

def s13(ctx, t, T):
    jungle_bg(ctx, t, t * 20)
    for k, (ch, x) in enumerate(((ONODA, 520), (SHIMADA, 860), (KOZUKA, 1200))):
        ch.draw(ctx, x, 700, 0.8, t + k, "neutral", walk=t + k, arm_l=10, arm_r=-10)
    for k in range(4):
        ctx.new_path(); ctx.arc(1550 + (k % 2) * 70, 860 - (k // 2) * 60, 32, 0, 6.283); rgb(ctx, WOOD_D); ctx.fill()
    year_counter(ctx, 1600, 200, 1946 + int(prog(t, 0.5, T - 0.5) * 6), "en la selva")
    jungle_fg(ctx, t)
    sticker(ctx, "una guerra solo para ellos", 700, 160, t, T * 0.3, style="orange", size=56, rot=-0.03)

def s14(ctx, t, T):
    jungle_bg(ctx, t, rays=False, dark=0.5)
    cave(ctx, 960, 720, 1.2)
    ONODA.draw(ctx, 860, 760, 0.7, t, "neutral", look=(0.4, 0.4), arm_r=-60, arm_l=-40)
    rifle(ctx, 1080, 800, 0.8, -0.2)
    rain(ctx, t, 170, 0.3)
    tag(ctx, "temporada de lluvias", 960, 110, t, 0.3, size=44)
    sticker(ctx, "uniformes remendados", 1500, 950, t, T * 0.5, style="orange", size=56, rot=0.03)

def s15(ctx, t, T):
    village(ctx, t, dim=0.6)
    for k in range(5):
        ph = (t * 0.3 + k / 5) % 1
        ctx.new_path(); ctx.arc(1500 + 30 * math.sin(k + t), 720 - ph * 400, 40 + 60 * ph, 0, 6.283); rgb(ctx, (0.35, 0.33, 0.33), 0.5 * (1 - ph)); ctx.fill()
    FARMER.draw(ctx, 620, 720, 0.85, t, "sad", look=(0.5, 0.3))
    FARMER2.draw(ctx, 900, 730, 0.8, t + 1, "sad", look=(-0.5, 0.3))
    card_box(ctx, 1420, 380, 560, 220, "cerca de 30 víctimas\nsegún los vecinos", PAPER, t, T * 0.55, size=48)
    tag(ctx, "Lubang", 300, 120, t, 0.3, size=44)
    sticker(ctx, "no eran héroes", 760, 970, t, T * 0.25, style="orange", size=66, rot=-0.03)
    tag(ctx, "las cifras varían", 1420, 560, t, T * 0.7, size=36)

def s16(ctx, t, T):
    jungle_bg(ctx, t, dark=0.2)
    p = ease_io(prog(t, 0.5, T * 0.7))
    AKATSU.draw(ctx, lerp(900, 1750, p), 700, 0.8 * (1 - 0.3 * p), t, "sad", walk=t, flip=True)
    ONODA.draw(ctx, 520, 700, 0.85, t, "scared" if t > T * 0.5 else "neutral", look=(1, 0))
    jungle_fg(ctx, t)
    tag(ctx, "1949", 960, 110, t, 0.3, size=50)
    tag(ctx, "Akatsu se va", 1400, 300, t, 1.0, size=40)
    sticker(ctx, "¿los delatará?", 520, 980, t, T * 0.55, style="orange", size=62, rot=-0.03)

def s17(ctx, t, T):
    sky(ctx)
    plane_paper().blit(ctx, 300 + t * 180, 160, scale=0.8)
    falling_papers(ctx, t, n=8, txt="CARTA DE\nTU FAMILIA", seed=8, s=1.2)
    rgb(ctx, (0.12, 0.30, 0.20)); ctx.rectangle(0, 820, W, 260); ctx.fill()
    ONODA.draw(ctx, 1400, 720, 0.9, t, "determined", look=(-0.6, -0.5), arm_r=-70, flip=True)
    photo(ctx, 1150, 600, 260, 300, -0.08, t, back(prog(t, 1.2, 1.7)), lambda c: (rgb(c, (0.75, 0.70, 0.62)), c.paint()))
    sticker(ctx, "¿un montaje?", 600, 900, t, T * 0.55, style="orange", size=70, rot=-0.03)

def s18(ctx, t, T):
    jungle_bg(ctx, t, dark=0.35)
    ONODA.draw(ctx, 620, 700, 0.85, t, "sad", look=(0.6, 0.3))
    KOZUKA.draw(ctx, 900, 700, 0.85, t + 1, "sad", look=(-0.6, 0.3))
    jungle_fg(ctx, t)
    tag(ctx, "1954: muere Shimada", 760, 300, t, 0.3, size=42)
    p = back(prog(t, T * 0.5, T * 0.6))
    if p > 0:
        ctx.save(); ctx.translate(1450, 520); ctx.rotate(0.04); ctx.scale(p, p)
        rrect(ctx, -230, -280, 460, 560, 8); rgb(ctx, PAPER); ctx.fill()
        draw_text(ctx, "JAPÓN · 1959", 0, -200, 38, INK, ARCHIVO)
        for i in range(6): ctx.rectangle(-170, -130 + i * 45, 340 - (i % 3) * 60, 10); rgb(ctx, GRAY); ctx.fill()
        ctx.restore()
        stamp(ctx, "DECLARADO MUERTO", 1450, 640, t, T * 0.65, size=50, rot=-0.1)
    sticker(ctx, "quedan dos", 760, 980, t, T * 0.3, style="orange", size=64, rot=-0.03)

def s19(ctx, t, T):
    bg_room(ctx, 0, 880, wall=NAVY_L)
    def scr(c):
        rgb(c, (0.08, 0.08, 0.10)); c.paint()
        c.new_path(); c.arc(180, 160, 70, 0, 6.283); rgb(c, (0.85, 0.85, 0.80)); c.fill()
        c.new_path(); c.rectangle(130, 230, 30, 20); rgb(c, PAPER); c.fill()
    ctx.save(); ctx.translate(560, 520); ctx.scale(0.9, 0.9)
    outline_box(ctx, -260, -190, 520, 380, WOOD, r=30)
    outline_box(ctx, -220, -160, 360, 300, (0.15, 0.17, 0.18), r=30, lw=6)
    ctx.save(); rrect(ctx, -220, -160, 360, 300, 30); ctx.clip(); ctx.translate(-220, -160); scr(ctx); ctx.restore()
    ctx.restore()
    year_counter(ctx, 1350, 380, 1960 + int(prog(t, 0.3, T - 0.5) * 12), "mientras tanto…", INK, 150)
    tag(ctx, "1969: la Luna", 560, 820, t, T * 0.45, size=40)
    sticker(ctx, "el mundo cambió", 1350, 760, t, T * 0.3, style="orange", size=66, rot=0.03)

def s20(ctx, t, T):
    jungle_bg(ctx, t, rays=False, dark=0.6)
    onoda_jungle(ctx, t, x=960, y=700, s=1.0, expr="sad", aim=False, look=(0, 0.3))
    jungle_fg(ctx, t)
    tag(ctx, "octubre de 1972", 960, 110, t, 0.3, size=46)
    counter(ctx, 1550, 380, "27", "años en la selva", 150)
    sticker(ctx, "completamente solo", 960, 980, t, T * 0.5, style="orange", size=66, rot=-0.03)

def s21(ctx, t, T):
    jungle_bg(ctx, t, t * 15)
    for k in range(2):
        x = (t * 160 + k * 900) % 2400 - 250
        helicopter().blit(ctx, x, 160 + k * 90, scale=0.6)
    ONODA.draw(ctx, 1500, 760, 0.7, t, "neutral", look=(-0.6, -0.6))
    jungle_fg(ctx, t)
    tree_paper(1, (0.10, 0.30, 0.18)).blit(ctx, 1460, 920, scale=1.4)
    tag(ctx, "nuevas búsquedas", 500, 300, t, 0.4, size=42)
    sticker(ctx, "conocía cada sendero", 700, 960, t, T * 0.5, style="orange", size=60, rot=-0.03)

def s22(ctx, t, T):
    bg_room(ctx, 0, 880, wall=TEAL)
    SUZUKI.draw(ctx, 480, 650, 1.05, t, "happy", arm_r=-120, look=(1, -0.2))
    for k, txt in enumerate(["1. Onoda", "2. un panda", "3. el Yeti"]):
        card_box(ctx, 1200 + (k - 1) * 60, 280 + k * 200, 460, 150, txt, [MUSTARD, PAPER, SKY][k], t, 0.8 + k * 0.9, size=56)
    tag(ctx, "Norio Suzuki", 480, 960, t, 0.3, size=44)
    sticker(ctx, "según se contó", 1550, 960, t, T * 0.6, size=50, rot=0.03)

def s23(ctx, t, T):
    jungle_bg(ctx, t, dark=0.2)
    tent(ctx, 300, 880, 0.9)
    campfire(ctx, 960, 900, t, 0.7)
    SUZUKI.draw(ctx, 700, 720, 0.85, t, "surprised" if t < T * 0.5 else "happy", look=(1, 0), arm_l=20, arm_r=-60)
    onoda_jungle(ctx, t, x=1300, y=720, s=0.9, expr="neutral", aim=t < T * 0.5)
    jungle_fg(ctx, t)
    if t > T * 0.5: quote_card(ctx, "…", 960, 300, t, T * 0.5, size=80)
    sticker(ctx, "le habló en japonés", 960, 1000, t, T * 0.35, style="orange", size=60, rot=-0.02)

def s24(ctx, t, T):
    jungle_bg(ctx, t, dark=0.3)
    if (t % 3) < 0.15: rgb(ctx, WHITE, 0.7); ctx.paint()
    def pic(c):
        jungle_bg(c, 0, rays=False)
        ONODA.draw(c, 820, 700, 1.4, 0, "neutral")
        SUZUKI.draw(c, 1150, 700, 1.4, 0, "happy")
    def inner(c):
        c.save(); c.translate(-110, -150); c.scale(0.13, 0.13); pic(c); c.restore()
    photo(ctx, 1300, 480, 420, 460, 0.06, t, back(prog(t, 0.8, 1.3)), inner)
    quote_card(ctx, "sin una orden, no", 600, 380, t, T * 0.3, size=56)
    sticker(ctx, "una foto como prueba", 1300, 900, t, T * 0.6, style="orange", size=60, rot=0.03)

def s25(ctx, t, T):
    bg_room(ctx, 0, 880, wall=NAVY_D)
    shelves(ctx, 1300, 470, 900, 640)
    TANI_OLD.draw(ctx, 560, 650, 1.05, t, "neutral", look=(0.5, 0), arm_r=-40)
    tag(ctx, "Yoshimi Taniguchi, 1974", 560, 220, t, 0.3, size=42)
    sticker(ctx, "vendía libros", 1300, 960, t, T * 0.5, style="orange", size=66, rot=0.03)

def s26(ctx, t, T):
    jungle_bg(ctx, t, rays=True, dark=0.1)
    TANI_OLD.draw(ctx, 620, 700, 0.95, t, "neutral", arm_r=-80, arm_l=-70, look=(1, 0))
    leaflet(ctx, 760, 600, 1.4, -0.05, "ORDEN:\nCESAR")
    ONODA.draw(ctx, 1300, 700, 0.95, t, "sad" if t > T * 0.6 else "neutral", look=(-1, 0), flip=True)
    jungle_fg(ctx, t)
    a = prog(t, T * 0.7, T * 0.8) * (1 - prog(t, T * 0.85, T * 0.98))
    if a > 0: rgb(ctx, (0, 0, 0), 0.7 * a); ctx.paint()
    tag(ctx, "9 de marzo de 1974", 960, 110, t, 0.3, size=46)
    sticker(ctx, "cesar toda actividad militar", 960, 980, t, T * 0.3, style="orange", size=56, rot=-0.02)

def s27(ctx, t, T):
    bg_room(ctx, 0, 880, wall=(0.55, 0.20, 0.18))
    MARCOS.draw(ctx, 1300, 650, 1.0, t, "neutral", look=(-1, 0), arm_l=-60, flip=True)
    ONODA.draw(ctx, 620, 650, 1.0, t, "determined", look=(1, 0), arm_r=-80)
    p = ease(prog(t, 0.8, 2.0))
    sword(ctx, lerp(760, 1000, p), 600, 1.0, 0.0)
    tag(ctx, "Manila · marzo de 1974", 960, 120, t, 0.3, size=44)
    tag(ctx, "Ferdinand Marcos", 1300, 960, t, 0.8, size=38)
    sticker(ctx, "51 años", 560, 960, t, T * 0.55, style="orange", size=66, rot=-0.03)

def s28(ctx, t, T):
    if t < T * 0.45:
        bg_room(ctx, 0, 880, wall=(0.55, 0.20, 0.18))
        MARCOS.draw(ctx, 620, 650, 1.0, t, "neutral", arm_r=-90)
        card_box(ctx, 1300, 450, 480, 260, "PERDÓN\nOFICIAL", PAPER, t, 0.4, size=64)
    else:
        village(ctx, t, dim=0.5)
        FARMER2.draw(ctx, 760, 720, 0.85, t, "sad")
        FARMER.draw(ctx, 1060, 720, 0.85, t + 1, "sad")
        candles(ctx, 1350, 960, 6, t)
        sticker(ctx, "las heridas no se borran", 960, 220, t, T * 0.55, style="orange", size=62, rot=-0.02)

def s29(ctx, t, T):
    bg_room(ctx, 0, 880)
    for k in range(8):
        person_icon([GRAY, TEAL, MUSTARD, RED][k % 4]).blit(ctx, 150 + k * 110, 860 - abs(math.sin(t * 4 + k)) * 12, scale=1.4)
    ONODA.draw(ctx, 1150, 650, 0.95, t, "sad", look=(-0.5, 0.2))
    tag(ctx, "Japón, 1974", 560, 300, t, 0.3, size=44)
    p = prog(t, T * 0.55, T)
    if p > 0:
        plane_paper().blit(ctx, lerp(1300, 1900, p), lerp(400, 200, p), scale=0.7)
        tag(ctx, "1975: Brasil", 1600, 560, t, T * 0.55, size=40)
    sticker(ctx, "extraño en su tierra", 1150, 980, t, T * 0.35, style="orange", size=60, rot=0.02)

def s30(ctx, t, T):
    sky(ctx)
    rgb(ctx, (0.48, 0.70, 0.40)); ctx.rectangle(0, 780, W, 300); ctx.fill()
    for k in range(6): tree_paper(k % 2, (0.20, 0.48, 0.28)).blit(ctx, 100 + k * 340, 700, scale=0.7)
    tent(ctx, 1500, 850, 0.8, (0.30, 0.55, 0.85))
    campfire(ctx, 1150, 880, t, 0.6)
    TANI = None
    ONODA_OLD = Char("onoda_old", outfit=(0.55, 0.62, 0.45), hair=HAIR_GRAY, style="short", skirt=False, shoes=(0.25, 0.2, 0.15))
    ONODA_OLD.draw(ctx, 520, 700, 0.95, t, "happy", arm_r=-100, look=(1, 0))
    for k in range(3): KID.draw(ctx, 820 + k * 150, 760, 0.55, t + k, "happy", look=(-1, 0))
    tag(ctx, "escuela en la naturaleza", 960, 120, t, 0.3, size=44)
    sticker(ctx, "Tokio · 2014 · 91 años", 1450, 980, t, T * 0.6, style="orange", size=56, rot=0.03)

def s31(ctx, t, T):
    bg_plain(ctx, t * 5, 0, NAVY)
    spotlight(ctx, 960, 0, width=1000, length=1000, alpha=0.18)
    tilt = 0.18 * math.sin(t * 1.2) * (1 - 0.3 * prog(t, 0, T))
    ctx.save(); ctx.translate(960, 560); ctx.rotate(tilt)
    outline_box(ctx, -560, -14, 1120, 28, WOOD, r=10)
    ctx.save(); ctx.translate(-430, -14); outline_box(ctx, -190, -150, 380, 150, MUSTARD, r=20); draw_text(ctx, "LEALTAD", 0, -75, 56, INK, LILITA); ctx.restore()
    ctx.save(); ctx.translate(430, -14); outline_box(ctx, -190, -150, 380, 150, PAPER, r=20); draw_text(ctx, "VIDAS", 0, -95, 52, INK, LILITA); draw_text(ctx, "INOCENTES", 0, -45, 44, INK, LILITA); ctx.restore()
    ctx.restore()
    ctx.new_path(); ctx.move_to(960, 575); ctx.line_to(900, 760); ctx.line_to(1020, 760); ctx.close_path(); rgb(ctx, WOOD_D); ctx.fill()
    counter(ctx, 960, 900, "29 años", "fiel a una orden", 90)
    sticker(ctx, "la paradoja", 960, 180, t, T * 0.2, style="orange", size=76, rot=-0.03)

def s32(ctx, t, T):
    jungle_bg(ctx, t, dark=0.2)
    tent(ctx, 420, 880, 1.0)
    campfire(ctx, 700, 900, t, 0.8)
    SUZUKI.draw(ctx, 620, 720, 0.75, t, "neutral", look=(1, 0))
    lower = ease(prog(t, T * 0.4, T * 0.7))
    ONODA.draw(ctx, 1350, 700, 0.9, t, "sad" if lower > 0.5 else "determined", look=(-1, 0.2 * lower), arm_l=lerp(-70, 10, lower), arm_r=lerp(-60, 15, lower), flip=True)
    rifle(ctx, lerp(1250, 1420, lower), lerp(665, 720, lower), 1.0, lerp(0.05, 1.35, lower))
    jungle_fg(ctx, t)
    tag(ctx, "20 de febrero de 1974", 960, 110, t, 0.3, size=44)
    sticker(ctx, "baja el rifle", 1350, 980, t, T * 0.7, style="orange", size=66, rot=-0.03)

def s33(ctx, t, T):
    bg_plain(ctx, t * 4, 0, NAVY)
    card_box(ctx, 560, 460, 520, 300, "¿Lealtad\nadmirable?", MUSTARD, t, 0.3, size=64)
    card_box(ctx, 1360, 460, 520, 300, "¿Obediencia\nciega?", PAPER, t, 1.0, size=64)
    sticker(ctx, "te leo en los comentarios", 960, 860, t, T * 0.5, style="orange", size=62, rot=0.02)

def s34(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    tag(ctx, "Hiroo Onoda · 1922 – 2014", 960, 640, t, 0.2, size=52)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártela", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 35)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
