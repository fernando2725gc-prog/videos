# Hachiko: el perro que esperó casi diez años (historia real, estilo papel recortado)
import sys, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from comun import *
from props import *
from chars import Char, HAIR_DARK, HAIR_BROWN, HAIR_GRAY

_spec = importlib.util.spec_from_file_location("alv_escenas", os.path.join(HERE, "..", "alvarenga", "escenas.py"))
AV = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(AV)
pop, sky, sun, stars, moon_disc = AV.pop, AV.sky, AV.sun, AV.stars, AV.moon_disc
counter_box, bubble, card_box_simple, newspaper_like = AV.counter_box, AV.bubble, AV.card_box_simple, AV.newspaper_like

ASKIN = (0.93, 0.78, 0.60)
COAT = (0.97, 0.93, 0.84); COAT_S = (0.86, 0.79, 0.66); COAT_D = (0.72, 0.62, 0.48)
BRONZE = (0.55, 0.40, 0.24); BRONZE_S = (0.42, 0.30, 0.17); BRONZE_D = (0.30, 0.21, 0.12)
DUSK_T = (0.98, 0.56, 0.36); DUSK_B = (1.0, 0.84, 0.60)
WOODW = (0.62, 0.42, 0.26); WOODW_D = (0.40, 0.26, 0.15); ROOF = (0.30, 0.33, 0.40); PLASTER = (0.93, 0.88, 0.76)
TRAIN = (0.36, 0.48, 0.36); TRAIN_D = (0.22, 0.32, 0.24)
SNOWC = (0.96, 0.97, 1.0)

UENO = Char("ueno", outfit=(0.22, 0.24, 0.30), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, glasses=True, beard=None)
UENO_H = Char("ueno_h", outfit=(0.22, 0.24, 0.30), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, glasses=True, hat=(0.30, 0.26, 0.22))
YAEKO = Char("yaeko", outfit=(0.62, 0.36, 0.42), hair=HAIR_DARK, style="bun", skin=ASKIN)
YAEKO_V = Char("yaeko_v", outfit=(0.30, 0.30, 0.40), hair=HAIR_GRAY, style="bun", skin=ASKIN)
KOBA = Char("koba", outfit=(0.36, 0.42, 0.52), hair=HAIR_DARK, style="short", skin=(0.86, 0.68, 0.48), skirt=False, cap=(0.30, 0.30, 0.34))
KOBA_W = Char("koba_w", outfit=(0.80, 0.72, 0.56), hair=HAIR_DARK, style="short", skin=(0.86, 0.68, 0.48), skirt=False)
SAITO = Char("saito", outfit=(0.34, 0.30, 0.26), hair=HAIR_GRAY, style="short", skin=ASKIN, skirt=False, glasses=True, hat=(0.20, 0.18, 0.16))
MASTER = Char("master", outfit=(0.14, 0.18, 0.30), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, cap=(0.12, 0.15, 0.26))
POLICE = Char("police", outfit=(0.10, 0.12, 0.20), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, cap=(0.08, 0.10, 0.18))
VENDOR = Char("vendor", outfit=(0.85, 0.82, 0.74), hair=HAIR_DARK, style="short", skin=(0.86, 0.68, 0.48), skirt=False, scarf=(0.75, 0.30, 0.25))
KID1 = Char("kid1", outfit=(0.20, 0.25, 0.40), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, cap=(0.15, 0.18, 0.30))
GIRL1 = Char("girl1", outfit=(0.20, 0.26, 0.45), hair=HAIR_DARK, style="long", skin=ASKIN)
GIRL2 = Char("girl2", outfit=(0.55, 0.25, 0.30), hair=HAIR_DARK, style="bun", skin=ASKIN)
PASS1 = Char("pass1", outfit=(0.45, 0.40, 0.34), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, hat=(0.30, 0.27, 0.22))
PASS2 = Char("pass2", outfit=(0.40, 0.48, 0.58), hair=HAIR_DARK, style="bun", skin=ASKIN)
PASS3 = Char("pass3", outfit=(0.28, 0.30, 0.34), hair=HAIR_GRAY, style="short", skin=ASKIN, skirt=False, hat=(0.16, 0.16, 0.18))
HELEN = Char("helen", outfit=(0.55, 0.60, 0.72), hair=HAIR_GRAY, style="bun", skin=(0.96, 0.84, 0.74), hat=(0.30, 0.32, 0.45))
SCI1 = Char("sci1", outfit=(0.96, 0.96, 0.96), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False, glasses=True)
SCI2 = Char("sci2", outfit=(0.96, 0.96, 0.96), hair=HAIR_DARK, style="long", skin=ASKIN)
SHIO = Char("shio", outfit=(0.30, 0.34, 0.42), hair=HAIR_GRAY, style="short", skin=ASKIN, skirt=False, glasses=True)
TOUR1 = Char("tour1", outfit=(0.95, 0.55, 0.30), hair=HAIR_BROWN, style="long", skin=(0.96, 0.82, 0.70))
TOUR2 = Char("tour2", outfit=(0.30, 0.60, 0.65), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False)

# ------------------------------------------------------------ el perro (akita, de perfil mirando a la derecha; y = suelo)
def _pal(bronze):
    return (BRONZE, BRONZE_S, BRONZE_D) if bronze else (COAT, COAT_S, COAT_D)

def _fill(ctx, col, lw=5):
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(lw); rgb(ctx, INK); ctx.stroke()

def _ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()

def _tail(ctx, x, y, r, c, cs, wag):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.12 * wag)
    ctx.new_path(); ctx.arc(0, 0, r, 0.6, 6.0); ctx.set_line_width(r * 0.75 + 10); rgb(ctx, INK); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, r, 0.6, 6.0); ctx.set_line_width(r * 0.75); rgb(ctx, c); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, r * 0.95, 3.3, 5.6); ctx.set_line_width(r * 0.25); rgb(ctx, cs); ctx.stroke()
    ctx.restore()

def _head(ctx, hx, hy, rot, c, cs, cd, t, droop, eyes, mouth, collar, blink=True):
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(rot); ctx.scale(1.15, 1.15)
    # oreja de atrás
    ctx.new_path(); ctx.move_to(-38, -30); ctx.line_to(-20, -92); ctx.line_to(4, -40); ctx.close_path(); _fill(ctx, cs, 4)
    # cráneo + hocico
    ctx.new_path(); ctx.arc(0, 0, 56, 0, 6.283); _fill(ctx, c)
    ctx.new_path(); ctx.move_to(20, -18); ctx.curve_to(70, -26, 100, -20, 108, -2); ctx.curve_to(110, 20, 92, 32, 60, 34); ctx.curve_to(36, 34, 20, 24, 14, 14); ctx.close_path(); _fill(ctx, c)
    ctx.arc(0, 0, 50, 0, 6.283); rgb(ctx, c); ctx.fill()
    # máscara más clara y mejilla
    _ell(ctx, 40, 18, 46, 20); rgb(ctx, PAPER, 0.55); ctx.fill()
    # nariz y boca
    _ell(ctx, 106, -6, 12, 10); rgb(ctx, INK); ctx.fill()
    ctx.set_line_width(4); rgb(ctx, INK)
    if mouth == "open":
        ctx.move_to(100, 14); ctx.curve_to(80, 30, 60, 30, 46, 22); ctx.stroke()
        ctx.move_to(70, 26); ctx.curve_to(74, 46, 92, 46, 92, 26); rgb(ctx, (0.88, 0.42, 0.45)); ctx.fill()
    elif eyes == "sad":
        ctx.move_to(104, 12); ctx.curve_to(90, 16, 66, 24, 50, 30); ctx.stroke()
    else:
        ctx.move_to(104, 10); ctx.curve_to(90, 22, 64, 24, 48, 18); ctx.stroke()
    # ojo
    if eyes == "closed" or (blink and (t * 0.7 + 0.3) % 3.3 < 0.12):
        ctx.move_to(18, -12); ctx.curve_to(26, -6, 36, -6, 44, -12); ctx.set_line_width(5); ctx.stroke()
    else:
        _ell(ctx, 32, -12, 10, 9); rgb(ctx, INK); ctx.fill()
        ctx.arc(35, -15, 3, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
        if eyes == "sad":
            ctx.move_to(14, -24); ctx.line_to(44, -34); ctx.set_line_width(6); rgb(ctx, cd); ctx.stroke()
            _ell(ctx, 30, 2, 5, 7); rgb(ctx, (0.55, 0.80, 0.98), 0.9); ctx.fill()
    # oreja de delante (la izquierda, que se cayó en 1929)
    ctx.save(); ctx.translate(-10, -38)
    if droop: ctx.rotate(0.9 * droop)
    ctx.new_path(); ctx.move_to(-26, 4); ctx.line_to(-6, -62); ctx.line_to(18, 2); ctx.close_path(); _fill(ctx, c, 4)
    ctx.move_to(-16, 0); ctx.line_to(-6, -44); ctx.line_to(8, 0); ctx.close_path(); rgb(ctx, cs); ctx.fill()
    ctx.restore()
    ctx.restore()
    if collar:
        ctx.save(); ctx.translate(hx - 30, hy + 50); ctx.rotate(0.5)
        rrect(ctx, -30, -10, 60, 20, 8); rgb(ctx, RED); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, INK); ctx.stroke()
        ctx.restore()

def dog(ctx, x, y, s, t, pose="sit", flip=False, look=0.0, droop=0.0, eyes="open", mouth="closed", wag=None,
        walk=0.0, bronze=False, collar=True, thin=0.0, alpha=1.0, blink=True, pal=None):
    """Hachiko. pose: sit / stand / walk / lie. look: giro de la cabeza (negativo = mira arriba)."""
    c, cs, cd = pal or _pal(bronze)
    if wag is None: wag = math.sin(t * 5)
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    ctx.push_group()
    br = 0 if bronze else 2.0 * math.sin(t * 2.2)  # respiración
    if pose == "sit":
        _tail(ctx, -112, -196 + br, 34, c, cs, wag)
        _ell(ctx, -58, -70, 86, 72); _fill(ctx, c)                   # anca
        ctx.new_path(); ctx.move_to(-130, -60); ctx.curve_to(-140, -150, -90, -210, -20, -238 + br)
        ctx.curve_to(40, -250, 80, -222, 84, -170); ctx.curve_to(88, -110, 70, -60, 60, -30); ctx.line_to(-80, -20); ctx.close_path(); _fill(ctx, c)
        _ell(ctx, -58, -70, 80, 66); rgb(ctx, c); ctx.fill()
        _ell(ctx, 52, -150, 28, 64, 0.15); rgb(ctx, PAPER, 0.45); ctx.fill()    # pecho claro
        _ell(ctx, -16, -8, 56, 15); _fill(ctx, cs, 4)                  # pata trasera
        for lx in (18, 56):                                           # patas delanteras
            rrect(ctx, lx - 15, -130, 30, 128, 14); _fill(ctx, c, 4)
            _ell(ctx, lx + 8, -6, 24, 11); _fill(ctx, c, 4)
        _head(ctx, 66, -262 + br, look, c, cs, cd, t, droop, eyes, mouth, collar, blink)
    elif pose in ("stand", "walk"):
        ph = walk * 7.0
        sw = (lambda k: 0.30 * math.sin(ph + k * math.pi)) if pose == "walk" else (lambda k: 0.0)
        legs = [(-100, 0, 0.0), (90, 1, 0.5)]
        for lx, k, off in ((-90, 1, 0), (100, 0, 0)):                  # patas de atrás (sombra)
            ctx.save(); ctx.translate(lx, -130); ctx.rotate(sw(k))
            rrect(ctx, -14, 0, 28, 126, 12); _fill(ctx, cs, 4); ctx.restore()
        _tail(ctx, -150, -232 + br, 32, c, cs, wag)
        ctx.new_path(); ctx.move_to(-165, -170); ctx.curve_to(-170, -230, -110, -232, 0, -226 + br)
        ctx.curve_to(90, -226, 150, -230, 168, -180); ctx.curve_to(176, -130, 140, -110, 100, -112); ctx.line_to(-120, -112)
        ctx.curve_to(-160, -112, -164, -140, -165, -170); ctx.close_path(); _fill(ctx, c)
        _ell(ctx, 30, -128, 110, 18); rgb(ctx, PAPER, 0.4); ctx.fill()
        for lx, k in ((-120, 0), (130, 1)):                            # patas de delante
            ctx.save(); ctx.translate(lx, -140); ctx.rotate(sw(k))
            rrect(ctx, -15, 0, 30, 130, 13); _fill(ctx, c, 4)
            _ell(ctx, 8, 128, 22, 10); _fill(ctx, c, 4); ctx.restore()
        _head(ctx, 175, -276 + br + (4 * math.sin(ph * 2) if pose == "walk" else 0), look, c, cs, cd, t, droop, eyes, mouth, collar, blink)
    elif pose == "lie":
        _tail(ctx, -150, -66, 30, c, cs, wag * 0.3)
        ctx.new_path(); ctx.move_to(-170, -10); ctx.curve_to(-190, -110, -60, -130, 40, -118 + br)
        ctx.curve_to(110, -110, 140, -70, 130, -10); ctx.close_path(); _fill(ctx, c)
        _ell(ctx, -100, -40, 70, 44); rgb(ctx, cs, 0.5); ctx.fill()
        for k in range(2):
            rrect(ctx, 60 + k * 26, -36, 150, 30, 14); _fill(ctx, c, 4)
        _head(ctx, 150, -96, 0.25 + look, c, cs, cd, t, droop, eyes, mouth, collar, blink)
    if thin > 0:   # vejez: tono más gris
        ctx.set_operator(cairo.OPERATOR_ATOP); ctx.rectangle(-400, -500, 800, 600); rgb(ctx, (0.55, 0.55, 0.58), 0.25 * thin); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    if bronze:
        ctx.set_operator(cairo.OPERATOR_ATOP)
        g = cairo.LinearGradient(-200, -400, 200, 0); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.30); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.25)
        ctx.set_source(g); ctx.rectangle(-400, -500, 800, 600); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

