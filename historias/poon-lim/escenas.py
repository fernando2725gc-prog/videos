# Poon Lim: 133 días solo en una balsa (historia real, estilo papel recortado)
import sys, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from comun import *
from props import *
from explicar import callout, measure
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

# mar, cielo, aves, peces, contadores: reutilizados de la historia de Alvarenga
_spec = importlib.util.spec_from_file_location("alv_escenas", os.path.join(HERE, "..", "alvarenga", "escenas.py"))
AV = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(AV)
pop, sky, sun, stars, moon_disc, ocean = AV.pop, AV.sky, AV.sun, AV.stars, AV.moon_disc, AV.ocean
day_sea, hot_sea, night_sea, storm_sea, rain = AV.day_sea, AV.hot_sea, AV.night_sea, AV.storm_sea, AV.rain
boat_draw, fish_draw, bird_draw, palm = AV.boat_draw, AV.fish_draw, AV.bird_draw, AV.palm
counter_box, bubble, card_box_simple, newspaper_like = AV.counter_box, AV.bubble, AV.card_box_simple, AV.newspaper_like
SEA, SEA_D, SEA_N, SKYB, SKYD, SAND, YEL, LEAF = AV.SEA, AV.SEA_D, AV.SEA_N, AV.SKYB, AV.SKYD, AV.SAND, AV.YEL, AV.LEAF

ASKIN = (0.93, 0.76, 0.56); BSKIN = (0.72, 0.52, 0.36); BSKIN2 = (0.55, 0.38, 0.26)
PLANK = (0.72, 0.52, 0.30); PLANK_D = (0.50, 0.34, 0.18); CANVAS = (0.88, 0.82, 0.66)
STEEL = (0.42, 0.45, 0.50); STEEL_D = (0.28, 0.30, 0.34); JACKET = (0.98, 0.62, 0.20)

POON = Char("poon", outfit=(0.96, 0.96, 0.93), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False)
POON_R = Char("poon_r", outfit=(0.80, 0.76, 0.64), hair=HAIR_DARK, style="short", skin=(0.86, 0.66, 0.46), skirt=False)
POON_V = Char("poon_v", outfit=(0.20, 0.24, 0.36), hair=HAIR_GRAY, style="short", skin=ASKIN, skirt=False, glasses=True)
CAPT = Char("capt", outfit=(0.18, 0.22, 0.36), hair=HAIR_GRAY, style="short", skirt=False, cap=(0.15, 0.18, 0.30), beard=HAIR_GRAY)
CREW1 = Char("crew1", outfit=(0.35, 0.45, 0.60), hair=HAIR_BROWN, style="short", skirt=False)
CREW2 = Char("crew2", outfit=(0.55, 0.50, 0.42), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False)
PES1 = Char("pes1", outfit=(0.95, 0.85, 0.55), hair=HAIR_DARK, style="short", skin=BSKIN, skirt=False, hat=(0.85, 0.75, 0.45))
PES2 = Char("pes2", outfit=(0.40, 0.65, 0.55), hair=HAIR_DARK, style="short", skin=BSKIN2, skirt=False)
PES3 = Char("pes3", outfit=(0.85, 0.40, 0.30), hair=HAIR_GRAY, style="short", skin=BSKIN, skirt=False, beard=HAIR_GRAY)
DOC = Char("doc", outfit=(0.96, 0.96, 0.96), hair=HAIR_DARK, style="short", skin=BSKIN, skirt=False, glasses=True)
NURSE = Char("nurse", outfit=(0.85, 0.92, 0.95), hair=HAIR_BROWN, style="bun", skin=BSKIN)

# ------------------------------------------------------------ objetos
def raft_draw(ctx, x, y, s, t, rough=1.0, canopy=True, rot_extra=0.0, stuff=True):
    """balsa cuadrada de madera (2,4 m) vista de frente y un poco desde arriba; y = borde delantero de la cubierta"""
    ctx.save(); ctx.translate(x, y + 7 * rough * math.sin(t * 1.6)); ctx.rotate(0.025 * rough * math.sin(t * 1.2) + rot_extra); ctx.scale(s, s)
    if canopy:
        for px in (-205, 205):
            ctx.move_to(px, -70); ctx.line_to(px, -420); ctx.set_line_width(12); rgb(ctx, PLANK_D); ctx.stroke()
        ctx.move_to(-215, -425); ctx.line_to(215, -425); ctx.line_to(240, -345 + 6 * math.sin(t * 2)); ctx.line_to(-240, -345 + 6 * math.sin(t * 2 + 1)); ctx.close_path()
        rgb(ctx, CANVAS); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(-260, 0); ctx.line_to(260, 0); ctx.line_to(215, -70); ctx.line_to(-215, -70); ctx.close_path()
    rgb(ctx, PLANK); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(1, 7):
        f = k / 7; ctx.move_to(lerp(-260, 260, f), 0); ctx.line_to(lerp(-215, 215, f), -70); ctx.set_line_width(3); rgb(ctx, PLANK_D); ctx.stroke()
    ctx.rectangle(-262, 0, 524, 50); rgb(ctx, PLANK_D); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(4): ctx.rectangle(-240 + k * 150, 8, 80, 34); rgb(ctx, (0.40, 0.26, 0.12)); ctx.fill()
    if stuff:
        rrect(ctx, 120, -62, 90, 50, 8); rgb(ctx, (0.30, 0.48, 0.62)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.restore()
    # agua que lame la balsa
    yy = y + 46 * s + 7 * rough * math.sin(t * 1.6)
    ctx.move_to(x - 300 * s, yy)
    for k in range(0, 13): ctx.line_to(x - 300 * s + k * 50 * s, yy + 8 * s * math.sin(k + t * 3))
    ctx.set_line_width(5 * s); rgb(ctx, PAPER, 0.6); ctx.stroke()

def on_raft(ctx, t, x, y, s, people, rough=1.0, canopy=True, stuff=True):
    """personajes sentados en la balsa: (char, dx, expr, look, arm_l, arm_r); las piernas quedan detrás del borde"""
    by = y + 7 * rough * math.sin(t * 1.6)
    raft_draw(ctx, x, y, s, t, rough, canopy=canopy, stuff=stuff)
    ctx.save(); ctx.rectangle(0, 0, W, by - 8 * s); ctx.clip()
    for ch, dx, expr, look, al, ar in people:
        ch.draw(ctx, x + dx * s, by - 150 * s, 0.70 * s, t, expr, look=look, arm_l=al, arm_r=ar)
    ctx.restore()
    ctx.save(); ctx.translate(x, by); ctx.scale(s, s)
    ctx.rectangle(-262, -10, 524, 60); rgb(ctx, PLANK_D); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(4): ctx.rectangle(-240 + k * 150, -2, 80, 34); rgb(ctx, (0.40, 0.26, 0.12)); ctx.fill()
    ctx.restore()

def freighter(ctx, x, y, s, flip=False, smoke=0.0, t=0.0):
    """viejo barco de carga a vapor (como el Benlomond)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    if smoke > 0:
        for k in range(5):
            ctx.arc(60 - k * 50 - (t * 20) % 50, -300 - k * 30, 26 + k * 8, 0, 6.283); rgb(ctx, (0.35, 0.35, 0.38), 0.35 * smoke * (1 - k / 6)); ctx.fill()
    ctx.new_path(); ctx.move_to(-440, -60); ctx.line_to(460, -80); ctx.line_to(400, 50); ctx.line_to(-400, 50); ctx.close_path()
    rgb(ctx, (0.22, 0.22, 0.25)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-410, 28, 820, 22); rgb(ctx, RED); ctx.fill()
    ctx.rectangle(-60, -170, 180, 110); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    for k in range(4): ctx.rectangle(-40 + k * 40, -150, 24, 22); rgb(ctx, SKY); ctx.fill()
    ctx.rectangle(20, -280, 60, 110); rgb(ctx, (0.20, 0.20, 0.22)); ctx.fill()
    ctx.rectangle(20, -280, 60, 20); rgb(ctx, RED); ctx.fill()
    for mx in (-300, 320):
        ctx.move_to(mx, -70); ctx.line_to(mx, -300); ctx.set_line_width(8); rgb(ctx, (0.30, 0.22, 0.14)); ctx.stroke()
        ctx.move_to(mx - 60, -230); ctx.line_to(mx + 60, -230); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def uboat(ctx, x, y, s, t=0.0):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.4)); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-460, 0); ctx.curve_to(-300, -50, 300, -50, 470, -10); ctx.line_to(440, 20); ctx.line_to(-430, 20); ctx.close_path()
    rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(-80, -36); ctx.line_to(-60, -130); ctx.line_to(70, -130); ctx.line_to(100, -36); ctx.close_path()
    rgb(ctx, STEEL_D); ctx.fill_preserve(); ctx.stroke()
    ctx.move_to(10, -130); ctx.line_to(10, -210); ctx.set_line_width(6); rgb(ctx, STEEL_D); ctx.stroke()
    ctx.rectangle(-150, -52, 20, 18); rgb(ctx, STEEL_D); ctx.fill()
    ctx.restore()
    ctx.move_to(x - 470 * s, y + 20 * s)
    for k in range(20): ctx.line_to(x - 470 * s + k * 50 * s, y + 20 * s + 6 * math.sin(k * 1.3 + t * 3))
    ctx.set_line_width(5); rgb(ctx, PAPER, 0.7); ctx.stroke()

def periscope(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-10, -160, 20, 160); rgb(ctx, STEEL_D); ctx.fill()
    ctx.rectangle(-10, -170, 50, 26); ctx.fill()
    ctx.restore()
    for k in range(3):
        r = (t * 60 + k * 40) % 120
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, r * s * 2, 0, 6.283); ctx.restore()
        ctx.set_line_width(3); rgb(ctx, PAPER, 0.5 * (1 - r / 120)); ctx.stroke()

def patrol_plane(ctx, x, y, s, rot=0.0):
    """avión patrulla (hidroavión de ala alta con dos motores)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-260, 0); ctx.curve_to(-200, -40, 180, -40, 260, -10); ctx.curve_to(200, 40, -180, 50, -260, 0); ctx.close_path()
    rgb(ctx, (0.55, 0.62, 0.72)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(-240, -10); ctx.line_to(-290, -90); ctx.line_to(-230, -90); ctx.line_to(-190, -20); ctx.close_path(); rgb(ctx, (0.55, 0.62, 0.72)); ctx.fill_preserve(); ctx.stroke()
    ctx.rectangle(-300, -70, 470, 22); rgb(ctx, (0.45, 0.52, 0.62)); ctx.fill_preserve(); ctx.stroke()
    for ex in (-130, 20):
        rrect(ctx, ex - 30, -62, 80, 30, 12); rgb(ctx, STEEL_D); ctx.fill()
    ctx.arc(-90, 0, 14, 0, 6.283); rgb(ctx, PAPER); ctx.fill(); ctx.arc(-90, 0, 6, 0, 6.283); rgb(ctx, RED); ctx.fill()
    for k in range(5): ctx.arc(120 + k * 24, -14, 7, 0, 6.283); rgb(ctx, SKY); ctx.fill()
    ctx.restore()

def buoy(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 2)); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.line_to(14, -70); ctx.line_to(-14, -70); ctx.close_path(); rgb(ctx, RED); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-22, -40, 44, 14); rgb(ctx, PAPER); ctx.fill()
    ctx.move_to(0, -70); ctx.line_to(0, -120); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(0, -120); ctx.line_to(40, -108); ctx.line_to(0, -96); ctx.close_path(); rgb(ctx, YEL); ctx.fill()
    ctx.restore()

