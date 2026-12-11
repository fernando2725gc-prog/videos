# Cómo funciona Internet bajo el mar (formato explicativo, kit/explicar.py)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char

YEL = (0.99, 0.83, 0.42); PEACH = (0.98, 0.72, 0.58); MINT = (0.70, 0.88, 0.74)
LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96); SAND = (0.93, 0.86, 0.74)
SEA1 = (0.20, 0.55, 0.78); SEA2 = (0.06, 0.18, 0.36); SEA3 = (0.02, 0.06, 0.14)
LAND = (0.86, 0.80, 0.62); LAND_D = (0.70, 0.62, 0.44); MAPSEA = (0.55, 0.78, 0.92)
LIGHT = (0.55, 0.98, 1.0); COPPER = (0.85, 0.50, 0.25); STEEL = (0.72, 0.74, 0.78)
POLY = (0.15, 0.16, 0.20); ALERT = (0.92, 0.22, 0.18); MUD = (0.55, 0.42, 0.28)
GUIA = Explicador(acc=TEAL)
HEEZEN = Char("heezen", outfit=(0.35, 0.42, 0.55), hair=(0.25, 0.18, 0.12), style="short", skirt=False)
EWING = Char("ewing", outfit=(0.45, 0.38, 0.30), hair=(0.55, 0.52, 0.50), style="short", skirt=False, glasses=True)

# ------------------------------------------------------------ utilidades
def card_box(ctx, x, y, w, h, title, col, t, t0, size=48):
    s = back(prog(t, t0, t0 + 0.45))
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 22); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -w / 2, -h / 2, w, h, col, r=22)
    lines = title.split("\n")
    for i, ln in enumerate(lines):
        draw_text(ctx, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.1 + 4, size, OUT, LILITA)
    ctx.restore()

def counter(ctx, x, y, value, label, size=150, color=OUT):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    if label: draw_text(ctx, label, x, y + size * 0.72, size * 0.3, color, RUBIK)

def pop(t, t0, d=0.45): return max(0.001, back(prog(t, t0, t0 + d)))

def polyline_at(pts, f):
    segs = list(zip(pts, pts[1:])); lens = [math.dist(a, b) for a, b in segs]; L = sum(lens) or 1
    d = clamp(f) * L
    for (a, b), l in zip(segs, lens):
        if d <= l:
            k = d / l if l else 0; return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        d -= l
    return pts[-1]

def draw_poly(ctx, pts, p=1.0, col=ALERT, lw=7, dash=None):
    if p <= 0.001 or len(pts) < 2: return
    n = max(2, int(len(pts) * 0 + 60))
    ctx.new_path()
    for i in range(n + 1):
        x, y = polyline_at(pts, p * i / n)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash: ctx.set_dash(dash)
    rgb(ctx, col); ctx.stroke(); ctx.set_dash([])

def pulses(ctx, pts, t, n=6, speed=0.35, r=9, col=LIGHT, a=1.0):
    for k in range(n):
        x, y = polyline_at(pts, (k / n + t * speed) % 1)
        ctx.new_path(); ctx.arc(x, y, r * 2.2, 0, 6.283); rgb(ctx, col, 0.25 * a); ctx.fill()
        ctx.arc(x, y, r, 0, 6.283); rgb(ctx, col, a); ctx.fill()

def smooth_path(ctx, pts):
    """curva cerrada suave (Catmull-Rom) por los puntos"""
    n = len(pts); ctx.new_path(); ctx.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)
    ctx.close_path()

# ------------------------------------------------------------ mapa del mundo (lon, lat aproximados)
CONT = {
 "na": [(-165, 65), (-150, 71), (-120, 72), (-90, 70), (-78, 62), (-62, 58), (-55, 50), (-66, 45), (-76, 38), (-80, 31), (-81, 25), (-90, 29),
        (-97, 26), (-97, 20), (-90, 16), (-84, 10), (-79, 8), (-86, 13), (-95, 16), (-105, 20), (-112, 30), (-117, 33), (-124, 40), (-125, 49), (-135, 58), (-152, 58), (-165, 60)],
 "gr": [(-55, 60), (-43, 60), (-22, 70), (-20, 80), (-60, 82), (-72, 78), (-58, 68)],
 "sa": [(-80, 8), (-72, 12), (-60, 10), (-50, 0), (-35, -6), (-38, -15), (-41, -22), (-48, -27), (-53, -34), (-58, -38), (-65, -41), (-66, -48), (-69, -52),
        (-74, -52), (-73, -40), (-71, -30), (-70, -18), (-76, -14), (-81, -5), (-79, 2)],
 "eu": [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (2, 51), (8, 54), (10, 58), (5, 60), (10, 63), (20, 70), (30, 71), (40, 67), (55, 68), (60, 55), (50, 46),
        (40, 42), (28, 41), (24, 38), (20, 40), (15, 38), (12, 44), (8, 44), (3, 43), (-2, 37)],
 "uk": [(-5, 50), (1, 51), (0, 54), (-3, 58), (-6, 57), (-5, 54)],
 "af": [(-17, 21), (-16, 12), (-8, 5), (5, 5), (9, 4), (9, -1), (13, -10), (12, -17), (15, -27), (18, -34), (25, -34), (32, -28), (35, -20), (40, -15),
        (40, -5), (43, 0), (51, 11), (43, 12), (35, 27), (32, 31), (20, 32), (10, 37), (0, 36), (-6, 35), (-10, 30)],
 "as": [(40, 42), (50, 46), (60, 55), (55, 68), (70, 73), (100, 77), (140, 72), (170, 68), (178, 65), (160, 60), (155, 52), (140, 50), (135, 43), (128, 35),
        (122, 30), (120, 22), (108, 20), (105, 10), (100, 13), (98, 8), (100, 3), (95, 15), (90, 22), (80, 15), (77, 8), (72, 20), (66, 25), (57, 25),
        (50, 30), (55, 17), (43, 12), (35, 30), (36, 36)],
 "jp": [(130, 31), (136, 34), (141, 38), (142, 44), (140, 42), (135, 36)],
 "au": [(114, -22), (122, -18), (131, -12), (137, -12), (142, -11), (146, -19), (153, -26), (151, -34), (146, -39), (138, -35), (131, -31), (116, -35), (114, -28)],
}
CABLES = [
 [(-74, 40), (-50, 45), (-20, 50), (-6, 51)], [(-76, 37), (-40, 42), (-3, 43.3)], [(-70, 42), (-35, 48), (-9, 53)],
 [(-80, 26), (-60, 15), (-30, 5), (-17, 15)], [(-35, -6), (-15, 0), (-8, 4)], [(-9, 38), (-12, 20), (-16, 12)],
 [(-122, 37), (-150, 30), (-178, 25)], [(178, 30), (160, 33), (140, 35)], [(-118, 34), (-100, 10), (-85, -15), (-71.6, -33)],
 [(-79, 33.7), (-60, 10), (-35, -10), (-45, -30), (-56.7, -36.5)], [(-80, 26), (-70, 18), (-61, 12)], [(5, 43), (20, 34), (32, 31)],
 [(43, 12), (60, 15), (72, 19)], [(80, 7), (95, 5), (104, 1.3)], [(104, 1.3), (110, 10), (121, 22), (140, 35)], [(104, 1.3), (112, -15), (115, -32)],
 [(151, -34), (165, -20), (178, -15)], [(32, -29), (45, -20), (55, -5), (51, 11)], [(-157, 21), (-140, 30), (-122, 37)],
]

class MapProj:
    def __init__(self, cx=960, cy=560, s=5.0, lon0=0.0, lat0=0.0):
        self.cx, self.cy, self.s, self.lon0, self.lat0 = cx, cy, s, lon0, lat0
    def __call__(self, lon, lat): return self.cx + (lon - self.lon0) * self.s, self.cy - (lat - self.lat0) * self.s
    def pts(self, L): return [self(*p) for p in L]