def shadow(ctx, x, y, w, a=0.22):
    _ell(ctx, x, y, w, w * 0.12); rgb(ctx, (0, 0, 0), a); ctx.fill()

def puppy(ctx, x, y, s, t, flip=False, eyes="open"):
    """cachorro de akita (redondo, orejas pequeñas)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    br = 2 * math.sin(t * 3)
    _tail(ctx, -70, -110 + br, 20, COAT, COAT_S, math.sin(t * 8))
    _ell(ctx, -10, -60, 80, 62); _fill(ctx, COAT)
    for lx in (-50, 30): rrect(ctx, lx - 14, -40, 28, 42, 12); _fill(ctx, COAT, 4)
    ctx.save(); ctx.translate(40, -130 + br)
    for ex in (-30, 22):
        ctx.new_path(); ctx.move_to(ex - 16, -30); ctx.line_to(ex, -66); ctx.line_to(ex + 16, -30); ctx.close_path(); _fill(ctx, COAT_S, 4)
    ctx.new_path(); ctx.arc(0, 0, 50, 0, 6.283); _fill(ctx, COAT)
    _ell(ctx, 26, 16, 30, 18); rgb(ctx, PAPER); ctx.fill()
    _ell(ctx, 50, 8, 9, 7); rgb(ctx, INK); ctx.fill()
    if eyes == "closed":
        for ex in (-4, 26): ctx.move_to(ex - 8, -8); ctx.curve_to(ex - 4, -3, ex + 4, -3, ex + 8, -8)
        ctx.set_line_width(4); rgb(ctx, INK); ctx.stroke()
    else:
        for ex in (-4, 26): ctx.arc(ex, -8, 7, 0, 6.283); rgb(ctx, INK); ctx.fill()
    ctx.restore(); ctx.restore()

# ------------------------------------------------------------ escenarios
def snow(ctx, t, n=120, a=0.85, speed=1.0, wind=40):
    rnd = random.Random(7)
    for k in range(n):
        x = (rnd.uniform(0, W) + t * wind * speed + 30 * math.sin(t + k)) % W
        y = (rnd.uniform(0, H) + t * 120 * speed * rnd.uniform(0.6, 1.3)) % H
        ctx.arc(x, y, rnd.uniform(3, 7), 0, 6.283); rgb(ctx, SNOWC, a); ctx.fill()

def rain_l(ctx, t, n=160, a=0.35): rain(ctx, t, n, a, 12)

def house_low(ctx, x, y, w, h, wall=PLASTER, roof=ROOF, lit=0.0, seed=0):
    ctx.rectangle(x, y - h, w, h); _fill(ctx, wall, 4)
    ctx.new_path(); ctx.move_to(x - 24, y - h + 6); ctx.line_to(x + w * 0.5, y - h - h * 0.55); ctx.line_to(x + w + 24, y - h + 6); ctx.close_path(); _fill(ctx, roof, 4)
    rnd = random.Random(seed)
    for k in range(max(1, int(w // 90))):
        wx = x + 24 + k * 90
        ctx.rectangle(wx, y - h * 0.68, 50, h * 0.38); rgb(ctx, (1.0, 0.85, 0.50) if rnd.random() < lit else (0.35, 0.30, 0.26)); ctx.fill()
        for j in range(1, 3): ctx.rectangle(wx + j * 16, y - h * 0.68, 2, h * 0.38); rgb(ctx, PLASTER); ctx.fill()

def pole(ctx, x, y, h=420):
    ctx.rectangle(x - 7, y - h, 14, h); rgb(ctx, WOODW_D); ctx.fill()
    ctx.rectangle(x - 46, y - h + 30, 92, 9); ctx.fill()

def wires(ctx, xs, y, h=420):
    for k in range(len(xs) - 1):
        for dy in (26, 30):
            ctx.move_to(xs[k] - 40, y - h + dy + 4); ctx.curve_to(xs[k], y - h + dy + 60, xs[k + 1], y - h + dy + 60, xs[k + 1] + 40, y - h + dy + 4)
    ctx.set_line_width(2); rgb(ctx, INK, 0.7); ctx.stroke()

def station(ctx, x, y, s, t, lit=0.0, sign="SHIBUYA", clock=True):
    """estación de Shibuya de los años veinte: edificio bajo de madera con frontón, reloj y la salida"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-460, -300, 920, 300); _fill(ctx, PLASTER)
    for k in range(9): ctx.rectangle(-460 + k * 115 - 5, -300, 10, 300); rgb(ctx, WOODW); ctx.fill()
    ctx.rectangle(-460, -310, 920, 24); _fill(ctx, WOODW_D, 4)
    ctx.new_path(); ctx.move_to(-500, -300); ctx.line_to(-380, -420); ctx.line_to(380, -420); ctx.line_to(500, -300); ctx.close_path(); _fill(ctx, ROOF)
    ctx.new_path(); ctx.move_to(-150, -400); ctx.line_to(0, -520); ctx.line_to(150, -400); ctx.close_path(); _fill(ctx, ROOF)
    if clock:
        ctx.arc(0, -440, 42, 0, 6.283); _fill(ctx, PAPER, 4)
        a = t * 0.05
        ctx.move_to(0, -440); ctx.line_to(26 * math.sin(a * 12), -440 - 26 * math.cos(a * 12)); ctx.move_to(0, -440); ctx.line_to(18 * math.sin(a + 4.2), -440 - 18 * math.cos(a + 4.2))
        ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    rrect(ctx, -200, -282, 400, 64, 10); _fill(ctx, WOODW_D, 4)
    draw_text(ctx, sign, 0, -248, 48, PAPER, ARCHIVO)
    # salida: arcos de entrada
    for k, ex in enumerate((-300, 0, 300)):
        ctx.rectangle(ex - 90, -200, 180, 200); rgb(ctx, (0.20, 0.18, 0.20) if lit < 0.5 else (1.0, 0.82, 0.48)); ctx.fill()
        ctx.rectangle(ex - 90, -200, 180, 200); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
        if lit > 0:
            ctx.rectangle(ex - 90, -200, 180, 200); rgb(ctx, (1.0, 0.85, 0.5), 0.5 * lit); ctx.fill()
    # farol
    ctx.rectangle(400, -230, 12, 230); rgb(ctx, INK); ctx.fill()
    ctx.arc(406, -240, 22, 0, 6.283); rgb(ctx, (1.0, 0.86, 0.5) if lit > 0 else PAPER); ctx.fill()
    if lit > 0:
        g = cairo.RadialGradient(406, -240, 10, 406, -240, 200); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.45 * lit); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(406, -240, 200, 0, 6.283); ctx.fill()
    ctx.restore()

