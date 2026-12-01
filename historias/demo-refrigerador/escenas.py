# Demo: ¿Cómo funciona un refrigerador? (nuevos graficos explicativos)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *

YEL = (0.99, 0.83, 0.42); TEALBG = (0.55, 0.82, 0.84); PEACH = (0.98, 0.72, 0.58)
GUIA = Explicador(acc=ORANGE)
FX, FY, FWW, FHH = 1060, 520, 420, 760     # refrigerador (centro, ancho, alto)

def fridge(ctx, x=FX, y=FY, w=FWW, h=FHH, door=0.0, inside=False, t=0.0, back_hot=0.0):
    """refrigerador de frente; door 0..1 abre la puerta superior"""
    outline_box(ctx, x - w / 2, y - h / 2, w, h, (0.93, 0.95, 0.97), r=30)
    ctx.move_to(x - w / 2, y - h / 2 + h * 0.62); ctx.line_to(x + w / 2, y - h / 2 + h * 0.62); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for yy in (y - h / 2 + 120, y - h / 2 + h * 0.62 + 70):
        rrect(ctx, x + w / 2 - 50, yy, 18, 110, 9); rgb(ctx, GRAY); ctx.fill()
    if inside or door > 0:
        ix, iy, iw, ih = x - w / 2 + 22, y - h / 2 + 22, w - 44, h * 0.62 - 44
        rrect(ctx, ix, iy, iw, ih, 18); rgb(ctx, (0.80, 0.92, 0.98)); ctx.fill()
        for k in range(2):
            ctx.move_to(ix, iy + ih * (k + 1) / 3); ctx.line_to(ix + iw, iy + ih * (k + 1) / 3); ctx.set_line_width(5); rgb(ctx, (0.6, 0.75, 0.85)); ctx.stroke()
        ctx.arc(ix + 90, iy + ih / 3 - 40, 36, 0, 6.283); rgb(ctx, RED); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        outline_box(ctx, ix + iw - 140, iy + ih * 2 / 3 - 130, 70, 120, WHITE, r=8, lw=5)
        outline_box(ctx, ix + 60, iy + ih - 80, 140, 70, (0.95, 0.75, 0.35), r=10, lw=5)
    if door > 0:
        dw = (w) * (1 - door * 0.85)
        outline_box(ctx, x - w / 2 - (w - dw) * 0.0, y - h / 2, dw * 0.25 + 10, h * 0.62, (0.88, 0.90, 0.93), r=12)

def tubes_pts(x=FX, y=FY, w=FWW, h=FHH):
    L, R, T, B = x - w / 2 - 70, x + w / 2 + 70, y - h / 2 + 60, y + h / 2 - 70
    return [(x - 120, T + 80), (x + 120, T + 80), (x + 120, T + 150), (x - 120, T + 150), (x - 120, T + 220), (x + 140, T + 220),
            (R, T + 220), (R, B - 40), (x + 80, B - 40), (L, B - 40), (L, T + 80)]

def phase_color(u):
    # recorrido: evaporador (frio) -> compresor -> condensador (caliente) -> valvula
    if u < 0.30: return COLD
    if u < 0.55: return lerp_c(COLD, HEAT, (u - 0.30) / 0.25)
    if u < 0.80: return HEAT
    return lerp_c(HEAT, COLD, (u - 0.80) / 0.20)

def compressor(ctx, x, y, t, buzz=0.0):
    sh = math.sin(t * 60) * 4 * buzz
    outline_box(ctx, x - 90 + sh, y - 70, 180, 140, (0.45, 0.48, 0.55), r=40)
    for k in range(3):
        ctx.move_to(x - 50 + sh, y - 30 + k * 30); ctx.line_to(x + 50 + sh, y - 30 + k * 30)
    ctx.set_line_width(5); rgb(ctx, (0.3, 0.32, 0.38)); ctx.stroke()

