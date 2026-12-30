# Golden State Killer (casos reales K03, acabado cine + kit 3D Fluent Emoji MIT)
# Sobriedad: nada de los ataques; el ADN y el árbol genealógico son los protagonistas; siluetas, nunca caras reales.
import sys, os, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "kit"))
from comun import *
from explicar import *
from cine import *
from miniatura import silueta
from estilo3d import icon, pop_icon, float_icon, rol, Guia
import mapas as M                      # mapas reales (Natural Earth + condados del censo, dominio público)
import iconos as IC                    # iconos vectoriales Lucide (ISC)
import tipo as TP                      # tipografía de documental (Archivo Black, Bebas Neue, Oswald, Special Elite)

_sticker, _tag = sticker, tag
def sticker(ctx, s, x, y, *a, **k): return _sticker(ctx, s, x, min(y, 850), *a, **k)
def tag(ctx, s, x, y, *a, **k): return _tag(ctx, s, x, min(y, 900), *a, **k)

INK = (0.03, 0.03, 0.06); PAPERC = (0.95, 0.93, 0.86); RED = (0.92, 0.20, 0.18)
WARM = (1.0, 0.72, 0.35); GREEN = (0.30, 0.85, 0.45); VIOLET = (0.62, 0.45, 1.0)
BLUE = (0.35, 0.65, 1.0)
G = Guia()

def pop(t, t0, d=0.4): return max(0.001, back(prog(t, t0, t0 + d)))

def title(ctx, s, t, t0=0.1, y=120, size=70, col=WHITE):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.save(); ctx.translate(0, (1 - p) * -30); label(ctx, s, 960, y, size, col, font=LILITA); ctx.restore()

def cam(ctx, t, T, z0=1.0, z1=1.06, cx=960, cy=540):
    z = lerp(z0, z1, ease(prog(t, 0, T)))
    ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)

# ------------------------------------------------------------------ fondos
def noche(ctx, t, lluvia=False, seed=5):
    night_sky(ctx, t, seed=seed); skyline(ctx, t, seed=seed)
    if lluvia: rain(ctx, t, n=150, alpha=0.2)

def lab(ctx, t, col=(0.25, 0.55, 0.9)):
    vgrad(ctx, (0.04, 0.07, 0.13), (0.01, 0.02, 0.05)); blueprint(ctx, t, grid=80, col=col)

def archivo(ctx, t, col=(0.3, 0.5, 0.8)):
    vgrad(ctx, (0.05, 0.07, 0.13), (0.01, 0.02, 0.04)); blueprint(ctx, t, grid=80, col=col)

def calle(ctx, t, foco=(960, 420)):
    vgrad(ctx, (0.08, 0.08, 0.14), (0.02, 0.02, 0.05)); glow(ctx, foco[0], foco[1], 760, WARM, 0.16)
    ctx.rectangle(0, 760, 1920, 320); ctx.set_source_rgba(0.10, 0.10, 0.14, 0.95); ctx.fill()

def calido(ctx, t):
    vgrad(ctx, (0.14, 0.11, 0.20), (0.03, 0.03, 0.07)); glow(ctx, 960, 420, 820, WARM, 0.12)

# ------------------------------------------------------------------ piezas propias
def card_box(ctx, x, y, w, h, col=CYAN, a=0.12):
    rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*col, a); ctx.fill(); neon_rect(ctx, x, y, w, h, col, lw=3)

def caja(ctx, cx, cy, w, h, t, t0, txt, col=CYAN, size=48, ic=None):
    p = pop(t, t0)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(p, p)
    card_box(ctx, -w / 2, -h / 2, w, h, col, 0.15)
    if ic: icon(ctx, ic, -w / 2 + 70, 0, 90); label(ctx, txt, 40, size * 0.35, size, WHITE, font=LILITA)
    else: label(ctx, txt, 0, size * 0.35, size, WHITE, font=LILITA)
    ctx.restore()

def calendar_card(ctx, x, y, t, t0, day, month, year, col=RED, s=1.0):
    p = pop(t, t0) * s
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    rrect(ctx, -170, -190, 340, 380, 20); ctx.set_source_rgb(*PAPERC); ctx.fill()
    rrect(ctx, -170, -190, 340, 100, 20); ctx.set_source_rgb(*col); ctx.fill()
    label(ctx, month, 0, -140, 46, WHITE, font=LILITA, shadow=False)
    label(ctx, day, 0, 10, 150, INK, font=LILITA, shadow=False)
    label(ctx, year, 0, 130, 44, (0.35, 0.35, 0.4), font=LILITA, shadow=False)
    ctx.restore()

def helix(ctx, x, y, h, t, w=110, n=26, col_a=CYAN, col_b=VIOLET, p=1.0, speed=1.6, lw=7):
    """doble hélice de ADN girando"""
    m = max(1, int(n * p))
    for i in range(m):
        f = i / max(1, n - 1); yy = y - h / 2 + f * h
        a = t * speed + f * 7.0
        x1 = x + math.cos(a) * w; x2 = x - math.cos(a) * w
        z = math.sin(a)
        ctx.set_line_width(lw * (0.6 + 0.4 * (z + 1) / 2))
        ctx.move_to(x1, yy); ctx.line_to(x2, yy)
        ctx.set_source_rgba(0.6, 0.75, 1.0, 0.25 + 0.3 * (z + 1) / 2); ctx.stroke()
        for xx, c in ((x1, col_a), (x2, col_b)):
            ctx.arc(xx, yy, 9 + 4 * (z + 1) / 2, 0, 2 * math.pi); ctx.set_source_rgba(*c, 0.95); ctx.fill()

def seg_bar(ctx, x, y, w, h, segs, t, t0=0.0, col=CYAN, base=(0.2, 0.24, 0.34)):
    """barra de cromosoma con trozos compartidos resaltados: segs = [(inicio0-1, largo0-1)]"""
    rrect(ctx, x, y, w, h, h / 2); ctx.set_source_rgba(*base, 0.9); ctx.fill()
    p = ease(prog(t, t0, t0 + 0.8))
    for a, L in segs:
        rrect(ctx, x + w * a, y, w * L * p, h, h / 2); ctx.set_source_rgba(*col, 0.95); ctx.fill()

def tree(ctx, cx, cy, t, levels=4, spread=1500, dy=150, t0=0.0, hl=None, col=(0.55, 0.7, 1.0)):
    """árbol genealógico que se abre hacia abajo; hl = (nivel, índice) a resaltar en dorado"""
    nodes = {}
    for lv in range(levels):
        n = 2 ** lv; wsp = spread * (lv / max(1, levels - 1)) if levels > 1 else 0
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * (wsp / max(1, n - 1)) if n > 1 else cx
            nodes[(lv, i)] = (x, cy + lv * dy)
    for lv in range(levels - 1):
        for i in range(2 ** lv):
            p = ease(prog(t, t0 + lv * 0.45, t0 + 0.9 + lv * 0.45))
            if p <= 0: continue
            x0, y0 = nodes[(lv, i)]
            for j in (2 * i, 2 * i + 1):
                x1, y1 = nodes[(lv + 1, j)]
                ctx.move_to(x0, y0); ctx.line_to(lerp(x0, x1, p), lerp(y0, y1, p))
                ctx.set_source_rgba(*col, 0.5); ctx.set_line_width(3); ctx.stroke()
    for (lv, i), (x, y) in nodes.items():
        p = pop(t, t0 + lv * 0.45, 0.4)
        if p <= 0.02: continue
        g = hl == (lv, i)
        r = (16 if lv else 22) * min(1.6, p) * (1.5 if g else 1.0)
        if g: glow(ctx, x, y, 90, GOLD, 0.5)
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*(GOLD if g else (0.75, 0.82, 0.95)), 0.95); ctx.fill()
    return nodes