def world_map(ctx, t, proj=None, sea=MAPSEA):
    proj = proj or MapProj()
    rgb(ctx, sea); ctx.paint()
    for k in range(8):
        y = (k * 150 + t * 8) % H
        ctx.new_path(); ctx.move_to(0, y)
        for i in range(1, 20): ctx.line_to(i * 110, y + 6 * math.sin(i + t))
        ctx.set_line_width(3); rgb(ctx, WHITE, 0.15); ctx.stroke()
    for key, L in CONT.items():
        P = proj.pts(L)
        ctx.save(); ctx.translate(8, 10); smooth_path(ctx, P); rgb(ctx, (0, 0, 0), 0.18); ctx.fill(); ctx.restore()
        smooth_path(ctx, P); rgb(ctx, LAND); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    return proj

def map_cable(ctx, proj, L, t, p=1.0, col=ALERT, lw=7, glow=True, n=4):
    P = proj.pts(L)
    draw_poly(ctx, P, p, col=(0, 0, 0), lw=lw + 5)
    draw_poly(ctx, P, p, col=col, lw=lw)
    if glow and p >= 1: pulses(ctx, P, t, n=n, r=6, speed=0.25)

def pinpoint(ctx, x, y, label, t, t0, dy=-60, size=36, col=ALERT):
    s = pop(t, t0)
    if prog(t, t0, t0 + 0.01) <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 14, 0, 6.283); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()
    tag(ctx, label, x, y + dy, t, t0 + 0.15, size=size)

# ------------------------------------------------------------ océano en corte
def ocean_section(ctx, t, surf=230, shelf_l=True, shelf_r=False, depth_dark=1.0, camx=0.0):
    g = cairo.LinearGradient(0, 0, 0, surf); g.add_color_stop_rgb(0, 0.62, 0.82, 0.96); g.add_color_stop_rgb(1, 0.88, 0.94, 0.98); ctx.set_source(g)
    ctx.rectangle(0, 0, W, surf); ctx.fill()
    g = cairo.LinearGradient(0, surf, 0, H); g.add_color_stop_rgb(0, *SEA1); g.add_color_stop_rgb(0.5, *SEA2); g.add_color_stop_rgb(1, *lerp_c(SEA2, SEA3, depth_dark))
    ctx.set_source(g); ctx.rectangle(0, surf, W, H - surf); ctx.fill()
    ctx.new_path(); ctx.move_to(0, surf)
    for i in range(0, 41): ctx.line_to(i * 48, surf + 7 * math.sin(i * 0.8 + t * 2.4 + camx * 0.01))
    ctx.line_to(W, surf - 20); ctx.line_to(0, surf - 20); ctx.close_path(); rgb(ctx, WHITE, 0.35); ctx.fill()
    # partículas
    rnd = random.Random(5)
    for k in range(40):
        x = (rnd.uniform(0, W) - camx * 0.3 + t * 6) % W; y = rnd.uniform(surf + 40, H - 120) + 8 * math.sin(t + k)
        ctx.arc(x, y, rnd.uniform(1.5, 3.5), 0, 6.283); rgb(ctx, WHITE, 0.25); ctx.fill()
    return seabed(ctx, shelf_l, shelf_r)

def seabed(ctx, shelf_l=True, shelf_r=False):
    pts = []
    for i in range(0, 41):
        x = i * 48
        y = 960
        if shelf_l: y = min(y, lerp(330, 960, clamp((x - 160) / 520)) if x > 160 else 330)
        if shelf_r: y = min(y, lerp(960, 330, clamp((x - 1240) / 520)) if x < 1760 else 330)
        y += 10 * math.sin(i * 1.3)
        pts.append((x, y))
    ctx.new_path(); ctx.move_to(0, H)
    for p in pts: ctx.line_to(*p)
    ctx.line_to(W, H); ctx.close_path(); rgb(ctx, (0.42, 0.36, 0.30)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    return [(x, y - 8) for x, y in pts]

def beach(ctx, x0=0, w=260, surf=230):
    ctx.new_path(); ctx.move_to(0, surf - 30); ctx.line_to(x0 + w, surf - 10); ctx.line_to(x0 + w + 120, surf + 40); ctx.line_to(0, surf + 120); ctx.close_path()
    rgb(ctx, SAND); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()

def sea_cable(ctx, bed, t, a=1.0, glow=True, col=POLY, x0=0, x1=W):
    pts = [p for p in bed if x0 <= p[0] <= x1]
    if len(pts) < 2: return pts
    draw_poly(ctx, pts, 1, col=OUT, lw=16); draw_poly(ctx, pts, 1, col=col, lw=10)
    if glow: pulses(ctx, pts, t, n=7, r=7, speed=0.18, a=a)
    return pts

# ------------------------------------------------------------ objetos
def satellite(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx in (-1, 1):
        outline_box(ctx, sx * 70 - 55, -30, 110, 60, (0.30, 0.45, 0.80), r=4, lw=5)
        for k in range(1, 4):
            ctx.move_to(sx * 70 - 55 + k * 27, -30); ctx.line_to(sx * 70 - 55 + k * 27, 30)
        ctx.set_line_width(2); rgb(ctx, WHITE, 0.6); ctx.stroke()
    outline_box(ctx, -28, -38, 56, 76, (0.85, 0.75, 0.35), r=8, lw=5)
    ctx.arc(0, -52, 16, math.pi, 2 * math.pi); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.restore()

def phone_draw(ctx, x, y, s, t, play=True, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90 + 10, -170 + 12, 180, 340, 26); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    outline_box(ctx, -90, -170, 180, 340, (0.15, 0.16, 0.20), r=26)
    rrect(ctx, -75, -145, 150, 280, 12); rgb(ctx, lerp_c((0.30, 0.55, 0.85), LIGHT, glow)); ctx.fill()
    if play:
        ctx.move_to(-22, -40); ctx.line_to(30, -5); ctx.line_to(-22, 30); ctx.close_path(); rgb(ctx, WHITE); ctx.fill()
        rrect(ctx, -60, 80, 120, 10, 5); rgb(ctx, WHITE, 0.4); ctx.fill()
        rrect(ctx, -60, 80, 120 * ((t * 0.08) % 1), 10, 5); rgb(ctx, ALERT); ctx.fill()
    ctx.restore()

def ship(ctx, x, y, s, t, col=(0.92, 0.92, 0.90), hull=ALERT, label=None, drum=True):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.6)); ctx.rotate(0.02 * math.sin(t * 1.3)); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-260, -40); ctx.line_to(260, -40); ctx.line_to(220, 40); ctx.line_to(-230, 40); ctx.close_path()
    rgb(ctx, hull); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, 60, -150, 150, 110, col, r=8, lw=6)
    for k in range(3): outline_box(ctx, 78 + k * 42, -128, 28, 26, SKYB, r=4, lw=3)
    outline_box(ctx, 130, -200, 40, 50, (0.30, 0.30, 0.34), r=4, lw=5)
    if drum:
        ctx.arc(-120, -80, 52, 0, 6.283); rgb(ctx, POLY); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        for r in (38, 24): ctx.new_path(); ctx.arc(-120, -80, r, t * 2, t * 2 + 5); ctx.set_line_width(4); rgb(ctx, GRAY); ctx.stroke()
    # popa con roldana
    ctx.new_path(); ctx.arc(-262, -46, 18, 0, 6.283); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    if label: draw_text(ctx, label, -20, 4, 34, WHITE, LILITA)
    ctx.restore()

