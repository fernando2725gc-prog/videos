# Steven Callahan: 76 días a la deriva en el Atlántico (historia real, estilo papel recortado)
import sys, os, math, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from comun import *
from props import *
from explicar import callout, measure, human_silhouette
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

def _load(name, folder):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, "..", folder, "escenas.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
PL = _load("poon_escenas", "poon-lim")       # incluye AV (Alvarenga): mar, cielo, peces, aves
IM = _load("ibm_escenas", "internet-bajo-el-mar")
AV = PL.AV
pop, sky, sun, stars, moon_disc, ocean = AV.pop, AV.sky, AV.sun, AV.stars, AV.moon_disc, AV.ocean
day_sea, hot_sea, night_sea, storm_sea, rain = AV.day_sea, AV.hot_sea, AV.night_sea, AV.storm_sea, AV.rain
fish_draw, bird_draw, palm = AV.fish_draw, AV.bird_draw, AV.palm
counter_box, bubble, newspaper_like = AV.counter_box, AV.bubble, AV.newspaper_like
SEA, SEA_D, SKYB, YEL = AV.SEA, AV.SEA_D, AV.SKYB, AV.YEL
freighter, shark, fishing_boat, card_text, board = PL.freighter, PL.shark, PL.fishing_boat, PL.card_text, PL.board
PES1, PES2, PES3 = PL.PES1, PL.PES2, PL.PES3

TUBE = (0.20, 0.21, 0.24); TUBE_L = (0.34, 0.35, 0.40); CANOPY = (0.96, 0.52, 0.16); CANOPY_D = (0.80, 0.38, 0.10)
HULLW = (0.97, 0.97, 0.94); HULLB = (0.18, 0.36, 0.62); SAILC = (0.98, 0.96, 0.90)
DOR = (0.36, 0.70, 0.42); DOR_Y = (0.98, 0.84, 0.30); DOR_B = (0.22, 0.50, 0.78)
PLASTIC = (0.80, 0.90, 0.96)
ALERT = (0.92, 0.22, 0.18)

STEVE = Char("steve", outfit=(0.85, 0.30, 0.25), hair=HAIR_BROWN, style="short", skirt=False)
STEVE_R = Char("steve_r", outfit=(0.70, 0.45, 0.38), hair=HAIR_BROWN, style="short", skirt=False, beard=HAIR_BROWN)
STEVE_V = Char("steve_v", outfit=(0.25, 0.35, 0.55), hair=HAIR_GRAY, style="short", skirt=False, beard=HAIR_GRAY)
SAIL2 = Char("sail2", outfit=(0.30, 0.55, 0.70), hair=HAIR_DARK, style="short", skirt=False, cap=(0.85, 0.80, 0.70))
DOCC = Char("docc", outfit=(0.96, 0.96, 0.96), hair=HAIR_DARK, style="short", skirt=False, glasses=True)

# ------------------------------------------------------------ objetos
def sloop(ctx, x, y, s, t, rough=1.0, tilt=0.0, sails=True, name=True, lights=False):
    """velero pequeño (Napoleon Solo), de costado; y = línea de flotación"""
    ctx.save(); ctx.translate(x, y + 6 * rough * math.sin(t * 1.5)); ctx.rotate(tilt + 0.03 * rough * math.sin(t * 1.2)); ctx.scale(s, s)
    if sails:
        ctx.move_to(0, -40); ctx.line_to(0, -560); ctx.set_line_width(10); rgb(ctx, (0.40, 0.40, 0.44)); ctx.stroke()
        ctx.move_to(10, -540); ctx.curve_to(120, -380, 190, -200, 230, -70); ctx.line_to(10, -70); ctx.close_path()
        rgb(ctx, SAILC); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        ctx.move_to(-10, -520); ctx.curve_to(-90, -380, -180, -230, -250, -60); ctx.line_to(-10, -60); ctx.close_path()
        rgb(ctx, (0.92, 0.90, 0.84)); ctx.fill_preserve(); ctx.stroke()
        ctx.move_to(10, -70); ctx.line_to(240, -70); ctx.set_line_width(7); rgb(ctx, (0.40, 0.40, 0.44)); ctx.stroke()
    ctx.new_path(); ctx.move_to(-300, -50); ctx.line_to(290, -50); ctx.curve_to(270, 10, 200, 45, 120, 50); ctx.line_to(-240, 50); ctx.curve_to(-290, 30, -300, -10, -300, -50); ctx.close_path()
    ctx.save(); ctx.translate(8, 12); rgb(ctx, (0, 0, 0), 0.25); ctx.fill_preserve(); ctx.restore()
    rgb(ctx, HULLW); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-296, 8, 570, 16); rgb(ctx, HULLB); ctx.fill()
    rrect(ctx, -120, -96, 150, 50, 10); rgb(ctx, HULLW); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(3):
        ctx.arc(-90 + k * 45, -72, 10, 0, 6.283); rgb(ctx, (1.0, 0.86, 0.45) if lights else SKY); ctx.fill()
    if name: draw_text(ctx, "NAPOLEON SOLO", 30, -18, 28, HULLB, ARCHIVO)
    ctx.restore()

def avon(ctx, x, y, s, t, rough=1.0, canopy=True, soft=0.0, door=True):
    """balsa salvavidas redonda (Avon de 6 plazas) con toldo naranja; y = línea del agua. soft: 0..1 desinflada"""
    by = y + 7 * rough * math.sin(t * 1.6); rot = 0.03 * rough * math.sin(t * 1.2)
    ctx.save(); ctx.translate(x, by); ctx.rotate(rot); ctx.scale(s, s)
    sag = 40 * soft
    if canopy:
        ctx.new_path(); ctx.move_to(-230, -70); ctx.curve_to(-220, -330 + sag * 3, 220, -330 + sag * 3, 230, -70); ctx.close_path()
        rgb(ctx, CANOPY); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
        ctx.move_to(0, -300 + sag * 3); ctx.line_to(0, -340 + sag * 3); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
        ctx.arc(0, -346 + sag * 3, 12, 0, 6.283); rgb(ctx, (1.0, 0.9, 0.5)); ctx.fill()
        if door:
            ctx.new_path(); ctx.move_to(-130, -70); ctx.curve_to(-120, -240 + sag * 2, 120, -240 + sag * 2, 130, -70); ctx.close_path()
            rgb(ctx, (0.18, 0.12, 0.10)); ctx.fill()
    for k, (yy, hh) in enumerate(((-58, 60), (-4, 56))):
        ctx.save(); ctx.translate(0, yy + (sag if k == 1 else 0)); ctx.scale(1, 1 - 0.35 * soft * (k == 1))
        rrect(ctx, -270, -hh / 2, 540, hh, hh / 2); rgb(ctx, TUBE if k else TUBE_L); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        ctx.restore()
    ctx.restore()
    return by, rot