CAL = {"SACRAMENTO": (470, 250), "RANCHO CORDOVA": (560, 300), "AUBURN": (540, 180), "EXETER": (640, 560),
       "CITRUS HEIGHTS": (505, 235), "ROSEVILLE": (520, 205), "SANTA BÁRBARA": (660, 790), "CONDADO DE ORANGE": (830, 900)}
def ca_map(ctx, x, y, s, t, pins=(), line=None, p=1.0, lab_dx=0):
    """silueta esquemática de California (no a escala)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(330, 0); ctx.line_to(760, 0); ctx.line_to(980, 420); ctx.line_to(1000, 980)
    ctx.line_to(900, 1030); ctx.line_to(700, 880); ctx.line_to(520, 700); ctx.line_to(430, 460)
    ctx.line_to(330, 300); ctx.close_path()
    ctx.set_source_rgba(0.12, 0.22, 0.40, 0.85); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.65, 1.0, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    for i, nm in enumerate(pins):
        px, py = CAL[nm]; X, Y = x + px * s, y + py * s
        q = pop(t, 0.4 + i * 0.6)
        if q < 0.03: continue
        icon(ctx, "round_pushpin", X, Y - 28 * q, 66 * q)
        if q > 0.5: label(ctx, nm, X + lab_dx, Y + 44, 28, WHITE, font=LILITA)
    if line:
        pts = [(x + CAL[n][0] * s, y + CAL[n][1] * s) for n in line]
        neon_line(ctx, pts, RED, lw=4, p=p)

def db_grid(ctx, x, y, cols, rows, cell, t, t0=0.0, hit=None, col=(0.30, 0.40, 0.60)):
    """rejilla de fichas de una base de datos; hit = índice que se ilumina"""
    for i in range(cols * rows):
        p = ease(prog(t, t0 + i * 0.006, t0 + 0.4 + i * 0.006))
        if p <= 0: continue
        cx = x + (i % cols) * cell; cy = y + (i // cols) * cell
        on = hit is not None and i == hit
        rrect(ctx, cx, cy, cell * 0.8, cell * 0.8, 5)
        ctx.set_source_rgba(*(GOLD if on else col), (0.95 if on else 0.55) * p); ctx.fill()
        if on: glow(ctx, cx + cell * 0.4, cy + cell * 0.4, 90, GOLD, 0.5)

def swab(ctx, x, y, t, t0, ang=-0.5, l=260):
    """hisopo que baja y toca"""
    p = ease(prog(t, t0, t0 + 1.0))
    ox, oy = x - math.cos(ang) * l * (1 - p) - 40, y - 320 * (1 - p) - 20
    ctx.save(); ctx.translate(ox, oy); ctx.rotate(ang)
    ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(l, 0); ctx.set_source_rgba(0.9, 0.9, 0.95, 0.95); ctx.stroke()
    ctx.arc(l, 0, 24, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.98); ctx.fill()
    ctx.restore()
    if p > 0.95: glow(ctx, x, y, 150, CYAN, 0.35 + 0.15 * math.sin(t * 6))

def car(ctx, x, y, s, t, col=(0.55, 0.58, 0.65), handle=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -320, -60, 640, 150, 30); ctx.set_source_rgb(*col); ctx.fill()
    ctx.move_to(-200, -60); ctx.line_to(-130, -170); ctx.line_to(140, -170); ctx.line_to(220, -60); ctx.close_path()
    ctx.set_source_rgb(*[c * 0.85 for c in col]); ctx.fill()
    ctx.move_to(-182, -72); ctx.line_to(-120, -155); ctx.line_to(-10, -155); ctx.line_to(-10, -72); ctx.close_path()
    ctx.set_source_rgba(0.35, 0.55, 0.75, 0.8); ctx.fill()
    ctx.move_to(10, -72); ctx.line_to(10, -155); ctx.line_to(128, -155); ctx.line_to(196, -72); ctx.close_path()
    ctx.set_source_rgba(0.35, 0.55, 0.75, 0.8); ctx.fill()
    for wx in (-190, 190):
        ctx.arc(wx, 92, 62, 0, 2 * math.pi); ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.fill()
        ctx.arc(wx, 92, 26, 0, 2 * math.pi); ctx.set_source_rgb(0.6, 0.62, 0.68); ctx.fill()
    ctx.move_to(-60, -10); ctx.line_to(-60, 60); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, 22, -4, 88, 22, 11); ctx.set_source_rgb(0.80, 0.82, 0.88); ctx.fill()
    ctx.restore()
    return (x + 66 * s, y + 7 * s)

def house(ctx, x, y, s, t, lit=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-230, -40); ctx.line_to(0, -210); ctx.line_to(230, -40); ctx.close_path()
    ctx.set_source_rgb(0.32, 0.20, 0.18); ctx.fill()
    ctx.rectangle(-190, -40, 380, 230); ctx.set_source_rgb(0.22, 0.22, 0.28); ctx.fill()
    for wx in (-110, 110):
        ctx.rectangle(wx - 52, 10, 104, 84)
        ctx.set_source_rgba(*(WARM if lit else (0.12, 0.14, 0.2)), 0.95); ctx.fill()
    ctx.rectangle(-42, 70, 84, 120); ctx.set_source_rgb(0.15, 0.12, 0.12); ctx.fill()
    ctx.restore()

def paso(ctx, n, txt, x, y, t, t0, col=CYAN, w=560):
    p = pop(t, t0)
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    card_box(ctx, -w / 2, -62, w, 124, col, 0.14)
    ctx.arc(-w / 2 + 62, 0, 40, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.95); ctx.fill()
    label(ctx, str(n), -w / 2 + 62, 16, 46, (0.05, 0.06, 0.1), font=LILITA, shadow=False)
    label(ctx, txt, -w / 2 + 120, 15, 40, WHITE, font=LILITA, align="l")
    ctx.restore()

def persona_misterio(ctx, x, y, s, t, a=1.0):
    """silueta genérica con interrogación: nunca una cara real"""
    silueta(ctx, x, y, s)
    if a > 0: label(ctx, "?", x, y - 150 * s / 300, 150 * s / 300, (1, 1, 1, ), font=LILITA)

def mapa_ca(ctx, t, x=90, y=40, w=900, h=1000, zoom=1.0):
    """California de verdad, con sus condados, costa y lagos (sustituye al dibujo a mano)"""
    ctx.save(); rrect(ctx, x - 10, y - 10, w + 20, h + 20, 18)
    ctx.set_source_rgba(0.35, 0.55, 0.85, 0.22); ctx.set_line_width(3); ctx.stroke()
    proj = M.mapa_estado(ctx, x, y, w, h, zoom=zoom, t=t)
    ctx.restore(); return proj

def mapa_eeuu(ctx, t, x, y, w, h, destacar=("United States of America",)):
    return M.mapa_mundo(ctx, x, y, w, h, centro=(-98, 38), zoom=4.2, destacar=destacar)

def chip(ctx, nombre, texto, x, y, t, t0, col=CYAN, w=680, size=42):
    IC.chip(ctx, nombre, texto, x, y, w=w, h=132, color=col, p=pop(t, t0), size=size)

# ------------------------------------------------------------------ escenas
def s01(ctx, t, T):
    calle(ctx, t, (1150, 420)); cam(ctx, t, T, 1.0, 1.07)
    hx, hy = car(ctx, 1080, 560, 1.0, t)
    icon(ctx, "office_building", 420, 480, 190, alpha=ease(prog(t, 0.4, 1.0)))
    label(ctx, "TIENDA", 420, 640, 40, (0.85, 0.87, 0.95), font=LILITA)
    if t > T * 0.42: swab(ctx, hx, hy, t, T * 0.42)
    TP.rotulo(ctx, "18 DE ABRIL DE 2018 · ROSEVILLE, CALIFORNIA", 960, 130, 38, (0.92, 0.94, 1.0))
    letterbox(ctx, 60)

def s02(ctx, t, T):
    lab(ctx, t); cam(ctx, t, T, 1.0, 1.06)
    helix(ctx, 560, 540, 660, t, p=ease(prog(t, 0.2, 1.4)))
    if t > 0.9:
        q = ease(prog(t, 0.9, 1.5))
        TP.cifra(ctx, "42", 1380, 470, 300 * (0.7 + 0.3 * q), GOLD)
        TP.rotulo(ctx, "AÑOS BUSCÁNDOLO", 1380, 560, 44, (0.92, 0.94, 1.0))
    if t > T * 0.55: sticker(ctx, "DESDE 1976", 1380, 760, t, T * 0.55, style="orange", size=66)

def s03(ctx, t, T):
    archivo(ctx, t)
    tree(ctx, 620, 240, t, levels=4, spread=820, dy=145, t0=0.2)
    pop_icon(ctx, "magnifying_glass_tilted_left", 1420, 400, 320, t, 0.8, glow=GOLD)
    float_icon(ctx, "warning", 1660, 700, 150, t)
    sticker(ctx, "UN ÁRBOL", 1400, 740, t, T * 0.45, style="orange", size=68)

def s04(ctx, t, T):
    lab(ctx, t)
    p0 = ease(prog(t, 0.1, 0.7))
    if p0 > 0:
        TP.titulo(ctx, "GOLDEN STATE KILLER", 960, 175, 96, GOLD, ow=12)
        TP.rotulo(ctx, "CASO REAL · CALIFORNIA · 1976-1986", 960, 240, 36, (0.85, 0.88, 0.96))
    helix(ctx, 960, 620, 400, t, w=90, n=18, p=pop(t, 0.5))
    caja(ctx, 420, 620, 460, 130, t, 1.3, "GENEALOGÍA", CYAN, 48)
    caja(ctx, 1500, 620, 460, 130, t, 2.0, "GENÉTICA", VIOLET, 48)
    pop_icon(ctx, "dna", 420, 430, 130, t, 1.5); pop_icon(ctx, "detective", 1500, 430, 130, t, 2.2)

def s05(ctx, t, T):
    vgrad(ctx, (0.04, 0.04, 0.07), (0.0, 0.0, 0.02))
    for i in range(7):
        a = ease(prog(t, 0.6 + i * 0.3, 1.3 + i * 0.3)); x = 420 + i * 180
        glow(ctx, x, 470, 110, WARM, 0.22 * a); icon(ctx, "candle", x, 500, 130, alpha=a)
    if t > 3: label(ctx, "SIN DETALLES · CON RESPETO", 960, 720, 52, WHITE, font=LILITA)
    sticker(ctx, "VÍCTIMAS REALES", 960, 230, t, T * 0.5, style="paper", size=58)

def s06(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.10), (0.01, 0.02, 0.04))
    proj = mapa_ca(ctx, t, 80, 40, 880, 1000)
    M.pin(ctx, proj, "Rancho Cordova", t, 0.6, label="RANCHO CORDOVA", dy=-30, size=30, glow_f=glow)
    calendar_card(ctx, 1480, 470, t, 0.7, "18", "JUNIO", "1976")
    TP.rotulo(ctx, "CONDADO DE SACRAMENTO", 1480, 790, 38, (0.88, 0.91, 0.98))

def s07(ctx, t, T):
    archivo(ctx, t)
    for i in range(10):
        p = pop(t, 0.3 + i * 0.16)
        if p < 0.03: continue
        x = 330 + (i % 5) * 320; y = 360 + (i // 5) * 300
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p); house(ctx, 0, 0, 0.5, t); ctx.restore()
    if t > T * 0.55:
        caja(ctx, 960, 840, 1120, 120, t, T * 0.55, "\"EL VIOLADOR DEL ÁREA ESTE\"", RED, 52)

def s08(ctx, t, T):
    noche(ctx, t, seed=11); cam(ctx, t, T, 1.0, 1.05)
    house(ctx, 620, 640, 1.0, t)
    for i, (ic, s) in enumerate((("eye", "VIGILA ANTES"), ("door", "CONOCE LAS SALIDAS"), ("alarm_clock", "DE MADRUGADA"))):
        p = pop(t, 0.6 + i * 0.7); ctx.save(); ctx.translate(1420, 300 + i * 200); ctx.scale(p, p)
        card_box(ctx, -340, -70, 680, 140, CYAN, 0.14); icon(ctx, ic, -260, 0, 100)
        label(ctx, s, -180, 18, 44, WHITE, font=LILITA, align="l"); ctx.restore()
    sticker(ctx, "METÓDICO", 620, 300, t, T * 0.5, style="orange", size=64)

def s09(ctx, t, T):
    vgrad(ctx, (0.06, 0.05, 0.10), (0.01, 0.01, 0.03))
    calendar_card(ctx, 420, 470, t, 0.4, "FEB", "", "1978", s=0.85)
    for i, (nm, sub) in enumerate((("Brian Maggiore", "paseaban a su perro"), ("Katie Maggiore", "un matrimonio joven"))):
        a = ease(prog(t, 1.0 + i * 0.6, 1.8 + i * 0.6)); x = 1130 + i * 480
        glow(ctx, x, 440, 150, WARM, 0.25 * a); icon(ctx, "candle", x, 470, 160, alpha=a)
        if a > 0.3:
            label(ctx, nm, x, 620, 38, WHITE, font=LILITA); label(ctx, sub, x, 666, 27, (0.8, 0.8, 0.86))
    if t > T * 0.7: label(ctx, "PRIMEROS HOMICIDIOS DEL CASO", 960, 800, 44, (0.9, 0.9, 0.95), font=LILITA)

def s10(ctx, t, T):
    archivo(ctx, t, col=(0.25, 0.3, 0.45))
    n = 14
    for i in range(n):
        x = 260 + i * 105; on = i < 9
        p = ease(prog(t, 0.2 + i * 0.09, 0.5 + i * 0.09))
        h = 300 * p if on else 0
        rrect(ctx, x, 620 - h, 70, max(6, h), 8); ctx.set_source_rgba(*(RED if on else (0.25, 0.3, 0.4)), 0.9); ctx.fill()
    label(ctx, "1976", 300, 690, 36, (0.8, 0.84, 0.95), font=LILITA)
    label(ctx, "1979", 1230, 690, 36, (0.8, 0.84, 0.95), font=LILITA)
    if t > T * 0.5:
        pop_icon(ctx, "red_question_mark", 1570, 420, 240, t, T * 0.5, glow=GOLD)
        sticker(ctx, "SE DETIENEN", 1570, 720, t, T * 0.62, style="orange", size=62)

def s11(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.10), (0.01, 0.02, 0.04))
    proj = mapa_ca(ctx, t, 80, 40, 880, 1000)
    M.pin(ctx, proj, "Sacramento", t, 0.4, label="SACRAMENTO", dy=-30, size=28, glow_f=glow)
    M.hilo(ctx, proj, ["Sacramento", "Santa Bárbara", "Irvine"], p=ease(prog(t, 1.2, 3.2)))
    M.pin(ctx, proj, "Santa Bárbara", t, 2.0, label="SANTA BÁRBARA", dx=-120, dy=-34, size=28, glow_f=glow)
    M.pin(ctx, proj, "Irvine", t, 2.8, label="CONDADO DE ORANGE", dx=110, dy=48, size=28, glow_f=glow)
    if t > 1.6:
        TP.cifra(ctx, "600 km", 1470, 420, 170, GOLD)
        TP.rotulo(ctx, "MÁS AL SUR", 1470, 490, 40, (0.9, 0.92, 0.98))
    if t > T * 0.58:
        caja(ctx, 1470, 700, 780, 130, t, T * 0.58, "\"ACOSADOR NOCTURNO\"", VIOLET, 48)

def s12(ctx, t, T):
    archivo(ctx, t)
    for i, (s, col) in enumerate((("CASO DEL NORTE", CYAN), ("CASO DEL SUR", VIOLET))):
        p = pop(t, 0.4 + i * 0.7); x = 560 + i * 800
        ctx.save(); ctx.translate(x, 470); ctx.scale(p, p)
        card_box(ctx, -300, -220, 600, 440, col, 0.12)
        icon(ctx, "card_file_box", 0, -70, 200); label(ctx, s, 0, 150, 44, WHITE, font=LILITA); ctx.restore()
    if t > T * 0.55:
        q = pop(t, T * 0.55)
        ctx.save(); ctx.translate(960, 470); ctx.scale(q, q)
        icon(ctx, "cross_mark", 0, 0, 200); ctx.restore()
        label(ctx, "NADIE LOS RELACIONA", 960, 820, 50, WHITE, font=LILITA)

def s13(ctx, t, T):
    vgrad(ctx, (0.05, 0.08, 0.14), (0.01, 0.02, 0.05)); cold_flakes(ctx, 960, 400, t, n=40, spread=900, alpha=0.5)
    if t > 0.4:
        TP.cifra(ctx, "1986", 960, 440, 280, (0.78, 0.89, 1.0))
        TP.rotulo(ctx, "EL RASTRO SE ENFRÍA", 960, 530, 48, (0.88, 0.93, 1.0))
    if t > T * 0.55: label(ctx, "15 AÑOS SIN NADA", 960, 760, 58, WHITE, font=LILITA)

def s14(ctx, t, T):
    lab(ctx, t)
    tag(ctx, "2001", 360, 140, t, 0.2, size=36)
    pop_icon(ctx, "microscope", 480, 460, 300, t, 0.3, glow=CYAN)
    TP.chyron(ctx, "PAUL HOLES", "criminalista del condado de Contra Costa", x=150, y=700, t=t, t0=0.8)
    helix(ctx, 1280, 500, 460, t, w=80, n=18, p=ease(prog(t, 0.8, 1.8)), col_a=CYAN)
    helix(ctx, 1620, 500, 460, t, w=80, n=18, p=ease(prog(t, 1.2, 2.2)), col_a=VIOLET, col_b=VIOLET, speed=1.6)

def s15(ctx, t, T):
    lab(ctx, t); cam(ctx, t, T, 1.0, 1.05)
    p = ease(prog(t, 0.3, 1.6))
    helix(ctx, lerp(560, 900, p), 480, 460, t, w=80, n=18, col_a=CYAN)
    helix(ctx, lerp(1380, 1020, p), 480, 460, t, w=80, n=18, col_a=VIOLET, col_b=VIOLET)
    if t > T * 0.45:
        stamp(ctx, "COINCIDEN", 960, 820, t, T * 0.45, size=90, color=GREEN)
        label(ctx, "UN SOLO HOMBRE · 10 AÑOS · 10 CONDADOS", 960, 200, 50, WHITE, font=LILITA)

def s16(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "dna", 520, 460, 320, t, 0.3, glow=CYAN)
    neon_arrow(ctx, 760, 460, 1120, 460, GOLD, lw=8, p=ease(prog(t, 0.9, 1.7)))
    p = pop(t, 1.6)
    ctx.save(); ctx.translate(1420, 460); ctx.scale(p, p)
    card_box(ctx, -340, -200, 680, 400, (0.4, 0.45, 0.6), 0.12)
    db_grid(ctx, -300, -160, 10, 6, 62, t, t0=1.8)
    ctx.restore()
    if t > T * 0.68: stamp(ctx, "SIN COINCIDENCIAS", 1420, 820, t, T * 0.68, size=62)

def s17(ctx, t, T):
    archivo(ctx, t)
    TP.titulo(ctx, "CODIS", 960, 180, 120, CYAN, ow=12)
    TP.rotulo(ctx, "LA BASE DE ADN DEL FBI", 960, 245, 36, (0.85, 0.9, 1.0))
    db_grid(ctx, 300, 300, 14, 7, 72, t, t0=0.4)
    for i, (ic, s) in enumerate((("handcuffs", "DETENIDOS"), ("gavel", "CONDENADOS"))):
        chip(ctx, ic if IC.existe(ic) else "user", s, 1520, 390 + i * 190, t, 1.4 + i * 0.6, w=560)
    if t > T * 0.75: sticker(ctx, "SI NO ESTÁS, NO APARECES", 960, 830, t, T * 0.75, style="orange", size=56)

def s18(ctx, t, T):
    lab(ctx, t)
    helix(ctx, 480, 540, 700, t, w=120, p=1.0)
    for i in range(20):
        p = pop(t, 0.4 + i * 0.05, 0.3)
        if p < 0.03: continue
        x = 1050 + (i % 5) * 180; y = 330 + (i // 5) * 150
        ctx.arc(x, y, 26 * p, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.9); ctx.fill()
    if t > 1.6:
        TP.cifra(ctx, "20 MARCADORES", 1340, 840, 120, GOLD)
        TP.rotulo(ctx, "NO TU GENOMA ENTERO", 1340, 900, 38, (0.9, 0.92, 0.98))

def s19(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "locked", 960, 430, 330, t, 0.3, glow=GOLD)
    for i, (s, col) in enumerate((("O ESTÁ DENTRO", GREEN), ("O NO TIENES NADA", RED))):
        caja(ctx, 500 + i * 920, 760, 700, 120, t, 1.0 + i * 0.6, s, col, 48)
    if t > 1.8:
        TP.cifra(ctx, "17 AÑOS ESPERANDO", 960, 190, 100, GOLD)

def s20(ctx, t, T):
    calido(ctx, t)
    pop_icon(ctx, "writing_hand", 480, 430, 300, t, 0.3, glow=WARM)
    TP.chyron(ctx, "MICHELLE McNAMARA", "escritora · le puso el nombre al caso", x=140, y=680, t=t, t0=0.7)
    if t > T * 0.4:
        p = pop(t, T * 0.4)
        ctx.save(); ctx.translate(1380, 470); ctx.scale(p, p)
        card_box(ctx, -420, -140, 840, 280, GOLD, 0.13)
        label(ctx, "GOLDEN STATE", 0, -20, 76, GOLD, font=LILITA)
        label(ctx, "KILLER", 0, 70, 76, WHITE, font=LILITA); ctx.restore()
    tag(ctx, "HACIA 2011", 400, 140, t, 0.2, size=34)

def s21(ctx, t, T):
    calido(ctx, t)
    for i, (ic, s, y) in enumerate((("world_map", "MAPAS", 330), ("card_file_box", "EXPEDIENTES", 530), ("desktop_computer", "FOROS", 730))):
        p = pop(t, 0.3 + i * 0.5); ctx.save(); ctx.translate(560, y); ctx.scale(p, p)
        card_box(ctx, -330, -75, 660, 150, CYAN, 0.13); icon(ctx, ic, -240, 0, 110)
        label(ctx, s, -150, 20, 46, WHITE, font=LILITA, align="l"); ctx.restore()
    pop_icon(ctx, "books", 1450, 450, 300, t, 1.8, glow=GOLD)
    if t > T * 0.62: label(ctx, "FEBRERO DE 2018", 1450, 700, 46, GOLD, font=LILITA)
    if t > T * 0.75: label(ctx, "ella murió en 2016", 1450, 760, 34, (0.85, 0.85, 0.9))

def s22(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "shield", 540, 450, 300, t, 0.3, glow=CYAN); label(ctx, "FBI", 540, 470, 72, WHITE, font=LILITA)
    if t > 1.0:
        TP.cifra(ctx, "50.000 US$", 1340, 450, 180, GOLD)
        TP.rotulo(ctx, "DE RECOMPENSA · 2016", 1340, 525, 40, (0.9, 0.92, 0.98))
    if t > T * 0.62: stamp(ctx, "NADIE LA COBRÓ", 1340, 760, t, T * 0.62, size=64)

def s23(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    G.draw(ctx, 420, 650, 1.0, t, mood="doubt", arm_r=50 + 20 * math.sin(t * 3))
    helix(ctx, 1000, 470, 380, t, w=70, n=14, p=pop(t, 0.4))
    for i, (s, c) in enumerate((("SÍ", GREEN), ("NO", RED))):
        p = pop(t, 1.0 + i * 0.6); ctx.save(); ctx.translate(1560, 360 + i * 210); ctx.scale(p, p)
        card_box(ctx, -170, -70, 340, 140, c, 0.16); label(ctx, s, 0, 24, 70, c, font=LILITA); ctx.restore()
    sticker(ctx, "¿SUBIRÍAS TU ADN?", 960, 840, t, T * 0.45, style="orange", size=58)

def s24(ctx, t, T):
    calido(ctx, t)
    tag(ctx, "MARZO DE 2017", 400, 140, t, 0.2, size=34)
    pop_icon(ctx, "telephone_receiver", 450, 460, 220, t, 0.3, glow=CYAN)
    neon_arrow(ctx, 630, 460, 1000, 460, GOLD, lw=8, p=ease(prog(t, 0.8, 1.6)))
    pop_icon(ctx, "old_woman", 1280, 400, 300, t, 1.4, glow=GOLD)
    TP.chyron(ctx, "BARBARA RAE-VENTER", "genealogista genética", x=980, y=660, t=t, t0=1.8)

def s25(ctx, t, T):
    archivo(ctx, t)
    p = pop(t, 0.3)
    ctx.save(); ctx.translate(560, 480); ctx.scale(p, p)
    card_box(ctx, -300, -190, 600, 380, RED, 0.12); persona_misterio(ctx, 0, 20, 300, t)
    label(ctx, "NO BUSCAR AL CULPABLE", 0, 230, 36, WHITE, font=LILITA); ctx.restore()
    neon_arrow(ctx, 900, 480, 1200, 480, GOLD, lw=9, p=ease(prog(t, 1.2, 2.0)))
    q = pop(t, 1.9)
    ctx.save(); ctx.translate(1500, 480); ctx.scale(q, q)
    card_box(ctx, -330, -190, 660, 380, GREEN, 0.12)
    for i in range(3):
        icon(ctx, "bust_in_silhouette", -180 + i * 180, 10, 150)
    label(ctx, "BUSCAR A SUS PRIMOS", 0, 230, 36, WHITE, font=LILITA); ctx.restore()

def s26(ctx, t, T):
    lab(ctx, t)
    datos = (("HERMANO", "50 %", 0.5, GREEN), ("PRIMO HERMANO", "12,5 %", 0.125, CYAN), ("PRIMO TERCERO", "< 1 %", 0.01, GOLD))
    for i, (nm, pc, f, col) in enumerate(datos):
        y = 300 + i * 200; p = ease(prog(t, 0.4 + i * 0.8, 1.2 + i * 0.8))
        label(ctx, nm, 420, y + 14, 44, WHITE, font=LILITA, align="r")
        seg_bar(ctx, 480, y - 28, 900, 56, [(0, f)], t, 0.4 + i * 0.8, col=col)
        if p > 0.6: label(ctx, pc, 1460, y + 16, 54, col, font=LILITA, align="l")
    sticker(ctx, "ADN COMPARTIDO", 960, 150, t, 0.3, style="orange", size=58)

def s27(ctx, t, T):
    lab(ctx, t)
    label(ctx, "AL AZAR", 420, 330, 44, (0.85, 0.87, 0.95), font=LILITA)
    seg_bar(ctx, 420, 370, 1100, 60, [(0.05, 0.01), (0.2, 0.012), (0.33, 0.008), (0.5, 0.01), (0.72, 0.012), (0.88, 0.009)], t, 0.3, col=(0.5, 0.55, 0.7))
    label(ctx, "UN ANTEPASADO COMÚN", 420, 610, 44, GOLD, font=LILITA)
    seg_bar(ctx, 420, 650, 1100, 60, [(0.12, 0.22), (0.58, 0.16)], t, 1.4, col=GOLD)
    if t > T * 0.68: sticker(ctx, "TROZOS LARGOS", 1200, 820, t, T * 0.68, style="orange", size=60)

def s28(ctx, t, T):
    archivo(ctx, t)
    p = pop(t, 0.3)
    ctx.save(); ctx.translate(420, 440); ctx.scale(p, p); persona_misterio(ctx, 0, 0, 300, t); ctx.restore()
    label(ctx, "ÉL: EN NINGUNA BASE", 420, 680, 40, RED, font=LILITA)
    for i in range(24):
        q = pop(t, 1.2 + i * 0.055, 0.3)
        if q < 0.03: continue
        x = 1020 + (i % 8) * 120; y = 320 + (i // 8) * 150
        icon(ctx, "bust_in_silhouette", x, y, 100 * min(1.2, q))
    if t > T * 0.72:
        TP.cifra(ctx, "CIENTOS", 1440, 820, 110, GOLD)
        TP.rotulo(ctx, "DE PRIMOS LEJANOS", 1440, 880, 36, (0.9, 0.92, 0.98))

def s29(ctx, t, T):
    calido(ctx, t)
    for i in range(6):
        p = pop(t, 0.3 + i * 0.3); x = 360 + (i % 3) * 400; y = 400 + (i // 3) * 290
        if p < 0.03: continue
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
        icon(ctx, "test_tube", 0, 0, 170); ctx.restore()
    if t > T * 0.5:
        caja(ctx, 1560, 450, 600, 130, t, T * 0.5, "¿DE DÓNDE VENGO?", CYAN, 44)
        caja(ctx, 1560, 640, 600, 130, t, T * 0.62, "MILLONES DE KITS", GOLD, 44)

def s30(ctx, t, T):
    lab(ctx, t)
    title(ctx, "GEDmatch", t, 0.1, y=170, size=92, col=GREEN)
    helix(ctx, 480, 580, 420, t, w=80, n=16, p=pop(t, 0.4))
    neon_arrow(ctx, 680, 580, 1060, 580, GOLD, lw=9, p=ease(prog(t, 1.0, 1.8)))
    p = pop(t, 1.7)
    ctx.save(); ctx.translate(1420, 580); ctx.scale(p, p)
    card_box(ctx, -380, -220, 760, 440, GREEN, 0.10); db_grid(ctx, -340, -180, 11, 6, 64, t, t0=1.9)
    ctx.restore()
    if t > T * 0.78: sticker(ctx, "PÁGINA PÚBLICA", 1420, 850, t, T * 0.78, style="orange", size=56)

def s31(ctx, t, T):
    archivo(ctx, t)
    nodes = []
    for i in range(7):
        a = -2.4 + i * 0.63; r = 420
        nodes.append((960 + r * math.cos(a) * 1.5, 500 + r * math.sin(a) * 0.75))
    for i, (x, y) in enumerate(nodes):
        p = pop(t, 0.4 + i * 0.28)
        if p < 0.03: continue
        neon_line(ctx, [(960, 500), (x, y)], CYAN, lw=3, p=ease(prog(t, 0.4 + i * 0.28, 1.0 + i * 0.28)))
        icon(ctx, "bust_in_silhouette", x, y, 110 * min(1.2, p))
    pop_icon(ctx, "dna", 960, 500, 180, t, 0.2, glow=GOLD)
    if t > T * 0.72: label(ctx, "DESCONOCIDOS QUE NO SABÍAN NADA", 960, 870, 46, WHITE, font=LILITA)

def s32(ctx, t, T):
    archivo(ctx, t); cam(ctx, t, T, 1.06, 1.0)
    tree(ctx, 960, 230, t, levels=4, spread=1400, dy=180, t0=0.3)
    if t > T * 0.6:
        label(ctx, "TATARABUELOS", 960, 170, 46, GOLD, font=LILITA)
        neon_arrow(ctx, 1700, 300, 1700, 760, GOLD, lw=6, p=ease(prog(t, T * 0.6, T * 0.85)))
        label(ctx, "HOY", 1760, 800, 44, WHITE, font=LILITA, align="l")

def s33(ctx, t, T):
    calido(ctx, t)
    for i, (ic, s) in enumerate((("bookmark_tabs", "CENSOS"), ("newspaper", "OBITUARIOS"), ("notebook", "ACTAS"), ("spiral_calendar", "MESES"))):
        p = pop(t, 0.3 + i * 0.5); x = 420 + (i % 2) * 1080; y = 390 + (i // 2) * 290
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
        card_box(ctx, -300, -100, 600, 200, GOLD if i == 3 else CYAN, 0.13)
        icon(ctx, ic, -190, 0, 130); label(ctx, s, -90, 20, 48, WHITE, font=LILITA, align="l"); ctx.restore()
    pop_icon(ctx, "busts_in_silhouette", 960, 520, 240, t, 1.0, glow=GOLD)

def s34(ctx, t, T):
    archivo(ctx, t)
    tree(ctx, 640, 200, t, levels=4, spread=900, dy=160, t0=0.2, hl=(3, 5))
    for i, (ic, s) in enumerate((("man", "¿HOMBRE?"), ("alarm_clock", "¿EDAD EN 1976?"), ("round_pushpin", "¿EN CALIFORNIA?"))):
        p = pop(t, 1.2 + i * 0.6); ctx.save(); ctx.translate(1500, 320 + i * 200); ctx.scale(p, p)
        card_box(ctx, -330, -70, 660, 140, GOLD, 0.14); icon(ctx, ic, -250, 0, 100)
        label(ctx, s, -170, 18, 44, WHITE, font=LILITA, align="l"); ctx.restore()

def s35(ctx, t, T):
    noche(ctx, t, seed=31)
    tag(ctx, "MARZO DE 2017 · OREGÓN", 440, 140, t, 0.2, size=34)
    pop_icon(ctx, "balance_scale", 480, 450, 260, t, 0.3, glow=GOLD)
    neon_arrow(ctx, 680, 460, 1050, 460, RED, lw=8, p=ease(prog(t, 0.9, 1.7)))
    pop_icon(ctx, "old_man", 1330, 440, 300, t, 1.5)
    if t > T * 0.55: label(ctx, "73 AÑOS · UNA RESIDENCIA", 1330, 700, 46, WHITE, font=LILITA)
    if t > T * 0.72: sticker(ctx, "ORDEN JUDICIAL", 480, 720, t, T * 0.72, style="orange", size=58)

def s36(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "old_man", 560, 450, 300, t, 0.3)
    if t > 1.0: stamp(ctx, "NO ERA ÉL", 560, 760, t, 1.0, size=86, color=RED)
    for i, (ic, s) in enumerate((("dna", "UN MARCADOR POCO COMÚN"), ("telephone_receiver", "EL FBI LLAMÓ A LA FAMILIA"))):
        p = pop(t, 1.4 + i * 0.7); ctx.save(); ctx.translate(1420, 400 + i * 210); ctx.scale(p, p)
        card_box(ctx, -380, -75, 760, 150, CYAN, 0.13); icon(ctx, ic, -290, 0, 110)
        label(ctx, s, -205, 16, 36, WHITE, font=LILITA, align="l"); ctx.restore()

def s37(ctx, t, T):
    archivo(ctx, t)
    nodes = tree(ctx, 760, 220, t, levels=4, spread=1000, dy=170, t0=0.1)
    if t > T * 0.45:
        p = ease(prog(t, T * 0.45, T * 0.75))
        for j in (0, 1, 2, 3):
            x, y = nodes[(3, j)]
            ctx.save(); ctx.translate(x, y); ctx.scale(1, 1)
            icon(ctx, "cross_mark", 0, 0, 70 * p); ctx.restore()
    caja(ctx, 1560, 620, 620, 130, t, 1.6, "EQUIVOCARSE = AVANZAR", GREEN, 42)
    sticker(ctx, "SE CAE UNA RAMA", 1560, 820, t, T * 0.6, style="orange", size=54)

def s38(ctx, t, T):
    vgrad(ctx, (0.05, 0.06, 0.10), (0.01, 0.02, 0.04)); cam(ctx, t, T, 1.0, 1.05)
    proj = mapa_ca(ctx, t, 70, 60, 820, 960, zoom=lerp(1.0, 1.12, ease(prog(t, 0.2, 2.4))))
    M.pin(ctx, proj, "Citrus Heights", t, 0.6, label="CITRUS HEIGHTS", dy=-30, size=28, glow_f=glow)
    p = pop(t, 0.9)
    ctx.save(); ctx.translate(1380, 470); ctx.scale(p, p)
    card_box(ctx, -420, -170, 840, 340, GOLD, 0.12)
    label(ctx, "JOSEPH JAMES", 0, -30, 62, WHITE, font=LILITA)
    label(ctx, "DeANGELO", 0, 60, 76, GOLD, font=LILITA); ctx.restore()
    if t > T * 0.7: label(ctx, "72 AÑOS", 1380, 760, 50, WHITE, font=LILITA)

def s39(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "police_officer", 500, 460, 340, t, 0.3, glow=RED)
    for i, (s, y) in enumerate((("EXETER · 1973-1976", 400), ("AUBURN · 1976-1979", 580))):
        caja(ctx, 1380, y, 800, 130, t, 1.0 + i * 0.7, s, CYAN, 46)
    if t > T * 0.72: stamp(ctx, "ERA POLICÍA", 500, 790, t, T * 0.72, size=74, color=RED)

def s40(ctx, t, T):
    noche(ctx, t, seed=14)
    icon(ctx, "police_car", 460, 560, 320, alpha=ease(prog(t, 0.2, 0.9)))
    for i, s in enumerate(("SABE QUÉ DEJA RASTRO", "SABE CÓMO SE PATRULLA", "SABE CUÁNDO PASA LA RONDA")):
        p = pop(t, 0.7 + i * 0.6); ctx.save(); ctx.translate(1290, 320 + i * 190); ctx.scale(p, p)
        card_box(ctx, -440, -62, 880, 124, RED, 0.12)
        label(ctx, s, 0, 14, 38, WHITE, font=LILITA); ctx.restore()

def s41(ctx, t, T):
    calle(ctx, t, (700, 430))
    calendar_card(ctx, 400, 470, t, 0.3, "21", "JULIO", "1979", s=0.8)
    for i, (ic, s) in enumerate((("hammer", "UN MARTILLO"), ("dog_face", "REPELENTE PARA PERROS"))):
        p = pop(t, 1.0 + i * 0.6); ctx.save(); ctx.translate(1230, 390 + i * 200); ctx.scale(p, p)
        card_box(ctx, -400, -75, 800, 150, GOLD, 0.13); icon(ctx, ic, -310, 0, 110)
        label(ctx, s, -225, 16, 40, WHITE, font=LILITA, align="l"); ctx.restore()
    if t > T * 0.72: stamp(ctx, "DESPEDIDO", 1230, 790, t, T * 0.72, size=78, color=RED)

def s42(ctx, t, T):
    archivo(ctx, t)
    tree(ctx, 560, 240, t, levels=3, spread=620, dy=170, t0=0.2)
    if t > 1.4: stamp(ctx, "NO ES PRUEBA", 560, 790, t, 1.4, size=72)
    pop_icon(ctx, "dna", 1420, 420, 300, t, 1.8, glow=CYAN)
    if t > T * 0.68: sticker(ctx, "HACE FALTA SU ADN", 1420, 740, t, T * 0.68, style="orange", size=58)

def s43(ctx, t, T):
    calle(ctx, t, (1150, 430)); cam(ctx, t, T, 1.0, 1.08)
    hx, hy = car(ctx, 1080, 560, 1.0, t)
    icon(ctx, "office_building", 400, 470, 180, alpha=ease(prog(t, 0.2, 0.8)))
    swab(ctx, hx, hy, t, 0.8)
    if t > T * 0.6: sticker(ctx, "CÉLULAS DE PIEL", 620, 760, t, T * 0.6, style="orange", size=58)
    tag(ctx, "18 ABR 2018", 380, 140, t, 0.2, size=34)

def s44(ctx, t, T):
    lab(ctx, t)
    pop_icon(ctx, "microscope", 480, 460, 280, t, 0.3, glow=CYAN)
    helix(ctx, 980, 470, 420, t, w=70, n=16, p=ease(prog(t, 0.8, 1.6)))
    if t > T * 0.42: stamp(ctx, "COINCIDE", 980, 790, t, T * 0.42, size=80, color=GREEN)
    pop_icon(ctx, "wastebasket", 1540, 470, 260, t, T * 0.6)
    if t > T * 0.75: label(ctx, "UN PAÑUELO TIRADO", 1540, 720, 40, WHITE, font=LILITA)

def s45(ctx, t, T):
    noche(ctx, t, seed=3); cam(ctx, t, T, 1.0, 1.05)
    house(ctx, 620, 600, 1.1, t)
    for k in range(3):
        a = (t * 2 + k * 0.7) % 2
        glow(ctx, 1250, 400, 180, (1, 0.25, 0.2) if a < 1 else (0.3, 0.5, 1), 0.25)
    icon(ctx, "police_car_light", 1250, 400, 200)
    calendar_card(ctx, 1600, 560, t, 0.8, "24", "ABRIL", "2018", s=0.78)
    if t > T * 0.62: label(ctx, "SIN RESISTENCIA", 620, 880, 48, WHITE, font=LILITA)

def s46(ctx, t, T):
    calido(ctx, t)
    pop_icon(ctx, "balance_scale", 460, 440, 280, t, 0.3, glow=GOLD)
    TP.chyron(ctx, "ANNE MARIE SCHUBERT", "fiscal del condado de Sacramento", x=130, y=660, t=t, t0=0.9)
    p = pop(t, 1.0)
    ctx.save(); ctx.translate(1320, 470); ctx.scale(p, p)
    card_box(ctx, -500, -190, 1000, 380, GOLD, 0.12)
    label(ctx, "\"UNA AGUJA", 0, -70, 64, WHITE, font=LILITA)
    label(ctx, "EN UN PAJAR\"", 0, 10, 64, WHITE, font=LILITA)
    label(ctx, "pero sabíamos que estaba ahí", 0, 110, 36, GOLD, font=LILITA); ctx.restore()

def s47(ctx, t, T):
    archivo(ctx, t)
    tag(ctx, "JUNIO DE 2020", 420, 140, t, 0.2, size=34)
    if t > 0.4:
        TP.cifra(ctx, "13", 560, 450, 240, RED); TP.rotulo(ctx, "HOMICIDIOS", 560, 540, 42, (0.92, 0.93, 0.98))
    if t > 1.2:
        TP.cifra(ctx, "13", 1360, 450, 240, RED); TP.rotulo(ctx, "CARGOS POR SECUESTRO", 1360, 540, 40, (0.92, 0.93, 0.98))
    if t > T * 0.6: caja(ctx, 960, 800, 1200, 120, t, T * 0.6, "+ DECENAS DE CASOS PRESCRITOS", (0.6, 0.6, 0.7), 44)

def s48(ctx, t, T):
    archivo(ctx, t)
    for i, (ic, s) in enumerate((("balance_scale", "MORATORIA EN CALIFORNIA"), ("warning", "LA PANDEMIA"), ("old_man", "LA EDAD DE TODOS"))):
        p = pop(t, 0.3 + i * 0.55); ctx.save(); ctx.translate(620, 330 + i * 200); ctx.scale(p, p)
        card_box(ctx, -440, -72, 880, 144, CYAN, 0.12); icon(ctx, ic, -350, 0, 105)
        label(ctx, s, -265, 16, 40, WHITE, font=LILITA, align="l"); ctx.restore()
    if t > T * 0.58:
        caja(ctx, 1540, 420, 600, 130, t, T * 0.58, "SIN PENA DE MUERTE", (0.6, 0.6, 0.7), 44)
        caja(ctx, 1540, 620, 600, 130, t, T * 0.72, "ADMITIÓ LOS HECHOS", GREEN, 44)

def s49(ctx, t, T):
    calido(ctx, t)
    calendar_card(ctx, 430, 470, t, 0.3, "21", "AGOSTO", "2020", s=0.82)
    pop_icon(ctx, "judge", 1150, 440, 300, t, 1.0, glow=GOLD)
    if t > T * 0.45: caja(ctx, 1450, 760, 820, 130, t, T * 0.45, "PERPETUA SIN LIBERTAD", RED, 46)
    for i in range(5):
        a = ease(prog(t, T * 0.6 + i * 0.12, T * 0.75 + i * 0.12))
        icon(ctx, "bust_in_silhouette", 1480 + (i - 2) * 120, 400, 110, alpha=a)
    if t > T * 0.8: label(ctx, "DECENAS DE SOBREVIVIENTES HABLARON", 1450, 290, 40, WHITE, font=LILITA)

def s50(ctx, t, T):
    lab(ctx, t)
    for i in range(18):
        p = pop(t, 0.3 + i * 0.09, 0.35)
        if p < 0.03: continue
        x = 380 + (i % 6) * 230; y = 350 + (i // 6) * 210
        ctx.save(); ctx.translate(x, y); ctx.scale(min(1.2, p), min(1.2, p))
        icon(ctx, "card_file_box", 0, 0, 130)
        if i < 12: icon(ctx, "check_mark_button", 48, 42, 70)
        ctx.restore()
    if t > T * 0.68: sticker(ctx, "CIENTOS DE CASOS FRÍOS", 960, 840, t, T * 0.68, style="orange", size=60)

def s51(ctx, t, T):
    archivo(ctx, t)
    pop_icon(ctx, "test_tube", 480, 420, 230, t, 0.3, glow=CYAN)
    label(ctx, "TU PRUEBA", 480, 620, 44, WHITE, font=LILITA)
    neon_arrow(ctx, 650, 430, 1000, 430, GOLD, lw=8, p=ease(prog(t, 0.9, 1.7)))
    for i in range(8):
        q = pop(t, 1.6 + i * 0.16)
        if q < 0.03: continue
        x = 1150 + (i % 4) * 190; y = 330 + (i // 4) * 200
        icon(ctx, "bust_in_silhouette", x, y, 120 * min(1.2, q))
    if t > T * 0.78: label(ctx, "TAMBIÉN ES LA DE TU FAMILIA", 1440, 780, 46, GOLD, font=LILITA)

def s52(ctx, t, T):
    archivo(ctx, t)
    for i, (ic, s, col) in enumerate((("locked", "PERMISO EXPLÍCITO", GREEN), ("balance_scale", "SOLO DELITOS GRAVES", CYAN))):
        p = pop(t, 0.3 + i * 0.6); ctx.save(); ctx.translate(620, 400 + i * 220); ctx.scale(p, p)
        card_box(ctx, -420, -80, 840, 160, col, 0.13); icon(ctx, ic, -330, 0, 115)
        label(ctx, s, -240, 18, 44, WHITE, font=LILITA, align="l"); ctx.restore()
    G.draw(ctx, 1520, 660, 1.0, t, mood="think", arm_r=50 + 18 * math.sin(t * 3))
    sticker(ctx, "PRIVACIDAD vs CASOS", 960, 180, t, 0.3, style="orange", size=56)

def s53(ctx, t, T):
    calle(ctx, t, (1150, 420)); cam(ctx, t, T, 1.08, 1.0)
    hx, hy = car(ctx, 1080, 560, 1.0, t)
    swab(ctx, hx, hy, t, 0.3)
    if t > T * 0.45: label(ctx, "42 AÑOS: SOLO SU ADN", 620, 300, 50, WHITE, font=LILITA)
    if t > T * 0.68: label(ctx, "HABLÓ EN BOCA DE SUS PRIMOS", 620, 370, 46, GOLD, font=LILITA)
    letterbox(ctx, 60)

def s54(ctx, t, T):
    vgrad(ctx, (0.10, 0.14, 0.24), (0.03, 0.04, 0.08))
    G.draw(ctx, 420, 660, 1.0, t, mood="think", arm_r=55 + 20 * math.sin(t * 3))
    helix(ctx, 980, 450, 340, t, w=66, n=13, p=pop(t, 0.3))
    for i, (s, c) in enumerate((("SÍ", GREEN), ("NO", RED))):
        p = pop(t, 1.2 + i * 0.7); ctx.save(); ctx.translate(1570, 350 + i * 210); ctx.scale(p, p)
        card_box(ctx, -170, -70, 340, 140, c, 0.16); label(ctx, s, 0, 24, 70, c, font=LILITA); ctx.restore()
    sticker(ctx, "¿TÚ QUÉ OPINAS?", 960, 840, t, T * 0.45, style="orange", size=58)

def s55(ctx, t, T):
    pantalla_final(ctx, t, T, titulo="SIGUIENTE CASO", izq="Cómo atraparon a BTK", der="elegido para ti")


SCENES = {k: v for k, v in globals().items() if k.startswith("s") and len(k) == 3 and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER, look="cine2")