def old_ship(ctx, x, y, s, t, funnels=5, masts=6, label=None):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.4)); ctx.scale(s, s)
    for k in range(masts):
        mx = -380 + k * 150
        ctx.move_to(mx, -40); ctx.line_to(mx, -300); ctx.set_line_width(6); rgb(ctx, WOOD_D); ctx.stroke()
        ctx.move_to(mx - 50, -230); ctx.line_to(mx + 50, -230); ctx.set_line_width(4); ctx.stroke()
    for k in range(funnels):
        fx = -260 + k * 130
        outline_box(ctx, fx - 22, -190, 44, 150, (0.20, 0.20, 0.22), r=4, lw=5)
        puff_s(ctx, fx + 40 + 30 * ((t * 0.5 + k * 0.2) % 1), -230 - 60 * ((t * 0.5 + k * 0.2) % 1), 30, 0.5 * (1 - (t * 0.5 + k * 0.2) % 1))
    ctx.new_path(); ctx.move_to(-460, -40); ctx.line_to(470, -40); ctx.line_to(420, 50); ctx.line_to(-430, 50); ctx.close_path()
    rgb(ctx, (0.12, 0.12, 0.14)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(-440, -40, 900, 14); rgb(ctx, (0.85, 0.20, 0.18)); ctx.fill()
    if label: draw_text(ctx, label, 0, 16, 38, WHITE, LILITA)
    ctx.restore()

def puff_s(ctx, x, y, r, a):
    if a <= 0: return
    for dx, dy, k in ((0, 0, 1.0), (-0.7, 0.25, 0.75), (0.7, 0.2, 0.8)):
        ctx.new_sub_path(); ctx.arc(x + dx * r, y + dy * r, r * k, 0, 6.283)
    rgb(ctx, (0.85, 0.85, 0.88), a); ctx.fill()

def repeater(ctx, x, y, s, ang=0.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if glow > 0: ctx.arc(0, 0, 70, 0, 6.283); rgb(ctx, LIGHT, 0.35 * glow); ctx.fill()
    rrect(ctx, -60, -26, 120, 52, 26); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for sx in (-1, 1):
        ctx.move_to(sx * 36, -26); ctx.line_to(sx * 36, 26); ctx.set_line_width(3); rgb(ctx, OUT, 0.5); ctx.stroke()
    ctx.restore()

def anchor(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(0, -90, 18, 0, 6.283); ctx.set_line_width(10); rgb(ctx, OUT); ctx.stroke()
    ctx.move_to(0, -72); ctx.line_to(0, 70); ctx.move_to(-40, -40); ctx.line_to(40, -40); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 20, 60, 0.15, math.pi - 0.15); ctx.set_line_width(14); ctx.stroke()
    for sx in (-1, 1):
        ctx.move_to(sx * 60, 30); ctx.line_to(sx * 76, 4); ctx.line_to(sx * 48, 14); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    ctx.restore()

def trawl_net(ctx, x, y, w, h, t):
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.move_to(-w / 2, -h / 2); ctx.curve_to(0, -h / 2 - 20, w * 0.3, -h / 2, w / 2, 0); ctx.curve_to(w * 0.3, h / 2, 0, h / 2 + 20, -w / 2, h / 2); ctx.close_path()
    rgb(ctx, (0.85, 0.70, 0.30), 0.35); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); smooth_path(ctx, [(-w / 2, -h / 2), (w / 2, 0), (-w / 2, h / 2)]); ctx.clip()
    for k in range(-10, 11):
        ctx.move_to(-w / 2 + k * 26, -h); ctx.line_to(-w / 2 + k * 26 + h, h)
        ctx.move_to(-w / 2 + k * 26, h); ctx.line_to(-w / 2 + k * 26 + h, -h)
    ctx.set_line_width(2); rgb(ctx, OUT, 0.6); ctx.stroke(); ctx.restore()
    ctx.restore()

def shark(ctx, x, y, s, t, bite=0.0):
    ctx.save(); ctx.translate(x + 8 * math.sin(t * 2), y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-220, 0); ctx.curve_to(-120, -70, 80, -70, 170, -10); ctx.curve_to(120, 40, -100, 50, -220, 0); ctx.close_path()
    rgb(ctx, (0.55, 0.50, 0.45)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(-20, -50); ctx.line_to(20, -110); ctx.line_to(50, -48); ctx.close_path(); rgb(ctx, (0.50, 0.45, 0.40)); ctx.fill_preserve(); ctx.stroke()
    ctx.new_path(); ctx.move_to(-215, 0); ctx.line_to(-290, -60 + 10 * math.sin(t * 6)); ctx.line_to(-270, 0); ctx.line_to(-290, 50 + 10 * math.sin(t * 6)); ctx.close_path(); rgb(ctx, (0.50, 0.45, 0.40)); ctx.fill_preserve(); ctx.stroke()
    ctx.arc(110, -18, 14, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(114, -18, 7, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    ctx.new_path(); ctx.move_to(120, 14 + 10 * bite); ctx.line_to(170, -4); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def building_station(ctx, x, base, s, label="estación de amarre"):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    outline_box(ctx, -170, -200, 340, 200, (0.92, 0.90, 0.84), r=8, lw=6)
    ctx.new_path(); ctx.move_to(-190, -200); ctx.line_to(0, -270); ctx.line_to(190, -200); ctx.close_path(); rgb(ctx, (0.55, 0.40, 0.35)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    outline_box(ctx, -40, -110, 80, 110, WOOD, r=4, lw=5)
    for sx in (-1, 1): outline_box(ctx, sx * 110 - 35, -160, 70, 60, SKYB, r=4, lw=4)
    ctx.restore()

def datacenter(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    for k in range(3):
        outline_box(ctx, -150 + k * 105, -320, 90, 320, (0.22, 0.24, 0.30), r=8, lw=5)
        for j in range(8):
            on = (math.sin(t * 7 + j * 1.7 + k * 3) > 0)
            ctx.arc(-150 + k * 105 + 22, -295 + j * 38, 6, 0, 6.283); rgb(ctx, (0.35, 0.95, 0.55) if on else (0.25, 0.40, 0.30)); ctx.fill()
            ctx.rectangle(-150 + k * 105 + 38, -300 + j * 38, 40, 8); rgb(ctx, (0.45, 0.48, 0.55)); ctx.fill()
    ctx.restore()

def globe(ctx, x, y, r, t, wraps=0.0):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 6.283); rgb(ctx, MAPSEA); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); ctx.arc(0, 0, r, 0, 6.283); ctx.clip()
    rnd = random.Random(2)
    for k in range(6):
        cx = ((rnd.uniform(-1, 1) * r + t * 30) % (2.6 * r)) - 1.3 * r; cy = rnd.uniform(-0.7, 0.7) * r
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.7); ctx.arc(0, 0, rnd.uniform(0.18, 0.35) * r, 0, 6.283); ctx.restore(); rgb(ctx, LAND); ctx.fill()
    ctx.restore()
    n = int(wraps)
    for k in range(n + 1):
        f = 1.0 if k < n else wraps - n
        if f <= 0: break
        yy = -r * 0.9 + (k % 36) * r * 1.8 / 35
        ww = math.sqrt(max(0, r * r - yy * yy))
        ctx.new_path(); ctx.save(); ctx.translate(0, yy); ctx.scale(1, 0.12); ctx.arc(0, 0, ww, 0, 6.283 * f); ctx.restore()
        ctx.set_line_width(3); rgb(ctx, ALERT); ctx.stroke()
    ctx.restore()

def cross_section(ctx, x, y, R, t, p=1.0, armored=False):
    """corte del cable: fibras, tubo, acero, cobre, plástico (y blindaje)"""
    ctx.new_path(); ctx.save(); ctx.translate(x, y); s = max(0.001, ease(p)); ctx.scale(s, s)
    if armored:
        ctx.arc(0, 0, R * 1.55, 0, 6.283); rgb(ctx, (0.25, 0.22, 0.18)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
        for k in range(26):
            a = k * 6.283 / 26
            ctx.arc(R * 1.3 * math.cos(a), R * 1.3 * math.sin(a), R * 0.15, 0, 6.283); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, R, 0, 6.283); rgb(ctx, POLY); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, R * 0.72, 0, 6.283); rgb(ctx, COPPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, R * 0.62, 0, 6.283); rgb(ctx, (0.55, 0.56, 0.60)); ctx.fill()
    for k in range(16):
        a = k * 6.283 / 16
        ctx.arc(R * 0.5 * math.cos(a), R * 0.5 * math.sin(a), R * 0.085, 0, 6.283); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, OUT); ctx.stroke()
    ctx.arc(0, 0, R * 0.32, 0, 6.283); rgb(ctx, (0.95, 0.80, 0.30)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    cols = [(0.3, 0.6, 1), (1, 0.4, 0.3), (0.4, 0.9, 0.5), (1, 0.85, 0.3), (0.8, 0.5, 1), (1, 1, 1), (0.3, 0.9, 0.9), (1, 0.6, 0.8)]
    for k, c in enumerate(cols):
        a = k * 6.283 / 8 + t * 0.3
        rr = R * 0.17
        ctx.arc(rr * math.cos(a), rr * math.sin(a), R * 0.055, 0, 6.283); rgb(ctx, c); ctx.fill()
    ctx.restore()

def fiber_strand(ctx, x0, x1, y, t, h=70, bend=0.0, colors=None, light=True):
    def cy(x): return y + bend * math.sin((x - x0) / (x1 - x0) * math.pi) * 120
    for lw, col in ((h + 40, (0.75, 0.88, 0.95)), (h, (0.88, 0.97, 1.0))):
        ctx.new_path()
        for i in range(61):
            x = lerp(x0, x1, i / 60); (ctx.move_to if i == 0 else ctx.line_to)(x, cy(x))
        ctx.set_line_width(lw + 8); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(lw); rgb(ctx, col); ctx.stroke()
    if not light: return
    colors = colors or [LIGHT]
    for ci, col in enumerate(colors):
        ph = ci * 0.37
        ctx.new_path()
        step = 70
        for i in range(int((x1 - x0) / step) + 1):
            x = x0 + i * step + (t * 140 + ph * 80) % step
            if x > x1: break
            yy = cy(x) + (h / 2 - 8) * (1 if i % 2 else -1) * (1 - 0.15 * ci)
            (ctx.move_to if i == 0 else ctx.line_to)(x, yy)
        ctx.set_line_width(6); rgb(ctx, col); ctx.stroke()

def volcano_sea(ctx, x, base, s, t, erupt=1.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-320, 0); ctx.line_to(-70, -330); ctx.line_to(70, -330); ctx.line_to(320, 0); ctx.close_path()
    rgb(ctx, (0.30, 0.26, 0.24)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    if erupt > 0:
        for k in range(10):
            ph = (t * 0.7 + k / 10) % 1
            puff_s(ctx, 40 * math.sin(k * 2.3) * (1 + ph), -340 - ph * 600, 50 + 90 * ph, erupt * 0.8 * (1 - ph))
        ctx.new_path(); ctx.arc(0, -330, 60, math.pi, 2 * math.pi); rgb(ctx, (1.0, 0.45, 0.15), erupt); ctx.fill()
    ctx.restore()

def clock_counter(ctx, x, y, hours, label="horas"):
    outline_box(ctx, x - 150, y - 80, 300, 160, WHITE, r=20)
    draw_text(ctx, f"{hours:0.0f} h", x, y - 8, 90, OUT, ARCHIVO)
    draw_text(ctx, label, x, y + 52, 30, OUT, RUBIK)

def crack(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 34, 0, 6.283); rgb(ctx, ALERT, 0.35 * a); ctx.fill()
    ctx.move_to(-18, -26); ctx.line_to(4, -4); ctx.line_to(-8, 4); ctx.line_to(16, 28)
    ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, WHITE, a); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.08, 0.10, 0.22); g.add_color_stop_rgb(1, 0.25, 0.30, 0.50); ctx.set_source(g); ctx.paint()
    rnd = random.Random(1)
    for k in range(70):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(1, 3), 0, 6.283); rgb(ctx, WHITE, 0.5 + 0.4 * math.sin(t * 2 + k)); ctx.fill()
    globe(ctx, 960, 1350, 620, t)
    for i, (sx, sy) in enumerate(((560, 230), (1380, 180))):
        satellite(ctx, sx + 30 * math.sin(t * 0.6 + i), sy + 14 * math.cos(t * 0.8 + i), 0.9, rot=0.2 * math.sin(t * 0.4 + i))
    p = prog(t, 1.0, 2.5)
    draw_poly(ctx, [(1500, 760), (1380, 260), (560, 300), (420, 760)], p, col=WHITE, lw=5, dash=[16, 14])
    phone_draw(ctx, 1500, 800, 0.8, t)
    GUIA.draw(ctx, 360, 740, 0.75, t, mood="think", look=(1, -0.6), arm_r=-150)
    sticker(ctx, "¿por satélite?", 960, 520, t, T * 0.45, style="orange", size=74, rot=-0.03)