def train(ctx, x, y, s, cars=2, flip=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    for k in range(cars):
        ox = -k * 560
        rrect(ctx, ox - 270, -230, 540, 200, 22); _fill(ctx, TRAIN)
        ctx.rectangle(ox - 270, -90, 540, 22); rgb(ctx, MUSTARD); ctx.fill()
        for j in range(5):
            rrect(ctx, ox - 240 + j * 100, -200, 70, 80, 8); rgb(ctx, (0.85, 0.90, 0.80)); ctx.fill()
        ctx.rectangle(ox - 270, -30, 540, 16); rgb(ctx, INK); ctx.fill()
        for wx in (-190, -110, 110, 190):
            ctx.arc(ox + wx, -10, 26, 0, 6.283); _fill(ctx, (0.25, 0.25, 0.28), 4)
        if k == 0:
            ctx.move_to(ox + 40, -230); ctx.line_to(ox + 100, -300); ctx.line_to(ox + 160, -230); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.restore()

def rails(ctx, y):
    ctx.rectangle(0, y, W, 14); rgb(ctx, (0.35, 0.33, 0.32)); ctx.fill()
    for x in range(0, W, 60): ctx.rectangle(x, y + 14, 34, 10); rgb(ctx, WOODW_D); ctx.fill()

def shibuya_old(ctx, t, dusk=0.6, lit=None, camx=0.0, people=True, weather=None, ground=860):
    """plaza de la estación en los años veinte"""
    top = lerp_c(SKY, DUSK_T, dusk); bot = lerp_c((0.92, 0.95, 0.98), DUSK_B, dusk)
    if weather in ("rain", "snow"): top, bot = (0.45, 0.50, 0.58), (0.70, 0.74, 0.80)
    sky(ctx, top, bot, ground)
    if weather is None and dusk > 0.3: sun(ctx, 1600 - camx * 0.2, 420, 70, (1.0, 0.85, 0.55), 0.8)
    ctx.save(); ctx.translate(-camx * 0.4, 0)
    for k, (hx, hw, hh) in enumerate(((-60, 300, 170), (230, 240, 150), (1500, 280, 170), (1760, 300, 140), (2050, 260, 160))):
        house_low(ctx, hx, ground - 60, hw, hh, lit=dusk * 0.6, seed=k)
    xs = [120, 520, 1400, 1820]
    for px in xs: pole(ctx, px, ground)
    wires(ctx, xs, ground)
    ctx.restore()
    ctx.rectangle(0, ground - 60, W, H - ground + 60); rgb(ctx, (0.72, 0.64, 0.52)); ctx.fill()
    for k in range(10): ctx.rectangle(0, ground - 40 + k * 26, W, 2); rgb(ctx, (0.62, 0.54, 0.42), 0.6); ctx.fill()
    station(ctx, 960 - camx, ground - 60, 1.0, t, lit=(dusk if lit is None else lit))
    if weather == "snow":
        ctx.rectangle(0, ground - 70, W, 30); rgb(ctx, SNOWC); ctx.fill()

def mountains_snow(ctx, t, ground=820):
    sky(ctx, (0.62, 0.72, 0.84), (0.90, 0.93, 0.97), ground)
    for k, (cx, w, h, col) in enumerate(((300, 700, 420, (0.55, 0.62, 0.74)), (1000, 900, 520, (0.48, 0.56, 0.70)), (1650, 760, 440, (0.55, 0.62, 0.74)))):
        ctx.move_to(cx - w / 2, ground); ctx.line_to(cx, ground - h); ctx.line_to(cx + w / 2, ground); ctx.close_path(); rgb(ctx, col); ctx.fill()
        ctx.move_to(cx - w * 0.14, ground - h * 0.72); ctx.line_to(cx, ground - h); ctx.line_to(cx + w * 0.14, ground - h * 0.72)
        ctx.line_to(cx + w * 0.05, ground - h * 0.78); ctx.line_to(cx - w * 0.04, ground - h * 0.70); ctx.close_path(); rgb(ctx, SNOWC); ctx.fill()
    ctx.rectangle(0, ground, W, H - ground); rgb(ctx, SNOWC); ctx.fill()
    for k in range(7):
        x = 80 + k * 300
        ctx.move_to(x, ground + 20); ctx.line_to(x + 40, ground - 140); ctx.line_to(x + 80, ground + 20); ctx.close_path(); rgb(ctx, (0.18, 0.36, 0.30)); ctx.fill()

def farmhouse(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -200, 440, 200); _fill(ctx, (0.72, 0.56, 0.38))
    ctx.new_path(); ctx.move_to(-280, -180); ctx.line_to(-120, -400); ctx.line_to(120, -400); ctx.line_to(280, -180); ctx.close_path(); _fill(ctx, (0.68, 0.58, 0.36))
    ctx.move_to(-280, -180); ctx.line_to(-120, -400); ctx.line_to(120, -400); ctx.line_to(280, -180); ctx.line_to(240, -200); ctx.line_to(100, -380); ctx.line_to(-100, -380); ctx.line_to(-240, -200); ctx.close_path()
    rgb(ctx, SNOWC); ctx.fill()
    ctx.rectangle(-60, -130, 120, 130); rgb(ctx, (0.30, 0.22, 0.16)); ctx.fill()
    for wx in (-170, 110): ctx.rectangle(wx, -150, 60, 60); rgb(ctx, (1.0, 0.85, 0.5)); ctx.fill()
    ctx.restore()

def japan_map(ctx, x, y, s, p, t, label_t0=0.4):
    """Japón muy simplificado (Honshu + Hokkaido + Kyushu + Shikoku) con hilo rojo de Odate a Tokio"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    honshu = [(120, -360), (170, -330), (175, -250), (190, -170), (200, -90), (170, -10), (110, 30), (60, 70), (-20, 110), (-110, 150), (-200, 170), (-280, 200), (-330, 190), (-300, 150), (-210, 120), (-120, 80), (-40, 30), (40, -30), (80, -110), (90, -200), (80, -300)]
    hokk = [(110, -420), (170, -520), (260, -540), (320, -480), (250, -430), (170, -400)]
    kyu = [(-370, 210), (-330, 230), (-320, 320), (-370, 340), (-400, 270)]
    shik = [(-260, 230), (-170, 220), (-150, 260), (-250, 270)]
    for poly in (honshu, hokk, kyu, shik):
        ctx.move_to(*poly[0])
        for q in poly[1:]: ctx.line_to(*q)
        ctx.close_path(); _fill(ctx, (0.80, 0.86, 0.66), 4)
    od, tk = (135, -310), (150, -20)
    string(ctx, od[0], od[1], tk[0], tk[1], p)
    pin(ctx, *od); pin(ctx, *tk)
    ctx.restore()
    tag(ctx, "Odate, Akita", x + 135 * s + 130, y - 310 * s - 40, t, label_t0, size=30)
    tag(ctx, "Tokio", x + 150 * s + 90, y - 20 * s, t, label_t0 + 0.4, size=30)

def map_board(ctx, x, y, w, h):
    rrect(ctx, x - w / 2 + 10, y - h / 2 + 12, w, h, 16); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 16); rgb(ctx, (0.55, 0.72, 0.82)); ctx.fill_preserve(); ctx.set_line_width(14); rgb(ctx, WOOD_D); ctx.stroke()

def room(ctx, t, wall=(0.86, 0.74, 0.56), floor=(0.80, 0.70, 0.44), fy=780):
    """habitación japonesa: paredes de papel shoji y tatami"""
    ctx.rectangle(0, 0, W, fy); rgb(ctx, wall); ctx.fill()
    for k in range(6):
        x0 = 60 + k * 310
        ctx.rectangle(x0, 120, 260, fy - 160); rgb(ctx, (0.98, 0.95, 0.86)); ctx.fill()
        for j in range(1, 4): ctx.rectangle(x0 + j * 65, 120, 5, fy - 160); rgb(ctx, WOODW); ctx.fill()
        for j in range(1, 5): ctx.rectangle(x0, 120 + j * (fy - 160) / 5, 260, 5); rgb(ctx, WOODW); ctx.fill()
        ctx.rectangle(x0, 120, 260, fy - 160); ctx.set_line_width(8); rgb(ctx, WOODW_D); ctx.stroke()
    ctx.rectangle(0, fy, W, H - fy); rgb(ctx, floor); ctx.fill()
    for k in range(5): ctx.rectangle(k * 420, fy, 6, H - fy); rgb(ctx, (0.55, 0.45, 0.25)); ctx.fill()
    ctx.rectangle(0, fy, W, 12); rgb(ctx, WOODW_D); ctx.fill()

def university(ctx, t, ground=860):
    sky(ctx, SKY, (0.93, 0.96, 0.98), ground)
    ctx.rectangle(260, ground - 460, 1400, 460); _fill(ctx, (0.72, 0.38, 0.28))
    for k in range(11):
        ax = 330 + k * 120
        ctx.new_path(); ctx.move_to(ax, ground - 80); ctx.line_to(ax, ground - 260); ctx.arc(ax + 40, ground - 260, 40, math.pi, 0); ctx.line_to(ax + 80, ground - 80); ctx.close_path(); rgb(ctx, (0.85, 0.90, 0.92)); ctx.fill()
        ctx.rectangle(ax, ground - 420, 80, 100); rgb(ctx, (0.85, 0.90, 0.92)); ctx.fill()
    ctx.rectangle(840, ground - 640, 240, 200); _fill(ctx, (0.66, 0.34, 0.25))
    ctx.new_path(); ctx.move_to(820, ground - 640); ctx.line_to(960, ground - 740); ctx.line_to(1100, ground - 640); ctx.close_path(); _fill(ctx, ROOF)
    ctx.rectangle(0, ground, W, H - ground); rgb(ctx, (0.50, 0.66, 0.40)); ctx.fill()
    for k in range(9): tree_paper(1).blit(ctx, 80 + k * 230, ground + 20, scale=0.55)

def cemetery(ctx, t, ground=840):
    sky(ctx, (0.74, 0.80, 0.88), (0.94, 0.94, 0.95), ground)
    ctx.rectangle(0, ground, W, H - ground); rgb(ctx, (0.56, 0.60, 0.50)); ctx.fill()
    for k, (gx, gh) in enumerate(((220, 240), (520, 200), (1400, 230), (1700, 190))):
        rrect(ctx, gx - 60, ground - gh, 120, gh, 6); _fill(ctx, (0.62, 0.64, 0.66))
        ctx.rectangle(gx - 90, ground - 20, 180, 30); _fill(ctx, (0.55, 0.57, 0.60))

def ueno_grave(ctx, x, y, s, t, names=False, small_dog=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -40, 440, 50); _fill(ctx, (0.55, 0.57, 0.60))
    rrect(ctx, -90, -420, 180, 380, 8); _fill(ctx, (0.66, 0.68, 0.70))
    ctx.rectangle(-60, -390, 120, 320); rgb(ctx, (0.60, 0.62, 0.64)); ctx.fill()
    draw_text(ctx, "UENO", 0, -230, 40, INK, ARCHIVO)
    if names:
        draw_text(ctx, "Yaeko", 0, -170, 30, INK, RUBIK)
    for fx in (-160, 160):
        ctx.rectangle(fx - 10, -100, 20, 60); rgb(ctx, (0.40, 0.42, 0.45)); ctx.fill()
        ctx.arc(fx, -116, 22, 0, 6.283); rgb(ctx, (0.95, 0.60, 0.70)); ctx.fill()
    ctx.restore()
    if small_dog:
        ctx.save(); ctx.translate(x + 300 * s, y); ctx.scale(s, s)
        rrect(ctx, -80, -150, 160, 150, 8); _fill(ctx, (0.62, 0.64, 0.66)); ctx.restore()
        dog(ctx, x + 300 * s, y - 150 * s, 0.32 * s, t, bronze=True, collar=False, blink=False)

def pedestal_dog(ctx, x, y, s, t, alpha=1.0, new=False):
    """estatua de bronce de Hachiko sobre su pedestal"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-170, -260, 340, 260); _fill(ctx, (0.70, 0.68, 0.64))
    ctx.rectangle(-200, -290, 400, 40); _fill(ctx, (0.62, 0.60, 0.56))
    ctx.rectangle(-200, -20, 400, 30); _fill(ctx, (0.62, 0.60, 0.56))
    rrect(ctx, -110, -190, 220, 80, 6); rgb(ctx, BRONZE_D); ctx.fill()
    draw_text(ctx, "HACHIKO", 0, -150, 34, (0.95, 0.85, 0.55), ARCHIVO)
    ctx.restore()
    dog(ctx, x, y - 290 * s, 0.9 * s, t, bronze=True, collar=False, blink=False, droop=0.6 if new else 0.0, alpha=alpha)

def modern_shibuya(ctx, t, ground=880):
    sky(ctx, (0.10, 0.12, 0.25), (0.40, 0.30, 0.50), ground)
    rnd = random.Random(3)
    for k in range(12):
        bx = -40 + k * 170; bh = rnd.uniform(380, 760); bw = rnd.uniform(150, 200)
        ctx.rectangle(bx, ground - bh, bw, bh); rgb(ctx, (0.16, 0.18, 0.28)); ctx.fill()
        for j in range(int(bh // 50)):
            for i in range(3):
                if rnd.random() < 0.55:
                    ctx.rectangle(bx + 18 + i * 46, ground - bh + 20 + j * 50, 28, 24); rgb(ctx, (1.0, 0.86, 0.55), 0.8); ctx.fill()
        if k in (2, 6, 9):
            rrect(ctx, bx + 10, ground - bh + 30, bw - 20, 120, 8)
            hue = [(0.95, 0.35, 0.55), (0.30, 0.75, 0.90), (0.98, 0.75, 0.25)][k % 3]
            rgb(ctx, hue, 0.75 + 0.25 * math.sin(t * 3 + k)); ctx.fill()
    ctx.rectangle(0, ground, W, H - ground); rgb(ctx, (0.22, 0.22, 0.26)); ctx.fill()
    for k in range(14): ctx.rectangle(k * 150, ground + 80, 90, 40); rgb(ctx, PAPER, 0.8); ctx.fill()

def crowd(ctx, t, y, n=10, seed=1, speed=60, a=1.0, s=0.45):
    rnd = random.Random(seed)
    for k in range(n):
        ch = [PASS1, PASS2, PASS3, TOUR1, TOUR2][k % 5]
        d = 1 if rnd.random() < 0.5 else -1
        x = (rnd.uniform(0, W) + d * t * speed * rnd.uniform(0.7, 1.3)) % (W + 200) - 100
        ch.draw(ctx, x, y + rnd.uniform(-20, 20), s, t + k, "neutral", look=(d, 0), walk=t * 1.2 + k, flip=d < 0, alpha=a)

def newspaper(ctx, x, y, s, t, t0, head="", sub="", rot=-0.04):
    sc = pop(t, t0) * s
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.rectangle(-330 + 10, -400 + 12, 660, 800); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    ctx.rectangle(-330, -400, 660, 800); rgb(ctx, (0.95, 0.92, 0.82)); ctx.fill()
    draw_text(ctx, "TOKIO ASAHI", 0, -340, 56, INK, ARCHIVO)
    ctx.rectangle(-300, -300, 600, 6); rgb(ctx, INK); ctx.fill()
    draw_text(ctx, head, 0, -240, 44, INK, LILITA)
    if sub: draw_text(ctx, sub, 0, -186, 30, INK, RUBIK)
    ctx.rectangle(-290, -140, 260, 220); rgb(ctx, (0.80, 0.76, 0.66)); ctx.fill()
    dog(ctx, -160, 70, 0.62, 0, blink=False, collar=False, droop=0.6)
    for k in range(12):
        ctx.rectangle(10, -130 + k * 34, 280 if k % 4 else 200, 12); rgb(ctx, GRAY, 0.6); ctx.fill()
    for k in range(7):
        ctx.rectangle(-290, 120 + k * 34, 580 if k % 3 else 420, 12); rgb(ctx, GRAY, 0.6); ctx.fill()
    ctx.restore()

def letter(ctx, x, y, s, t, t0, rot=0.05):
    sc = pop(t, t0) * s
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.rectangle(-200 + 8, -250 + 10, 400, 500); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    ctx.rectangle(-200, -250, 400, 500); rgb(ctx, PAPER); ctx.fill()
    for k in range(12):
        ctx.move_to(-160, -200 + k * 36); ctx.line_to(140 - (k % 3) * 40, -200 + k * 36 + 2 * math.sin(k))
    ctx.set_line_width(4); rgb(ctx, (0.30, 0.35, 0.60), 0.7); ctx.stroke()
    ctx.restore()

def coin_jar(ctx, x, y, s, fill=0.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-90, -220 * fill, 180, 220 * fill); rgb(ctx, MUSTARD); ctx.fill()
    for k in range(int(8 * fill)): ctx.arc(-60 + (k * 37) % 120, -20 - k * 22 * fill, 16, 0, 6.283); rgb(ctx, (0.95, 0.80, 0.35)); ctx.fill()
    rrect(ctx, -100, -240, 200, 240, 20); rgb(ctx, (0.80, 0.92, 0.98), 0.35); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    ctx.rectangle(-110, -270, 220, 36); _fill(ctx, WOODW, 4)
    ctx.restore()

def museum_case(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, 0, 600, 160); _fill(ctx, (0.30, 0.26, 0.24))
    ctx.restore()
    dog(ctx, x - 20 * s, y, 1.0 * s, t, pose="stand", blink=False, collar=False, droop=0.6, wag=0.4, thin=0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, -520, 600, 520); rgb(ctx, (0.80, 0.92, 0.98), 0.18); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, PAPER, 0.8); ctx.stroke()
    ctx.move_to(-240, -480); ctx.line_to(-120, -480 + 220); ctx.set_line_width(14); rgb(ctx, PAPER, 0.25); ctx.stroke()
    ctx.restore()

def microscope(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -120, -30, 240, 40, 10); _fill(ctx, (0.25, 0.28, 0.34))
    ctx.new_path(); ctx.move_to(60, -30); ctx.curve_to(120, -120, 110, -240, 40, -290); ctx.set_line_width(36); rgb(ctx, INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(60, -30); ctx.curve_to(120, -120, 110, -240, 40, -290); ctx.set_line_width(26); rgb(ctx, (0.85, 0.87, 0.90)); ctx.stroke()
    ctx.save(); ctx.translate(-10, -250); ctx.rotate(-0.5)
    rrect(ctx, -26, -110, 52, 200, 14); _fill(ctx, (0.30, 0.34, 0.40)); ctx.restore()
    rrect(ctx, -110, -130, 180, 24, 8); _fill(ctx, (0.40, 0.44, 0.50))
    ctx.restore()

def scan_screen(ctx, x, y, w, h, t, t0, reveal=1.0):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -w / 2 - 16, -h / 2 - 16, w + 32, h + 32, 20); rgb(ctx, (0.20, 0.22, 0.28)); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 10); rgb(ctx, (0.04, 0.08, 0.12)); ctx.fill()
    # pulmones y corazón (esquema)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * w * 0.16, 0); ctx.scale(w * 0.12, h * 0.34); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        ctx.set_line_width(4); rgb(ctx, (0.55, 0.85, 0.95), 0.9); ctx.stroke()
    ctx.save(); ctx.translate(w * 0.04, h * 0.12); ctx.scale(w * 0.08, h * 0.16); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    ctx.set_line_width(5); rgb(ctx, (0.95, 0.55, 0.55), 0.9); ctx.stroke()
    for k, (px, py) in enumerate(((-0.18, -0.10), (0.20, 0.05), (0.06, 0.14), (-0.12, 0.18))):
        if reveal > k * 0.25:
            a = 0.6 + 0.4 * math.sin(t * 4 + k)
            ctx.arc(px * w, py * h, 16, 0, 6.283); rgb(ctx, (1.0, 0.80, 0.30), a); ctx.fill()
    yy = -h / 2 + ((t * 120) % h)
    ctx.rectangle(-w / 2, yy, w, 4); rgb(ctx, (0.55, 0.85, 0.95), 0.4); ctx.fill()
    ctx.restore()

def skewer(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-180, -5, 360, 10); _fill(ctx, (0.90, 0.80, 0.60), 3)
    for k in range(4): ctx.arc(-120 + k * 62, 0, 28, 0, 6.283); _fill(ctx, (0.70, 0.40, 0.20), 4)
    ctx.restore()

def ship(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.5)); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-420, -60); ctx.line_to(440, -70); ctx.line_to(380, 50); ctx.line_to(-380, 50); ctx.close_path(); _fill(ctx, (0.18, 0.20, 0.26))
    ctx.rectangle(-200, -170, 360, 110); _fill(ctx, PAPER, 4)
    for k in range(7): ctx.arc(-170 + k * 50, -120, 12, 0, 6.283); rgb(ctx, SKY); ctx.fill()
    for fx in (-80, 60):
        ctx.rectangle(fx, -280, 60, 110); _fill(ctx, RED, 4)
        ctx.rectangle(fx, -280, 60, 22); rgb(ctx, INK); ctx.fill()
    ctx.restore()