def in_avon(ctx, t, x, y, s, ch, expr="neutral", look=(0, 0), arm_l=20, arm_r=-20, rough=1.0, soft=0.0, canopy=True):
    """balsa con Steven sentado en la puerta del toldo"""
    by, rot = avon(ctx, x, y, s, t, rough, canopy=canopy, soft=soft)
    ctx.save(); ctx.rectangle(x - 300 * s, 0, 600 * s, by - 80 * s); ctx.clip()
    ch.draw(ctx, x, by - 135 * s, 0.72 * s, t, expr, look=look, arm_l=arm_l, arm_r=arm_r)
    ctx.restore()
    ctx.save(); ctx.translate(x, by); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -270, -88, 540, 60, 30); rgb(ctx, TUBE_L); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def dorado(ctx, x, y, s, t, flip=False, rot=0.0, col=DOR):
    """dorado (mahi-mahi): frente alta, aleta dorsal larga, verde-dorado"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(-s if flip else s, s)
    sw = 0.18 * math.sin(t * 7)
    ctx.new_path(); ctx.move_to(160, 10); ctx.curve_to(170, -60, 120, -80, 60, -70); ctx.curve_to(-40, -55, -130, -20, -170, 0)
    ctx.curve_to(-130, 30, -40, 50, 60, 45); ctx.curve_to(120, 40, 160, 35, 160, 10); ctx.close_path()
    g = cairo.LinearGradient(0, -80, 0, 50); g.add_color_stop_rgb(0, *DOR_B); g.add_color_stop_rgb(0.45, *col); g.add_color_stop_rgb(1, *DOR_Y)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(130, -70); ctx.curve_to(40, -110, -80, -70, -140, -14); ctx.line_to(-120, -18); ctx.curve_to(-60, -55, 40, -70, 120, -66); ctx.close_path()
    rgb(ctx, DOR_B); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.translate(-165, 0); ctx.rotate(sw)
    ctx.move_to(0, 0); ctx.line_to(-80, -60); ctx.line_to(-55, 0); ctx.line_to(-80, 60); ctx.close_path(); rgb(ctx, DOR_Y); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.restore()
    for k in range(5): ctx.arc(60 - k * 40, 0 + (k % 2) * 10, 5, 0, 6.283); rgb(ctx, DOR_B); ctx.fill()
    ctx.arc(120, -10, 9, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.restore()

def speargun(ctx, x, y, s, rot=0.0, broken=False, fired=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -200, -20, 260, 40, 12); rgb(ctx, (0.30, 0.30, 0.34)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(-150, 20); ctx.line_to(-170, 90); ctx.line_to(-130, 90); ctx.line_to(-115, 20); ctx.close_path(); rgb(ctx, WOOD_D); ctx.fill_preserve(); ctx.stroke()
    off = 260 * fired
    ctx.move_to(60 + off, 0); ctx.line_to(240 + off if not broken else 170 + off, 0); ctx.set_line_width(7); rgb(ctx, (0.75, 0.75, 0.78)); ctx.stroke()
    if not broken:
        ctx.move_to(240 + off, -14); ctx.line_to(280 + off, 0); ctx.line_to(240 + off, 14); ctx.close_path(); rgb(ctx, (0.75, 0.75, 0.78)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    else:
        ctx.move_to(170 + off, -10); ctx.line_to(180 + off, 4); ctx.line_to(172 + off, 12); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        for k in range(3):
            ctx.arc(-40 + k * 30, 0, 22, 0, 6.283); ctx.set_line_width(4); rgb(ctx, (0.85, 0.70, 0.40)); ctx.stroke()
    ctx.restore()

def still(ctx, x, y, s, t, level=0.5, cut=False):
    """destilador solar inflable: globo transparente con una bolsita para el agua dulce"""
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 1.8)); ctx.scale(s, s)
    ctx.arc(0, -120, 120, 0, 6.283); rgb(ctx, PLASTIC, 0.55); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.arc(-40, -170, 28, 0, 6.283); rgb(ctx, PAPER, 0.7); ctx.fill()
    ctx.save(); ctx.translate(0, -110); ctx.scale(1, 0.75); ctx.arc(0, 0, 70, 0, 6.283); ctx.restore(); rgb(ctx, (0.15, 0.15, 0.18)); ctx.fill()
    rrect(ctx, -60, -10, 120, 40, 10); rgb(ctx, (0.92, 0.55, 0.20)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(-20, 30); ctx.line_to(-30, 110); ctx.line_to(30, 110); ctx.line_to(20, 30); ctx.close_path(); rgb(ctx, PLASTIC, 0.7); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    if level > 0:
        hh = 70 * level; ctx.move_to(-28, 110 - hh); ctx.line_to(-30, 110); ctx.line_to(30, 110); ctx.line_to(28, 110 - hh); ctx.close_path(); rgb(ctx, (0.35, 0.65, 0.95)); ctx.fill()
    if cut:
        ctx.move_to(60, -240); ctx.line_to(20, -150); ctx.line_to(70, -90); ctx.set_line_width(8); rgb(ctx, ALERT); ctx.stroke()
    ctx.restore()

def pencils(ctx, x, y, s, ang=0.5):
    """sextante de lápices: dos lápices atados en V"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for a in (0.0, -ang):
        ctx.save(); ctx.rotate(a)
        ctx.rectangle(0, -12, 300, 24); rgb(ctx, (0.98, 0.80, 0.25)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        ctx.move_to(300, -12); ctx.line_to(345, 0); ctx.line_to(300, 12); ctx.close_path(); rgb(ctx, (0.95, 0.85, 0.65)); ctx.fill_preserve(); ctx.stroke()
        ctx.move_to(330, -4); ctx.line_to(345, 0); ctx.line_to(330, 4); ctx.close_path(); rgb(ctx, INK); ctx.fill()
        ctx.rectangle(-30, -12, 30, 24); rgb(ctx, (0.95, 0.55, 0.60)); ctx.fill_preserve(); ctx.stroke()
        ctx.restore()
    ctx.arc(0, 0, 18, 0, 6.283); rgb(ctx, (0.85, 0.70, 0.40)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def whale(ctx, x, y, s, t, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-420, 0); ctx.curve_to(-380, -120, 260, -140, 380, -30); ctx.curve_to(400, 30, 300, 90, 100, 90); ctx.curve_to(-200, 90, -380, 50, -420, 0); ctx.close_path()
    rgb(ctx, (0.10, 0.16, 0.26), a); ctx.fill()
    ctx.save(); ctx.translate(-420, 0); ctx.rotate(0.2 * math.sin(t * 2))
    ctx.move_to(0, 0); ctx.line_to(-110, -80); ctx.line_to(-80, 0); ctx.line_to(-110, 80); ctx.close_path(); rgb(ctx, (0.10, 0.16, 0.26), a); ctx.fill(); ctx.restore()
    ctx.restore()

def underwater(ctx, t, top=(0.14, 0.42, 0.62), bot=(0.03, 0.10, 0.22)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()
    for k in range(7):
        x = 150 + k * 280 + 40 * math.sin(t * 0.7 + k)
        ctx.move_to(x, 0); ctx.line_to(x + 120, H); ctx.line_to(x + 200, H); ctx.line_to(x + 40, 0); ctx.close_path(); rgb(ctx, PAPER, 0.05); ctx.fill()
    rnd = random.Random(4)
    for k in range(30):
        bx = rnd.uniform(0, W); by = (rnd.uniform(0, H) - t * 60 * rnd.uniform(0.5, 1.5)) % H
        ctx.arc(bx, by, rnd.uniform(3, 8), 0, 6.283); rgb(ctx, PAPER, 0.25); ctx.fill()

def raft_from_below(ctx, x, y, s, t, hole=False):
    """balsa vista desde abajo: círculo oscuro sobre la superficie"""
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 1.5)); ctx.scale(s, s * 0.35)
    ctx.arc(0, 0, 280, 0, 6.283); rgb(ctx, TUBE); ctx.fill()
    ctx.arc(0, 0, 210, 0, 6.283); rgb(ctx, (0.30, 0.30, 0.32)); ctx.fill()
    ctx.restore()
    rnd = random.Random(9)
    for k in range(16):
        bx = x + rnd.uniform(-200, 200) * s; by = y + 30 * s + rnd.uniform(0, 40) * s
        ctx.save(); ctx.translate(bx, by); ctx.scale(s, s)
        ctx.move_to(-10, 0); ctx.line_to(0, 34); ctx.line_to(10, 0); ctx.close_path(); rgb(ctx, (0.90, 0.88, 0.80)); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, INK); ctx.stroke()
        ctx.restore()
    if hole:
        for k in range(6):
            yy = y + 60 * s - ((t * 120 + k * 40) % 240)
            ctx.arc(x + 120 * s + 10 * math.sin(k + t * 3), yy, 8 + k % 3 * 4, 0, 6.283); rgb(ctx, PAPER, 0.6); ctx.fill()