def s02(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True, shelf_r=True)
    beach(ctx, 0, 140);
    sea_cable(ctx, bed, t)
    satellite(ctx, 1650, 110, 0.6)
    stamp(ctx, "NO", 1650, 110, t, 0.8, size=90, rot=-0.15, color=ALERT)
    s = pop(t, T * 0.45)
    if T * 0.45 < t:
        ctx.save(); ctx.translate(960, 560); ctx.scale(s, s)
        outline_box(ctx, -260, -110, 520, 220, PAPER, r=24)
        ctx.new_path(); ctx.arc(-130, 0, 60, 0, 6.283); ctx.set_line_width(22); rgb(ctx, (0.30, 0.65, 0.35)); ctx.stroke()
        draw_text(ctx, "≈", 0, 0, 80, OUT, ARCHIVO)
        ctx.new_path(); ctx.arc(130, 0, 26, 0, 6.283); rgb(ctx, POLY); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        ctx.restore()
        tag(ctx, "grosor de una manguera", 960, 740, t, T * 0.45 + 0.3, size=40)
    sticker(ctx, "por el fondo del mar", 960, 120, t, 0.4, style="orange", size=72, rot=-0.02)

def s03(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True, depth_dark=1.0)
    for k, off in enumerate((0, 50, 100, 150)):
        pts = [(x, y + off * 0.0) for x, y in bed]
        sel = [(x, y - off) for x, y in pts if x > 120]
        draw_poly(ctx, sel, 1, col=OUT, lw=12); draw_poly(ctx, sel, 1, col=POLY, lw=7)
        tb = 1.2 + k * 0.7
        if t > tb:
            x = 420 + k * 280; yy = polyline_at(sel, (x - sel[0][0]) / (sel[-1][0] - sel[0][0]))[1]
            crack(ctx, x, yy, 1.0, ease(prog(t, tb, tb + 0.3)))
    tag(ctx, "1929", 300, 120, t, 0.4, size=60)
    sticker(ctx, "¿qué los cortó?", 1300, 140, t, T * 0.5, style="orange", size=74, rot=-0.03)

def s04(ctx, t, T):
    proj = world_map(ctx, t)
    for i, L in enumerate(CABLES): map_cable(ctx, proj, L, t, p=ease(prog(t, 0.2 + i * 0.05, 1.0 + i * 0.05)))
    sticker(ctx, "pieza por pieza", 960, 980, t, 0.4, style="orange", size=76, rot=-0.02)

def s05(ctx, t, T):
    proj = world_map(ctx, t)
    n = len(CABLES); k = int(clamp(prog(t, 0.3, T * 0.7)) * n)
    for i, L in enumerate(CABLES[:max(1, k)]): map_cable(ctx, proj, L, t, p=1.0)
    v = int(570 * ease(prog(t, 0.3, T * 0.7)))
    s = pop(t, 0.3)
    ctx.save(); ctx.translate(960, 930); ctx.scale(s, s)
    outline_box(ctx, -330, -110, 660, 220, WHITE, r=24); counter(ctx, 0, -20, f"~{v}", "cables en servicio", size=110)
    ctx.restore()
    tag(ctx, "TeleGeography, 2025", 1650, 80, t, 0.8, size=34)

def s06(ctx, t, T):
    bg_warm(ctx, SKYB)
    w = 35 * ease(prog(t, 0.6, T * 0.85))
    globe(ctx, 620, 560, 330, t, wraps=w)
    counter(ctx, 1380, 380, "1.400.000 km", "de cable bajo el mar", size=96)
    s = pop(t, T * 0.5)
    if t > T * 0.5:
        ctx.save(); ctx.translate(1380, 720); ctx.scale(s, s)
        outline_box(ctx, -280, -90, 560, 180, YEL, r=22); draw_text(ctx, f"≈ {int(w)} vueltas", 0, -10, 70, OUT, ARCHIVO)
        draw_text(ctx, "a la Tierra", 0, 50, 34, OUT, RUBIK); ctx.restore()
    GUIA.draw(ctx, 1700, 900, 0.5, t, mood="surprised", look=(-1, -0.4))

def s07(ctx, t, T):
    bg_warm(ctx, MINT)
    p = ease(prog(t, 0.4, 2.0))
    cx, cy, r = 620, 540, 300
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); rgb(ctx, (0.80, 0.82, 0.86)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 * 0.99 * p); ctx.close_path(); rgb(ctx, TEAL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, f"+{int(99 * p)} %", cx, cy, 120, WHITE, ARCHIVO)
    tag(ctx, "entre continentes", cx, cy + r + 70, t, 1.0, size=42)
    items = ["mensajes", "videos", "llamadas", "pagos"]
    for i, it in enumerate(items):
        card_box(ctx, 1400, 250 + i * 170, 420, 130, it, [YEL, PEACH, LILAC, SKYB][i], t, 1.4 + i * 0.35, size=58)
    sticker(ctx, "por cables", 1400, 960, t, T * 0.6, style="orange", size=70, rot=0.03)