def film_frame(ctx, x, y, w, h, t, t0, year, title):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -w / 2, -h / 2, w, h, 12); rgb(ctx, (0.10, 0.10, 0.12)); ctx.fill()
    for k in range(int(w // 50)):
        for yy in (-h / 2 + 12, h / 2 - 30):
            rrect(ctx, -w / 2 + 14 + k * 50, yy, 26, 18, 4); rgb(ctx, PAPER, 0.85); ctx.fill()
    rrect(ctx, -w / 2 + 20, -h / 2 + 50, w - 40, h - 100, 8); rgb(ctx, (0.95, 0.80, 0.55)); ctx.fill()
    draw_text(ctx, year, 0, -h / 2 + 110, 56, INK, ARCHIVO)
    draw_text(ctx, title, 0, h / 2 - 90, 36, INK, LILITA)
    ctx.restore()

def year_card(ctx, x, y, text, t, t0, col=PAPER, size=72, rot=0.0):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -170 + 8, -70 + 10, 340, 140, 18); rgb(ctx, (0, 0, 0), 0.25); ctx.fill()
    rrect(ctx, -170, -70, 340, 140, 18); rgb(ctx, col); ctx.fill()
    draw_text(ctx, text, 0, 4, size, INK, ARCHIVO)
    ctx.restore()

def heart(ctx, x, y, r, col=RED, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 50, r / 50)
    ctx.move_to(0, 40); ctx.curve_to(-70, -10, -40, -70, 0, -30); ctx.curve_to(40, -70, 70, -10, 0, 40); ctx.close_path()
    rgb(ctx, col, a); ctx.fill(); ctx.restore()

# ------------------------------------------------------------ más ayudas
JOHN = ((0.97, 0.95, 0.90), (0.62, 0.40, 0.24), (0.45, 0.28, 0.16))
ESU = ((0.40, 0.30, 0.24), (0.30, 0.22, 0.17), (0.20, 0.14, 0.10))
UENO_B = Char("ueno_b", outfit=BRONZE, hair=BRONZE_D, style="short", skin=BRONZE_S, skirt=False, glasses=True)
G = 1000   # suelo habitual

def feet(ch_s, ground=G): return ground - 270 * ch_s

def passengers(ctx, t, t0, door_x=960, y=G, n=6, s=0.55, seed=2):
    """gente que sale por la puerta de la estación y se aleja hacia los lados"""
    rnd = random.Random(seed)
    for k in range(n):
        tt = t - t0 - k * 0.7
        if tt <= 0: continue
        d = -1 if k % 2 == 0 else 1
        x = door_x + d * tt * rnd.uniform(45, 75)
        if x < -120 or x > W + 120: continue
        ch = [PASS1, PASS2, PASS3, VENDOR, KID1, YAEKO][k % 6]
        ch.draw(ctx, x, feet(s, y + rnd.uniform(-10, 25)), s, t + k, "neutral", look=(d, 0), walk=tt, flip=d < 0, alpha=min(1, tt * 2))

def polaroid(ctx, x, y, w, h, t, t0, rot, inner, cap=""):
    sc = pop(t, t0)
    if t < t0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.rectangle(-w / 2 + 8, -h / 2 + 10, w, h + 70); rgb(ctx, (0, 0, 0), 0.3); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h + 70); rgb(ctx, PAPER); ctx.fill()
    ctx.save(); ctx.rectangle(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36); ctx.clip(); ctx.translate(-w / 2 + 18, -h / 2 + 18)
    inner(ctx, w - 36, h - 36)
    ctx.restore()
    if cap: draw_text(ctx, cap, 0, h / 2 + 20, 34, INK, LILITA)
    ctx.restore()

def sepia(ctx, a=0.35):
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.65, 0.48, 0.28), a); ctx.fill()

def night(ctx, a):
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.05, 0.08, 0.20), a); ctx.fill()

def splash(ctx, x, y, t, t0):
    p = prog(t, t0, t0 + 0.8)
    if p <= 0 or p >= 1: return
    for k in range(9):
        a = -2.4 + k * 0.2
        ctx.arc(x + math.cos(a) * 160 * p, y + math.sin(a) * 120 * p + 260 * p * p, 10 - 5 * p, 0, 6.283)
        rgb(ctx, (0.55, 0.78, 0.95), 1 - p); ctx.fill()

def kanji_eight(ctx, x, y, s, t, t0):
    """el 8 japonés dibujado a pincel: dos trazos que se abren hacia abajo"""
    p = ease(prog(t, t0, t0 + 0.8))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, INK)
    ctx.move_to(-20, -120); ctx.curve_to(-30, -40, -60, 40, -130 * p - 0, 120 * p); ctx.set_line_width(34); ctx.stroke()
    if p > 0.3:
        q = (p - 0.3) / 0.7
        ctx.move_to(30, -110); ctx.curve_to(50, -20, 90, 60, 30 + 110 * q, -110 + 230 * q); ctx.set_line_width(34); ctx.stroke()
    ctx.restore()

def straw_bag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 90, 110); _fill(ctx, (0.84, 0.72, 0.44))
    for k in range(-4, 5):
        ctx.move_to(k * 18, -100 + abs(k) * 6); ctx.line_to(k * 20, 100 - abs(k) * 6); ctx.set_line_width(3); rgb(ctx, (0.66, 0.54, 0.30)); ctx.stroke()
    ctx.restore()
    puppy(ctx, x + 10 * s, y - 70 * s, 0.55 * s, t)

def coffin(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-300, -110, 600, 110); _fill(ctx, (0.86, 0.80, 0.66))
    ctx.rectangle(-320, -130, 640, 30); _fill(ctx, (0.78, 0.72, 0.58), 4)
    for fx in (-380, 380):
        ctx.rectangle(fx - 8, -180, 16, 180); rgb(ctx, (0.35, 0.30, 0.26)); ctx.fill()
        ctx.arc(fx, -200, 30, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
    ctx.restore()

def candle(ctx, x, y, s, t):
    ctx.rectangle(x - 10 * s, y - 80 * s, 20 * s, 80 * s); rgb(ctx, PAPER); ctx.fill()
    fl = 1 + 0.15 * math.sin(t * 11)
    _ell(ctx, x, y - 96 * s, 10 * s, 18 * s * fl); rgb(ctx, (1.0, 0.75, 0.30)); ctx.fill()
    g = cairo.RadialGradient(x, y - 96 * s, 5, x, y - 96 * s, 120 * s); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    ctx.set_source(g); ctx.arc(x, y - 96 * s, 120 * s, 0, 6.283); ctx.fill()

def rope(ctx, x1, y1, x2, y2, sag=40):
    ctx.move_to(x1, y1); ctx.curve_to(x1 + (x2 - x1) * 0.3, y1 + sag, x1 + (x2 - x1) * 0.7, y2 + sag, x2, y2)
    ctx.set_line_width(6); rgb(ctx, (0.55, 0.42, 0.26)); ctx.stroke()

def bed(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-320, -230, 640, 90); _fill(ctx, (0.92, 0.92, 0.96))
    ctx.rectangle(-320, -150, 640, 40); _fill(ctx, WOODW, 4)
    for lx in (-310, 290): ctx.rectangle(lx, -150, 20, 150); rgb(ctx, WOODW_D); ctx.fill()
    ctx.rectangle(-340, -330, 30, 330); rgb(ctx, WOODW_D); ctx.fill()
    ctx.restore()

def grill(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-180, -160, 360, 160); _fill(ctx, (0.45, 0.30, 0.22))
    ctx.rectangle(-170, -190, 340, 30); rgb(ctx, (0.20, 0.18, 0.18)); ctx.fill()
    for k in range(4): skewer(ctx, -120 + k * 80, -200, 0.45, 1.57)
    for k in range(4):
        ph = (t * 0.6 + k * 0.25) % 1
        ctx.arc(-80 + k * 50 + 20 * math.sin(t + k), -260 - ph * 220, 24 + 30 * ph, 0, 6.283); rgb(ctx, PAPER, 0.35 * (1 - ph)); ctx.fill()
    ctx.restore()

def ring_c(ctx, x, y, r, t, t0):
    p = ease(prog(t, t0, t0 + 0.5))
    if p <= 0: return
    ctx.new_path(); ctx.arc(x, y, r, -1.6, -1.6 + 6.283 * p); ctx.set_line_width(10); rgb(ctx, RED); ctx.stroke()

def crane_hook(ctx, x, y, top=0):
    ctx.move_to(x, top); ctx.line_to(x, y); ctx.set_line_width(9); rgb(ctx, INK); ctx.stroke()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.75, lit=0.8)
    passengers(ctx, t, 1.5, n=8)
    shadow(ctx, 520, G, 160)
    dog(ctx, 520, G, 0.75, t, look=-0.05 * math.sin(t * 0.7), wag=math.sin(t * 5) * (1 - prog(t, T * 0.5, T)))
    tag(ctx, "21 de mayo de 1925", 380, 110, t, 0.4, size=46)
    tag(ctx, "estación de Shibuya, Tokio", 440, 200, t, 0.8, size=38)
    sticker(ctx, "esperando", 1560, 220, t, T * 0.4, style="orange", size=70, rot=0.04)