def coils(ctx, x, y, w, h, hot, t):
    col = lerp_c((0.55, 0.58, 0.65), HEAT, hot)
    for k in range(9):
        yy = y - h / 2 + k * h / 8
        ctx.move_to(x - w / 2, yy); ctx.line_to(x + w / 2, yy)
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()
    ctx.move_to(x - w / 2, y - h / 2); ctx.line_to(x - w / 2, y + h / 2); ctx.move_to(x + w / 2, y - h / 2); ctx.line_to(x + w / 2, y + h / 2)
    ctx.set_line_width(9); ctx.stroke()

# ------------------------------------------------------------ escenas
def e1(ctx, t, T):
    bg_warm(ctx, YEL, floor=930)
    fridge(ctx, door=ease(prog(t, 0.4, 1.2)), inside=True, t=t)
    cold_flakes(ctx, FX - 60, FY - 250, t, n=8, spread=140, alpha=1 - prog(t, T * 0.4, T * 0.55))
    open_ = t > 0.6
    GUIA.draw(ctx, 470, 700, 1.15, t, mood="surprised" if t > T * 0.35 else "happy", look=(1, -0.3), arm_r=-110 if open_ else 20, arm_l=25)
    sticker(ctx, "NO produce frío", 470, 300, t, T * 0.12, style="orange", size=84, rot=-0.04)
    if t > T * 0.5:
        heat_waves(ctx, FX + FWW / 2 + 120, FY - 60, t, n=3, h=200)
        p = prog(t, T * 0.55, T * 0.8)
        flow(ctx, [(FX - 60, FY - 200), (FX + FWW / 2 + 40, FY - 200), (FX + FWW / 2 + 240, FY - 320)], t, HEAT, n=6, speed=0.5, r=12, width=0, tube=False, alpha=p)
        sticker(ctx, "saca el calor", 1600, 230, t, T * 0.62, size=72, rot=0.04)

def e2(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=960)
    p = prog(t, 0.2, 1.0)
    def inner(c):
        rgb(c, (0.93, 0.95, 0.97)); c.paint()
        flow(c, tubes_pts(), t, phase_color, n=26, speed=0.12, r=10, width=12, closed=True)
    fridge(ctx, t=t)
    reveal(ctx, FX, FY, FWW + 260, FHH + 60, p, inner)
    callout(ctx, FX + FWW / 2 + 70, FY + 80, 1650, 330, "refrigerante", t, T * 0.45, size=40)
    GUIA.draw(ctx, 380, 720, 1.0, t, mood="neutral", look=(1, 0), arm_r=-80)
    sticker(ctx, "circuito cerrado", 400, 240, t, T * 0.65, style="orange", size=72)

def e3(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=960)
    def inner(c):
        rgb(c, (0.85, 0.94, 0.99)); c.paint()
        coils(c, FX, FY - 230, 300, 150, 0.0, t)
        flow(c, tubes_pts(), t, phase_color, n=26, speed=0.12, r=10, width=12, closed=True, alpha=0.5)
        c.arc(FX - 80, FY + 80, 50, 0, 6.283); rgb(c, RED); c.fill_preserve(); c.set_line_width(6); rgb(c, OUT); c.stroke()
        for k in range(5):
            ph = (t * 0.6 + k / 5) % 1
            xx, yy = lerp(FX - 80, FX, ph), lerp(FY + 30, FY - 200, ph)
            c.arc(xx + 30 * math.sin(k + t * 3), yy, 11, 0, 6.283); rgb(c, HEAT, 1 - ph * 0.3); c.fill()
    fridge(ctx, t=t)
    reveal(ctx, FX, FY, FWW + 260, FHH + 60, 1.0, inner)
    callout(ctx, FX + 150, FY - 230, 1700, 220, "evaporador", t, T * 0.15, size=42, color=(0.25, 0.62, 0.95))
    thermometer(ctx, 360, 520, lerp(22, 4, ease(prog(t, T * 0.4, T))), vmin=-10, vmax=30, h=420)
    sticker(ctx, "se vuelve gas", 1600, 880, t, T * 0.35, size=64, rot=-0.03)
    sticker(ctx, "absorbe el calor", 1600, 1000, t, T * 0.6, style="orange", size=64, rot=0.03)