def s08(ctx, t, T):
    bg_dark(ctx, t)
    fiber_strand(ctx, 120, 1800, 520, t, h=90, light=ease(prog(t, 1.2, 1.4)) > 0.5)
    # cabello
    ctx.new_path(); ctx.move_to(200, 760); ctx.curve_to(700, 720, 1200, 800, 1750, 740); ctx.set_line_width(14); rgb(ctx, (0.35, 0.22, 0.12)); ctx.stroke()
    tag(ctx, "hilo de vidrio (ampliado)", 960, 360, t, 0.4, size=44)
    tag(ctx, "un cabello, para comparar", 960, 850, t, 0.9, size=38)
    sticker(ctx, "no electricidad: LUZ", 960, 150, t, T * 0.55, style="orange", size=74, rot=-0.03)

def s09(ctx, t, T):
    bg_dark(ctx, t)
    fiber_strand(ctx, 100, 1820, 470, t, h=110, light=False)
    bits = "1011001110100101"
    off = (t * 2.2) % 1
    for i, b in enumerate(bits):
        x = 160 + (i + off) * 110
        if x > 1780: continue
        if b == "1":
            ctx.arc(x, 470, 40, 0, 6.283); rgb(ctx, LIGHT, 0.35); ctx.fill(); ctx.arc(x, 470, 22, 0, 6.283); rgb(ctx, LIGHT); ctx.fill()
        draw_text(ctx, b, x, 640, 70, LIGHT if b == "1" else GRAY, ARCHIVO)
    tag(ctx, "encendido = 1", 560, 820, t, 0.8, size=44); tag(ctx, "apagado = 0", 1360, 820, t, 1.2, size=44)
    sticker(ctx, "miles de millones por segundo", 960, 160, t, T * 0.5, style="orange", size=64, rot=-0.02)

def s10(ctx, t, T):
    bg_warm(ctx, LILAC)
    bend = 0.8 * ease(prog(t, T * 0.45, T * 0.75))
    fiber_strand(ctx, 160, 1760, 470, t, h=150, bend=bend)
    callout(ctx, 500, 470, 500, 160, "núcleo de vidrio", t, 0.6, size=40)
    callout(ctx, 1200, 470 + 95 + bend * 110, 1200, 900, "otro vidrio alrededor", t, 1.1, size=40)
    sticker(ctx, "rebota hacia adentro", 1450, 160, t, T * 0.35, style="orange", size=64, rot=0.03)

def s11(ctx, t, T):
    bg_warm(ctx, YEL)
    counter(ctx, 960, 230, "200.000 km/s", "la luz dentro del vidrio", size=120)
    x0, x1, y = 300, 1620, 640
    rrect(ctx, x0 - 120, y - 130, 240, 260, 30); rgb(ctx, LAND); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, x1 - 120, y - 130, 240, 260, 30); rgb(ctx, LAND); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.rectangle(x0 + 120, y - 90, x1 - x0 - 240, 180); rgb(ctx, MAPSEA); ctx.fill()
    draw_poly(ctx, [(x0 + 60, y), (x1 - 60, y)], 1, col=OUT, lw=14); draw_poly(ctx, [(x0 + 60, y), (x1 - 60, y)], 1, col=POLY, lw=8)
    ph = (t * 1.6) % 1.4
    if ph <= 1:
        x = lerp(x0 + 60, x1 - 60, ph); ctx.arc(x, y, 30, 0, 6.283); rgb(ctx, LIGHT, 0.4); ctx.fill(); ctx.arc(x, y, 16, 0, 6.283); rgb(ctx, LIGHT); ctx.fill()
    tag(ctx, "América", x0, y + 180, t, 0.6, size=40); tag(ctx, "Europa", x1, y + 180, t, 0.8, size=40)
    sticker(ctx, "una fracción de segundo", 960, 930, t, T * 0.5, style="orange", size=66, rot=-0.02)

def s12(ctx, t, T):
    bg_dark(ctx, t)
    fiber_strand(ctx, 120, 1800, 500, t, h=200, colors=[(1, 0.35, 0.3), (1, 0.8, 0.25), (0.4, 0.95, 0.45), LIGHT, (0.7, 0.5, 1)])
    for i, (c, lab) in enumerate((((1, 0.35, 0.3), "video"), ((1, 0.8, 0.25), "mensaje"), ((0.4, 0.95, 0.45), "llamada"), (LIGHT, "foto"), ((0.7, 0.5, 1), "pago"))):
        s = pop(t, 0.6 + i * 0.3)
        if t < 0.6 + i * 0.3: continue
        ctx.save(); ctx.translate(260 + i * 350, 820); ctx.scale(s, s)
        rrect(ctx, -130, -45, 260, 90, 20); rgb(ctx, c); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, lab, 0, 4, 44, OUT, LILITA); ctx.restore()
    sticker(ctx, "colores = carriles", 960, 170, t, T * 0.45, style="orange", size=72, rot=-0.02)

def s13(ctx, t, T):
    bg_warm(ctx, PEACH)
    cross_section(ctx, 640, 540, 300, t, p=prog(t, 0.2, 0.9))
    callout(ctx, 640, 540, 1250, 170, "fibras de vidrio", t, 1.0, size=40)
    callout(ctx, 640 + 300 * 0.45, 540 - 300 * 0.2, 1350, 330, "alambres de acero", t, 1.6, size=40)
    callout(ctx, 640 + 300 * 0.67, 540 + 60, 1400, 500, "capa de cobre", t, 2.2, size=40)
    callout(ctx, 640 + 300 * 0.86, 540 + 160, 1400, 670, "cubierta de plástico", t, 2.8, size=40)
    measure(ctx, 340, 900, 940, 900, "~2 cm (en el fondo)", t, 3.4, color=OUT)

def s14(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True)
    beach(ctx, 0, 200)
    ship(ctx, 600, 210, 0.45, t, hull=(0.30, 0.45, 0.65), drum=False)
    ctx.move_to(520, 230); ctx.line_to(470, 470); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    anchor(ctx, 470, 510, 0.5, rot=0.2 * math.sin(t))
    sea_cable(ctx, bed, t, x1=1100)
    s = pop(t, 0.8)
    ctx.save(); ctx.translate(1420, 560); ctx.scale(s, s)
    outline_box(ctx, -330, -320, 660, 640, PAPER, r=26); ctx.restore()
    if t > 0.8:
        cross_section(ctx, 1420, 520, 150, t, p=prog(t, 0.9, 1.4), armored=True)
        tag(ctx, "con armadura de acero", 1420, 800, t, 1.4, size=40)
    sticker(ctx, "cerca de la costa", 400, 900, t, T * 0.5, style="orange", size=64, rot=0.02)

def s15(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False)
    pts = [p for p in bed]
    draw_poly(ctx, pts, 1, col=OUT, lw=16); draw_poly(ctx, pts, 1, col=POLY, lw=10)
    reps = [480, 960, 1440]
    for k in range(10):
        f = (k / 10 + t * 0.12) % 1
        x, y = polyline_at(pts, f)
        seg = min([abs(x - r) for r in reps] + [x])
        last = max([r for r in reps if r <= x] + [0])
        strength = 1 - clamp((x - last) / 480) * 0.8
        ctx.arc(x, y, 18 * strength + 4, 0, 6.283); rgb(ctx, LIGHT, 0.25 * strength); ctx.fill()
        ctx.arc(x, y, 8, 0, 6.283); rgb(ctx, LIGHT, 0.25 + 0.75 * strength); ctx.fill()
    for i, rx in enumerate(reps):
        x, y = polyline_at(pts, rx / W)
        repeater(ctx, x, y, 0.9, glow=0.5 + 0.5 * math.sin(t * 4 + i))
    callout(ctx, 960, polyline_at(pts, 0.5)[1] - 20, 960, 420, "repetidor", t, 0.8, size=44)
    measure(ctx, 480, 760, 960, 760, "50-60 km", t, 1.6, color=WHITE)
    sticker(ctx, "la luz se cansa", 420, 330, t, T * 0.25, style="orange", size=64, rot=-0.03)