def s02(ctx, t, T):
    shibuya_old(ctx, t, dusk=lerp(0.85, 1.0, t / T), lit=1.0)
    night(ctx, 0.25 * t / T)
    shadow(ctx, 960, G, 170)
    dog(ctx, 960, G, 0.8, t, look=-0.08, eyes="sad", wag=0.2)
    y = int(lerp(1925, 1935, ease(prog(t, T * 0.35, T * 0.85))))
    counter_box(ctx, 380, 250, f"{y}", "y seguía volviendo", t, T * 0.3, w=440, size=96)
    sticker(ctx, "nadie pudo explicárselo", 1420, 330, t, 0.6, style="paper", size=52, rot=0.03)

def s03(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    def p1(c, w, h):
        rgb(c, (0.88, 0.92, 0.95)); c.paint(); microscope(c, w / 2, h - 30, 0.75)
    def p2(c, w, h):
        rgb(c, (0.98, 0.88, 0.70)); c.paint(); skewer(c, w / 2, h / 2, 0.8, -0.4)
        draw_text(c, "?", w / 2 + 110, h / 2 - 70, 120, RED, ARCHIVO)
    def p3(c, w, h):
        rgb(c, (0.80, 0.86, 0.92)); c.paint(); ueno_grave(c, w / 2 - 50, h - 20, 0.55, t, small_dog=False)
    polaroid(ctx, 420, 470, 420, 400, t, 0.5, -0.06, p1, "2011")
    polaroid(ctx, 960, 450, 420, 400, t, 1.3, 0.03, p2, "la leyenda")
    polaroid(ctx, 1500, 470, 420, 400, t, 2.1, 0.07, p3, "91 años")
    sticker(ctx, "quédate hasta el final", 960, 960, t, T * 0.55, style="orange", size=60)

def s04(ctx, t, T):
    bg_plain(ctx, t * 8, 0, NAVY); spotlight(ctx, 960, 0, width=900, length=1000, alpha=0.2)
    rrect(ctx, 600, 150, 720, 720, 20); rgb(ctx, WOOD_D); ctx.fill()
    ctx.save(); rrect(ctx, 630, 180, 660, 660, 10); ctx.clip()
    shibuya_old(ctx, t, dusk=0.7)
    ctx.restore()
    ctx.save(); rrect(ctx, 630, 180, 660, 660, 10); ctx.clip()
    dog(ctx, 930, 900, 1.25, t, look=-0.05)
    ctx.restore()
    tag(ctx, "Hachiko", 960, 930, t, 0.4, size=64)
    sticker(ctx, "historia real", 1600, 260, t, 0.9, style="orange", size=70, rot=0.05)
    counter_box(ctx, 330, 540, "10", "años esperando (casi)", t, 1.4, w=400, size=110)

def s05(ctx, t, T):
    mountains_snow(ctx, t)
    farmhouse(ctx, 1450, 830, 0.9)
    for k in range(4):
        x = 360 + k * 170 + 20 * math.sin(t * 1.5 + k); 
        puppy(ctx, x, 930 + 8 * math.sin(t * 3 + k), 0.75, t + k, flip=k % 2 == 1, eyes="closed" if k == 2 else "open")
    snow(ctx, t, 80, 0.7, 0.6)
    tag(ctx, "noviembre de 1923", 400, 110, t, 0.4, size=46)
    tag(ctx, "Odate, prefectura de Akita", 470, 200, t, 0.8, size=38)
    sticker(ctx, "raza akita", 1450, 230, t, T * 0.45, style="orange", size=70, rot=0.04)

def s06(ctx, t, T):
    sky(ctx, (0.62, 0.58, 0.56), (0.86, 0.82, 0.76), 860)
    p = ease(prog(t, T * 0.45, T * 0.9))
    for k in range(7):
        hx = 60 + k * 270; tilt = (0.12 if k % 2 else -0.10) * (1 - p)
        ctx.save(); ctx.translate(hx + 120, 860); ctx.rotate(tilt); ctx.translate(-hx - 120, -860)
        house_low(ctx, hx, 860, 240, 150 + (k % 3) * 20, seed=k)
        ctx.restore()
        if p > 0.2 and k % 2 == 0:
            for j in range(4):
                ctx.rectangle(hx + j * 70, 860 - 260, 8, 260); rgb(ctx, WOODW_D); ctx.fill()
            ctx.rectangle(hx - 10, 860 - 180, 260, 8); ctx.fill()
    for k in range(5):
        ph = (t * 0.25 + k * 0.2) % 1
        ctx.arc(300 + k * 330, 700 - ph * 500, 60 + 80 * ph, 0, 6.283); rgb(ctx, (0.45, 0.42, 0.42), 0.35 * (1 - ph) * (1 - p)); ctx.fill()
    ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.60, 0.54, 0.46)); ctx.fill()
    KOBA_W.draw(ctx, 1500, feet(0.6, 1010), 0.6, t, "determined", look=(-1, 0), arm_l=60 + 30 * math.sin(t * 4), arm_r=-20)
    calendar("SEP", 1, 1923, RED).blit(ctx, 260, 250, rot=-0.05, scale=0.7 * pop(t, 0.3))
    sticker(ctx, "gran terremoto de Kanto", 1150, 200, t, 0.9, style="orange", size=60, rot=0.03)
    sticker(ctx, "reconstrucción", 1300, 420, t, T * 0.55, style="paper", size=52, rot=-0.03)

def s07(ctx, t, T):
    university(ctx, t)
    UENO.draw(ctx, 1240, feet(0.85, 1030), 0.85, t, "happy", look=(-1, 0), arm_l=40, arm_r=-30)
    shadow(ctx, 900, 1030, 140); dog(ctx, 900, 1030, 0.6, t, pal=JOHN, collar=False)
    shadow(ctx, 1580, 1030, 110); dog(ctx, 1580, 1030, 0.45, t + 1, pal=ESU, flip=True, collar=False)
    tag(ctx, "Hidesaburo Ueno", 380, 110, t, 0.4, size=46)
    tag(ctx, "Universidad Imperial de Tokio", 460, 200, t, 0.8, size=36)
    tag(ctx, "John", 900, 720, t, T * 0.55, size=30); tag(ctx, "Esu", 1580, 790, t, T * 0.62, size=30)
    sticker(ctx, "ingeniería agrícola", 1500, 330, t, 1.4, style="paper", size=48, rot=0.03)
    sticker(ctx, "amaba los perros", 520, 420, t, T * 0.45, style="orange", size=60, rot=-0.04)

def s08(ctx, t, T):
    sky(ctx, (0.55, 0.60, 0.70), (0.82, 0.86, 0.92), 840)
    ctx.rectangle(0, 840, W, H - 840); rgb(ctx, SNOWC); ctx.fill()
    for k in range(6): ctx.move_to(k * 380 - 100, 840); ctx.line_to(k * 380 + 40, 680); ctx.line_to(k * 380 + 180, 840); ctx.close_path(); rgb(ctx, (0.40, 0.48, 0.58), 0.6); ctx.fill()
    wx = lerp(250, 650, t / T)
    KOBA.draw(ctx, wx, feet(0.75, 1020), 0.75, t, "determined", look=(1, 0.2), walk=t * 0.8, arm_l=30, arm_r=-80)
    straw_bag(ctx, wx + 110, 780, 0.75, t)
    snow(ctx, t, 220, 0.9, 1.6, 160)
    map_board(ctx, 1420, 520, 640, 760)
    japan_map(ctx, 1380, 600, 0.8, prog(t, T * 0.45, T * 0.85), t, T * 0.4)
    tag(ctx, "14 de enero de 1924", 380, 110, t, 0.4, size=44)
    sticker(ctx, "bolsa de paja de arroz", 520, 330, t, T * 0.25, style="orange", size=52, rot=-0.03)
    counter_box(ctx, 1420, 990, "~600 km", "de Odate a Tokio", t, T * 0.6, w=380, size=64)

def s09(ctx, t, T):
    sky(ctx, (0.08, 0.10, 0.24), (0.25, 0.28, 0.45), 820); stars(ctx, t, 90, 4, 600); moon_disc(ctx, 1600, 170, 50)
    for k in range(5):
        cx = (k * 520 - t * 60) % (W + 600) - 300
        ctx.move_to(cx - 400, 820); ctx.line_to(cx, 560); ctx.line_to(cx + 400, 820); ctx.close_path(); rgb(ctx, (0.18, 0.22, 0.34)); ctx.fill()
        ctx.move_to(cx - 90, 627); ctx.line_to(cx, 560); ctx.line_to(cx + 90, 627); ctx.close_path(); rgb(ctx, SNOWC, 0.8); ctx.fill()
    ctx.rectangle(0, 820, W, H - 820); rgb(ctx, (0.30, 0.34, 0.45)); ctx.fill()
    rails(ctx, 900)
    tx = lerp(-200, 2300, t / T)
    train(ctx, tx, 900, 0.8, cars=3)
    for k in range(3):
        ph = (t * 0.6 + k * 0.33) % 1
        ctx.arc(tx + 40 - ph * 300, 620 - ph * 120, 30 + 50 * ph, 0, 6.283); rgb(ctx, PAPER, 0.3 * (1 - ph)); ctx.fill()
    h = int(20 * ease(prog(t, 0.5, T * 0.6)))
    counter_box(ctx, 400, 260, f"{h} horas", "en tren", t, 0.3, w=430, size=92)
    tag(ctx, "15 de enero: estación de Ueno, Tokio", 1300, 1010, t, T * 0.55, size=36)
    sticker(ctx, "llegó agotado", 1450, 300, t, T * 0.7, style="orange", size=60, rot=0.04)

def s10(ctx, t, T):
    room(ctx, t)
    bed(ctx, 620, 1000, 1.0)
    puppy(ctx, 620, 1000, 0.8, t, eyes="closed" if t < T * 0.5 else "open")
    YAEKO.draw(ctx, 1080, feet(0.8, 1010), 0.8, t, "happy", look=(-1, 0.3), arm_l=50, arm_r=-30)
    UENO.draw(ctx, 1330, feet(0.85, 1010), 0.85, t, "happy", look=(-1, 0.3), arm_l=20, arm_r=-40)
    rrect(ctx, 1420, 140, 380, 330, 18); rgb(ctx, PAPER); ctx.fill()
    kanji_eight(ctx, 1610, 290, 0.8, t, T * 0.45)
    draw_text(ctx, "Hachi = ocho", 1610, 430, 40, INK, LILITA)
    tag(ctx, "Yaeko Sakano", 1080, 560, t, 0.6, size=36)
    sticker(ctx, "número de buena suerte", 560, 200, t, T * 0.6, style="orange", size=54, rot=-0.03)

def s11(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.0, lit=0.0, camx=lerp(-60, 60, t / T))
    for k, ch in enumerate((PASS1, PASS2)):
        x = (300 + k * 900 + t * 40 * (1 if k == 0 else -1)) % W
        ch.draw(ctx, x, feet(0.5, 1000), 0.5, t + k, "neutral", look=(1 if k == 0 else -1, 0), walk=t, flip=k == 1)
    tag(ctx, "Shibuya, años veinte", 400, 110, t, 0.4, size=46)
    sticker(ctx, "casas bajas", 1500, 200, t, T * 0.35, style="orange", size=64, rot=0.04)
    sticker(ctx, "sin rascacielos", 420, 330, t, T * 0.6, style="paper", size=52, rot=-0.03)