def shark(ctx, x, y, s, t, fin_only=False, flip=False, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(-s if flip else s, s)
    if fin_only:
        ctx.move_to(-50, 0); ctx.curve_to(-30, -40, 0, -90, 20, -100); ctx.curve_to(20, -60, 30, -20, 60, 0); ctx.close_path()
        rgb(ctx, (0.40, 0.46, 0.52)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
        ctx.move_to(-80, 6); ctx.line_to(90, 6); ctx.set_line_width(4); rgb(ctx, PAPER, 0.7); ctx.stroke()
    else:
        sw = 0.15 * math.sin(t * 6)
        ctx.new_path(); ctx.move_to(200, 0); ctx.curve_to(150, -60, -100, -70, -180, -10); ctx.curve_to(-100, 40, 150, 50, 200, 0); ctx.close_path()
        rgb(ctx, (0.45, 0.52, 0.58)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        ctx.save(); ctx.translate(-175, -8); ctx.rotate(sw)
        ctx.move_to(0, 0); ctx.line_to(-70, -70); ctx.line_to(-50, 0); ctx.line_to(-70, 60); ctx.close_path(); rgb(ctx, (0.45, 0.52, 0.58)); ctx.fill_preserve(); ctx.stroke(); ctx.restore()
        ctx.move_to(10, -52); ctx.line_to(-20, -120); ctx.line_to(-60, -50); ctx.close_path(); rgb(ctx, (0.45, 0.52, 0.58)); ctx.fill_preserve(); ctx.stroke()
        ctx.move_to(40, 30); ctx.line_to(0, 80); ctx.line_to(-20, 34); ctx.close_path(); ctx.fill_preserve(); ctx.stroke()
        ctx.new_path(); ctx.move_to(190, 4); ctx.curve_to(120, 40, -100, 30, -170, 0); ctx.curve_to(-100, 40, 150, 50, 190, 4); rgb(ctx, (0.90, 0.92, 0.92)); ctx.fill()
        ctx.arc(140, -14, 7, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.restore()

def jug(ctx, x, y, s, level=1.0, rot=0.0):
    """bidón de agua"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -70 + 6, -110 + 8, 140, 200, 16); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -70, -110, 140, 200, 16); rgb(ctx, (0.35, 0.50, 0.45)); ctx.fill()
    if level > 0:
        ctx.save(); rrect(ctx, -60, -100, 120, 180, 12); ctx.clip()
        ctx.rectangle(-60, 80 - 180 * level, 120, 180 * level); rgb(ctx, (0.45, 0.75, 0.95)); ctx.fill(); ctx.restore()
    else:
        rrect(ctx, -60, -100, 120, 180, 12); rgb(ctx, (0.20, 0.30, 0.28)); ctx.fill()
    rrect(ctx, -70, -110, 140, 200, 16); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-25, -140, 50, 32); rgb(ctx, STEEL_D); ctx.fill()
    ctx.restore()

def tin(ctx, x, y, s, label="galletas", empty=False, col=(0.85, 0.30, 0.25)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-70 + 6, -90 + 8, 140, 180); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    ctx.rectangle(-70, -90, 140, 180); rgb(ctx, (0.70, 0.72, 0.75) if empty else col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-70, -40, 140, 70); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, label, 0, -4, 26, INK, RUBIK)
    ctx.restore()

def flashlight(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -120, -30, 190, 60, 14); rgb(ctx, (0.25, 0.30, 0.45)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.move_to(70, -30); ctx.line_to(130, -55); ctx.line_to(130, 55); ctx.line_to(70, 30); ctx.close_path(); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.stroke()
    ctx.rectangle(126, -50, 10, 100); rgb(ctx, (1.0, 0.95, 0.70)); ctx.fill()
    ctx.restore()

def spring(ctx, x, y, s, p=0.0):
    """resorte que se va estirando y doblando en anzuelo (p de 0 a 1)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    n = 60
    for i in range(n + 1):
        f = i / n
        coil = (1 - p) * 22 * math.sin(f * 40)
        xx = lerp(-120, 80, f) if f < 0.8 or p < 0.5 else 80 + 40 * math.sin((f - 0.8) / 0.2 * math.pi * p)
        yy = coil if f < 0.8 or p < 0.5 else -40 * (1 - math.cos((f - 0.8) / 0.2 * math.pi * p)) * -1
        (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
    ctx.set_line_width(7); rgb(ctx, (0.75, 0.75, 0.78)); ctx.stroke_preserve(); ctx.set_line_width(2); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def hook(ctx, x, y, s, col=(0.78, 0.78, 0.80)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -80); ctx.line_to(0, 30); ctx.curve_to(0, 70, -50, 70, -50, 30); ctx.line_to(-38, 18)
    ctx.set_line_width(10); rgb(ctx, INK); ctx.stroke_preserve(); ctx.set_line_width(6); rgb(ctx, col); ctx.stroke()
    ctx.arc(0, -86, 10, 0, 6.283); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def nail(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-40, -10, 30, 20); rgb(ctx, STEEL_D); ctx.fill()
    ctx.move_to(-12, -5); ctx.line_to(120, -3); ctx.line_to(140, 0); ctx.line_to(120, 3); ctx.line_to(-12, 5); ctx.close_path(); rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(2); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def rope_knots(ctx, x, y, w, n, t, col=(0.82, 0.68, 0.42)):
    """cuerda horizontal con n nudos"""
    ctx.move_to(x, y)
    for k in range(0, 41): ctx.line_to(x + w * k / 40, y + 10 * math.sin(k * 0.6 + t))
    ctx.set_line_width(10); rgb(ctx, col); ctx.stroke()
    for i in range(n):
        f = (i + 0.5) / max(n, 1); kx = x + w * f; ky = y + 10 * math.sin(f * 40 * 0.6 + t)
        ctx.arc(kx, ky, 11, 0, 6.283); rgb(ctx, (0.60, 0.46, 0.25)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()

def lifejacket(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        rrect(ctx, sx * 20 - (60 if sx < 0 else 0), -90, 60, 180, 18); rgb(ctx, JACKET); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for yy in (-40, 30): ctx.rectangle(-80, yy, 160, 12); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def swimmer(ctx, ch, x, y, s, t, expr="scared", look=(1, -0.3), arm=True):
    """persona flotando con chaleco: solo asoma del agua hacia arriba"""
    yy = y + 6 * math.sin(t * 2)
    ctx.save(); ctx.rectangle(0, 0, W, yy); ctx.clip()
    ch.draw(ctx, x, yy + 40 * s, 0.62 * s, t, expr, look=look, arm_l=150 + 20 * math.sin(t * 4) if arm else 20, arm_r=-30)
    ctx.restore()
    ctx.save(); ctx.translate(x, yy); ctx.scale(s, s)
    rrect(ctx, -70, -20, 140, 36, 16); rgb(ctx, JACKET); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    ctx.restore()
    for k in range(2):
        r = (t * 50 + k * 50) % 100
        ctx.save(); ctx.translate(x, yy + 10); ctx.scale(1, 0.25); ctx.arc(0, 0, (90 + r) * s, 0, 6.283); ctx.restore()
        ctx.set_line_width(3); rgb(ctx, PAPER, 0.6 * (1 - r / 100)); ctx.stroke()

def medal(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.05 * math.sin(t * 1.5)); ctx.scale(s, s)
    ctx.move_to(-50, -260); ctx.line_to(50, -260); ctx.line_to(30, -60); ctx.line_to(-30, -60); ctx.close_path(); rgb(ctx, (0.85, 0.40, 0.55)); ctx.fill()
    ctx.rectangle(-8, -260, 16, 200); rgb(ctx, (0.65, 0.68, 0.75)); ctx.fill()
    ctx.arc(0, 30, 100, 0, 6.283); rgb(ctx, (0.80, 0.80, 0.84)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    ctx.arc(0, 30, 72, 0, 6.283); ctx.set_line_width(4); rgb(ctx, (0.55, 0.57, 0.62)); ctx.stroke()
    ctx.move_to(-30, 50); ctx.line_to(0, -10); ctx.line_to(30, 50); ctx.set_line_width(8); rgb(ctx, (0.55, 0.57, 0.62)); ctx.stroke()
    ctx.restore()

def daycount(ctx, d, t, t0=0.0, x=1720, y=110, label="solo en la balsa"):
    s = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -160 + 6, -62 + 8, 320, 124, 14); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    rrect(ctx, -160, -62, 320, 124, 14); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, f"día {int(d)}", 0, -8, 56, INK, ARCHIVO)
    draw_text(ctx, label, 0, 38, 24, INK, RUBIK)
    ctx.restore()

def card_text(ctx, x, y, text, t, t0, w=420, size=48, col=PAPER, rot=0.0):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -w / 2 + 6, -70 + 8, w, 140, 20); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -w / 2, -70, w, 140, 20); rgb(ctx, col); ctx.fill()
    draw_text(ctx, text, 0, 4, size, INK, LILITA)
    ctx.restore()

def board(ctx, cx, cy, w, h, col=(0.60, 0.78, 0.90)):
    rrect(ctx, cx - w / 2 - 25, cy - h / 2 - 25, w + 50, h + 50, 18); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 10); rgb(ctx, col); ctx.fill()

LAND = (0.88, 0.82, 0.64)
SAM = [(-820, -270), (-600, -255), (-500, -170), (-455, -95), (-300, -80), (-160, -70), (-60, 10), (-110, 200), (-260, 440), (-820, 440)]
AFR = [(820, -440), (320, -440), (240, -250), (330, -140), (500, -110), (560, 120), (610, 380), (700, 440), (820, 440)]

def atlantic_map(ctx, t, route=0.0, drift=0.0, plan=0.0, cx=960, cy=540, s=1.0, sink=True):
    """mapa esquemático del Atlántico sur: Sudamérica a la izquierda, África a la derecha"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    board(ctx, 0, 0, 1640, 880)
    ctx.save(); rrect(ctx, -820, -440, 1640, 880, 10); ctx.clip()
    for poly in (SAM, AFR):
        ctx.move_to(*poly[0])
        for q in poly[1:]: ctx.line_to(*q)
        ctx.close_path(); rgb(ctx, LAND); ctx.fill()
    ctx.move_to(-820, -120); ctx.line_to(820, -120); ctx.set_dash([10, 10]); ctx.set_line_width(3); rgb(ctx, INK, 0.35); ctx.stroke(); ctx.set_dash([])
    draw_text(ctx, "ecuador", 180, -142, 24, (0.30, 0.42, 0.55), RUBIK)
    draw_text(ctx, "BRASIL", -480, 120, 40, (0.50, 0.44, 0.30), ARCHIVO)
    draw_text(ctx, "ÁFRICA", 600, -20, 40, (0.50, 0.44, 0.30), ARCHIVO)
    draw_text(ctx, "océano Atlántico", 120, 230, 34, (0.30, 0.42, 0.55), RUBIK)
    ctx.restore()
    cape, sinkp, para, bel = (610, 370), (-240, -150), (-610, -250), (-460, -110)
    if route > 0:
        ctx.move_to(*cape); x2 = lerp(cape[0], sinkp[0], route); y2 = lerp(cape[1], sinkp[1], route)
        ctx.curve_to(lerp(cape[0], 200, route), lerp(cape[1], 200, route), lerp(cape[0], 0, route), lerp(cape[1], -60, route), x2, y2)
        ctx.set_line_width(6); rgb(ctx, INK, 0.8); ctx.stroke()
    if plan > 0:
        ctx.move_to(*sinkp); ctx.line_to(lerp(sinkp[0], para[0], plan), lerp(sinkp[1], para[1], plan))
        ctx.set_dash([14, 12]); ctx.set_line_width(5); rgb(ctx, INK, 0.45); ctx.stroke(); ctx.set_dash([])
    if drift > 0:
        n = 60; ctx.new_path()
        for i in range(n + 1):
            f = drift * i / n
            xx = lerp(sinkp[0], bel[0] + 30, f); yy = lerp(sinkp[1], bel[1] - 30, f) + 14 * math.sin(f * 18)
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.set_line_width(7); ctx.set_dash([18, 10]); rgb(ctx, RED); ctx.stroke(); ctx.set_dash([])
    pin(ctx, *cape)
    if sink and route >= 0.99:
        for d in (-1, 1):
            ctx.move_to(sinkp[0] - 18, sinkp[1] - 18 * d); ctx.line_to(sinkp[0] + 18, sinkp[1] + 18 * d)
        ctx.set_line_width(8); rgb(ctx, RED); ctx.stroke()
    if drift >= 0.99: pin(ctx, bel[0], bel[1])
    ctx.restore()
    P = lambda q: (cx + s * q[0], cy + s * q[1])
    return P(cape), P(sinkp), P(para), P(bel)

def coast_sea(ctx, t, hz=600, green=0.0):
    """mar cerca de la costa (más verdoso según green)"""
    sky(ctx, SKYB, (0.92, 0.96, 0.98), hz); sun(ctx, 1550, 180, 80)
    ctx.rectangle(0, hz - 30, W, 30); rgb(ctx, (0.40, 0.60, 0.35)); ctx.fill()
    for k in range(14): palm(ctx, 80 + k * 140, hz - 10, 70 + 15 * (k % 3), t, 0.35)
    c1 = lerp_c(SEA, (0.25, 0.55, 0.52), green); c2 = lerp_c(SEA_D, (0.15, 0.38, 0.36), green)
    ocean(ctx, t, hz, c1, c2)

def fishing_boat(ctx, t, x, y, s, people, sail=True):
    """bote de pescadores con vela triangular; people = (char, dx, expr, look, al, ar)"""
    by = y + 7 * math.sin(t * 1.7)
    if sail:
        ctx.save(); ctx.translate(x, by); ctx.scale(s, s)
        ctx.move_to(-40, -40); ctx.line_to(-40, -520); ctx.set_line_width(10); rgb(ctx, PLANK_D); ctx.stroke()
        ctx.move_to(-30, -510); ctx.curve_to(120, -380, 200, -200, 220, -70); ctx.line_to(-30, -70); ctx.close_path()
        rgb(ctx, (0.95, 0.90, 0.78)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        ctx.restore()
    ctx.save(); ctx.rectangle(0, 0, W, by - 20 * s); ctx.clip()
    for ch, dx, expr, look, al, ar in people:
        ch.draw(ctx, x + dx * s, by - 95 * s, 0.62 * s, t, expr, look=look, arm_l=al, arm_r=ar)
    ctx.restore()
    ctx.save(); ctx.translate(x, by); ctx.rotate(0.02 * math.sin(t * 1.3)); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-300, -40); ctx.line_to(300, -40); ctx.curve_to(270, 30, 220, 60, 150, 60); ctx.line_to(-200, 60); ctx.curve_to(-270, 50, -300, 0, -300, -40); ctx.close_path()
    rgb(ctx, (0.30, 0.55, 0.65)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-295, -40, 595, 18); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def moon_row(ctx, x, y, n, t, t0, r=34, gap=96):
    for i in range(n):
        if t < t0 + i * 0.3: break
        sc = pop(t, t0 + i * 0.3)
        ctx.save(); ctx.translate(x + i * gap, y); ctx.scale(sc, sc)
        ctx.arc(0, 0, r, 0, 6.283); rgb(ctx, (0.97, 0.95, 0.85)); ctx.fill()
        ctx.restore()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    coast_sea(ctx, t, 560, green=0.6)
    p = ease(prog(t, 0.3, T * 0.85))
    fishing_boat(ctx, t, lerp(340, 560, p), 820, 0.85, [(PES1, -160, "surprised", (1, -0.1), 20, -20), (PES2, 0, "neutral", (1, 0), 40, -140), (PES3, 160, "surprised", (1, 0), 30, -30)])
    wave = 150 + 25 * math.sin(t * 6)
    on_raft(ctx, t, 1400, 830, 0.95, [(POON_R, -40, "shout", (-1, -0.2), wave, -wave)], rough=0.6)
    tag(ctx, "5 de abril de 1943", 420, 110, t, 0.4, size=46)
    tag(ctx, "costa de Pará, Brasil", 460, 200, t, 0.8, size=38)
    sticker(ctx, "una balsa", 1400, 300, t, T * 0.45, style="orange", size=70, rot=0.03)

def s02(ctx, t, T):
    day_sea(ctx, t, 620, (1500, 180))
    on_raft(ctx, t, 960, 860, 0.7, [(POON_R, -20, "sad", (0, -0.2), 20, -20)], rough=0.8)
    d = int(133 * ease(prog(t, 0.4, T * 0.55)))
    counter_box(ctx, 960, 230, f"{d} días", "solo en el océano", t, 0.3, w=520, size=100)
    sticker(ctx, "sin saber nadar bien", 1500, 500, t, T * 0.65, style="orange", size=56, rot=0.04)

def s03(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=900, alpha=0.18)
    newspaper_like(ctx, 520, 560, "¡133 DÍAS!", t, 0.3, -0.12)
    newspaper_like(ctx, 1400, 560, "RÉCORD", t, 0.7, 0.10)
    POON.draw(ctx, 960, 760, 0.85, t, "surprised", look=(0, -0.2))
    bubble(ctx, 960, 250, "¿qué respondió?", t, T * 0.35, w=560, size=52)
    sticker(ctx, "quédate hasta el final", 960, 1010, t, T * 0.6, style="orange", size=56)

def s04(ctx, t, T):
    bg_plain(ctx, t * 8, 0, NAVY); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    rrect(ctx, 610, 170, 700, 700, 20); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 640, 200, 640, 640, 10); rgb(ctx, SKYB); ctx.fill()
    ctx.save(); rrect(ctx, 640, 200, 640, 640, 10); ctx.clip()
    ocean(ctx, t, 640)
    POON.draw(ctx, 960, 760, 2.2, t, "neutral", look=(0.3, 0))
    ctx.restore()
    tag(ctx, "Poon Lim", 960, 920, t, 0.4, size=60)
    sticker(ctx, "historia real", 1560, 260, t, 0.9, style="orange", size=70, rot=0.05)
    counter_box(ctx, 340, 540, "133", "días en una balsa", t, 1.4, w=380, size=110)

def s05(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    board(ctx, 760, 520, 1000, 700)
    ctx.save(); rrect(ctx, 260, 170, 1000, 700, 10); ctx.clip()
    poly = [(260, 170), (1100, 170), (1060, 330), (900, 420), (780, 470), (620, 520), (480, 560), (260, 600)]
    ctx.move_to(*poly[0])
    for q in poly[1:]: ctx.line_to(*q)
    ctx.close_path(); rgb(ctx, LAND); ctx.fill()
    ctx.save(); ctx.translate(560, 730); ctx.scale(1.3, 1); ctx.arc(0, 0, 70, 0, 6.283); ctx.restore(); rgb(ctx, LAND); ctx.fill()
    draw_text(ctx, "CHINA", 640, 300, 46, (0.50, 0.44, 0.30), ARCHIVO)
    draw_text(ctx, "Hainan", 560, 735, 30, INK, RUBIK)
    ctx.restore()
    pin(ctx, 560, 700); pin(ctx, 850, 440)
    string(ctx, 560, 700, 850, 440, ease(prog(t, T * 0.45, T * 0.65)))
    tag(ctx, "Hong Kong", 900, 520, t, T * 0.6, size=36)
    tag(ctx, "8 de marzo de 1918", 760, 110, t, 0.4, size=44)
    POON.draw(ctx, 1560, 900, 0.75, t, "neutral", look=(-1, 0))
    sticker(ctx, "aprende a ser marinero", 1500, 330, t, T * 0.7, style="orange", size=50, rot=0.03)

def s06(ctx, t, T):
    bg_plain(ctx, t * 6, 0, (0.22, 0.20, 0.26)); spotlight(ctx, 960, 0, width=1000, alpha=0.15)
    calendar_ = [("1937", "Japón invade gran parte de China"), ("1939", "empieza la Segunda Guerra Mundial")]
    for i, (y, txt) in enumerate(calendar_):
        t0 = 0.4 + i * T * 0.3
        card_text(ctx, 520, 330 + i * 260, y, t, t0, w=260, size=70, col=MUSTARD)
        if t > t0 + 0.2: draw_text(ctx, txt, 1130, 330 + i * 260, 44, PAPER, RUBIK)
    freighter(ctx, 1000, 930, 0.45, smoke=1.0, t=t)
    POON.draw(ctx, 1650, 1000, 0.55, t, "determined", look=(-1, 0))
    sticker(ctx, "lejos de la guerra", 400, 900, t, T * 0.7, style="orange", size=56, rot=-0.04)

def s07(ctx, t, T):
    sky(ctx, (0.80, 0.88, 0.95), (0.95, 0.95, 0.92), 640); ocean(ctx, t, 640, rough=0.4)
    freighter(ctx, 700, 560, 0.85, smoke=1.0, t=t)
    ctx.rectangle(1080, 600, 840, 480); rgb(ctx, (0.85, 0.78, 0.62)); ctx.fill()
    ctx.rectangle(1080, 600, 840, 16); rgb(ctx, WOOD_D); ctx.fill()
    rrect(ctx, 1300, 760, 440, 40, 8); rgb(ctx, WOOD); ctx.fill()
    for k in range(3): ctx.arc(1360 + k * 140, 752, 34, math.pi, 0); rgb(ctx, PAPER); ctx.fill()
    POON.draw(ctx, 1550 + 30 * math.sin(t * 0.8), 860, 0.75, t, "happy", look=(-1, 0), arm_l=60, arm_r=-60)
    CREW1.draw(ctx, 1220, 890, 0.62, t, "neutral", look=(1, 0))
    tag(ctx, "SS Benlomond · 1922", 700, 120, t, 0.4, size=44)
    sticker(ctx, "segundo camarero", 1500, 230, t, T * 0.45, style="orange", size=64, rot=0.03)

def s08(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    cape, sinkp, para, bel = atlantic_map(ctx, t, route=ease(prog(t, 0.8, T * 0.6)) * 0.999, plan=ease(prog(t, T * 0.6, T * 0.8)), sink=False)
    tag(ctx, "Ciudad del Cabo", cape[0] - 60, cape[1] + 60, t, 0.4, size=32)
    tag(ctx, "Paramaribo, Surinam", para[0] + 130, para[1] - 50, t, T * 0.75, size=30)
    tag(ctx, "noviembre de 1942", 960, 70, t, 0.3, size=40)
    sticker(ctx, "→ Nueva York", 380, 220, t, T * 0.85, style="orange", size=48, rot=-0.04)

def s09(ctx, t, T):
    sky(ctx, (0.62, 0.70, 0.80), (0.88, 0.90, 0.90), 600); ocean(ctx, t, 600, rough=1.2)
    freighter(ctx, lerp(1500, 1200, prog(t, 0, T)), 560, 0.45, smoke=1.0, t=t)
    periscope(ctx, 520, 860, 1.2, t)
    tag(ctx, "submarinos alemanes en el Atlántico", 700, 120, t, T * 0.5, size=38)
    sticker(ctx, "sin escolta", 1300, 300, t, 0.6, style="orange", size=72, rot=0.03)

def s10(ctx, t, T):
    sky(ctx, (0.45, 0.42, 0.50), (0.85, 0.65, 0.55), 560); ocean(ctx, t, 560, (0.20, 0.32, 0.45), (0.06, 0.12, 0.20))
    freighter(ctx, 1300, 520, 0.6, smoke=1.0, t=t)
    for k, (sx, sy) in enumerate(((260, 1040), (420, 1060))):
        p = ease(prog(t, 0.6 + k * 0.4, T * 0.8))
        ex, ey = lerp(sx, 1200 + k * 120, p), lerp(sy, 600, p)
        ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_line_width(10 - 4 * p); rgb(ctx, PAPER, 0.55); ctx.stroke()
    tag(ctx, "23 de noviembre de 1942", 520, 110, t, 0.3, size=44)
    tag(ctx, "cerca del ecuador · ~400 km de Brasil", 560, 200, t, 0.7, size=34)
    sticker(ctx, "2 torpedos", 1500, 900, t, T * 0.45, style="orange", size=72, rot=0.03)
    tag(ctx, "submarino U-172", 1500, 1010, t, T * 0.55, size=32)

def s11(ctx, t, T):
    sky(ctx, (0.40, 0.40, 0.46), (0.75, 0.62, 0.55), 560); ocean(ctx, t, 560, (0.18, 0.28, 0.40), (0.05, 0.10, 0.18))
    p = ease(prog(t, 0.2, T * 0.6))
    ctx.save(); ctx.rectangle(0, 0, W, 600); ctx.clip()
    ctx.save(); ctx.translate(1300, 520 + 260 * p); ctx.rotate(-0.35 * p); freighter(ctx, 0, 0, 0.55); ctx.restore()
    ctx.restore()
    swimmer(ctx, POON, 560, 840, 1.1, t, "scared", look=(1, -0.2))
    counter_box(ctx, 1500, 860, "~2 min", "y el barco desapareció", t, T * 0.3, w=480)
    sticker(ctx, "un solo sobreviviente", 560, 150, t, T * 0.65, style="orange", size=60, rot=-0.03)

def s12(ctx, t, T):
    sky(ctx, (0.55, 0.62, 0.72), (0.85, 0.85, 0.85), 560); ocean(ctx, t, 560, rough=1.3)
    for k in range(6):
        ctx.save(); ctx.translate(200 + k * 290, 640 + 40 * (k % 2)); ctx.rotate(k * 0.7); ctx.rectangle(-60, -10, 120, 20); rgb(ctx, PLANK_D); ctx.fill(); ctx.restore()
    p = ease(prog(t, 0.3, T * 0.8))
    raft_draw(ctx, 1400, 800, 0.8, t, rough=1.0, stuff=False)
    swimmer(ctx, POON, lerp(400, 1040, p), 860, 1.0, t, "determined", look=(1, 0))
    counter_box(ctx, 480, 200, "~2 horas", "en el agua", t, 0.4, w=420)
    sticker(ctx, "una balsa vacía", 1400, 400, t, T * 0.5, style="orange", size=64, rot=0.03)

def s13(ctx, t, T):
    sky(ctx, (0.62, 0.72, 0.82), (0.90, 0.92, 0.92), 560); ocean(ctx, t, 560)
    p = ease(prog(t, T * 0.3, T * 0.95))
    on_raft(ctx, t, lerp(560, 400, p), 840, 0.75, [(POON, 0, "scared", (1, -0.1), 140, -20)], rough=0.8, stuff=False)
    ox = lerp(1300, 1650, p); oy = lerp(640, 600, p); s2 = lerp(0.42, 0.30, p)
    on_raft(ctx, t + 1, ox, oy, s2, [(CREW1, -150, "shout", (-1, 0), 150, -20), (CREW2, -50, "neutral", (-1, 0), 20, -150), (CAPT, 60, "neutral", (-1, 0), 20, -20), (CREW1, 160, "shout", (-1, 0), 150, -150)], rough=0.8, canopy=False, stuff=False)
    if t > T * 0.3:
        ctx.move_to(lerp(560, 400, p) + 260, 760); ctx.line_to(ox - 130, oy - 20); ctx.set_dash([12, 12]); ctx.set_line_width(4); rgb(ctx, PAPER, 0.7); ctx.stroke(); ctx.set_dash([])
    sticker(ctx, "sin remos", 960, 200, t, T * 0.45, style="orange", size=72, rot=-0.03)

def s14(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1100, alpha=0.18)
    raft_draw(ctx, 600, 700, 1.05, t, rough=0.1)
    measure(ctx, 600 - 1.05 * 260, 820, 600 + 1.05 * 260, 820, "~2,4 m", t, 0.4)
    callout(ctx, 600, 300, 300, 160, "techo de lona", t, 1.0, size=36)
    items = [("bidón de agua ~40 L", (0.45, 0.75, 0.95)), ("galletas", PAPER), ("chocolate", PAPER), ("azúcar", PAPER), ("jugo de lima", PAPER), ("bengalas", PAPER), ("linterna", PAPER)]
    for i, (it, col) in enumerate(items):
        tag(ctx, it, 1460, 190 + i * 112, t, T * 0.3 + i * T * 0.07, size=38, rot=(-0.04 if i % 2 else 0.03))
    jug(ctx, 1080, 560, 0.7, 1.0)

def s15(ctx, t, T):
    day_sea(ctx, t, 620, (400, 200))
    on_raft(ctx, t, 760, 860, 0.85, [(POON, 0, "neutral", (1, 0.2), 40, -60)], rough=0.6)
    n = 1 + int(8 * prog(t, 0.6, T * 0.9))
    rope_knots(ctx, 1150, 420, 600, n, t)
    daycount(ctx, n, t, 0.3)
    sticker(ctx, "un nudo por día", 1450, 600, t, T * 0.4, style="orange", size=64, rot=0.03)

def s16(ctx, t, T):
    day_sea(ctx, t, 600, (1600, 160))
    freighter(ctx, lerp(1700, 1250, ease(prog(t, 0, T * 0.7))), 560, 0.7, flip=True, smoke=1.0, t=t)
    wave = 150 + 25 * math.sin(t * 7)
    on_raft(ctx, t, 560, 880, 0.9, [(POON, 0, "shout", (1, -0.3), wave, -wave)], rough=0.7)
    sticker(ctx, "¡lo vieron!", 1300, 860, t, T * 0.6, style="orange", size=72, rot=0.03)

def s17(ctx, t, T):
    day_sea(ctx, t, 600, (1600, 160))
    freighter(ctx, lerp(1250, 2300, ease(prog(t, 0.2, T * 0.9))), 560, lerp(0.7, 0.5, prog(t, 0, T)), flip=True, smoke=1.0, t=t)
    on_raft(ctx, t, 560, 880, 0.9, [(POON, 0, "sad", (1, 0), 20, -20)], rough=0.7)
    bubble(ctx, 560, 280, "¿me confundieron\ncon un japonés?", t, T * 0.25, w=640, size=46)
    sticker(ctx, "siguió de largo", 1350, 860, t, T * 0.55, style="orange", size=66, rot=0.03)

def s18(ctx, t, T):
    sky(ctx, (0.55, 0.62, 0.72), (0.88, 0.88, 0.86), 600); ocean(ctx, t, 600, rough=0.9)
    p = ease(prog(t, 0.2, T * 0.45)); q = ease(prog(t, T * 0.7, T))
    ctx.save(); ctx.rectangle(0, 0, W, 640); ctx.clip()
    uboat(ctx, lerp(1250, 1900, q), lerp(760, 600, p), 0.75, t)
    ctx.restore()
    on_raft(ctx, t, 520, 880, 0.85, [(POON, 0, "scared", (1, -0.1), 20, -20)], rough=0.7)
    tag(ctx, "submarino alemán", 1250, 300, t, T * 0.3, size=40)
    sticker(ctx, "y se fueron", 1350, 900, t, T * 0.7, style="orange", size=70, rot=0.03)

def s19(ctx, t, T):
    hot_sea(ctx, t, 640)
    on_raft(ctx, t, 960, 880, 0.85, [(POON_R, 0, "sad", (0, 0.3), 20, -20)], rough=0.4)
    tin(ctx, 420, 470, 0.9, "galletas", empty=t > T * 0.3)
    jug(ctx, 1500, 470, 0.9, level=max(0.0, 1 - prog(t, T * 0.4, T * 0.75)))
    daycount(ctx, int(lerp(55, 70, prog(t, 0, T))), t, 0.2, label="aproximado")
    sticker(ctx, "sin comida ni agua", 960, 150, t, T * 0.75, style="orange", size=64, rot=-0.03)

def s20(ctx, t, T):
    sky(ctx, (0.40, 0.45, 0.52), (0.70, 0.74, 0.78), 620); ocean(ctx, t, 620, (0.20, 0.36, 0.48), (0.08, 0.16, 0.24))
    rain(ctx, t, 140, 0.35)
    on_raft(ctx, t, 760, 880, 0.9, [(POON_R, -60, "happy", (0, -0.4), 160, -160)], rough=0.6)
    ctx.save(); ctx.translate(1350, 560)
    ctx.move_to(-180, -140); ctx.curve_to(-60, -20, 60, -20, 180, -140); ctx.line_to(30, 40); ctx.line_to(-30, 40); ctx.close_path()
    rgb(ctx, JACKET); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke(); ctx.restore()
    for k in range(4):
        yy = 620 + ((t * 300 + k * 60) % 240)
        ctx.arc(1350, yy, 8, 0, 6.283); rgb(ctx, (0.55, 0.80, 0.98)); ctx.fill()
    jug(ctx, 1350, 960, 0.7, level=0.2 + 0.4 * prog(t, 0, T))
    sticker(ctx, "lona del chaleco", 1350, 230, t, T * 0.35, style="orange", size=60, rot=0.03)

def s21(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1200, alpha=0.18)
    flashlight(ctx, 380, 420, 1.3, -0.1)
    p = ease(prog(t, T * 0.25, T * 0.55))
    ctx.move_to(560, 420); ctx.line_to(740, 420); ctx.set_line_width(6); rgb(ctx, PAPER, 0.6 * min(1, p * 3)); ctx.stroke()
    spring(ctx, 960, 420, 1.3, p)
    if t > T * 0.55: hook(ctx, 1450, 420, 1.6)
    ctx.move_to(300, 800)
    for k in range(60): ctx.line_to(300 + k * 14, 800 + 8 * math.sin(k * 0.9 + t))
    ctx.set_line_width(12); rgb(ctx, (0.82, 0.68, 0.42)); ctx.stroke()
    q = ease(prog(t, T * 0.5, T * 0.8))
    for j in range(3):
        ctx.move_to(1140, 800)
        for k in range(30): ctx.line_to(1140 + k * 18, 800 + (j - 1) * 40 * q + 4 * math.sin(k + j))
        ctx.set_line_width(4); rgb(ctx, (0.82, 0.68, 0.42)); ctx.stroke()
    tag(ctx, "cuerda de cáñamo → hilo", 960, 920, t, T * 0.55, size=36)
    sticker(ctx, "resorte de linterna", 960, 150, t, 0.5, style="orange", size=62, rot=-0.03)

def s22(ctx, t, T):
    sky(ctx, SKYB, (0.90, 0.95, 0.98), 340); sun(ctx, 1600, 120, 60)
    g = cairo.LinearGradient(0, 340, 0, H); g.add_color_stop_rgb(0, 0.18, 0.46, 0.66); g.add_color_stop_rgb(1, 0.04, 0.14, 0.28); ctx.set_source(g); ctx.rectangle(0, 340, W, H - 340); ctx.fill()
    on_raft(ctx, t, 520, 330, 0.6, [(POON_R, 40, "determined", (1, 0.4), 30, -90)], rough=0.3)
    hx, hy = 900, 700 + 20 * math.sin(t)
    ctx.move_to(640, 300); ctx.line_to(hx, hy - 60); ctx.set_line_width(3); rgb(ctx, PAPER, 0.8); ctx.stroke()
    hook(ctx, hx, hy, 0.6)
    fish_draw(ctx, lerp(1500, 1050, ease(prog(t, 0.3, T * 0.5))), 720, 0.6, col=(0.80, 0.75, 0.40))
    fish_draw(ctx, lerp(1900, 1350, ease(prog(t, T * 0.4, T * 0.7))), 880, 1.1, col=(0.50, 0.58, 0.68))
    if t > T * 0.65:
        nail(ctx, 1450, 480, 1.2, 0.1)
        tag(ctx, "un clavo de la balsa", 1450, 560, t, T * 0.65, size=34)
    sticker(ctx, "pez pequeño → pez grande", 1300, 1000, t, T * 0.4, style="orange", size=50, rot=0.02)

def s23(ctx, t, T):
    hot_sea(ctx, t, 640)
    on_raft(ctx, t, 860, 900, 0.95, [(POON_R, -90, "neutral", (1, -0.2), 30, -120)], rough=0.4)
    lx1, lx2, ly = 700, 1200, 560 + 7 * 0.4 * math.sin(t * 1.6)
    ctx.move_to(lx1, ly); ctx.curve_to(850, ly + 40, 1050, ly + 40, lx2, ly); ctx.set_line_width(4); rgb(ctx, (0.82, 0.68, 0.42)); ctx.stroke()
    for k in range(6):
        f = (k + 0.5) / 6; xx = lerp(lx1, lx2, f); yy = ly + 30 * math.sin(f * math.pi)
        ctx.save(); ctx.translate(xx, yy); ctx.rotate(0.15 * math.sin(t * 2 + k))
        rrect(ctx, -14, 0, 28, 80, 8); rgb(ctx, (0.85, 0.55, 0.45)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke(); ctx.restore()
    sticker(ctx, "secado al sol", 1500, 260, t, T * 0.4, style="orange", size=64, rot=0.03)

def s24(ctx, t, T):
    day_sea(ctx, t, 620, (300, 170))
    on_raft(ctx, t, 900, 880, 0.95, [(POON_R, -120, "determined", (1, -0.3), 40, -60)], rough=0.4)
    ctx.save(); ctx.translate(1060, 830); ctx.scale(1, 0.4)
    for k in range(7): ctx.arc(-40 + k * 14, 0, 30, 0, 6.283); rgb(ctx, (0.35, 0.50, 0.25)); ctx.fill()
    ctx.restore()
    p = ease(prog(t, 0.3, T * 0.6))
    bird_draw(ctx, lerp(1700, 1070, p), lerp(250, 780, p), 0.55, t, flap=p < 0.98)
    tag(ctx, "nido de algas y pescado", 1500, 620, t, T * 0.3, size=36)
    sticker(ctx, "gaviotas", 600, 200, t, T * 0.55, style="orange", size=72, rot=-0.03)

def s25(ctx, t, T):
    day_sea(ctx, t, 600, (1600, 170))
    for k in range(3):
        a = t * 0.5 + k * 2.1
        shark(ctx, 960 + 650 * math.cos(a), 820 + 80 * math.sin(a), 0.9, t, fin_only=True, flip=math.sin(a) < 0)
    on_raft(ctx, t, 960, 860, 0.85, [(POON_R, 0, "determined", (0, 0.3), 60 + 15 * math.sin(t * 5), -60 - 15 * math.sin(t * 5))], rough=0.5)
    tag(ctx, "cuerda trenzada · manos envueltas en tela", 960, 110, t, T * 0.35, size=36)
    sticker(ctx, "tiburones", 1500, 300, t, 0.5, style="orange", size=76, rot=0.03)

def s26(ctx, t, T):
    sky(ctx, (0.58, 0.66, 0.76), (0.88, 0.90, 0.90), 600); ocean(ctx, t, 600, rough=1.2)
    shake = 6 * math.sin(t * 15) if T * 0.3 < t < T * 0.6 else 0
    raft_draw(ctx, 960 + shake, 860, 1.1, t, rough=0.8)
    shark(ctx, 1080 + shake, 780, 0.75, t * 2 if t < T * 0.6 else 0, rot=0.1 * math.sin(t * 8) if t < T * 0.6 else 0.05)
    up = T * 0.3 < t < T * 0.6 and math.sin(t * 6) > 0
    ctx.save(); ctx.rectangle(0, 0, W, 860 - 10); ctx.clip()
    POON_R.draw(ctx, 680 + shake, 790, 0.68, t, "shout" if t < T * 0.6 else "determined", look=(1, 0.2), arm_l=170 if up else 120, arm_r=-170 if up else -120)
    ctx.restore()
    if t > T * 0.25: jug(ctx, 680 + shake, 560 if up else 600, 0.45, 0.5)
    sticker(ctx, "lo venció", 1500, 260, t, T * 0.62, style="orange", size=76, rot=0.03)
    tag(ctx, "comida para varios días", 500, 200, t, T * 0.72, size=36)

def s27(ctx, t, T):
    day_sea(ctx, t, 560, (1600, 150))
    raft_draw(ctx, 760, 760, 0.75, t, rough=0.4)
    a = t * 0.6
    sx, sy = 760 + 520 * math.cos(a), 900 + 60 * math.sin(a)
    ctx.move_to(760, 780); ctx.curve_to(760, 900, sx, sy - 40, sx, sy); ctx.set_line_width(5); rgb(ctx, (0.82, 0.68, 0.42)); ctx.stroke()
    swimmer(ctx, POON_R, sx, sy, 0.8, t, "determined", look=(math.cos(a + 1.5), 0))
    tag(ctx, "1 o 2 veces al día, según contó", 1450, 300, t, T * 0.35, size=34)
    sticker(ctx, "atado a la balsa", 600, 200, t, T * 0.25, style="orange", size=66, rot=-0.03)

def s28(ctx, t, T):
    night_sea(ctx, t, 680, moon=True)
    on_raft(ctx, t, 600, 900, 0.8, [(POON_R, 0, "neutral", (1, -0.6), 20, -20)], rough=0.4)
    rope_knots(ctx, 1000, 520, 760, 40, t * 0.3, col=(0.70, 0.58, 0.36))
    moon_row(ctx, 1100, 760, 4, t, T * 0.4)
    tag(ctx, "cada luna llena = 1 mes", 1250, 860, t, T * 0.55, size=36)
    sticker(ctx, "demasiados nudos", 1380, 380, t, T * 0.15, style="orange", size=56, rot=0.03)

def s29(ctx, t, T):
    day_sea(ctx, t, 620, (1650, 160))
    p = ease(prog(t, 0.2, T * 0.5))
    patrol_plane(ctx, lerp(2200, 1150, p), lerp(160, 330, p), 0.8, 0.08 * (1 - p))
    bp = prog(t, T * 0.5, T * 0.75)
    if bp > 0:
        buoy(ctx, 1150 - 120 * bp, lerp(360, 760, ease(bp)), 0.9, t)
    wave = 150 + 25 * math.sin(t * 7)
    on_raft(ctx, t, 520, 880, 0.85, [(POON_R, 0, "happy", (1, -0.5), wave, -wave)], rough=0.6)
    tag(ctx, "Marina de los Estados Unidos", 960, 90, t, 0.6, size=38)
    sticker(ctx, "boya marcadora", 1500, 600, t, T * 0.7, style="orange", size=60, rot=0.03)

def s30(ctx, t, T):
    storm_sea(ctx, t); rain(ctx, t, 140, 0.35)
    p = ease(prog(t, 0.2, T * 0.9))
    buoy(ctx, lerp(1300, 1700, p), 640, 0.6, t)
    on_raft(ctx, t, lerp(700, 300, p), 860, 0.8, [(POON_R, 0, "scared", (1, -0.1), 120, -120)], rough=3.0)
    sticker(ctx, "perdido otra vez", 1100, 200, t, T * 0.55, style="orange", size=72, rot=-0.03)

def s31(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    cape, sinkp, para, bel = atlantic_map(ctx, t, route=1.0, drift=ease(prog(t, 0.6, T * 0.8)))
    ctx.move_to(sinkp[0], sinkp[1] + 20); ctx.line_to(sinkp[0], sinkp[1] + 75); ctx.set_line_width(4); ctx.set_dash([6, 6]); rgb(ctx, INK, 0.7); ctx.stroke(); ctx.set_dash([])
    tag(ctx, "~400 km", sinkp[0] + 90, sinkp[1] + 50, t, 0.5, size=30)
    tag(ctx, "Pará", bel[0] - 40, bel[1] + 60, t, T * 0.8, size=32)
    counter_box(ctx, 1250, 620, "+1.200 km", "a la deriva hacia el oeste", t, T * 0.6, w=520)

def s32(ctx, t, T):
    g = prog(t, 0.3, T * 0.8)
    sky(ctx, SKYB, (0.92, 0.96, 0.98), 560); sun(ctx, 1500, 160, 80)
    c1 = lerp_c((0.10, 0.25, 0.48), (0.25, 0.58, 0.55), g); c2 = lerp_c((0.03, 0.09, 0.22), (0.14, 0.38, 0.35), g)
    ocean(ctx, t, 560, c1, c2)
    for k in range(int(1 + 4 * g)): bird_draw(ctx, 300 + k * 260, 200 + 40 * math.sin(t + k), 0.3, t + k)
    on_raft(ctx, t, 960, 880, 0.85, [(POON_R, 0, "surprised", (0, 0.5), 20, -20)], rough=0.4)
    tag(ctx, "abril de 1943", 400, 110, t, 0.3, size=44)
    sticker(ctx, "agua más clara", 1500, 600, t, T * 0.5, style="orange", size=64, rot=0.03)

def s33(ctx, t, T):
    coast_sea(ctx, t, 560, green=0.7)
    p = ease(prog(t, 0.2, T * 0.7))
    fishing_boat(ctx, t, lerp(300, 820, p), 840, 0.85, [(PES1, -160, "happy", (1, 0), 20, -20), (PES2, 0, "neutral", (1, 0), 40, -140), (PES3, 160, "surprised", (1, 0), 140, -30)])
    on_raft(ctx, t, 1450, 850, 0.9, [(POON_R, -40, "happy" if p > 0.9 else "shout", (-1, -0.2), 150, -60)], rough=0.5)
    tag(ctx, "5 de abril de 1943", 420, 110, t, 0.3, size=44)
    tag(ctx, "a ~16 km de la costa de Pará", 470, 200, t, 0.7, size=36)
    sticker(ctx, "3 pescadores", 1450, 300, t, T * 0.5, style="orange", size=66, rot=0.03)

def s34(ctx, t, T):
    rgb(ctx, (0.90, 0.92, 0.88)); ctx.paint()
    ctx.rectangle(0, 760, W, 320); rgb(ctx, (0.75, 0.78, 0.72)); ctx.fill()
    rrect(ctx, 1150, 150, 500, 340, 12); rgb(ctx, WOOD_D); ctx.fill(); rrect(ctx, 1170, 170, 460, 300, 8); rgb(ctx, SKYB); ctx.fill()
    ctx.save(); rrect(ctx, 1170, 170, 460, 300, 8); ctx.clip(); palm(ctx, 1350, 470, 180, t, 0.7); palm(ctx, 1520, 470, 140, t, 0.6); ctx.restore()
    rrect(ctx, 300, 640, 820, 90, 14); rgb(ctx, PAPER); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(320, 730, 20, 150); ctx.rectangle(1080, 730, 20, 150); rgb(ctx, GRAY); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, W, 660); ctx.clip()
    POON_R.draw(ctx, 560, 640, 0.7, t, "eyes_closed" if (t % 4) < 1.2 else "neutral", look=(1, -0.3), arm_l=20, arm_r=-20)
    ctx.restore()
    DOC.draw(ctx, 1300, 860, 0.68, t, "surprised", look=(-1, 0), arm_l=30, arm_r=-110)
    NURSE.draw(ctx, 1600, 860, 0.62, t, "happy", look=(-1, 0))
    tag(ctx, "Belém, Brasil", 400, 110, t, 0.3, size=44)
    counter_box(ctx, 700, 330, "-9 kg", "pero vivo", t, T * 0.45, w=380)
    sticker(ctx, "vivo", 1500, 980, t, T * 0.7, style="orange", size=72, rot=0.03)

def s35(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    newspaper_like(ctx, 420, 560, "¡133 DÍAS!", t, T * 0.35, -0.10)
    newspaper_like(ctx, 1500, 560, "SOBREVIVIÓ", t, T * 0.55, 0.08)
    DOC.draw(ctx, 860, 880, 0.72, t, "surprised", look=(1, 0))
    Char("doc2", outfit=(0.96, 0.96, 0.96), hair=HAIR_GRAY, style="short", skirt=False).draw(ctx, 1080, 880, 0.72, t, "surprised", look=(-1, 0))
    stamp(ctx, "CONFIRMADO", 960, 220, t, T * 0.5, size=80, rot=-0.06, color=RED)

def s36(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 700, 0, width=900, alpha=0.2)
    medal(ctx, 640, 560, 1.4 * pop(t, 0.3), t)
    tag(ctx, "Medalla del Imperio Británico", 640, 960, t, 0.8, size=42)
    tag(ctx, "Jorge VI · 1943", 640, 90, t, 0.5, size=40)
    rrect(ctx, 1200, 330, 520, 380, 14); rgb(ctx, (0.25, 0.32, 0.50)); ctx.fill()
    if t > T * 0.5:
        sc = pop(t, T * 0.5)
        ctx.save(); ctx.translate(1460, 520); ctx.rotate(0.05); ctx.scale(sc, sc)
        rrect(ctx, -230, -170, 460, 340, 14); rgb(ctx, (0.20, 0.30, 0.48)); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, INK); ctx.stroke()
        draw_text(ctx, "MANUAL DE", 0, -60, 46, PAPER, ARCHIVO); draw_text(ctx, "SUPERVIVENCIA", 0, 0, 46, PAPER, ARCHIVO); draw_text(ctx, "en el mar", 0, 70, 38, YEL, RUBIK)
        ctx.restore()
    sticker(ctx, "valor · fortaleza · ingenio", 1460, 860, t, T * 0.3, style="orange", size=48, rot=0.02)

def s37(ctx, t, T):
    sky(ctx, (0.65, 0.78, 0.92), (0.92, 0.94, 0.95), 760)
    for i in range(9): building(floors=6 + (i * 5) % 7, cols=3 + i % 2, color=[GRAY, (0.50, 0.55, 0.65), (0.60, 0.58, 0.55)][i % 3], lit_seed=i).blit(ctx, 120 + i * 220, 760, scale=1.0)
    ctx.rectangle(0, 760, W, 320); rgb(ctx, (0.55, 0.56, 0.60)); ctx.fill()
    Char("poon_s", outfit=(0.25, 0.28, 0.40), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False).draw(ctx, 520, 900, 0.85, t, "neutral", look=(1, -0.2))
    bubble(ctx, 1200, 400, "Espero que nadie tenga\nque romper nunca\nese récord.", t, T * 0.45, w=900, size=52)
    tag(ctx, "Nueva York · julio de 1943", 520, 110, t, 0.3, size=44)
    stamp(ctx, "RÉCORD", 1450, 860, t, T * 0.25, size=80, rot=-0.08, color=RED)

def s38(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    sc = pop(t, 0.3)
    ctx.save(); ctx.translate(760, 560); ctx.rotate(-0.03); ctx.scale(sc, sc)
    rrect(ctx, -380 + 8, -300 + 10, 760, 600, 10); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -380, -300, 760, 600, 10); rgb(ctx, CREAM); ctx.fill()
    draw_text(ctx, "INMIGRACIÓN", 0, -220, 54, INK, ARCHIVO)
    for k in range(6): ctx.rectangle(-300, -120 + k * 50, 600 if k % 2 else 420, 14); rgb(ctx, GRAY, 0.6); ctx.fill()
    ctx.restore()
    stamp(ctx, "CUPO LLENO", 760, 640, t, T * 0.2, size=70, rot=-0.10, color=(0.45, 0.45, 0.50) if t > T * 0.55 else RED)
    stamp(ctx, "PERMISO ESPECIAL", 820, 420, t, T * 0.55, size=56, rot=0.06, color=GREEN)
    tag(ctx, "senador Warren Magnuson", 1500, 300, t, T * 0.45, size=36)
    card_text(ctx, 1500, 700, "1952: ciudadano", t, T * 0.75, w=520, size=50, col=MUSTARD)

def s39(ctx, t, T):
    day_sea(ctx, t, 640, (300, 180))
    freighter(ctx, 1250, 600, 0.75, smoke=0.7, t=t)
    POON_V.draw(ctx, 520, 900, 0.8, t, "happy", look=(1, -0.1), arm_l=40, arm_r=-80)
    tag(ctx, "United States Lines", 1250, 120, t, 0.4, size=40)
    card_text(ctx, 1250, 860, "1983: jefe de camareros", t, T * 0.35, w=640, size=46, col=PAPER)
    tag(ctx, "Brooklyn, Nueva York · 1991", 520, 220, t, T * 0.7, size=36)
    sticker(ctx, "volvió al mar", 1600, 330, t, T * 0.15, style="orange", size=60, rot=0.03)

def s40(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1300, alpha=0.15)
    raft_draw(ctx, 520, 620, 0.8, t, rough=0.3)
    boat_draw(ctx, 1420, 600, 0.75, t, rough=0.3)
    card_text(ctx, 520, 850, "balsa · 133 días", t, 0.5, w=520, size=46, col=MUSTARD)
    card_text(ctx, 1420, 850, "lancha · 438 días", t, 1.0, w=520, size=46, col=PAPER)
    tag(ctx, "Poon Lim · 1943", 520, 260, t, 0.3, size=36)
    tag(ctx, "Alvarenga · 2014", 1420, 260, t, 0.8, size=36)
    sticker(ctx, "récord en balsa", 960, 1000, t, T * 0.5, style="orange", size=60)

def s41(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1300, alpha=0.18)
    for i, x in enumerate((420, 960, 1500)):
        sc = pop(t, T * 0.35 + i * 0.5)
        if t < T * 0.35 + i * 0.5: continue
        ctx.save(); ctx.translate(x, 540); ctx.scale(sc, sc)
        rrect(ctx, -220, -220, 440, 440, 24); rgb(ctx, PAPER); ctx.fill()
        ctx.restore()
        if i == 0: spring(ctx, x - 10, 520, 1.1 * sc, 0.0)
        if i == 1: nail(ctx, x - 60, 520, 1.6 * sc, -0.3)
        if i == 2:
            ctx.save(); ctx.translate(x, 520); ctx.scale(sc, sc); ctx.move_to(-150, -110); ctx.curve_to(-50, 0, 50, 0, 150, -110); ctx.line_to(30, 80); ctx.line_to(-30, 80); ctx.close_path(); rgb(ctx, JACKET); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke(); ctx.restore()
        draw_text(ctx, ["un resorte", "un clavo", "una lona"][i], x, 700, 46, INK, LILITA)
    sticker(ctx, "lo más pequeño", 960, 150, t, 0.4, style="orange", size=70, rot=-0.03)

def s42(ctx, t, T):
    s01(ctx, t, T * 1.4)
    daycount(ctx, 133, t, 0.4, x=1720, y=420)

def s43(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    POON_R.draw(ctx, 960, 830, 0.8, t, "neutral", look=(0, -0.2))
    for i, (w, x, y) in enumerate((("la sed", 420, 330), ("el hambre", 1500, 330), ("la soledad", 420, 640), ("el barco", 1500, 640))):
        card_text(ctx, x, y, w, t, 0.5 + i * 0.4, w=400, size=54)
    sticker(ctx, "te leo en los comentarios", 960, 120, t, T * 0.5, style="orange", size=56)

def s44(ctx, t, T):
    sky(ctx, (0.98, 0.62, 0.35), (1.0, 0.88, 0.62), 640); sun(ctx, 960, 560, 110, (1.0, 0.80, 0.50))
    ocean(ctx, t, 640, (0.25, 0.40, 0.55), (0.08, 0.16, 0.28))
    on_raft(ctx, t, 960, 900, 0.75, [(POON, 0, "happy", (0, 0), 150, -150)], rough=0.4)
    for i, w in enumerate(("like", "suscríbete", "compártela")):
        card_box_simple(ctx, 400 + i * 560, 300, w, t, 0.4 + i * 0.4)
    sticker(ctx, "nos vemos en la próxima historia", 960, 1010, t, T * 0.5, style="orange", size=54)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 45)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