def s16(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True)
    beach(ctx, 0, 220)
    building_station(ctx, 160, 205, 0.55)
    pts = sea_cable(ctx, bed, t, glow=False)
    pts2 = [(x, y - 0) for x, y in pts]
    flow(ctx, pts2, t, color=(1.0, 0.85, 0.2), n=18, speed=0.12, r=7, tube=False)
    for i, rx in enumerate((900, 1500)):
        x, y = polyline_at(pts, rx / W)
        repeater(ctx, x, y, 0.9, glow=0.7 + 0.3 * math.sin(t * 5 + i))
    s = pop(t, 0.8)
    ctx.save(); ctx.translate(1260, 420); ctx.scale(s, s)
    outline_box(ctx, -280, -90, 560, 180, YEL, r=22); draw_text(ctx, "~15.000 V", 0, -8, 90, OUT, ARCHIVO)
    draw_text(ctx, "desde la costa", 0, 56, 32, OUT, RUBIK); ctx.restore()
    sticker(ctx, "no hay enchufes", 520, 380, t, T * 0.25, style="orange", size=64, rot=0.03)

def s17(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False, depth_dark=0.6, camx=t * 60)
    sx = 1100 - t * 25
    ship(ctx, sx, 200, 1.0, t, label="cablero")
    ctx.new_path(); ctx.move_to(sx - 262, 160); ctx.curve_to(sx - 300, 500, sx - 600, 800, sx - 900, bed[10][1] if bed else 900)
    ctx.set_line_width(12); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(7); rgb(ctx, POLY); ctx.stroke()
    draw_poly(ctx, [(0, bed[0][1]), (sx - 900, bed[10][1])], 1, col=POLY, lw=8)
    s = pop(t, 1.0)
    ctx.save(); ctx.translate(1520, 560); ctx.scale(s, s)
    outline_box(ctx, -250, -160, 500, 320, PAPER, r=24)
    for r in (120, 90, 60, 30): ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.set_line_width(14); rgb(ctx, POLY); ctx.stroke()
    ctx.restore()
    if t > 1.0: tag(ctx, "miles de km a bordo", 1520, 790, t, 1.3, size=40)
    sticker(ctx, "lo suelta poco a poco", 560, 560, t, T * 0.5, style="orange", size=62, rot=-0.03)

def s18(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True)
    beach(ctx, 0, 180)
    p = ease(prog(t, 0.3, T * 0.7))
    near = [q for q in bed if q[0] < 760]; far = [q for q in bed if q[0] >= 720]
    trench = [(x, y + 26) for x, y in near]
    draw_poly(ctx, trench, p * 1.0, col=(0.30, 0.25, 0.20), lw=26)
    draw_poly(ctx, trench, p, col=POLY, lw=9)
    px, py = polyline_at(trench, p)
    ctx.save(); ctx.translate(px, py - 40); ctx.rotate(math.atan2(near[-1][1] - near[0][1], near[-1][0] - near[0][0]))
    outline_box(ctx, -70, -40, 140, 60, (0.95, 0.70, 0.20), r=10, lw=5)
    ctx.move_to(40, 20); ctx.line_to(70, 60); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke(); ctx.restore()
    if p > 0.6: sea_cable(ctx, far, t, glow=True)
    tag(ctx, "enterrado ~1 m", 360, 620, t, 0.8, size=40)
    tag(ctx, "apoyado en el fondo", 1400, 860, t, T * 0.6, size=40)
    sticker(ctx, "arado submarino", 1300, 380, t, 0.5, style="orange", size=64, rot=0.03)

def s19(ctx, t, T):
    bg_warm(ctx, SKYB, floor=760)
    ctx.new_path(); ctx.move_to(0, 760); ctx.line_to(520, 760); ctx.line_to(420, H); ctx.line_to(0, H); ctx.close_path(); rgb(ctx, SEA1); ctx.fill()
    ctx.new_path(); ctx.move_to(520, 760); ctx.line_to(760, 760); ctx.line_to(700, H); ctx.line_to(420, H); ctx.close_path(); rgb(ctx, SAND); ctx.fill()
    building_station(ctx, 760, 760, 0.8)
    datacenter(ctx, 1260, 760, 0.8, t)
    phone_draw(ctx, 1720, 560, 0.7, t, glow=0.3)
    path = [(80, 1000), (500, 900), (700, 800), (760, 700), (1150, 700), (1450, 640), (1640, 560)]
    flow(ctx, path, t, color=LIGHT, n=16, speed=0.25, r=8, width=8)
    tag(ctx, "el cable sale del mar", 360, 640, t, 0.5, size=38)
    tag(ctx, "centro de datos", 1260, 830, t, 1.2, size=38)
    sticker(ctx, "estación de amarre", 760, 260, t, 0.3, style="orange", size=70, rot=-0.03)

def s20(ctx, t, T):
    proj = MapProj(cx=980, cy=520, s=13.0, lon0=-40, lat0=40)
    world_map(ctx, t, proj)
    L = [(-76, 36.8), (-55, 40), (-30, 43), (-3, 43.3)]
    map_cable(ctx, proj, L, t, p=ease(prog(t, 0.8, 2.6)), col=ALERT, lw=10, n=6)
    pinpoint(ctx, *proj(-76, 36.8), "Virginia Beach", t, 0.5, dy=70)
    pinpoint(ctx, *proj(-3, 43.3), "Bilbao", t, 2.6, dy=-70)
    s = pop(t, 3.0)
    if t > 3.0:
        ctx.save(); ctx.translate(980, 870); ctx.scale(s, s)
        outline_box(ctx, -380, -100, 760, 200, WHITE, r=24); draw_text(ctx, "MAREA · 6.600 km", 0, -18, 74, OUT, ARCHIVO)
        draw_text(ctx, "2017 · opera Telxius (Telefónica)", 0, 52, 34, OUT, RUBIK); ctx.restore()
    sticker(ctx, "de EE. UU. a España", 980, 120, t, 0.3, style="orange", size=66, rot=-0.02)

def s21(ctx, t, T):
    proj = MapProj(cx=1000, cy=560, s=8.0, lon0=-90, lat0=0)
    world_map(ctx, t, proj)
    L = [(-118, 34), (-110, 15), (-95, 0), (-82, -18), (-71.6, -33)]
    map_cable(ctx, proj, L, t, p=ease(prog(t, 0.8, 2.6)), col=ALERT, lw=10, n=6)
    pinpoint(ctx, *proj(-118, 34), "Los Ángeles", t, 0.5, dy=-60)
    pinpoint(ctx, *proj(-71.6, -33), "Valparaíso", t, 2.6, dy=70)
    s = pop(t, 3.0)
    if t > 3.0:
        ctx.save(); ctx.translate(1450, 300); ctx.scale(s, s)
        outline_box(ctx, -340, -100, 680, 200, WHITE, r=24); draw_text(ctx, "Curie · ~10.000 km", 0, -18, 60, OUT, ARCHIVO)
        draw_text(ctx, "llegó a Chile en 2019", 0, 52, 34, OUT, RUBIK); ctx.restore()

def s22(ctx, t, T):
    proj = MapProj(cx=980, cy=520, s=7.5, lon0=-62, lat0=0)
    world_map(ctx, t, proj)
    L = [(-79, 33.7), (-62, 15), (-35, -5), (-40, -25), (-56.7, -36.5)]
    map_cable(ctx, proj, L, t, p=ease(prog(t, 0.6, 2.4)), col=ALERT, lw=10, n=6)
    map_cable(ctx, proj, [(-40, -25), (-46.4, -24)], t, p=ease(prog(t, 2.4, 2.8)), col=ALERT, lw=7, glow=False)
    map_cable(ctx, proj, [(-50, -33), (-54.9, -34.9)], t, p=ease(prog(t, 2.6, 3.0)), col=ALERT, lw=7, glow=False)
    pinpoint(ctx, *proj(-79, 33.7), "EE. UU.", t, 0.4, dy=-60)
    pinpoint(ctx, *proj(-56.7, -36.5), "Las Toninas", t, 2.4, dy=70)
    tag(ctx, "Firmina · anunciado en 2021", 1500, 120, t, 0.8, size=40)
    s = pop(t, T * 0.55)
    if t > T * 0.55:
        ctx.save(); ctx.translate(1500, 700); ctx.scale(s, s)
        outline_box(ctx, -260, -110, 520, 220, YEL, r=24)
        rrect(ctx, -180, -40, 90, 80, 12); rgb(ctx, OUT); ctx.fill()
        ctx.move_to(-90, 0); ctx.line_to(180, 0); ctx.set_line_width(14); ctx.stroke()
        draw_text(ctx, "energía desde un solo lado", 0, 76, 30, OUT, RUBIK)
        ctx.restore()