def s12(ctx, t, T):
    half = T * 0.5
    if t < half:
        shibuya_old(ctx, t, dusk=0.0, lit=0.0)
        x = lerp(-150, 780, ease_io(t / half))
        UENO_H.draw(ctx, x, feet(0.75, 1020), 0.75, t, "happy", look=(1, 0.3), walk=t)
        dog(ctx, x + 180, 1020, 0.48, t, pose="walk", walk=t, look=-0.1)
        tag(ctx, "por la mañana", 400, 110, t, 0.3, size=44)
    else:
        u = t - half
        shibuya_old(ctx, t, dusk=0.7, lit=0.8)
        x = lerp(960, 760, ease(prog(u, 0.6, 1.8)))
        UENO_H.draw(ctx, x, feet(0.75, 1020), 0.75, t, "happy", look=(-1, 0.3), arm_l=40, arm_r=-70 if u > 1.5 else -12)
        jump = abs(math.sin(u * 5)) * 30 if u > 1.2 else 0
        dog(ctx, 480, 1020 - jump, 0.5, t, mouth="open" if u > 1.2 else "closed", wag=math.sin(t * 14))
        MASTER.draw(ctx, 1500, feet(0.62, 1000), 0.62, t, "happy", look=(-1, 0), arm_r=-120 + 20 * math.sin(t * 6))
        tag(ctx, "por la tarde", 400, 110, t, half + 0.2, size=44)
        sticker(ctx, "la costumbre", 1450, 230, t, half + 1.0, style="orange", size=66, rot=0.04)

def s13(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    def a(c, w, h):
        sky(c, SKY, (0.92, 0.95, 0.98), h); c.rectangle(0, h * 0.75, w, h); rgb(c, (0.50, 0.66, 0.40)); c.fill()
        UENO.draw(c, w * 0.35, h * 0.75 - 270 * 0.55 + 60, 0.55, t, "happy", look=(1, 0)); dog(c, w * 0.70, h * 0.92, 0.42, t, mouth="open")
    def b(c, w, h):
        sky(c, (0.98, 0.85, 0.65), (1.0, 0.95, 0.85), h); c.rectangle(0, h * 0.75, w, h); rgb(c, (0.50, 0.66, 0.40)); c.fill()
        dog(c, w * 0.30, h * 0.92, 0.42, t, pose="walk", walk=t); dog(c, w * 0.72, h * 0.92, 0.42, t, pal=JOHN, flip=True, collar=False)
    def cc(c, w, h):
        c.save(); c.scale(w / W * 1.6, h / H * 1.6); c.translate(-300, -380); shibuya_old(c, t, dusk=0.7); c.restore()
        dog(c, w * 0.35, h * 0.95, 0.40, t)
    polaroid(ctx, 420, 430, 420, 380, t, 0.5, -0.06, a, "paseos")
    polaroid(ctx, 960, 410, 420, 380, t, 1.2, 0.04, b, "juegos")
    polaroid(ctx, 1500, 430, 420, 380, t, 1.9, 0.07, cc, "esperas")
    m = int(16 * ease(prog(t, T * 0.45, T * 0.8)))
    counter_box(ctx, 960, 920, f"{m} meses", "juntos (enero 1924 - mayo 1925)", t, T * 0.4, w=600, size=80)

def s14(ctx, t, T):
    university(ctx, t)
    a = 1 - 0.85 * ease(prog(t, T * 0.45, T * 0.85))
    UENO.draw(ctx, 960, feet(0.8, 1030), 0.8, t, "neutral", look=(0, 0.2), alpha=a, arm_l=15, arm_r=-15)
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.10, 0.12, 0.20), 0.45 * ease(prog(t, T * 0.45, T * 0.9))); ctx.fill()
    calendar("MAYO", 21, 1925, RED).blit(ctx, 300, 300, rot=-0.05, scale=0.8 * pop(t, 0.3))
    tag(ctx, "Universidad Imperial de Tokio", 1380, 110, t, 0.6, size=38)
    sticker(ctx, "de repente", 1450, 330, t, T * 0.45, style="paper", size=62, rot=0.03)
    counter_box(ctx, 1450, 560, "53 años", "edad del profesor", t, T * 0.6, w=400, size=80)

def s15(ctx, t, T):
    half = T * 0.55
    if t < half:
        shibuya_old(ctx, t, dusk=lerp(0.7, 1.0, t / half), lit=1.0)
        night(ctx, 0.35 * t / half)
        passengers(ctx, t, 0.6, n=8, seed=5)
        dog(ctx, 520, G, 0.75, t, look=-0.1 * math.sin(t * 0.8), wag=0.3)
        tag(ctx, "esa tarde", 380, 110, t, 0.3, size=44)
        sticker(ctx, "esperó", 1450, 230, t, 1.2, style="orange", size=70, rot=0.04)
    else:
        room(ctx, t, wall=(0.55, 0.48, 0.40), floor=(0.55, 0.48, 0.30))
        night(ctx, 0.35)
        coffin(ctx, 1080, 900, 0.9)
        candle(ctx, 640, 900, 1.0, t); candle(ctx, 1520, 900, 1.0, t + 1)
        dog(ctx, 780, 1010, 0.7, t, pose="lie", eyes="sad", wag=0)
        tag(ctx, "el velatorio", 380, 110, t, half + 0.2, size=44)
        sticker(ctx, "dejó de comer", 1450, 230, t, half + 0.9, style="paper", size=60, rot=0.03)

def s16(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY)
    house_low(ctx, 200, 760, 420, 260, seed=3)
    YAEKO.draw(ctx, 760, feet(0.75, 1000), 0.75, t, "sad", look=(1, 0.2), walk=t * 0.5 if t < T * 0.4 else 0)
    suitcase((0.60, 0.40, 0.30)).blit(ctx, 880, 960, scale=0.6)
    p = ease(prog(t, T * 0.35, T * 0.7))
    for k, (x, y, lab) in enumerate(((1350, 300, "tienda de kimonos"), (1350, 700, "Asakusa (15 km)"))):
        string(ctx, 960, 650, x - 220, y, p)
        if p > 0.5:
            rrect(ctx, x - 230, y - 80, 460, 160, 18); rgb(ctx, PAPER); ctx.fill()
            draw_text(ctx, lab, x + 60, y + 4, 38, INK, LILITA)
            dog(ctx, x - 160, y + 70, 0.32, t, eyes="sad", wag=0)
    tag(ctx, "julio de 1925", 380, 110, t, 0.4, size=46)
    sticker(ctx, "sin herencia", 420, 260, t, T * 0.2, style="orange", size=60, rot=-0.03)

def s17(ctx, t, T):
    half = T * 0.55
    if t < half:
        bg_room(ctx, 0, 820, (0.48, 0.40, 0.34), stripes=False)
        ctx.rectangle(0, 820, W, H - 820); rgb(ctx, (0.55, 0.48, 0.38)); ctx.fill()
        ctx.rectangle(520, 640, 24, 380); rgb(ctx, WOODW_D); ctx.fill()
        pull = 30 * max(0, math.sin(t * 3))
        rope(ctx, 532, 760, 930 + pull, 820, 30)
        dog(ctx, 1000 + pull, 1010, 0.7, t, pose="stand", look=-0.1, eyes="sad", wag=0.2)
        tag(ctx, "Asakusa, 1925", 380, 110, t, 0.3, size=44)
        sticker(ctx, "no se adaptó", 1450, 250, t, 1.0, style="orange", size=66, rot=0.04)
    else:
        sky(ctx, (0.98, 0.80, 0.55), (1.0, 0.93, 0.80), 860)
        ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.50, 0.62, 0.38)); ctx.fill()
        for k in range(4): tree_paper(1).blit(ctx, 150 + k * 520, 880, scale=0.7)
        YAEKO.draw(ctx, 600, feet(0.75, 1010), 0.75, t, "sad", look=(1, 0.2), arm_r=-50)
        KOBA.draw(ctx, 1300, feet(0.8, 1010), 0.8, t, "happy", look=(-1, 0.3), arm_l=50)
        dog(ctx, 960, 1010, 0.5, t, mouth="open", look=-0.1)
        tag(ctx, "Kikusaburo Kobayashi, jardinero", 960, 110, t, half + 0.3, size=40)
        sticker(ctx, "cerca de la estación", 1500, 300, t, half + 1.2, style="paper", size=50, rot=0.03)

def s18(ctx, t, T):
    cam = lerp(-500, 0, ease_io(prog(t, 0, T * 0.55)))
    ctx.save(); ctx.translate(-cam, 0)
    shibuya_old(ctx, t, dusk=0.6, lit=0.6)
    house_low(ctx, -560, 940, 380, 220, seed=8)
    ctx.restore()
    x = lerp(-300, 520, ease_io(prog(t, 0, T * 0.55))) if t < T * 0.55 else 520
    if t < T * 0.55: dog(ctx, x, G, 0.62, t, pose="walk", walk=t)
    else: dog(ctx, 520, G, 0.75, t, look=-0.05)
    if t > T * 0.55: passengers(ctx, t, T * 0.6, n=6, seed=9)
    tag(ctx, "cada tarde", 380, 110, t, 0.4, size=46)
    sticker(ctx, "otra vez a la estación", 1420, 230, t, T * 0.6, style="orange", size=56, rot=0.04)

def s19(ctx, t, T):
    k = min(2, int(t / (T / 3)))
    shibuya_old(ctx, t, dusk=0.6 if k == 2 else 0.2, lit=0.5, weather=["rain", "snow", None][k])
    dog(ctx, 960, G, 0.78, t, look=-0.05, eyes="sad" if k < 2 else "open", wag=0.2)
    if k == 0: rain_l(ctx, t)
    if k == 1: snow(ctx, t, 150, 0.9)
    for i, yr in enumerate(("1926", "1927", "1928")):
        year_card(ctx, 380 + i * 400, 180, yr, t, i * T / 3 + 0.2, col=PAPER, size=64, rot=(-0.05, 0.03, -0.02)[i])
    sticker(ctx, "el perro seguía allí", 1500, 420, t, T * 0.75, style="orange", size=54, rot=0.04)

def s20(ctx, t, T):
    sky(ctx, (0.98, 0.84, 0.62), (1.0, 0.94, 0.82), 860)
    ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.55, 0.62, 0.40)); ctx.fill()
    house_low(ctx, 120, 870, 520, 300, seed=4)
    rec = ease(prog(t, T * 0.5, T * 0.9))
    dog(ctx, 980, 1010, 0.95, t, droop=0.8, thin=1 - rec, eyes="sad" if rec < 0.5 else "open", wag=0.3 + rec)
    KOBA.draw(ctx, 1450, feet(0.8, 1010), 0.8, t, "happy", look=(-1, 0.3), arm_l=60)
    ctx.arc(1330, 960, 50, 0, 3.14); rgb(ctx, (0.30, 0.45, 0.65)); ctx.fill()
    ring_c(ctx, 960, 690, 90, t, T * 0.25)
    tag(ctx, "1929", 380, 110, t, 0.4, size=54)
    sticker(ctx, "la oreja caída", 560, 330, t, T * 0.3, style="orange", size=64, rot=-0.04)
    sticker(ctx, "sarna", 1500, 330, t, T * 0.45, style="paper", size=56, rot=0.03)

def s21(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.3, lit=0.3)
    sepia(ctx, 0.15)
    cow = prog(t, T * 0.35, T * 0.45) - prog(t, T * 0.7, T * 0.8)
    dog(ctx, 700 - 40 * cow, G, 0.72, t, eyes="sad", look=0.15 * cow, wag=0)
    PASS3.draw(ctx, 470, feet(0.62, 1010), 0.62, t, "shout", look=(1, 0), arm_r=-70 * cow - 10)
    VENDOR.draw(ctx, 1150, feet(0.62, 1010), 0.62, t, "neutral", look=(-1, 0), arm_l=60 + 40 * prog(t, T * 0.6, T * 0.7))
    splash(ctx, 1060, 760, t, T * 0.62)
    KID1.draw(ctx, 1500, feet(0.45, 1010), 0.45, t, "happy", look=(-1, 0), arm_l=40 * math.sin(t * 6))
    sticker(ctx, "no todos lo querían", 960, 160, t, 0.5, style="orange", size=60, rot=-0.02)
    tag(ctx, "según los relatos de la época", 1450, 330, t, T * 0.3, size=32)