def triggerfish(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(80, 0); ctx.curve_to(60, -70, -40, -80, -70, 0); ctx.curve_to(-40, 80, 60, 70, 80, 0); ctx.close_path()
    rgb(ctx, (0.55, 0.50, 0.45)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(-66, 0); ctx.line_to(-105, -30); ctx.line_to(-105, 30); ctx.close_path(); rgb(ctx, (0.45, 0.40, 0.36)); ctx.fill_preserve(); ctx.stroke()
    ctx.move_to(10, -62); ctx.line_to(0, -100); ctx.line_to(-20, -60); ctx.close_path(); ctx.fill_preserve(); ctx.stroke()
    ctx.arc(45, -15, 7, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.restore()

def flyfish(ctx, x, y, s, t, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    w = 0.3 * math.sin(t * 12)
    for sx in (-1, 1):
        ctx.move_to(20, 0); ctx.line_to(-30, sx * (70 + 20 * w)); ctx.line_to(-60, sx * 10); ctx.close_path(); rgb(ctx, (0.70, 0.82, 0.92), 0.85); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    ctx.restore()
    fish_draw(ctx, x, y, 0.6 * s, rot, col=(0.45, 0.60, 0.80))

def flare(ctx, x, y, t, t0, h=520):
    p = prog(t, t0, t0 + 1.4)
    if p <= 0: return
    yy = y - h * ease(p)
    ctx.move_to(x, y); ctx.line_to(x + 30 * p, yy); ctx.set_line_width(5); rgb(ctx, PAPER, 0.5 * (1 - p * 0.5)); ctx.stroke()
    for k in range(3):
        ctx.arc(x + 30 * p, yy, 30 + k * 26 + 8 * math.sin(t * 9), 0, 6.283); rgb(ctx, (1.0, 0.40 + k * 0.15, 0.20), 0.6 - k * 0.17); ctx.fill()

def dark_room(ctx, t, col=NAVY):
    bg_plain(ctx, t * 6, 0, col); spotlight(ctx, 960, 0, width=1000, alpha=0.18)

def NA():
    return IM.MapProj(cx=960, cy=560, s=22, lon0=-32.5, lat0=32)
PTS = {"pen": (-5.5, 50.1), "cor": (-8.4, 43.4), "hie": (-18.0, 27.7), "sink": (-30.5, 21.0), "mg": (-61.3, 15.9), "ant": (-61.8, 17.1)}
ANTILLES = [(-61.8, 17.1), (-61.7, 16.2), (-61.3, 15.9), (-61.0, 14.6), (-61.0, 13.9), (-61.2, 13.2), (-61.7, 12.1), (-62.8, 17.9), (-63.1, 18.2), (-64.7, 18.0)]
CANARIES = [(-18.0, 27.7), (-17.2, 28.1), (-17.9, 28.7), (-16.6, 28.3), (-15.6, 28.0), (-14.0, 28.4), (-13.6, 29.0)]

def na_map(ctx, t):
    proj = NA(); IM.world_map(ctx, t, proj)
    for lon, lat in ANTILLES + CANARIES:
        x, y = proj(lon, lat); ctx.arc(x, y, 9, 0, 6.283); rgb(ctx, (0.86, 0.80, 0.62)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
    draw_text(ctx, "océano Atlántico", 760, 420, 40, (0.30, 0.46, 0.62), RUBIK)
    draw_text(ctx, "CARIBE", 300, 980, 34, (0.30, 0.46, 0.62), ARCHIVO)
    draw_text(ctx, "ÁFRICA", 1700, 760, 40, (0.50, 0.44, 0.30), ARCHIVO)
    draw_text(ctx, "EUROPA", 1760, 230, 40, (0.50, 0.44, 0.30), ARCHIVO)
    return proj

def drift_pts(proj, f=1.0, n=50):
    (lo1, la1), (lo2, la2) = PTS["sink"], PTS["mg"]
    out = []
    for i in range(n + 1):
        u = f * i / n
        out.append(proj(lerp(lo1, lo2, u), lerp(la1, la2, u) + 1.6 * math.sin(u * 9) * (1 - u)))
    return out

def daycount(ctx, d, t, t0=0.0, x=1720, y=110, label="a la deriva"):
    PL.daycount(ctx, d, t, t0, x, y, label)

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    night_sea(ctx, t, 640, phase=0.6)
    hit = t > T * 0.55
    sh = 10 * math.sin(t * 30) * max(0, 1 - (t - T * 0.55) / 1.2) if hit else 0
    sloop(ctx, 960 + sh, 760, 0.95, t, tilt=0.05 if hit else 0, lights=True)
    ctx.save(); ctx.rectangle(0, 800, W, 280); ctx.clip()
    whale(ctx, lerp(300, 820, ease(prog(t, 0.5, T * 0.55))), 930, 0.7, t, 0.55)
    ctx.restore()
    tag(ctx, "4 de febrero de 1982", 420, 110, t, 0.4, size=46)
    tag(ctx, "océano Atlántico", 420, 200, t, 0.9, size=38)
    if hit:
        sticker(ctx, "¡GOLPE!", 1480, 300, t, T * 0.55, style="orange", size=90, rot=0.05)

def s02(ctx, t, T):
    night_sea(ctx, t, 620, phase=0.6)
    in_avon(ctx, t, 960, 860, 0.95, STEVE, "scared", (0.3, -0.2), rough=0.9)
    d = int(76 * ease(prog(t, 0.6, T * 0.6)))
    counter_box(ctx, 400, 230, f"{d} días", "a la deriva", t, 0.5, w=440, size=100)
    sticker(ctx, "nadie sabe dónde está", 1450, 230, t, T * 0.65, style="orange", size=56, rot=0.03)
    tag(ctx, "Steven Callahan, 29 años", 960, 1010, t, T * 0.3, size=38)

def s03(ctx, t, T):
    ctx.rectangle(0, 0, W, 560); rgb(ctx, (0.62, 0.80, 0.94)); ctx.fill()
    ocean(ctx, t, 520, rough=0.6)
    avon(ctx, 960, 520, 0.7, t, rough=0.5)
    g = cairo.LinearGradient(0, 560, 0, H); g.add_color_stop_rgb(0, 0.12, 0.40, 0.60); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 580, W, H - 580); ctx.fill()
    for k in range(4):
        a = t * 0.6 + k * 1.6
        dorado(ctx, 960 + 420 * math.cos(a), 820 + 90 * math.sin(a), 0.6, t, flip=math.sin(a) > 0, col=(0.05, 0.12, 0.24))
        draw_text(ctx, "?", 960 + 420 * math.cos(a), 720 + 90 * math.sin(a), 70, (0.95, 0.85, 0.40), LILITA)
    sticker(ctx, "quédate hasta el final", 960, 160, t, T * 0.3, style="orange", size=64, rot=-0.02)
    tag(ctx, "lo acompañó todo el tiempo", 960, 1010, t, T * 0.6, size=36)

def s04(ctx, t, T):
    dark_room(ctx, t)
    rrect(ctx, 610, 170, 700, 700, 20); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 640, 200, 640, 640, 10); rgb(ctx, SKYB); ctx.fill()
    ctx.save(); rrect(ctx, 640, 200, 640, 640, 10); ctx.clip()
    ocean(ctx, t, 640)
    STEVE.draw(ctx, 960, 760, 2.2, t, "neutral", look=(0.3, 0))
    ctx.restore()
    tag(ctx, "Steven Callahan", 960, 920, t, 0.4, size=60)
    sticker(ctx, "historia real", 1560, 260, t, 0.9, style="orange", size=70, rot=0.05)
    counter_box(ctx, 340, 400, "76", "días a la deriva", t, 1.4, w=380, size=110)
    counter_box(ctx, 340, 700, "½ litro", "de agua al día", t, T * 0.4, w=380, size=90)
    stamp(ctx, "BEST SELLER", 1560, 760, t, T * 0.75, size=60)

def s05(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.24, 0.30, 0.40))
    ctx.rectangle(0, 860, W, 220); rgb(ctx, WOOD_D); ctx.fill()
    p = ease(prog(t, 0.4, T * 0.7))
    ctx.save(); ctx.rectangle(0, 0, W, 870); ctx.clip()
    sloop(ctx, 1150, 860 + 120 * (1 - p), 0.9, 0.0, rough=0, sails=p > 0.6, name=p > 0.85)
    ctx.restore()
    STEVE.draw(ctx, 420, 900, 0.85, t, "happy", look=(1, 0), arm_l=40, arm_r=-110 + 20 * math.sin(t * 6))
    measure(ctx, 1150 - 0.9 * 300, 960, 1150 + 0.9 * 290, 960, "6,5 m", t, T * 0.55)
    tag(ctx, "nació en 1952 · EE. UU.", 420, 120, t, 0.4, size=40)
    sticker(ctx, "lo construyó él mismo", 1250, 160, t, T * 0.5, style="orange", size=58, rot=0.03)

def s06(ctx, t, T):
    proj = na_map(ctx, t)
    x1, y1 = proj(*PTS["pen"]); x2, y2 = proj(*PTS["ant"])
    IM.pinpoint(ctx, x1, y1, "Penzance, Inglaterra", t, 0.5, dy=-60, size=34)
    IM.pinpoint(ctx, x2, y2, "Antigua", t, T * 0.4, dy=-60, size=34)
    P = [(x1, y1), proj(-12, 44), proj(-20, 30), proj(-40, 20), (x2, y2)]
    IM.draw_poly(ctx, P, ease(prog(t, 0.8, T * 0.5)), col=PAPER, lw=6, dash=[16, 12])
    tag(ctx, "Mini Transat · 1981", 960, 90, t, 0.3, size=46)
    sticker(ctx, "solo y sin ayuda", 900, 640, t, T * 0.65, style="orange", size=56, rot=-0.03)

def s07(ctx, t, T):
    storm_sea(ctx, t, 560); rain(ctx, t, 180, 0.45)
    for k, (bx, sc) in enumerate(((420, 0.35), (1500, 0.30))):
        sink = ease(prog(t, T * 0.25 + k * 0.6, T * 0.7))
        ctx.save(); ctx.rectangle(0, 0, W, 600); ctx.clip()
        sloop(ctx, bx, 590 + 140 * sink, sc, t * 2, rough=2, tilt=0.5 * sink * (1 if k else -1), name=False)
        ctx.restore()
    sloop(ctx, 960, 860, 0.7, t * 2, rough=2.2, tilt=0.12 * math.sin(t * 1.5))
    tag(ctx, "varios barcos se hundieron", 960, 110, t, T * 0.3, size=40)
    sticker(ctx, "abandona en La Coruña", 960, 1010, t, T * 0.6, style="orange", size=54, rot=0.02)

def s08(ctx, t, T):
    proj = na_map(ctx, t)
    xc, yc = proj(*PTS["cor"]); xh, yh = proj(*PTS["hie"])
    IM.pinpoint(ctx, xc, yc, "La Coruña", t, 0.3, dy=-60, size=34)
    IM.draw_poly(ctx, [(xc, yc), proj(-13, 37), (xh, yh)], ease(prog(t, 0.6, T * 0.45)), col=ALERT, lw=7)
    IM.pinpoint(ctx, xh, yh, "El Hierro, Canarias", t, T * 0.45, dy=60, size=34)
    IM.draw_poly(ctx, [(xh, yh), proj(-40, 22), proj(-61.8, 17.1)], ease(prog(t, T * 0.6, T * 0.95)), col=PAPER, lw=6, dash=[16, 12])
    calendar("enero", 29, 1982, head=TEAL).blit(ctx, 1640, 560, 0.05, 0.75)
    sticker(ctx, "rumbo al Caribe", 760, 620, t, T * 0.7, style="orange", size=58, rot=-0.03)

def s09(ctx, t, T):
    day_sea(ctx, t, 600, (300, 180))
    for k in range(3):
        xx = ((t * 60 + k * 600) % 2200) - 140
        ctx.move_to(xx, 200 + k * 90); ctx.line_to(xx + 160, 200 + k * 90); ctx.set_line_width(5); rgb(ctx, PAPER, 0.7); ctx.stroke()
    sloop(ctx, 960, 760, 0.95, t, rough=0.6, tilt=-0.06)
    ctx.save(); ctx.rectangle(0, 0, W, 712); ctx.clip()
    STEVE.draw(ctx, 870, 790, 0.45, t, "happy", look=(1, -0.1))
    ctx.restore()
    tag(ctx, "vientos alisios →", 1500, 330, t, T * 0.35, size=40, rot=0.03)
    sticker(ctx, "días tranquilos", 600, 950, t, T * 0.55, style="orange", size=60, rot=-0.03)

def s10(ctx, t, T):
    night_sea(ctx, t, 560, phase=0.4)
    p = prog(t, T * 0.3, T * 0.3 + 0.4)
    sh = 14 * math.sin(t * 40) * (1 - prog(t, T * 0.3 + 0.4, T * 0.3 + 1.5)) if t > T * 0.3 else 0
    ctx.save(); ctx.translate(sh, 0)
    rrect(ctx, 360, 200, 1200, 700, 40); rgb(ctx, (0.85, 0.80, 0.70)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    rrect(ctx, 400, 600, 520, 180, 14); rgb(ctx, (0.40, 0.50, 0.70)); ctx.fill()
    ctx.arc(1300, 340, 60, 0, 6.283); rgb(ctx, (0.10, 0.14, 0.24)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.arc(1300, 340, 60, 0, 6.283); ctx.clip(); stars(ctx, t, 6, ymax=600); ctx.restore()
    STEVE.draw(ctx, 660, 660, 0.75, t, "eyes_closed" if t < T * 0.3 else "scared", look=(1, -0.2), arm_l=20 if t < T * 0.3 else 150, arm_r=-20 if t < T * 0.3 else -150)
    ctx.restore()
    if t > T * 0.3:
        for k in range(8):
            a = k * 0.785; r = 60 + 120 * p
            ctx.move_to(1300 + 160 * math.cos(a), 700 + 160 * math.sin(a)); ctx.line_to(1300 + (160 + r) * math.cos(a), 700 + (160 + r) * math.sin(a))
        ctx.set_line_width(10); rgb(ctx, YEL); ctx.stroke()
        draw_text(ctx, "¡BUM!", 1300, 700, 110, ALERT, LILITA)
    tag(ctx, "7.ª noche en el mar", 960, 110, t, 0.4, size=42)
    sticker(ctx, "¿una ballena?", 1500, 980, t, T * 0.7, style="orange", size=60, rot=0.03)

def s11(ctx, t, T):
    dark_room(ctx, t, (0.16, 0.20, 0.30))
    rrect(ctx, 360, 160, 1200, 760, 40); rgb(ctx, (0.85, 0.80, 0.70)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    lvl = 900 - 420 * ease(prog(t, 0.2, T * 0.9))
    ctx.save(); rrect(ctx, 360, 160, 1200, 760, 40); ctx.clip()
    STEVE.draw(ctx, 960, 700, 0.85, t, "shout", look=(0, -0.4), arm_l=150, arm_r=-150)
    ctx.rectangle(360, lvl, 1200, 1000); rgb(ctx, (0.20, 0.45, 0.65), 0.55); ctx.fill()
    ctx.move_to(360, lvl)
    for x in range(360, 1580, 40): ctx.line_to(x, lvl + 8 * math.sin(x / 50 + t * 4))
    ctx.set_line_width(5); rgb(ctx, PAPER, 0.7); ctx.stroke()
    ctx.restore()
    for k in range(3):
        yy = 260 + ((t * 500 + k * 120) % 360)
        ctx.arc(1460 + 20 * k, yy, 12, 0, 6.283); rgb(ctx, (0.45, 0.75, 0.95)); ctx.fill()
    sticker(ctx, "entra el agua", 960, 90, t, 0.6, style="orange", size=64, rot=-0.02)
    stamp(ctx, "ABANDONAR", 1500, 860, t, T * 0.7, size=70)

def s12(ctx, t, T):
    night_sea(ctx, t, 560, phase=0.4)
    sloop(ctx, 600, 700 + 60 * prog(t, 0, T), 0.75, t, rough=1.2, tilt=0.25 * prog(t, 0, T), lights=False)
    pp = ease(prog(t, 0.4, T * 0.5))
    in_avon(ctx, t, 1350, 880, 0.75 * max(0.2, pp), STEVE, "determined", (-1, 0), 30, -120, rough=1.0)
    if t > T * 0.5:
        ctx.save(); ctx.translate(1520, 760 + 6 * math.sin(t * 1.6)); rrect(ctx, -50, -40, 100, 80, 14); rgb(ctx, (0.95, 0.75, 0.15)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke(); ctx.restore()
    measure(ctx, 1350 - 200, 990, 1350 + 200, 990, "~1,8 m", t, T * 0.45)
    tag(ctx, "balsa para 6 personas", 1350, 300, t, T * 0.3, size=40)
    sticker(ctx, "bolsa de emergencia", 650, 160, t, T * 0.6, style="orange", size=56, rot=-0.03)

def s13(ctx, t, T):
    storm_sea(ctx, t, 560)
    p = ease(prog(t, T * 0.25, T * 0.9))
    ctx.save(); ctx.rectangle(0, 0, W, 640); ctx.clip()
    sloop(ctx, lerp(900, 1700, p), lerp(640, 760, p), lerp(0.6, 0.35, p), t, rough=1.5, tilt=0.4, lights=False)
    ctx.restore()
    wx = lerp(-400, 2300, prog(t, 0, T * 0.45))
    ctx.new_path(); ctx.move_to(wx - 400, H); ctx.curve_to(wx - 200, 500, wx + 100, 420, wx + 260, 560); ctx.curve_to(wx + 160, 540, wx + 100, 640, wx + 200, H); ctx.close_path()
    rgb(ctx, (0.25, 0.45, 0.55), 0.85); ctx.fill()
    in_avon(ctx, t, 520, 880, 0.8, STEVE, "scared", (1, -0.1), 20, -20, rough=1.4)
    sticker(ctx, "solo en el Atlántico", 1350, 960, t, T * 0.6, style="orange", size=60, rot=0.03)

def s14(ctx, t, T):
    dark_room(ctx, t)
    items = [("fusil de pesca", lambda c: speargun(c, 0, 0, 0.9)), ("bengalas", None), ("linterna", lambda c: PL.flashlight(c, 0, 0, 0.8)),
             ("agua y algo de comida", None), ("3 destiladores solares", lambda c: still(c, 0, 60, 0.6, t))]
    for i, (lab, fn) in enumerate(items):
        t0 = 0.4 + i * T * 0.12; sc = pop(t, t0)
        if t < t0: continue
        x = 300 + (i % 3) * 660; y = 360 if i < 3 else 780
        if i >= 3: x = 630 + (i - 3) * 660
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        if fn: fn(ctx)
        elif lab == "bengalas":
            for k in range(3): ctx.save(); ctx.rotate(-0.3 + k * 0.3); rrect(ctx, -16, -100, 32, 160, 8); rgb(ctx, ALERT); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke(); ctx.restore()
        else:
            PL.jug(ctx, -60, 0, 0.55, 0.6); PL.tin(ctx, 80, 10, 0.6, "comida")
        ctx.restore()
        tag(ctx, lab, x, y + 150, t, t0 + 0.2, size=36)

def s15(ctx, t, T):
    bg_plain(ctx, t * 4, 0, (0.96, 0.90, 0.78))
    cx, cy, R = 820, 560, 330
    sun(ctx, 1600, 170, 90)
    for k in range(4):
        p = (t * 0.5 + k * 0.25) % 1
        ctx.move_to(1500 - 500 * p, 230 + 200 * p); ctx.line_to(1480 - 500 * p, 260 + 200 * p); ctx.set_line_width(8); rgb(ctx, YEL, 1 - p); ctx.stroke()
    ctx.arc(cx, cy, R, 0, 6.283); rgb(ctx, PLASTIC, 0.6); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy + 40); ctx.scale(1, 0.55); ctx.arc(0, 0, 200, 0, 6.283); ctx.restore(); rgb(ctx, (0.18, 0.40, 0.58)); ctx.fill()
    draw_text(ctx, "agua de mar", cx, cy + 40, 38, PAPER, RUBIK)
    for k in range(6):
        p = (t * 0.4 + k / 6) % 1
        xx = cx - 150 + k * 60; yy = cy - 20 - 230 * p
        ctx.arc(xx, yy, 10, 0, 6.283); rgb(ctx, PAPER, 0.8 * (1 - p)); ctx.fill()
    for k in range(5):
        a = math.pi + 0.3 + k * 0.6; p = (t * 0.5 + k * 0.2) % 1
        ctx.arc(cx + (R - 14) * math.cos(a + 0.4 * p), cy + (R - 14) * math.sin(a) + 260 * p, 11, 0, 6.283); rgb(ctx, (0.35, 0.65, 0.95)); ctx.fill()
    ctx.move_to(cx + 180, cy + 270); ctx.line_to(cx + 150, cy + 420); ctx.line_to(cx + 260, cy + 420); ctx.line_to(cx + 230, cy + 270); ctx.close_path(); rgb(ctx, PLASTIC); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    lv = 0.2 + 0.6 * prog(t, 0, T)
    ctx.rectangle(cx + 155, cy + 420 - 140 * lv, 100, 140 * lv); rgb(ctx, (0.35, 0.65, 0.95)); ctx.fill()
    callout(ctx, cx + 210, cy + 360, 1450, 820, "agua dulce", t, T * 0.4, size=40)
    callout(ctx, cx + 200, cy - 250, 1400, 470, "el vapor se condensa", t, T * 0.2, size=36)
    counter_box(ctx, 1500, 620, "~½ litro", "al día", t, T * 0.7, w=360, size=80)

def s16(ctx, t, T):
    dark_room(ctx, t)
    still(ctx, 620, 600, 1.4, t, 0.2)
    still(ctx, 1300, 600, 1.4, t, 0.0, cut=t > T * 0.35)
    if t > T * 0.35:
        ctx.save(); ctx.translate(1450, 380); ctx.rotate(-0.6 + 0.2 * math.sin(t * 3))
        ctx.rectangle(-10, -10, 120, 20); rgb(ctx, (0.75, 0.75, 0.78)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
        rrect(ctx, -90, -14, 80, 28, 8); rgb(ctx, ALERT); ctx.fill(); ctx.restore()
    tag(ctx, "funciona", 620, 900, t, 0.5, size=38)
    tag(ctx, "lo abrió para entenderlo", 1300, 900, t, T * 0.4, size=38)
    sticker(ctx, "aprender a cuidarlos", 960, 120, t, T * 0.65, style="orange", size=58, rot=-0.02)

def s17(ctx, t, T):
    hot_sea(ctx, t, 620)
    in_avon(ctx, t, 960, 880, 0.9, STEVE, "sad", (0, 0.2), 20, -20, rough=0.5)
    ctx.save(); ctx.translate(1440, 560 + 6 * math.sin(t * 2))
    ctx.rectangle(-70, -20, 140, 70); rgb(ctx, (0.85, 0.55, 0.45)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-6, -70, 12, 50); rgb(ctx, PAPER); ctx.fill()
    ctx.arc(0, -82 + 3 * math.sin(t * 9), 10, 0, 6.283); rgb(ctx, YEL); ctx.fill(); ctx.restore()
    calendar("febrero", 6, 1982, head=RED).blit(ctx, 420, 420, -0.05, 0.8)
    sticker(ctx, "30 años", 1440, 380, t, T * 0.4, style="orange", size=70, rot=0.04)

def s18(ctx, t, T):
    proj = na_map(ctx, t)
    for k in range(9):
        y0 = 640 + (k % 3) * 70; x0 = 1500 - (k // 3) * 420 - ((t * 60) % 140)
        ctx.move_to(x0, y0); ctx.line_to(x0 - 160, y0 + 10)
        ctx.set_line_width(7); rgb(ctx, PAPER, 0.7); ctx.stroke()
        ctx.move_to(x0 - 170, y0 + 10); ctx.line_to(x0 - 140, y0 - 6); ctx.line_to(x0 - 144, y0 + 22); ctx.close_path(); rgb(ctx, PAPER, 0.7); ctx.fill()
    xs, ys = proj(*PTS["sink"]); IM.pinpoint(ctx, xs, ys, "naufragio (aprox.)", t, 0.4, dy=-60, size=32)
    tag(ctx, "alisios y corriente → oeste", 960, 90, t, T * 0.3, size=42)
    sticker(ctx, "¿semanas o meses?", 520, 520, t, T * 0.7, style="orange", size=58, rot=-0.03)

def s19(ctx, t, T):
    proj = na_map(ctx, t)
    P = [proj(-6.2, 37.1), proj(-17.1, 28.1), proj(-35, 26), proj(-55, 22), proj(-75.5, 24.0)]
    IM.draw_poly(ctx, P, ease(prog(t, 0.5, T * 0.6)), col=MUSTARD, lw=8)
    if t > T * 0.5:
        xg, yg = proj(-17.1, 28.1); IM.pinpoint(ctx, xg, yg, "La Gomera", t, T * 0.15, dy=60, size=30)
    calendar("agosto", 3, 1492, head=MUSTARD).blit(ctx, 1640, 880, 0.05, 0.6)
    tag(ctx, "Cristóbal Colón · 1492", 960, 90, t, 0.4, size=46)
    xs, ys = proj(*PTS["sink"])
    if t > T * 0.65: IM.draw_poly(ctx, drift_pts(proj, 1.0), ease(prog(t, T * 0.65, T * 0.95)), col=ALERT, lw=7, dash=[16, 10])
    sticker(ctx, "la misma ruta", 560, 520, t, T * 0.7, style="orange", size=62, rot=-0.03)

def s20(ctx, t, T):
    night_sea(ctx, t, 700, moon=False)
    ctx.arc(1300, 180, 14, 0, 6.283); rgb(ctx, (1.0, 0.95, 0.70)); ctx.fill()
    for k in range(3): ctx.arc(1300, 180, 24 + k * 14 + 4 * math.sin(t * 3), 0, 6.283); rgb(ctx, (1.0, 0.95, 0.70), 0.18); ctx.fill()
    draw_text(ctx, "estrella Polar", 1300, 250, 34, PAPER, RUBIK)
    ang = 0.35 + 0.04 * math.sin(t * 0.8)
    pencils(ctx, 700, 700, 1.4, ang)
    ctx.move_to(700, 700); ctx.line_to(1300, 180); ctx.set_dash([12, 12]); ctx.set_line_width(3); rgb(ctx, PAPER, 0.6); ctx.stroke(); ctx.set_dash([])
    ctx.move_to(700, 700); ctx.line_to(1900, 700); ctx.set_dash([12, 12]); ctx.stroke(); ctx.set_dash([])
    sticker(ctx, "sextante de lápices", 520, 200, t, T * 0.3, style="orange", size=60, rot=-0.03)

def s21(ctx, t, T):
    bg_plain(ctx, t * 4, 0, (0.10, 0.14, 0.26))
    stars(ctx, t, 60, ymax=700)
    cx, cy, R = 960, 620, 420
    ctx.arc(cx, cy, R, math.pi, 2 * math.pi); ctx.set_line_width(6); rgb(ctx, PAPER, 0.8); ctx.stroke()
    ctx.move_to(cx - R - 60, cy); ctx.line_to(cx + R + 60, cy); ctx.set_line_width(6); rgb(ctx, PAPER); ctx.stroke()
    draw_text(ctx, "horizonte", cx + R - 60, cy + 40, 32, PAPER, RUBIK)
    lat = lerp(28, 17, ease(prog(t, T * 0.35, T * 0.9)))
    a = math.radians(lat)
    px, py = cx - R * math.cos(a) * 0 + R * math.cos(a), cy - R * math.sin(a)
    ctx.move_to(cx, cy); ctx.line_to(px, py); ctx.set_line_width(5); rgb(ctx, YEL); ctx.stroke()
    ctx.arc(px, py, 16, 0, 6.283); rgb(ctx, (1.0, 0.95, 0.70)); ctx.fill()
    ctx.arc(cx, cy, 120, -a, 0); ctx.set_line_width(5); rgb(ctx, YEL); ctx.stroke()
    draw_text(ctx, f"{int(round(lat))}°", cx + 190, cy - 40, 60, YEL, ARCHIVO)
    human_silhouette(ctx, cx, cy, 90, (0.80, 0.82, 0.88))
    counter_box(ctx, 400, 300, f"{int(round(lat))}° N", "latitud", t, 0.6, w=380, size=90)
    sticker(ctx, "altura = latitud", 1520, 260, t, T * 0.25, style="orange", size=60, rot=0.03)

def s22(ctx, t, T):
    ctx.rectangle(0, 0, W, 330); rgb(ctx, (0.62, 0.80, 0.94)); ctx.fill()
    ocean(ctx, t, 300, rough=0.5)
    underwater(ctx, t) if False else None
    g = cairo.LinearGradient(0, 330, 0, H); g.add_color_stop_rgb(0, 0.14, 0.44, 0.64); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 330, W, H - 330); ctx.fill()
    raft_from_below(ctx, 960, 330, 0.9, t)
    fish = [(0, 0.8), (1, 0.7), (2, 0.6), (3, 0.9)]
    for i, (k, sc) in enumerate(fish):
        t0 = 0.4 + i * T * 0.12
        if t < t0: continue
        a = t * 0.4 + k * 1.57
        dorado(ctx, 960 + 520 * math.cos(a), 700 + 120 * math.sin(a), 0.7 * sc, t, flip=math.sin(a) > 0)
    if t > T * 0.45:
        for k in range(4): triggerfish(ctx, 760 + k * 130, 500 + 20 * math.sin(t * 2 + k), 0.45, 0.1 * math.sin(t + k))
    if t > T * 0.6:
        flyfish(ctx, lerp(200, 600, (t * 0.3) % 1), 950, 0.7, t)
    sticker(ctx, "un arrecife flotante", 960, 160, t, T * 0.7, style="orange", size=60, rot=-0.02)
    tag(ctx, "dorados · peces ballesta · peces voladores", 960, 1020, t, T * 0.5, size=34)

def s23(ctx, t, T):
    ctx.rectangle(0, 0, W, 420); rgb(ctx, (0.62, 0.80, 0.94)); ctx.fill(); sun(ctx, 1650, 120, 60)
    ocean(ctx, t, 380, rough=0.5)
    g = cairo.LinearGradient(0, 420, 0, H); g.add_color_stop_rgb(0, 0.14, 0.44, 0.64); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 420, W, H - 420); ctx.fill()
    in_avon(ctx, t, 600, 420, 0.6, STEVE_R, "determined", (1, 0.6), 40, -100, rough=0.4, canopy=True)
    fp = ease(prog(t, T * 0.35, T * 0.45))
    speargun(ctx, 760, 520, 0.8, 0.6, fired=fp)
    dx, dy = 1250 + 30 * math.sin(t * 3), 760
    dorado(ctx, dx, dy, 1.0, t * (3 if fp > 0.9 else 1), flip=True, rot=0.2 * math.sin(t * 8) if fp > 0.9 else 0)
    if t > T * 0.6:
        speargun(ctx, 1500, 300, 0.9, -0.2, broken=True)
        tag(ctx, "otra vez roto… otra vez atado", 1500, 420, t, T * 0.6, size=34)
    sticker(ctx, "dorados", 300, 900, t, 0.6, style="orange", size=70, rot=-0.03)

def s24(ctx, t, T):
    hot_sea(ctx, t, 640)
    in_avon(ctx, t, 760, 900, 0.9, STEVE_R, "neutral", (1, -0.2), 30, -110, rough=0.4)
    lx1, lx2, ly = 1080, 1700, 420
    ctx.move_to(lx1, ly); ctx.curve_to(1250, ly + 50, 1500, ly + 50, lx2, ly); ctx.set_line_width(4); rgb(ctx, (0.82, 0.68, 0.42)); ctx.stroke()
    n = 1 + int(6 * prog(t, 0.4, T * 0.7))
    for k in range(n):
        f = (k + 0.5) / 7; xx = lerp(lx1, lx2, f); yy = ly + 38 * math.sin(f * math.pi)
        ctx.save(); ctx.translate(xx, yy); ctx.rotate(0.15 * math.sin(t * 2 + k))
        rrect(ctx, -14, 0, 28, 90, 8); rgb(ctx, (0.85, 0.55, 0.45)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke(); ctx.restore()
    tag(ctx, "percebes · aves marinas", 1400, 700, t, T * 0.6, size=36)
    sticker(ctx, "despensa al sol", 1400, 200, t, T * 0.35, style="orange", size=62, rot=0.03)

def s25(ctx, t, T):
    day_sea(ctx, t, 560, (1650, 150))
    fx = lerp(1250, 1500, prog(t, 0, T))
    freighter(ctx, fx, 540, 0.5, flip=True, smoke=1.0, t=t)
    wave = 150 + 25 * math.sin(t * 7)
    in_avon(ctx, t, 520, 900, 0.9, STEVE_R, "shout", (1, -0.3), wave, -wave, rough=0.6)
    flare(ctx, 760, 760, t, T * 0.2, 520)
    n = min(9, 1 + int(9 * prog(t, T * 0.55, T * 0.95)))
    if t > T * 0.55:
        for k in range(n):
            x = 1100 + (k % 5) * 150; y = 820 + (k // 5) * 130
            freighter(ctx, x, y, 0.13)
            ctx.move_to(x - 50, y - 40); ctx.line_to(x + 50, y + 20); ctx.set_line_width(6); rgb(ctx, ALERT); ctx.stroke()
    counter_box(ctx, 1400, 230, f"{n if t > T * 0.55 else 1}", "barcos que no lo vieron", t, T * 0.5, w=440, size=90)

def s26(ctx, t, T):
    day_sea(ctx, t, 600, (300, 170))
    in_avon(ctx, t, 600, 900, 0.85, STEVE_R, "determined", (1, 0), 30, -60, rough=0.4)
    steps = ["revisar el agua", "pescar", "reparar", "vigilar"]
    for i, s_ in enumerate(steps):
        t0 = 0.5 + i * T * 0.15
        if t < t0: continue
        sc = pop(t, t0)
        ctx.save(); ctx.translate(1380, 260 + i * 160); ctx.scale(sc, sc)
        rrect(ctx, -280, -55, 560, 110, 16); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        ctx.rectangle(-250, -22, 44, 44); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        if t > t0 + 0.6:
            ctx.move_to(-244, 0); ctx.line_to(-230, 16); ctx.line_to(-200, -24); ctx.set_line_width(8); rgb(ctx, OKG if False else GREEN); ctx.stroke()
        draw_text(ctx, s_, 40, 4, 44, INK, LILITA)
        ctx.restore()
    daycount(ctx, int(lerp(20, 40, prog(t, 0, T))), t, 0.2, x=300, y=120, label="aproximado")

def s27(ctx, t, T):
    sky(ctx, (0.55, 0.62, 0.72), (0.86, 0.88, 0.88), 420); ocean(ctx, t, 420, rough=0.8)
    g = cairo.LinearGradient(0, 470, 0, H); g.add_color_stop_rgb(0, 0.14, 0.44, 0.64); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 470, W, H - 470); ctx.fill()
    by = 470 + 8 * math.sin(t * 1.6) if 0.0 < t < T * 0.0 else 470
    in_avon(ctx, t, 960, 470, 0.7, STEVE_R, "sad", (0, 0.2), 20, -20, rough=0.5)
    for k in range(2):
        a = t * 0.5 + k * 3.1
        shark(ctx, 960 + 600 * math.cos(a), 800 + 80 * math.sin(a), 0.8, t, flip=math.sin(a) > 0)
    tag(ctx, "llagas por el agua salada", 420, 140, t, T * 0.3, size=38)
    tag(ctx, "músculos que se encogen", 1500, 140, t, T * 0.45, size=38)
    sticker(ctx, "tiburones", 960, 1000, t, T * 0.75, style="orange", size=66, rot=0.03)

def s28(ctx, t, T):
    ctx.rectangle(0, 0, W, 420); rgb(ctx, (0.62, 0.80, 0.94)); ctx.fill()
    ocean(ctx, t, 380, rough=0.6)
    g = cairo.LinearGradient(0, 420, 0, H); g.add_color_stop_rgb(0, 0.14, 0.44, 0.64); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 420, W, H - 420); ctx.fill()
    raft_from_below(ctx, 960, 420, 0.9, t, hole=t > T * 0.5)
    fp = ease(prog(t, T * 0.2, T * 0.3))
    speargun(ctx, 640, 360, 0.8, 0.5, fired=fp, broken=t > T * 0.4)
    k = t > T * 0.3
    dorado(ctx, 1150 + (20 * math.sin(t * 14) if k and t < T * 0.6 else 0), 620, 1.0, t * (4 if k else 1), flip=True, rot=0.35 * math.sin(t * 10) if k and t < T * 0.6 else 0)
    if t > T * 0.5:
        ctx.arc(1070, 440, 22, 0, 6.283); rgb(ctx, ALERT); ctx.fill()
        callout(ctx, 1070, 440, 1500, 300, "un agujero", t, T * 0.5, size=40, color=ALERT)
    daycount(ctx, 43, t, 0.3, x=300, y=900, label="aproximado")
    sticker(ctx, "pierde aire", 1450, 960, t, T * 0.75, style="orange", size=64, rot=0.03)

def s29(ctx, t, T):
    day_sea(ctx, t, 620, (1600, 160))
    soft = 0.6 + 0.4 * math.sin(t * 1.2) * 0.5 if t < T * 0.8 else 0.0
    soft = max(0.0, min(1.0, soft))
    in_avon(ctx, t, 760, 900, 0.95, STEVE_R, "determined", (0.4, 0.5), 60 + 40 * math.sin(t * 5), -60 - 40 * math.sin(t * 5), rough=0.4, soft=soft)
    n = min(9, 1 + int(9 * prog(t, 0.3, T * 0.8)))
    for k in range(n):
        x = 1250 + (k % 3) * 160; y = 280 + (k // 3) * 150
        rrect(ctx, x - 60, y - 50, 120, 100, 10); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        draw_text(ctx, str(19 + k), x, y + 4, 50, INK, ARCHIVO)
        if k < 8 or t < T * 0.8:
            ctx.move_to(x - 40, y - 30); ctx.line_to(x + 40, y + 30); ctx.set_line_width(6); rgb(ctx, ALERT); ctx.stroke()
    tag(ctx, "marzo de 1982", 1410, 140, t, 0.3, size=40)
    if t > T * 0.8:
        stamp(ctx, "28 DE MARZO: SELLADO", 960, 220, t, T * 0.8, size=60, color=GREEN)

def s30(ctx, t, T):
    proj = na_map(ctx, t)
    f = lerp(0.1, 0.75, ease(prog(t, 0.3, T * 0.9)))
    IM.draw_poly(ctx, drift_pts(proj, f), 1.0, col=ALERT, lw=8, dash=[16, 10])
    x, y = drift_pts(proj, f)[-1]
    ctx.save(); ctx.translate(x, y); ctx.scale(0.12, 0.12); avon(ctx, 0, 0, 1.0, t, rough=0); ctx.restore()
    counter_box(ctx, 1500, 900, "~40 km", "al día de media", t, T * 0.4, w=400, size=80)

def s31(ctx, t, T):
    sky(ctx, (0.98, 0.60, 0.35), (1.0, 0.86, 0.62), 640); sun(ctx, 1500, 560, 110, (1.0, 0.92, 0.60))
    ocean(ctx, t, 640, (0.25, 0.45, 0.60), (0.08, 0.20, 0.32))
    in_avon(ctx, t, 760, 920, 0.95, STEVE_R, "sad", (1, -0.1), 20, -20, rough=0.3)
    counter_box(ctx, 1450, 240, "1/3", "de su peso, perdido", t, T * 0.35, w=420, size=100)
    daycount(ctx, int(lerp(65, 75, prog(t, 0, T))), t, 0.2, x=400, y=120, label="a la deriva")

def s32(ctx, t, T):
    night_sea(ctx, t, 600, moon=False)
    for k in range(9):
        x = 1100 + k * 60 + 10 * math.sin(k * 3); a = 0.6 + 0.4 * math.sin(t * 3 + k)
        ctx.arc(x, 598, 6, 0, 6.283); rgb(ctx, (1.0, 0.88, 0.50), a * ease(prog(t, T * 0.3, T * 0.5))); ctx.fill()
    ctx.move_to(1040, 600); ctx.curve_to(1200, 560, 1500, 560, 1680, 600); ctx.close_path(); rgb(ctx, (0.08, 0.12, 0.20)); ctx.fill()
    in_avon(ctx, t, 600, 900, 0.95, STEVE_R, "surprised", (1, -0.2), 20, -20, rough=0.4)
    tag(ctx, "Marie-Galante, cerca de Guadalupe", 1380, 480, t, T * 0.5, size=36)
    tag(ctx, "20 de abril de 1982", 420, 110, t, 0.4, size=44)
    sticker(ctx, "¡luces!", 1380, 300, t, T * 0.35, style="orange", size=80, rot=0.04)

def _s33_papel(ctx, t, T):
    day_sea(ctx, t, 600, (300, 160))
    p = ease(prog(t, 0.3, T * 0.8))
    fishing_boat(ctx, t, lerp(1900, 1450, p), 860, 0.7, [(PES1, -160, "neutral", (-1, -0.3), 20, -20), (PES2, 0, "surprised", (-1, 0), 150, -30), (PES3, 160, "neutral", (-1, -0.2), 30, -30)])
    in_avon(ctx, t, 620, 900, 0.85, STEVE_R, "neutral", (1, 0), 150 if t > T * 0.7 else 20, -20, rough=0.4)
    for k in range(6):
        a = t * 1.2 + k * 1.05
        bird_draw(ctx, 620 + 260 * math.cos(a), 330 + 60 * math.sin(a), 0.35, t + k)
    sticker(ctx, "¿peces?", 620, 120, t, T * 0.3, style="orange", size=64, rot=-0.03)
    tag(ctx, "tres pescadores", 1450, 500, t, T * 0.45, size=40)

def s34(ctx, t, T):
    ctx.rectangle(0, 0, W, 420); rgb(ctx, (0.62, 0.80, 0.94)); ctx.fill()
    ocean(ctx, t, 380, rough=0.4)
    g = cairo.LinearGradient(0, 420, 0, H); g.add_color_stop_rgb(0, 0.14, 0.44, 0.64); g.add_color_stop_rgb(1, 0.03, 0.10, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 420, W, H - 420); ctx.fill()
    for k in range(5):
        a = t * 1.0 + k * 1.25
        bird_draw(ctx, 960 + 280 * math.cos(a), 170 + 50 * math.sin(a), 0.33, t + k)
    avon(ctx, 960, 400, 0.5, t, rough=0.3)
    for k in range(3):
        a = t * 0.5 + k * 2.1
        dorado(ctx, 960 + 380 * math.cos(a), 720 + 90 * math.sin(a), 0.6, t, flip=math.sin(a) > 0)
    steps = [("peces", 700), ("aves", 960), ("pescadores", 1220)]
    for i, (lab, x) in enumerate(steps):
        tag(ctx, lab, 300 + i * 0 , 560 + i * 140, t, 0.6 + i * T * 0.2, size=44)
    for i in range(2):
        if t > 0.9 + i * T * 0.2:
            draw_text(ctx, "↓", 300, 630 + i * 140, 50, PAPER, LILITA)
    counter_box(ctx, 1560, 860, "día 76", "rescatado", t, T * 0.7, w=380, size=90)

def s35(ctx, t, T):
    proj = na_map(ctx, t)
    IM.draw_poly(ctx, drift_pts(proj, 1.0), ease(prog(t, 0.3, T * 0.5)), col=ALERT, lw=8, dash=[16, 10])
    xm, ym = proj(*PTS["mg"]); IM.pinpoint(ctx, xm, ym, "Marie-Galante", t, T * 0.5, dy=60, size=32)
    counter_box(ctx, 960, 760, "~3.300 km", "a la deriva", t, T * 0.4, w=460, size=90)
    counter_box(ctx, 1480, 600, "9", "barcos", t, T * 0.7, w=260, size=90)

def s36(ctx, t, T):
    dark_room(ctx, t)
    sc = pop(t, 0.4)
    ctx.save(); ctx.translate(760, 560); ctx.rotate(-0.05); ctx.scale(sc, sc)
    rrect(ctx, -230 + 10, -320 + 14, 460, 640, 14); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -230, -320, 460, 640, 14); rgb(ctx, (0.12, 0.30, 0.48)); ctx.fill()
    ctx.save(); rrect(ctx, -230, -320, 460, 640, 14); ctx.clip(); ocean(ctx, t, 100); ctx.restore()
    draw_text(ctx, "ADRIFT", 0, -200, 90, PAPER, ARCHIVO)
    draw_text(ctx, "76 días perdido en el mar", 0, -110, 30, PAPER, RUBIK)
    ctx.save(); ctx.translate(0, 220); avon(ctx, 0, 0, 0.5, t, rough=0.3); ctx.restore()
    ctx.restore()
    calendar("—", 0, 1986, head=TEAL).blit(ctx, 1300, 380, 0.05, 0.55) if False else None
    counter_box(ctx, 1380, 360, "1986", "se publica", t, T * 0.25, w=360, size=90)
    counter_box(ctx, 1380, 680, "+36", "semanas en la lista del NYT", t, T * 0.5, w=520, size=90)

def s37(ctx, t, T):
    dark_room(ctx, (0.14, 0.12, 0.18)[0] * 0 + t, (0.14, 0.12, 0.18))
    ctx.save(); ctx.translate(560, 420); ctx.rotate(-0.08 + 0.05 * math.sin(t * 2))
    ctx.rectangle(-200, -40, 400, 60); rgb(ctx, INK); ctx.fill()
    for k in range(5): ctx.move_to(-180 + k * 80, -40); ctx.line_to(-140 + k * 80, 20); ctx.line_to(-110 + k * 80, 20); ctx.line_to(-150 + k * 80, -40); ctx.close_path(); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()
    ctx.rectangle(360, 460, 400, 300); rgb(ctx, INK); ctx.fill()
    draw_text(ctx, "LIFE OF PI", 560, 610, 52, PAPER, ARCHIVO)
    ocean(ctx, t, 900, rough=0.3) if False else None
    ctx.save(); ctx.translate(1350, 700)
    ctx.new_path(); ctx.move_to(-300, -40); ctx.line_to(300, -40); ctx.curve_to(270, 30, 220, 60, 150, 60); ctx.line_to(-200, 60); ctx.curve_to(-270, 50, -300, 0, -300, -40); ctx.close_path()
    rgb(ctx, (0.92, 0.88, 0.80)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.save(); ctx.translate(120, -100); ctx.scale(1.4, 1)
    ctx.arc(0, 0, 60, 0, 6.283); rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(3): ctx.move_to(-40 + k * 30, -50); ctx.line_to(-30 + k * 30, -10); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.restore()
    for sx in (-1, 1): ctx.arc(120 + sx * 34, -160, 14, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
    ctx.restore()
    for k in range(3):
        x = 1180 + k * 120
        if t > T * 0.5 + k * 0.4: PL.hook(ctx, x, 360, 0.6)
    tag(ctx, "director Ang Lee", 560, 860, t, T * 0.25, size=40)
    sticker(ctx, "asesor de la película", 1350, 200, t, T * 0.4, style="orange", size=58, rot=0.03)

def s38(ctx, t, T):
    bg_plain(ctx, t * 5, 0, (0.92, 0.94, 0.96))
    rrect(ctx, 260, 640, 640, 60, 20); rgb(ctx, (0.85, 0.88, 0.92)); ctx.fill()
    STEVE_V.draw(ctx, 580, 760, 0.9, t, "determined", look=(1, 0), arm_l=30, arm_r=-30)
    for k in range(3):
        ctx.save(); ctx.translate(1300 + k * 150, 500 + 20 * math.sin(t + k))
        ctx.arc(0, 0, 50, 0, 6.283); rgb(ctx, (0.85, 0.35, 0.40), 0.85); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        ctx.arc(0, 0, 20, 0, 6.283); rgb(ctx, (0.65, 0.20, 0.25)); ctx.fill(); ctx.restore()
    tag(ctx, "2012: leucemia", 1450, 250, t, 0.4, size=44)
    tag(ctx, "trasplante de células madre", 1450, 760, t, T * 0.4, size=38)
    sticker(ctx, "otra vez adelante", 960, 980, t, T * 0.7, style="orange", size=60, rot=-0.02)

def s39(ctx, t, T):
    hot_sea(ctx, t, 640)
    in_avon(ctx, t, 560, 900, 0.9, STEVE_R, "determined", (1, -0.1), 30, -30, rough=0.4)
    steps = ["agua", "comida", "reparar", "vigilar"]
    for i, s_ in enumerate(steps):
        t0 = 0.4 + i * T * 0.12
        card_text(ctx, 1150 + (i % 2) * 420, 320 + (i // 2) * 220, s_, t, t0, w=360, size=56, col=[MUSTARD, PAPER, PAPER, MUSTARD][i])
    sticker(ctx, "un día a la vez", 1360, 860, t, T * 0.7, style="orange", size=66, rot=0.03)

def s40(ctx, t, T):
    night_sea(ctx, t, 620, phase=0.6)
    for i, (lab, fn) in enumerate((("una balsa", lambda: avon(ctx, 380, 760, 0.55, t, rough=0.5)),
                                   ("un fusil de pesca", lambda: speargun(ctx, 960, 760, 1.0, -0.1)),
                                   ("3 globos de plástico", lambda: still(ctx, 1560, 820, 0.9, t, 0.4)))):
        if t > 0.4 + i * T * 0.18:
            fn(); tag(ctx, lab, [380, 960, 1560][i], 960, t, 0.4 + i * T * 0.18, size=40)
    sticker(ctx, "y cruzó el Atlántico", 960, 200, t, T * 0.75, style="orange", size=72, rot=-0.02)

def s41(ctx, t, T):
    day_sea(ctx, t, 640, (1650, 160))
    in_avon(ctx, t, 960, 920, 0.8, STEVE_R, "think" if False else "surprised", (1, 0.4), 20, -20, rough=0.4)
    dorado(ctx, 1450, 800, 0.9, t, flip=True)
    for i, (lab, txt, x, col) in enumerate((("A", "lo arpono", 480, MUSTARD), ("B", "aguanto el hambre", 1440, TEAL))):
        t0 = T * 0.25 + i * T * 0.2; sc = pop(t, t0)
        if t < t0: continue
        ctx.save(); ctx.translate(x, 300); ctx.scale(sc, sc)
        rrect(ctx, -300, -130, 600, 260, 26); rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
        draw_text(ctx, lab, -190, 0, 150, PAPER, LILITA)
        draw_text(ctx, txt, 60, 4, 46, PAPER, LILITA)
        ctx.restore()
    sticker(ctx, "escribe A o B", 960, 120, t, T * 0.7, style="orange", size=62, rot=-0.02)

def s42(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.2)
    in_avon(ctx, t, 960, 900, 0.9, STEVE_R, "happy", (0, 0), 150 + 20 * math.sin(t * 6), -20, rough=0.3)
    sticker(ctx, "suscríbete", 500, 300, t, 0.5, style="orange", size=76, rot=-0.04)
    sticker(ctx, "nunca te rindas", 1420, 300, t, T * 0.4, style="paper", size=64, rot=0.04)

# ------------------------------------------------------------ versión cinemática (ilustraciones generadas con IA, Higgsfield plan gratuito)
# Desde el 2026-12-20 (pedido del usuario: "más llamativos, parecen figuras de niños"): las escenas más fuertes usan
# una ilustración pintada a pantalla completa con movimiento de cámara lento, y encima las etiquetas y pegatinas.
from PIL import Image as _PILImage
IA_DIR = os.path.join(HERE, "ia"); _IA = {}
def ia_surface(name):
    if name not in _IA:
        im = _PILImage.open(os.path.join(IA_DIR, name + ".jpg")).convert("RGB")
        w, h = 2112, 1188; r = max(w / im.width, h / im.height)
        im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), _PILImage.LANCZOS)
        l, tp = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((l, tp, l + w, tp + h)).convert("RGBA")
        b = bytearray(im.tobytes("raw", "BGRA"))
        surf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, w, h, w * 4)
        _IA[name] = (surf, b)
    return _IA[name][0]

def ia_bg(ctx, name, t, T, z0=1.0, z1=1.07, pan=(0.0, 0.0), dark=0.0):
    """ilustración a pantalla completa con acercamiento lento (Ken Burns) y desplazamiento opcional"""
    surf = ia_surface(name); p = ease_io(prog(t, 0, T))
    z = lerp(z0, z1, p) * 1920 / 2112
    ctx.save(); ctx.translate(960 + pan[0] * p, 540 + pan[1] * p); ctx.scale(z, z); ctx.translate(-1056, -594)
    ctx.set_source_surface(surf, 0, 0); ctx.paint(); ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgba(0, 0, 0, 0, 0.25 + dark); g.add_color_stop_rgba(0.35, 0, 0, 0, dark)
    g.add_color_stop_rgba(0.75, 0, 0, 0, dark); g.add_color_stop_rgba(1, 0, 0, 0, 0.30 + dark); ctx.set_source(g); ctx.rectangle(0, 0, 1920, 1080); ctx.fill()
    draw_text(ctx, "ilustración generada con IA", 1820, 1030, 20, (1, 1, 1), RUBIK, align="r")  # dentro del zoom de make_wrap (5 %)

def s01(ctx, t, T):
    hit = t > T * 0.55
    sh = 14 * math.sin(t * 30) * max(0, 1 - (t - T * 0.55) / 1.2) if hit else 0
    ctx.save(); ctx.translate(sh, 0); ia_bg(ctx, "s01", t, T, 1.12, 1.0); ctx.restore()
    if hit:
        f = max(0, 1 - (t - T * 0.55) / 0.5); ctx.rectangle(0, 0, 1920, 1080); rgb(ctx, PAPER, 0.5 * f); ctx.fill()
        sticker(ctx, "¡GOLPE!", 1480, 300, t, T * 0.55, style="orange", size=96, rot=0.05)
    tag(ctx, "4 de febrero de 1982", 420, 110, t, 0.4, size=46)
    tag(ctx, "océano Atlántico", 420, 200, t, 0.9, size=38)

def s02(ctx, t, T):
    ia_bg(ctx, "mini", t, T, 1.0, 1.1, pan=(80, 0))
    d = int(76 * ease(prog(t, 0.6, T * 0.6)))
    counter_box(ctx, 1500, 260, f"{d} días", "a la deriva", t, 0.5, w=440, size=100)
    sticker(ctx, "nadie sabe dónde está", 1450, 520, t, T * 0.65, style="orange", size=56, rot=0.03)
    tag(ctx, "Steven Callahan, 29 años", 560, 160, t, T * 0.3, size=40)

def s03(ctx, t, T):
    ia_bg(ctx, "s22", t, T, 1.15, 1.05, dark=0.55)
    for k in range(5):
        a = t * 0.6 + k * 1.25
        draw_text(ctx, "?", 960 + 520 * math.cos(a), 700 + 110 * math.sin(a), 90, (0.98, 0.86, 0.40), LILITA)
    sticker(ctx, "quédate hasta el final", 960, 160, t, T * 0.3, style="orange", size=64, rot=-0.02)
    tag(ctx, "lo acompañó todo el tiempo", 960, 990, t, T * 0.6, size=38)

def s13(ctx, t, T):
    ctx.save(); ctx.translate(6 * math.sin(t * 2.3), 5 * math.sin(t * 1.7)); ia_bg(ctx, "s13", t, T, 1.0, 1.1, pan=(60, -20)); ctx.restore()
    rain(ctx, t, 120, 0.25)
    sticker(ctx, "solo en el Atlántico", 1350, 960, t, T * 0.6, style="orange", size=62, rot=0.03)

def s22(ctx, t, T):
    ia_bg(ctx, "s22", t, T, 1.0, 1.1, pan=(0, 40))
    sticker(ctx, "un arrecife flotante", 960, 1000, t, T * 0.7, style="orange", size=62, rot=-0.02)
    tag(ctx, "dorados · peces ballesta · peces voladores", 960, 90, t, T * 0.4, size=36)

def s25(ctx, t, T):
    ia_bg(ctx, "s25", t, T, 1.0, 1.08, pan=(-60, 0))
    n = min(9, 1 + int(9 * prog(t, T * 0.55, T * 0.95)))
    counter_box(ctx, 1560, 870, f"{n if t > T * 0.55 else 1}", "barcos que no lo vieron", t, T * 0.45, w=460, size=90)
    sticker(ctx, "siguió de largo", 1500, 140, t, T * 0.3, style="orange", size=64, rot=0.03)

def s31(ctx, t, T):
    ia_bg(ctx, "mini", t, T, 1.12, 1.0, pan=(-60, 0))
    counter_box(ctx, 1500, 260, "1/3", "de su peso, perdido", t, T * 0.35, w=440, size=100)
    daycount(ctx, int(lerp(65, 75, prog(t, 0, T))), t, 0.2, x=300, y=120, label="a la deriva")

def s32(ctx, t, T):
    ia_bg(ctx, "s32", t, T, 1.0, 1.1, pan=(-120, 0))
    tag(ctx, "Marie-Galante, cerca de Guadalupe", 1360, 470, t, T * 0.5, size=36)
    tag(ctx, "20 de abril de 1982", 420, 110, t, 0.4, size=44)
    sticker(ctx, "¡luces!", 1380, 330, t, T * 0.35, style="orange", size=84, rot=0.04)

def s33(ctx, t, T):
    if os.path.exists(os.path.join(IA_DIR, "s33.jpg")): ia_bg(ctx, "s33", t, T, 1.0, 1.08, pan=(40, 0))
    else: return _s33_papel(ctx, t, T)
    sticker(ctx, "¿peces?", 620, 120, t, T * 0.3, style="orange", size=68, rot=-0.03)
    tag(ctx, "tres pescadores", 1450, 980, t, T * 0.45, size=40)

def s12(ctx, t, T):
    ia_bg(ctx, "s12", t, T, 1.0, 1.1, pan=(0, -30))
    tag(ctx, "balsa para 6 personas · ~1,8 m", 1380, 140, t, T * 0.3, size=40)
    sticker(ctx, "bolsa de emergencia", 520, 140, t, T * 0.6, style="orange", size=58, rot=-0.03)

SCENES = {k: v for k, v in globals().items() if k[:1] == "s" and k[1:].isdigit()}
ORDER = sorted(SCENES)
wrap = make_wrap(SCENES, ORDER)