def s23(ctx, t, T):
    proj = world_map(ctx, t)
    for L in CABLES: map_cable(ctx, proj, L, t, p=1.0, glow=False, col=(0.55, 0.30, 0.30), lw=5)
    rnd = random.Random(4)
    for k in range(18):
        L = CABLES[rnd.randrange(len(CABLES))]; P = proj.pts(L); x, y = polyline_at(P, rnd.random())
        t0 = 0.4 + k * 0.18
        if t > t0: crack(ctx, x, y, 0.8, 0.5 + 0.5 * math.sin(t * 5 + k))
    s = pop(t, 0.6)
    ctx.save(); ctx.translate(960, 940); ctx.scale(s, s)
    outline_box(ctx, -360, -100, 720, 200, WHITE, r=24); counter(ctx, 0, -18, "150-200", "averías al año", size=100); ctx.restore()
    tag(ctx, "ICPC", 1700, 80, t, 0.8, size=36)

def s24(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True)
    beach(ctx, 0, 140)
    pts = sea_cable(ctx, bed, t, x1=1300)
    ship(ctx, 900 + 40 * math.sin(t * 0.3), 210, 0.5, t, hull=(0.25, 0.50, 0.45), drum=False)
    for dx in (-30, 30):
        ctx.move_to(780 + dx, 220); ctx.line_to(640 + dx * 2, 520); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    trawl_net(ctx, 560, 560, 260, 140, t)
    ship(ctx, 1500, 200, 0.55, t, hull=(0.20, 0.25, 0.35), drum=False)
    ctx.move_to(1400, 220); ctx.line_to(1240, 640); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    anchor(ctx, 1240, 690, 0.6, rot=0.4 + 0.1 * math.sin(t * 2))
    s = pop(t, T * 0.45)
    if t > T * 0.45:
        ctx.save(); ctx.translate(1600, 820); ctx.scale(s, s)
        outline_box(ctx, -250, -95, 500, 190, YEL, r=24); counter(ctx, 0, -14, "70-80 %", "pesca y anclas", size=86); ctx.restore()
    sticker(ctx, "accidentes humanos", 600, 360, t, 0.4, style="orange", size=60, rot=-0.03)

def s25(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False, depth_dark=1.0)
    sea_cable(ctx, bed, t)
    shark(ctx, 900, 760, 1.2, t, bite=0.5 + 0.5 * math.sin(t * 6))
    tag(ctx, "tiburón cocodrilo · Canarias, 1985-1987", 960, 330, t, 0.5, size=40)
    stamp(ctx, "CASI NUNCA", 1450, 520, t, T * 0.55, size=80, rot=-0.10, color=ALERT)
    sticker(ctx, "¿el mito del tiburón?", 520, 520, t, 0.2, style="orange", size=62, rot=0.03)

def s26(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False, depth_dark=0.6)
    sea_cable(ctx, bed, t, glow=False, x0=0, x1=760); sea_cable(ctx, bed, t, glow=False, x0=900, x1=W)
    ship(ctx, 900, 200, 0.75, t, label="reparación", drum=False)
    d = 0.5 + 0.5 * math.sin(t * 0.7)
    gx, gy = 800, lerp(260, bed[17][1] - 30, d)
    ctx.move_to(800, 210); ctx.line_to(gx, gy); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); ctx.translate(gx, gy); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in (-0.8, 0, 0.8): ctx.move_to(0, 0); ctx.line_to(40 * math.sin(a), 40 * math.cos(a)); ctx.line_to(55 * math.sin(a) - 12, 40 * math.cos(a) - 18)
    rgb(ctx, STEEL); ctx.stroke(); ctx.restore()
    crack(ctx, 830, bed[17][1], 1.0, 0.7 + 0.3 * math.sin(t * 5))
    step_cards(ctx, ["enganchar", "subir", "empalmar", "bajar"], 420, 960, t, 0.8, gap=360, active=int(t / 1.6) % 4, w=320, h=130)

def s27(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False, depth_dark=0.8)
    shake = 6 * math.sin(t * 40) * clamp(prog(t, 1.0, 1.2)) * (1 - clamp(prog(t, 3.0, 4.0)))
    ctx.save(); ctx.translate(shake, 0)
    volcano_sea(ctx, 1200, bed[25][1] + 20, 0.9, t, erupt=ease(prog(t, 1.0, 1.6)))
    ctx.restore()
    sea_cable(ctx, bed, t, glow=t < 1.4, x1=900)
    if t > 1.4: crack(ctx, 930, bed[19][1], 1.2, 1)
    tag(ctx, "Tonga · 15 de enero de 2022", 520, 330, t, 0.4, size=42)
    s = pop(t, T * 0.55)
    if t > T * 0.55:
        ctx.save(); ctx.translate(460, 600); ctx.scale(s, s)
        outline_box(ctx, -260, -90, 520, 180, WHITE, r=24); counter(ctx, 0, -14, "827 km", "el único cable", size=86); ctx.restore()

def s28(ctx, t, T):
    bg_warm(ctx, PEACH)
    d = int(1 + 37 * ease(prog(t, 0.4, T * 0.75)))
    sc = pop(t, 0.2)
    ctx.save(); ctx.translate(480, 420); ctx.scale(sc, sc); ctx.rotate(-0.03)
    outline_box(ctx, -200, -200, 400, 400, WHITE, r=18)
    rrect(ctx, -200, -200, 400, 90, 18); rgb(ctx, ALERT); ctx.fill()
    draw_text(ctx, "DÍA", 0, -152, 46, WHITE, LILITA)
    draw_text(ctx, str(d), 0, 40, 190, OUT, ARCHIVO)
    ctx.restore()
    tag(ctx, "días casi sin Internet", 480, 760, t, 0.8, size=42)
    ship(ctx, 1380, 560, 0.7, t, label="Reliance", drum=True)
    s = pop(t, T * 0.5)
    if t > T * 0.5:
        ctx.save(); ctx.translate(1380, 860); ctx.scale(s, s)
        outline_box(ctx, -330, -80, 660, 160, YEL, r=22); draw_text(ctx, "92 km reemplazados", 0, 4, 50, OUT, ARCHIVO); ctx.restore()
    satellite(ctx, 1700, 170, 0.5, rot=0.2 * math.sin(t))
    tag(ctx, "solo unos pocos satélites", 1380, 160, t, 1.2, size=34)

def s29(ctx, t, T):
    bg_warm(ctx, SAND)
    old_ship(ctx, 960, 760, 0.8, t, funnels=1, masts=3)
    s = pop(t, 0.9)
    ctx.save(); ctx.translate(520, 330); ctx.scale(s, s); ctx.rotate(-0.04)
    outline_box(ctx, -300, -170, 600, 340, PAPER, r=10)
    draw_text(ctx, "TELEGRAMA", 0, -110, 50, OUT, ARCHIVO)
    for k in range(5): rrect(ctx, -240, -50 + k * 40, 480 - (k == 4) * 200, 14, 7); rgb(ctx, GRAY, 0.6); ctx.fill()
    draw_text(ctx, "98 palabras", 0, 150, 40, ALERT, LILITA)
    ctx.restore()
    if t > 1.6:
        s2 = pop(t, 1.6)
        ctx.save(); ctx.translate(1440, 330); ctx.scale(s2, s2)
        clock_counter(ctx, 0, 0, 17 * ease(prog(t, 1.6, T * 0.8)), "horas en llegar"); ctx.restore()
    tag(ctx, "1858 · primer cable del Atlántico", 960, 970, t, 0.4, size=44)