def s22(ctx, t, T):
    half = T * 0.5
    if t < half:
        sky(ctx, SKY, (0.92, 0.95, 0.98), 860); ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.72, 0.64, 0.52)); ctx.fill()
        house_low(ctx, 1300, 870, 480, 280, seed=6)
        x = lerp(300, 1000, ease_io(t / half))
        POLICE.draw(ctx, x, feet(0.75, 1010), 0.75, t, "happy", look=(1, 0), walk=t, arm_r=-30)
        dog(ctx, x + 230, 1010, 0.5, t, pose="walk", walk=t, droop=0.7)
        rope(ctx, x + 50, 870, x + 230 + 70, 760, 40)
        tag(ctx, "de vuelta a casa de los Kobayashi", 520, 110, t, 0.3, size=38)
        sticker(ctx, "le robaban el collar", 520, 260, t, 1.0, style="paper", size=50, rot=-0.03)
    else:
        shibuya_old(ctx, t, dusk=0.75, lit=0.8)
        grill(ctx, 1250, 1000, 1.0, t)
        VENDOR.draw(ctx, 1450, feet(0.7, 1010), 0.7, t, "happy", look=(-1, 0.3), arm_l=80)
        dog(ctx, 820, G, 0.68, t, droop=0.7, mouth="open", look=-0.1, wag=math.sin(t * 10))
        skewer(ctx, 1080, 760, 0.35, -0.3)
        tag(ctx, "yakitori", 1250, 700, t, half + 0.5, size=40)
        sticker(ctx, "también hubo gente buena", 700, 200, t, half + 0.8, style="orange", size=54, rot=-0.02)

def s23(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.5, lit=0.4)
    dog(ctx, 620, G, 0.72, t, droop=0.8, look=-0.05, thin=0.3)
    x = lerp(1600, 1100, ease(prog(t, 0.3, T * 0.4)))
    if t > T * 0.6: x = lerp(1100, 860, ease(prog(t, T * 0.6, T)))
    SAITO.draw(ctx, x, feet(0.72, 1010), 0.72, t, "surprised" if t < T * 0.6 else "neutral", look=(-1, 0.3), walk=t if t < T * 0.4 else 0, arm_r=-60)
    note(4, PAPER, 120, 100).blit(ctx, x + 60, 800, rot=0.1, scale=0.8)
    tag(ctx, "Hirokichi Saito", 380, 110, t, 0.4, size=46)
    sticker(ctx, "protector de los perros japoneses", 1100, 230, t, 1.2, style="paper", size=44, rot=0.02)
    sticker(ctx, "lo siguió", 1500, 420, t, T * 0.6, style="orange", size=64, rot=0.04)

def s24(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1100, alpha=0.2)
    newspaper(ctx, 960, 560, 1.05, t, 0.3, "LLEVA SIETE AÑOS", "esperando a su difunto dueño", rot=-0.03 + 0.01 * math.sin(t))
    tag(ctx, "Tokio Asahi, 1932", 380, 110, t, 0.8, size=44)
    sticker(ctx, "conmovió a Japón", 1560, 820, t, T * 0.5, style="orange", size=60, rot=0.05)

def s25(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.4, lit=0.4)
    for k, (ch, x, ar) in enumerate(((PASS2, 360, -60), (GIRL1, 560, -80), (MASTER, 1360, -40), (PASS1, 1560, -70))):
        ch.draw(ctx, x, feet(0.6, 1010), 0.6, t + k, "happy", look=(1 if x < 960 else -1, 0.3), arm_r=ar if x < 960 else None, arm_l=None if x < 960 else -ar)
    dog(ctx, 960, G, 0.72, t, droop=0.8, mouth="open", wag=math.sin(t * 9))
    for k in range(6):
        ph = (t * 0.4 + k / 6) % 1
        heart(ctx, 760 + k * 80 + 20 * math.sin(t + k), 640 - ph * 320, 22, RED, 0.8 * (1 - ph))
    rrect(ctx, 650, 120, 620, 150, 20); rgb(ctx, PAPER); ctx.fill()
    draw_text(ctx, "HACHI", 860, 200, 90, INK, ARCHIVO)
    if t > T * 0.5:
        sc = pop(t, T * 0.5)
        ctx.save(); ctx.translate(1140, 200); ctx.scale(sc, sc); draw_text(ctx, "-KO", 0, 0, 90, RED, ARCHIVO); ctx.restore()
    sticker(ctx, "cariñoso y respetuoso", 1550, 380, t, T * 0.6, style="paper", size=44, rot=0.04)

def s26(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    for k in range(5):
        letter(ctx, 300 + k * 140, 420 + (k % 2) * 60, 0.55, t, 0.3 + k * 0.35, rot=-0.2 + k * 0.1)
    coin_jar(ctx, 1450, 900, 1.2, fill=0.2 + 0.7 * ease(prog(t, 1.0, T * 0.8)))
    GIRL1.draw(ctx, 820, feet(0.6, 1040), 0.6, t, "happy", look=(1, 0), arm_r=-60)
    GIRL2.draw(ctx, 1040, feet(0.6, 1040), 0.6, t + 1, "happy", look=(1, 0), arm_r=-40)
    tag(ctx, "enero de 1934", 380, 110, t, 0.4, size=46)
    sticker(ctx, "para una estatua", 1450, 250, t, T * 0.35, style="orange", size=62, rot=0.04)
    sticker(ctx, "y una queja", 520, 860, t, T * 0.65, style="paper", size=52, rot=-0.03)

def s27(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.1, lit=0.0)
    pedestal_dog(ctx, 1080, 1000, 0.85, t)
    p = ease(prog(t, T * 0.3, T * 0.5))
    if p < 1:
        ctx.rectangle(900, 1000 - 0.85 * 640 + p * 520, 360, (0.85 * 640) * (1 - p)); rgb(ctx, RED); ctx.fill()
    dog(ctx, 700, G, 0.62, t, droop=0.8, look=-0.15, thin=0.3)
    crowd(ctx, t * 0.2, 950, n=8, seed=4, speed=20, s=0.42)
    for k in range(14):
        ph = (t * 0.5 + k / 14) % 1
        if p > 0.9: ctx.rectangle(200 + k * 120, ph * 900, 14, 22); rgb(ctx, [RED, MUSTARD, TEAL, PAPER][k % 4], 0.9); ctx.fill()
    tag(ctx, "21 de abril de 1934", 380, 110, t, 0.4, size=46)
    tag(ctx, "escultor: Teru Ando", 400, 200, t, 0.8, size=36)
    sticker(ctx, "frente a su propia estatua", 1450, 200, t, T * 0.55, style="orange", size=54, rot=0.04)

def s28(ctx, t, T):
    room(ctx, t, wall=(0.70, 0.62, 0.50))
    rrect(ctx, 480, 160, 960, 480, 12); rgb(ctx, (0.18, 0.28, 0.24)); ctx.fill_preserve(); ctx.set_line_width(16); rgb(ctx, WOODW_D); ctx.stroke()
    ctx.save(); ctx.rectangle(480, 160, 960, 480); ctx.clip()
    dog(ctx, 760, 590, 0.85, 0, pal=((0.18, 0.28, 0.24), (0.30, 0.42, 0.36), PAPER), collar=False, blink=False, droop=0.6)
    ctx.restore()
    draw_text(ctx, "LEALTAD", 1180, 400, 70, PAPER, LILITA)
    for k, ch in enumerate((KID1, GIRL1, GIRL2, KID1)):
        ch.draw(ctx, 380 + k * 380, feet(0.55, 1080), 0.55, t + k, "neutral", look=(0, -1), arm_l=20, arm_r=-20)
    sticker(ctx, "ejemplo de lealtad", 1600, 760, t, T * 0.35, style="orange", size=56, rot=0.04)
    stamp(ctx, "símbolo nacional", 250, 420, t, T * 0.6, size=50, rot=-0.12)

def s29(ctx, t, T):
    shibuya_old(ctx, t, dusk=1.0, lit=1.0)
    night(ctx, 0.5); stars(ctx, t, 50, 3, 400); moon_disc(ctx, 1600, 160, 45)
    dog(ctx, 700, G, 0.78, t, pose="lie", droop=0.8, thin=0.7, eyes="closed" if (t % 6) < 3 else "sad", wag=0)
    tag(ctx, "1934 - 1935", 380, 110, t, 0.4, size=46)
    sticker(ctx, "le costaba caminar", 1400, 300, t, T * 0.3, style="orange", size=60, rot=0.04)
    sticker(ctx, "dormía en la estación", 1350, 480, t, T * 0.6, style="paper", size=50, rot=-0.03)

def s30(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.0, lit=0.0)
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.40, 0.50, 0.70), 0.35); ctx.fill()
    a = 0.5 + 0.2 * math.sin(t * 1.2)
    _ell(ctx, 520, G - 10, 150, 22); rgb(ctx, PAPER, 0.18 * a); ctx.fill()
    dog(ctx, 520, G, 0.75, t, alpha=0.18, blink=False, wag=0, droop=0.8)
    calendar("MARZO", 8, 1935, NAVY).blit(ctx, 1500, 300, rot=0.05, scale=0.75 * pop(t, 0.4))
    counter_box(ctx, 960, 200, "9 años y 10 meses", "desde la muerte del profesor (casi)", t, T * 0.45, w=760, size=70)
    tag(ctx, "tenía 11 años", 1500, 560, t, T * 0.7, size=40)

def s31(ctx, t, T):
    cemetery(ctx, t)
    ueno_grave(ctx, 560, 900, 0.9, t)
    for k in range(10):
        ph = (t * 0.15 + k / 10) % 1
        _ell(ctx, (100 + k * 190 + 60 * math.sin(t * 0.5 + k)) % W, ph * 900, 9, 6, t + k); rgb(ctx, (0.98, 0.75, 0.82), 0.9); ctx.fill()
    rrect(ctx, 1080, 150, 760, 760, 20); rgb(ctx, (0.25, 0.26, 0.32)); ctx.fill()
    ctx.save(); rrect(ctx, 1100, 170, 720, 720, 14); ctx.clip()
    rgb(ctx, (0.40, 0.42, 0.50)); ctx.paint(); spotlight(ctx, 1460, 170, length=700, width=500, alpha=0.25, lamp=False)
    museum_case(ctx, 1440, 780, 0.8, t)
    ctx.restore()
    tag(ctx, "cementerio de Aoyama, Tokio", 460, 110, t, 0.4, size=40)
    tag(ctx, "Museo Nacional de la Naturaleza y la Ciencia", 1300, 980, t, T * 0.5, size=32)
    sticker(ctx, "junto al profesor", 560, 260, t, T * 0.3, style="orange", size=56, rot=-0.03)

def s32(ctx, t, T):
    sky(ctx, (0.45, 0.45, 0.48), (0.68, 0.66, 0.64), 860)
    ctx.rectangle(0, 860, W, H - 860); rgb(ctx, (0.50, 0.46, 0.42)); ctx.fill()
    station(ctx, 960, 800, 0.9, t)
    lift = ease(prog(t, T * 0.35, T * 0.8)) * 500
    ctx.save(); ctx.rectangle(0, 0, W, 1000); ctx.clip()
    dog(ctx, 1500, 1000 - 0.8 * 290 - lift, 0.72, t, bronze=True, collar=False, blink=False)
    ctx.restore()
    ctx.save(); ctx.translate(1500, 1000); ctx.scale(0.8, 0.8)
    ctx.rectangle(-170, -260, 340, 260); _fill(ctx, (0.70, 0.68, 0.64)); ctx.restore()
    crane_hook(ctx, 1520, 1000 - 0.8 * 290 - lift - 250, 0)
    sepia(ctx, 0.25)
    tag(ctx, "1944", 380, 110, t, 0.4, size=56)
    sticker(ctx, "metal para la guerra", 560, 330, t, 1.0, style="orange", size=58, rot=-0.03)
    stamp(ctx, "fundida", 1500, 300, t, T * 0.8, size=80, rot=-0.10)

def s33(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.2, lit=0.1)
    pedestal_dog(ctx, 1200, 1010, 0.85, t, alpha=ease(prog(t, 0.3, 1.5)), new=True)
    Char("takeshi", outfit=(0.40, 0.36, 0.30), hair=HAIR_DARK, style="short", skin=ASKIN, skirt=False).draw(ctx, 700, feet(0.72, 1010), 0.72, t, "happy", look=(1, -0.2), arm_r=-70)
    tag(ctx, "1948", 380, 110, t, 0.4, size=56)
    tag(ctx, "Takeshi Ando, hijo del escultor", 450, 200, t, 0.8, size=36)
    rrect(ctx, 1360, 260, 440, 110, 14); rgb(ctx, (0.15, 0.40, 0.30)); ctx.fill()
    draw_text(ctx, "salida Hachiko", 1580, 316, 48, PAPER, LILITA)
    sticker(ctx, "en el mismo lugar", 700, 420, t, T * 0.5, style="orange", size=58, rot=-0.03)