def e4(ctx, t, T):
    bg_warm(ctx, PEACH, floor=950)
    cx, cy = 900, 650
    compressor(ctx, cx, cy, t, buzz=1.0)
    flow(ctx, [(300, cy), (cx - 90, cy)], t, COLD, n=6, speed=0.35, r=12, width=14)
    flow(ctx, [(cx + 90, cy), (1550, cy), (1550, 300)], t, HEAT, n=8, speed=0.55, r=12, width=14)
    callout(ctx, cx, cy - 70, cx, 300, "compresor", t, 0.3, size=44)
    for k in range(3):
        a = (t * 1.5 + k / 3) % 1
        ctx.arc(cx, cy, 110 + a * 120, -0.7, 0.7); ctx.set_line_width(5); rgb(ctx, OUT, 0.6 * (1 - a)); ctx.stroke()
        ctx.arc(cx, cy, 110 + a * 120, math.pi - 0.7, math.pi + 0.7); ctx.stroke()
    gauge(ctx, 1500, 860, 120, ease(prog(t, T * 0.35, T * 0.8)), "presión", color=HEAT)
    tag(ctx, "gas frío", 420, cy - 70, t, T * 0.2, size=36)
    tag(ctx, "gas caliente", 1350, cy - 70, t, T * 0.55, size=36)
    sticker(ctx, "¡bzzz!", 620, 400, t, T * 0.15, size=60, rot=-0.08)

def e5(ctx, t, T):
    bg_warm(ctx, PEACH, floor=950)
    bx, by = 900, 520
    outline_box(ctx, bx - 260, by - 380, 520, 760, (0.86, 0.88, 0.92), r=30)
    hot = ease(prog(t, 0.2, 1.4))
    coils(ctx, bx, by - 30, 380, 520, hot, t)
    compressor(ctx, bx, by + 300, t, buzz=0.4)
    for k in range(3): heat_waves(ctx, bx - 120 + k * 120, by - 340, t + k * 0.3, n=2, h=160, alpha=hot)
    callout(ctx, bx + 190, by - 120, 1550, 260, "condensador", t, T * 0.15, size=42, color=HEAT)
    GUIA.draw(ctx, 1450, 720, 1.0, t, mood="surprised" if t > T * 0.35 else "neutral", look=(-1, -0.2), arm_l=-75 if t > T * 0.25 else 20, sweat=t > T * 0.35, flip=True)
    sticker(ctx, "¡atrás está caliente!", 1480, 470, t, T * 0.38, style="orange", size=60, rot=0.04)
    sticker(ctx, "vuelve a ser líquido", 520, 960, t, T * 0.7, size=60, rot=-0.03)

def e6(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    pts = [(560, 280), (1360, 280), (1360, 760), (560, 760)]
    flow(ctx, pts, t, phase_color, n=30, speed=0.18, r=12, width=16, closed=True)
    labels = [("evaporador", 560, 280), ("compresor", 1360, 280), ("condensador", 1360, 760), ("válvula", 560, 760)]
    for i, (lab, x, y) in enumerate(labels):
        s = back(prog(t, 0.2 + i * 0.35, 0.6 + i * 0.35))
        if s <= 0: continue
        ctx.new_path(); ctx.arc(x, y, 46 * s, 0, 6.283); rgb(ctx, ORANGE if i in (1, 2) else COLD); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, str(i + 1), x, y + 2, 44 * s, WHITE, ARCHIVO)
        tag(ctx, lab, x + (-170 if x < 960 else 170), y + (-80 if y < 500 else 80), t, 0.4 + i * 0.35, size=38)
    a = (t * 1.2) % (2 * math.pi)
    sticker(ctx, "una y otra vez", 960, 520, t, T * 0.55, style="orange", size=84, rot=0.03 * math.sin(t * 2))
    GUIA.draw(ctx, 960, 870, 0.55, t, mood="happy", arm_l=150, arm_r=150)

SCENES = {k: globals()[k] for k in ["e1", "e2", "e3", "e4", "e5", "e6"]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