def s30(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=False, depth_dark=0.4)
    old_ship(ctx, 900 - t * 20, 200, 0.75, t, label="GREAT EASTERN")
    draw_poly(ctx, [(900 - t * 20 - 340, 230), (600 - t * 20, 600), (0, bed[0][1])], 1, col=POLY, lw=8)
    tag(ctx, "1866 · llega a Terranova", 1450, 520, t, 0.6, size=44)
    stamp(ctx, "FUNCIONÓ", 1450, 760, t, T * 0.45, size=90, rot=-0.08, color=TEAL)

def s31(ctx, t, T):
    bg_warm(ctx, MINT)
    stamp(ctx, "ERROR COMÚN", 960, 120, t, 0.3, size=80, rot=-0.04, color=ALERT)
    card_box(ctx, 520, 520, 640, 520, "", SKYB, t, 0.6)
    card_box(ctx, 1400, 520, 640, 520, "", (0.85, 0.90, 0.95), t, 1.0)
    if t > 0.9:
        satellite(ctx, 520, 420, 1.0, rot=0.15 * math.sin(t))
        draw_text(ctx, "satélites", 520, 600, 56, OUT, LILITA)
        draw_text(ctx, "islas, barcos, aviones", 520, 680, 34, OUT, RUBIK)
    if t > 1.3:
        cross_section(ctx, 1400, 420, 110, t, p=prog(t, 1.3, 1.8))
        draw_text(ctx, "cables", 1400, 600, 56, OUT, LILITA)
        draw_text(ctx, "el trabajo pesado", 1400, 680, 34, OUT, RUBIK)
    a = ease(prog(t, T * 0.5, T * 0.5 + 0.6))
    rrect(ctx, 270, 860, 500 * 0.06 * a + 4, 40, 10); rgb(ctx, ORANGE); ctx.fill()
    rrect(ctx, 1150, 860, 500 * a + 4, 40, 10); rgb(ctx, TEAL); ctx.fill()

def gb_map(ctx, t):
    """Terranova y el talud continental, de arriba (costa) hacia abajo (profundo)"""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *SEA1); g.add_color_stop_rgb(1, *SEA3); ctx.set_source(g); ctx.paint()
    smooth_path(ctx, [(-50, -50), (900, -50), (820, 120), (600, 180), (300, 160), (100, 220), (-50, 200)])
    rgb(ctx, LAND); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "Terranova", 380, 80, 50, OUT, LILITA)
    for k in range(6):
        y = 300 + k * 120
        ctx.new_path(); ctx.move_to(0, y + 30 * math.sin(k)); ctx.curve_to(600, y - 40, 1300, y + 40, W, y); ctx.set_line_width(2); rgb(ctx, WHITE, 0.18); ctx.stroke()

GB_CABLES = [330, 420, 520, 620, 720, 820, 920]
def gb_cables(ctx, t, tb, avalanche=False):
    for i, y in enumerate(GB_CABLES):
        pts = [(x, y + 25 * math.sin(x / 300 + i)) for x in range(0, W + 1, 60)]
        broken = t > tb[i]
        if not broken:
            draw_poly(ctx, pts, 1, col=OUT, lw=12); draw_poly(ctx, pts, 1, col=POLY, lw=7)
            pulses(ctx, pts, t + i, n=4, r=5, speed=0.15)
        else:
            L = [p for p in pts if p[0] < 760]; R = [p for p in pts if p[0] > 820]
            for P in (L, R): draw_poly(ctx, P, 1, col=OUT, lw=12); draw_poly(ctx, P, 1, col=(0.35, 0.30, 0.30), lw=7)
            crack(ctx, 790, y + 25 * math.sin(790 / 300 + i), 0.9, 1)

def s32(ctx, t, T):
    gb_map(ctx, t)
    tb = [0.8, 0.9, 1.0] + [lerp(1.6, T * 0.9, k / 3) for k in range(4)]
    gb_cables(ctx, t, tb)
    shake = 8 * math.sin(t * 45) * (1 - clamp(prog(t, 0.6, 1.4)))
    ctx.save(); ctx.translate(shake, 0); tag(ctx, "18 de noviembre de 1929", 1450, 90, t, 0.2, size=44); ctx.restore()
    hrs = 13 * clamp(prog(t, 1.0, T * 0.9))
    ctx.save(); ctx.translate(1600, 860); ctx.scale(0.8, 0.8); clock_counter(ctx, 0, 0, hrs, "tras el sismo"); ctx.restore()
    sticker(ctx, "uno por uno", 380, 960, t, T * 0.45, style="orange", size=70, rot=0.03)

def s33(ctx, t, T):
    gb_map(ctx, t)
    p = ease(prog(t, 0.3, T * 0.75))
    yfront = lerp(250, 980, p)
    tb = [-1, -1, -1] + [1e9] * 4
    for i, y in enumerate(GB_CABLES):
        if i >= 3 and yfront > y: tb[i] = 0
    gb_cables(ctx, t, tb)
    # avalancha de lodo
    ctx.new_path(); ctx.move_to(560, 200)
    for k in range(13):
        yy = lerp(200, yfront, k / 12); ctx.line_to(620 + 120 * (k / 12) + 25 * math.sin(k * 1.7 + t * 4), yy)
    for k in range(12, -1, -1):
        yy = lerp(200, yfront, k / 12); ctx.line_to(960 + 200 * (k / 12) + 25 * math.cos(k * 1.3 + t * 4), yy)
    ctx.close_path(); rgb(ctx, MUD, 0.85); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k in range(10):
        ph = (t * 0.8 + k / 10) % 1
        puff_s(ctx, 800 + 260 * math.sin(k * 2.1), yfront - ph * 160, 30 + 20 * ph, 0.5 * (1 - ph))
    HEEZEN.draw(ctx, 230, 760, 0.75, t, "surprised", look=(1, -0.2), arm_r=-60)
    EWING.draw(ctx, 1700, 760, 0.75, t, "happy", look=(-1, -0.2), arm_l=-60, flip=True)
    tag(ctx, "Heezen y Ewing · 1952", 960, 90, t, 0.4, size=42)
    sticker(ctx, "una avalancha de lodo", 1450, 330, t, T * 0.45, style="orange", size=60, rot=-0.03)

def s34(ctx, t, T):
    bg_warm(ctx, SAND)
    x0, x1, y = 240, 1680, 640
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    for i in range(5):
        x = lerp(x0 + 100, x1 - 100, i / 4)
        s = pop(t, 0.4 + i * 0.4)
        if t < 0.4 + i * 0.4: continue
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); crack(ctx, 0, 0, 1.2, 1); ctx.restore()
        tag(ctx, f"cable {i + 1}", x, y - 110, t, 0.5 + i * 0.4, size=34)
        if i in (0, 4): draw_text(ctx, ["0 h", "", "", "", "~13 h"][i], x, y + 100, 44, OUT, RUBIK)
    measure(ctx, x0 + 100, 820, x1 - 100, 820, "decenas de km/h", t, 2.6, color=OUT)
    sticker(ctx, "corrientes de turbidez", 960, 200, t, T * 0.45, style="orange", size=76, rot=-0.02)

def s35(ctx, t, T):
    bed = ocean_section(ctx, t, shelf_l=True, shelf_r=True)
    beach(ctx, 0, 140)
    sea_cable(ctx, bed, t)
    phone_draw(ctx, 150, 240, 0.4, t, play=False, glow=0.5 + 0.5 * math.sin(t * 4))
    phone_draw(ctx, 1770, 240, 0.4, t, play=False, glow=0.5 + 0.5 * math.sin(t * 4 + 2))
    sticker(ctx, "menos de un segundo", 960, 560, t, T * 0.45, style="orange", size=76, rot=-0.02)

def s36(ctx, t, T):
    bg_warm(ctx, YEL)
    for i, (lab, col) in enumerate((("mensajes", PEACH), ("videos", SKYB), ("música", LILAC), ("trabajo", MINT))):
        card_box(ctx, 330 + i * 420, 420, 360, 220, lab, col, t, 0.3 + i * 0.3, size=64)
    GUIA.draw(ctx, 960, 800, 0.7, t, mood="think", look=(math.sin(t * 1.5), -0.5), arm_r=-150)
    sticker(ctx, "¿qué extrañarías?", 960, 140, t, T * 0.3, style="orange", size=76, rot=-0.03)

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