def s34(ctx, t, T):
    mountains_snow(ctx, t)
    ctx.rectangle(0, 0, W, H); rgb(ctx, (1.0, 0.85, 0.55), 0.18); ctx.fill()
    HELEN.draw(ctx, 820, feet(0.85, 1010), 0.85, t, "happy", look=(1, 0.3), arm_r=-60, arm_l=20)
    PASS1.draw(ctx, 1460, feet(0.8, 1010), 0.8, t, "happy", look=(-1, 0.3), arm_l=60)
    puppy(ctx, 1140, 900 + 6 * math.sin(t * 2), 0.8, t, flip=False)
    tag(ctx, "julio de 1937", 380, 110, t, 0.4, size=46)
    tag(ctx, "Helen Keller en Akita", 430, 200, t, 0.8, size=38)
    sticker(ctx, "Kamikaze", 1150, 620, t, T * 0.55, style="orange", size=60, rot=0.04)
    sticker(ctx, "primer akita en EE. UU.", 1450, 260, t, T * 0.75, style="paper", size=46, rot=-0.03)

def s35(ctx, t, T):
    half = T * 0.45
    if t < half:
        sky(ctx, SKY, (0.90, 0.95, 0.98), 640); sun(ctx, 1600, 180, 70)
        AV.ocean(ctx, t, 640)
        ship(ctx, lerp(300, 1500, t / half), 740, 0.8, t)
        tag(ctx, "1939: Kenzan", 380, 110, t, 0.3, size=46)
        sticker(ctx, "rumbo a Estados Unidos", 1300, 300, t, 1.0, style="orange", size=56, rot=0.03)
    else:
        bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1100, alpha=0.2)
        film_frame(ctx, 600, 560, 640, 520, t, half + 0.3, "1987", "Hachiko Monogatari")
        film_frame(ctx, 1320, 560, 640, 520, t, half + 1.2, "2009", "Siempre a tu lado")
        ctx.save(); ctx.rectangle(300, 420, 600, 300); ctx.clip(); dog(ctx, 600, 740, 0.45, t) if t > half + 0.3 else None; ctx.restore()
        ctx.save(); ctx.rectangle(1020, 420, 600, 300); ctx.clip(); dog(ctx, 1320, 740, 0.45, t, flip=True) if t > half + 1.2 else None; ctx.restore()
        sticker(ctx, "en el cine", 960, 150, t, half + 0.6, style="orange", size=64, rot=-0.02)

def s36(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    ctx.save(); ctx.translate(960, 560); ctx.rotate(-0.03); ctx.scale(pop(t, 0.3), pop(t, 0.3))
    ctx.rectangle(-420, -360, 840, 720); rgb(ctx, (0.95, 0.92, 0.82)); ctx.fill()
    draw_text(ctx, "AUTOPSIA, 1935", 0, -300, 54, INK, ARCHIVO)
    _ell(ctx, 0, 20, 260, 180); rgb(ctx, (0.95, 0.75, 0.70)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, INK); ctx.stroke()
    for k in range(4):
        if t > 1.0 + k * 0.5: skewer(ctx, -120 + k * 80, -60 + (k % 2) * 90, 0.45, -0.6 + k * 0.35)
    ctx.restore()
    counter_box(ctx, 1620, 560, "4", "palitos de yakitori", t, T * 0.5, w=360, size=110)
    sticker(ctx, "la leyenda", 360, 200, t, 0.8, style="orange", size=70, rot=-0.04)

def s37(ctx, t, T):
    bg_room(ctx, 0, 820, (0.82, 0.88, 0.90), stripes=False)
    ctx.rectangle(0, 820, W, H - 820); rgb(ctx, (0.72, 0.76, 0.78)); ctx.fill()
    rrect(ctx, 120, 780, 700, 40, 8); rgb(ctx, (0.55, 0.58, 0.62)); ctx.fill()
    microscope(ctx, 300, 780, 0.9)
    SCI1.draw(ctx, 560, feet(0.75, 1040), 0.75, t, "surprised" if t > T * 0.5 else "neutral", look=(-1, 0.2), arm_l=60)
    scan_screen(ctx, 1320, 470, 760, 520, t, 0.5, reveal=prog(t, 1.0, T * 0.5))
    SCI2.draw(ctx, 1680, feet(0.7, 1050), 0.7, t + 2, "neutral", look=(-1, -0.2), arm_l=70)
    tag(ctx, "Universidad de Tokio, 2011", 420, 110, t, 0.4, size=42)
    sticker(ctx, "cáncer y filariasis", 1320, 830, t, T * 0.45, style="orange", size=56, rot=0.03)
    if t > T * 0.7:
        skewer(ctx, 520, 270, 0.6, -0.2); stamp(ctx, "no fue eso", 520, 420, t, T * 0.72, size=70, rot=-0.12)

def s38(ctx, t, T):
    university(ctx, t)
    ctx.save(); ctx.translate(960, 1040); ctx.scale(0.95, 0.95)
    ctx.rectangle(-360, -120, 720, 120); _fill(ctx, (0.62, 0.60, 0.58))
    ctx.restore()
    UENO_B.draw(ctx, 1100, feet(0.85, 1040 - 114), 0.85, 0, "happy", look=(-1, 0.3), arm_l=70, arm_r=-110, blink=False)
    ctx.save(); ctx.translate(820, 925); ctx.rotate(-0.35)
    dog(ctx, 0, 0, 0.62, 0, pose="stand", bronze=True, collar=False, blink=False, mouth="open", droop=0.6, wag=0.6)
    ctx.restore()
    for k in range(8):
        ph = (t * 0.3 + k / 8) % 1
        ctx.arc(700 + k * 70, 700 - ph * 300, 6, 0, 6.283); rgb(ctx, (1.0, 0.92, 0.55), 1 - ph); ctx.fill()
    tag(ctx, "2015, Universidad de Tokio", 420, 110, t, 0.4, size=44)
    tag(ctx, "80 años de su muerte", 440, 200, t, 0.8, size=36)
    sticker(ctx, "el reencuentro", 1500, 260, t, T * 0.5, style="orange", size=66, rot=0.04)

def s39(ctx, t, T):
    room(ctx, t, wall=(0.55, 0.48, 0.40), floor=(0.55, 0.48, 0.30)); night(ctx, 0.3)
    candle(ctx, 1300, 860, 1.2, t)
    YAEKO_V.draw(ctx, 820, feet(0.85, 1020), 0.85, t, "sad", look=(1, 0.2), arm_r=-40)
    letter(ctx, 1150, 560, 0.6, t, 0.6, rot=0.06)
    tag(ctx, "Yaeko Sakano (murió en 1961)", 480, 110, t, 0.4, size=40)
    sticker(ctx, "su deseo", 1500, 260, t, T * 0.4, style="orange", size=64, rot=0.04)
    sticker(ctx, "no se cumplió", 1450, 420, t, T * 0.7, style="paper", size=52, rot=-0.03)

def s40(ctx, t, T):
    half = T * 0.4
    if t < half:
        bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.2)
        letter(ctx, 960, 560, 1.0, t, 0.3, rot=-0.04)
        magnifier().blit(ctx, 1080 + 60 * math.sin(t), 500, rot=0.0, scale=1.0)
        SHIO.draw(ctx, 1550, feet(0.8, 1030), 0.8, t, "surprised", look=(-1, 0.2), arm_l=60)
        tag(ctx, "2013: profesor Sho Shiozawa", 450, 110, t, 0.3, size=40)
    else:
        cemetery(ctx, t)
        ueno_grave(ctx, 900, 900, 1.0, t, names=t > half + 1.0)
        for k in range(12):
            ph = (t * 0.15 + k / 12) % 1
            _ell(ctx, (60 + k * 170 + 60 * math.sin(t * 0.5 + k)) % W, ph * 900, 9, 6, t + k); rgb(ctx, (0.98, 0.75, 0.82), 0.9); ctx.fill()
        tag(ctx, "19 de mayo de 2016", 380, 110, t, half + 0.2, size=44)
        counter_box(ctx, 1560, 300, "91 años", "después de la muerte del profesor", t, half + 0.8, w=560, size=86)
        sticker(ctx, "los tres, juntos", 1500, 560, t, half + 1.8, style="orange", size=62, rot=0.04)

def s41(ctx, t, T):
    ctx.save(); ctx.rectangle(0, 0, W / 2, H); ctx.clip()
    ctx.save(); ctx.translate(-480, 0); shibuya_old(ctx, t, dusk=0.3, lit=0.3); sepia(ctx, 0.3)
    dog(ctx, 960, G, 0.7, t, eyes="sad", droop=0.8, wag=0)
    PASS3.draw(ctx, 1220, feet(0.6, 1010), 0.6, t, "shout", look=(-1, 0), arm_l=60 * max(0, math.sin(t * 2)))
    ctx.restore(); ctx.restore()
    ctx.save(); ctx.rectangle(W / 2, 0, W / 2, H); ctx.clip()
    ctx.save(); ctx.translate(480, 0); modern_shibuya(ctx, t)
    pedestal_dog(ctx, 960, 1010, 0.7, t, new=True)
    for k, (ch, x) in enumerate(((TOUR1, 700), (TOUR2, 1220))):
        ch.draw(ctx, x, feet(0.6, 1040), 0.6, t + k, "happy", look=(1 if x < 960 else -1, -0.2), arm_r=-100 if x < 960 else None, arm_l=100 if x > 960 else None)
        if (t * 1.5 + k) % 2 < 0.12: flash(ctx, 0.15)
    ctx.restore(); ctx.restore()
    ctx.rectangle(W / 2 - 6, 0, 12, H); rgb(ctx, PAPER); ctx.fill()
    sticker(ctx, "lo empujaban", 480, 200, t, 0.5, style="paper", size=56, rot=-0.03)
    sticker(ctx, "fotos con él", 1440, 200, t, 1.2, style="paper", size=56, rot=0.03)
    sticker(ctx, "cambió la mirada", 960, 470, t, T * 0.55, style="orange", size=64)

def s42(ctx, t, T):
    a = ease(prog(t, T * 0.4, T * 0.7))
    shibuya_old(ctx, t, dusk=0.75, lit=0.8)
    dog(ctx, 960, G, 0.78, t, look=-0.05)
    if a > 0:
        ctx.push_group(); modern_shibuya(ctx, t); pedestal_dog(ctx, 960, 1010, 0.8, t, new=True)
        crowd(ctx, t, 930, n=10, seed=7, s=0.42)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    tag(ctx, "21 de mayo de 1925", 380, 110, t, 0.4, size=44)
    if a > 0.5: tag(ctx, "hoy", 1600, 110, t, T * 0.6, size=50)
    sticker(ctx, "sigue esperando", 1450, 300, t, T * 0.75, style="orange", size=62, rot=0.04)
    if t > T * 0.85: tag(ctx, "cada 8 de marzo: ceremonia", 960, 430, t, T * 0.85, size=40)

def s43(ctx, t, T):
    bg_plain(ctx, t * 6, 0, NAVY); spotlight(ctx, 960, 0, width=1000, alpha=0.18)
    dog(ctx, 960, 980, 1.0, t, droop=0.8, look=-0.1 * math.sin(t))
    card_box_simple(ctx, 420, 520, "¿lealtad?", t, 0.6)
    card_box_simple(ctx, 1500, 520, "¿costumbre?", t, 1.4)
    sticker(ctx, "te leo en los comentarios", 960, 140, t, T * 0.5, style="orange", size=58)

def s44(ctx, t, T):
    shibuya_old(ctx, t, dusk=0.8, lit=0.9)
    UENO_H.draw(ctx, 1150, feet(0.75, 1020), 0.75, t, "happy", look=(-1, 0.3), arm_l=40, arm_r=-30)
    dog(ctx, 820, 1020, 0.55, t, mouth="open", wag=math.sin(t * 10), look=-0.1)
    for i, w in enumerate(("like", "suscríbete", "compártela")):
        card_box_simple(ctx, 400 + i * 560, 260, w, t, 0.4 + i * 0.4)
    sticker(ctx, "nos vemos en la próxima historia", 960, 560, t, T * 0.5, style="orange", size=52)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 45)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
