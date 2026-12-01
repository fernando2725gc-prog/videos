# Escenas: historia real de Juliane Koepcke (ejemplo completo)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *

def s01(ctx, t, T):
    jungle_bg(ctx, t)
    seated(ctx, JULIANE, 820, 820, 1.4, t, expr="eyes_closed" if t < T * 0.3 else "scared", look=(0.5, -0.8), rot=0.18)
    jungle_fg(ctx, t)
    tag(ctx, "24 de diciembre de 1971", W / 2, 90, t, 0.4, size=44)
    if t > T * 0.62:
        altimeter(ctx, 1640, 520, 3000 * ease(prog(t, T * 0.62, T * 0.9)), 640)
    sticker(ctx, "3 km de altura", 820, 1000, t, T * 0.8, style="orange", size=72)

def s02(ctx, t, T):
    camx = t * 40
    jungle_bg(ctx, t, camx)
    JULIANE.draw(ctx, 960, 760, 0.75, t, "scared", look=(math.sin(t * 1.3), 0), arm_l=20, arm_r=-20)
    rain(ctx, t, 120, 0.2)
    jungle_fg(ctx, t, camx)
    tag(ctx, "Amazonas", 960, 110, t, 0.3, size=44)
    sticker(ctx, "nadie", 700, 280, t, T * 0.25, size=110, rot=-0.05)
    sticker(ctx, "solo la selva", 1240, 330, t, T * 0.45, style="orange", size=80, rot=0.04)

def s03(ctx, t, T):
    bg_room(ctx, 0, 880)
    spotlight(ctx, 560, 0, width=800, length=900, alpha=0.18)
    HANS.draw(ctx, 560, 600, 1.15, t, "neutral", arm_r=-95)
    corkboard().blit(ctx, 1320, 470, scale=0.95 * back(prog(t, 0.2, 0.55)))
    note(0, MUSTARD, 380, 260, "UNA FRASE").blit(ctx, 1320, 470, rot=-0.04, scale=back(prog(t, T * 0.3, T * 0.4)))
    mx = 1320 + 120 * math.sin(t * 1.4); magnifier().blit(ctx, mx, 520, scale=0.75 * prog(t, T * 0.4, T * 0.5))
    sticker(ctx, "podría salvarte a ti", 1320, 860, t, T * 0.62, style="orange", size=72)

def s04(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY)
    spotlight(ctx, 620, 0, width=900, length=1000, alpha=0.2)
    p = back(prog(t, 0.1, 0.5))
    ctx.save(); ctx.translate(620, 540); ctx.rotate(-0.05); ctx.scale(p, p)
    rrect(ctx, -250, -330, 500, 640, 10); rgb(ctx, PAPER); ctx.fill()
    ctx.rectangle(-215, -295, 430, 470); rgb(ctx, SKY); ctx.fill()
    ctx.restore()
    if p > 0.5:
        ctx.save(); ctx.translate(620, 540); ctx.rotate(-0.05); ctx.rectangle(-215 * p, -295 * p, 430 * p, 470 * p); ctx.clip()
        JULIANE.draw(ctx, 0, 40, 1.1 * p, t, "happy", glasses=True)
        ctx.restore()
        draw_text(ctx, "Juliane, 1971", 610, 800, 40, INK, LILITA)
    sticker(ctx, "LA HISTORIA REAL DE", 1320, 380, t, 0.6, size=60)
    sticker(ctx, "JULIANE KOEPCKE", 1320, 520, t, 1.0, style="orange", size=96, rot=0.02)
    sticker(ctx, "quédate hasta el final", 1320, 720, t, T * 0.55, size=56, rot=-0.03)

def s05(ctx, t, T):
    bg_room(ctx, 0, 880)
    spotlight(ctx, 520, 0, width=900, length=900, alpha=0.16)
    MARIA.draw(ctx, 380, 600, 1.0, t, "happy", look=(0.6, 0))
    HANS.draw(ctx, 680, 600, 1.0, t + 1, "happy", look=(-0.6, 0))
    tag(ctx, "María · experta en aves", 380, 300, t, T * 0.15, size=34)
    tag(ctx, "Hans-Wilhelm · biólogo", 700, 240, t, T * 0.3, size=34, rot=0.04)
    for k in range(3):
        bx = 300 + ((t * 120 + k * 260) % 900); by = 180 + 30 * math.sin(t * 3 + k)
        ctx.save(); ctx.translate(bx, by); ctx.scale(0.6, 0.6)
        ctx.move_to(-40, 0); ctx.curve_to(-20, -26, -6, -8, 0, 0); ctx.curve_to(6, -8, 20, -26, 40, 0); ctx.set_line_width(7); rgb(ctx, PAPER); ctx.stroke(); ctx.restore()
    p = prog(t, T * 0.55, T * 0.75)
    peru_board().blit(ctx, 1440, 520, scale=0.62 * back(p))
    if p > 0.9:
        pin(ctx, 1440 + 0.62 * 120, 520 + 0.62 * (-20))
        tag(ctx, "Panguana · 1968", 1500, 380, t, T * 0.78, size=38)
    sticker(ctx, "en el corazón de la selva", 1440, 930, t, T * 0.8, style="orange", size=60)

def s06(ctx, t, T):
    jungle_bg(ctx, t)
    hut_paper().blit(ctx, 1500, 760, scale=1.1)
    HANS.draw(ctx, 560, 650, 1.0, t, "happy", arm_r=-100, look=(1, 0))
    JULIANE.draw(ctx, 860, 690, 0.85, t + 2, "neutral", look=(-1, -0.3), glasses=True)
    jungle_fg(ctx, t)
    for i, (lab, c) in enumerate((("qué plantas no tocar", PAPER), ("cómo moverse", PAPER), ("qué hacer si te pierdes", "orange"))):
        sticker(ctx, lab, 1200 + (i % 2) * 120, 240 + i * 140, t, T * (0.32 + i * 0.13), style="orange" if c == "orange" else "paper", size=60, rot=(-1) ** i * 0.03)

def s07(ctx, t, T):
    bg_room(ctx, 0, 940, stripes=True)
    spotlight(ctx, 820, 0, width=1100, length=960, alpha=0.14)
    peru_board().blit(ctx, 820, 500, scale=back(prog(t, 0.1, 0.5)))
    lima = (820 - 260, 500 + 80); puc = (820 + 140, 500 - 40)
    if t > 0.6:
        pin(ctx, *lima); pin(ctx, *puc, TEAL)
        tag(ctx, "Lima", lima[0] - 40, lima[1] + 60, t, 0.7, size=34); tag(ctx, "Pucallpa", puc[0] + 30, puc[1] - 70, t, 0.9, size=34)
    p = prog(t, T * 0.55, T * 0.95)
    string(ctx, *lima, *puc, p)
    if p > 0: paper_plane().blit(ctx, lerp(lima[0], puc[0], p), lerp(lima[1], puc[1], p) - 20, rot=-0.3, scale=0.5)
    ticket().blit(ctx, 1600, 330, rot=0.06, scale=0.8 * back(prog(t, T * 0.4, T * 0.5)))
    calendar("diciembre", 24, 1971, RED).blit(ctx, 1600, 700, rot=-0.05, scale=0.7 * back(prog(t, T * 0.2, T * 0.3)))
    tag(ctx, "Nochebuena", 1600, 880, t, T * 0.3, size=36)
    sticker(ctx, "menos de 1 hora", 820, 990, t, T * 0.82, style="orange", size=60)

def s08(ctx, t, T):
    shake = 10 * prog(t, T * 0.3, T * 0.45) * math.sin(t * 38)
    ctx.save(); ctx.translate(shake, shake * 0.4)
    rrect(ctx, -40, -40, W + 80, H + 80, 0); rgb(ctx, (0.88, 0.85, 0.76)); ctx.fill()
    ctx.rectangle(-40, 0, W + 80, 150); rgb(ctx, (0.78, 0.75, 0.66)); ctx.fill()
    for k in range(4):
        rrect(ctx, 80 + k * 470, 20, 400, 110, 14); rgb(ctx, (0.70, 0.67, 0.58)); ctx.fill()
    for k in range(4):
        wx = 240 + k * 470
        rrect(ctx, wx - 80, 240, 160, 220, 70); rgb(ctx, (0.72, 0.70, 0.62)); ctx.fill()
        rrect(ctx, wx - 64, 256, 128, 188, 60)
        ctx.save(); ctx.clip()
        storm_sky(ctx, t); rain(ctx, t, 60, 0.5)
        if t > T * 0.85: flash(ctx, 0.8 * (1 - prog(t, T * 0.85, T)))
        ctx.restore()
    for k in range(3):
        seated(ctx, (MARIA if k == 1 else (JULIANE if k == 2 else LUMBER[1])), 420 + k * 560, 820, 1.25, t + k,
               expr="scared" if t > T * 0.35 else "neutral", look=(1, -0.5) if k == 2 and t > T * 0.8 else (0, 0), glasses=True if k == 2 else None)
    for i, c in enumerate((ORANGE, TEAL, MUSTARD)):
        ft = prog(t, T * 0.45 + i * 0.3, T * 0.65 + i * 0.3)
        if ft > 0: suitcase(c).blit(ctx, 500 + i * 520, lerp(80, 700, ft * ft), rot=ft * 2 * (1 if i % 2 else -1), scale=0.8)
    ctx.restore()
    tag(ctx, "20 minutos después", W / 2, 200, t, 0.3, size=42)
    sticker(ctx, "tormenta", 960, 560, t, T * 0.3, style="orange", size=90, t1=T * 0.75)

def s09(ctx, t, T):
    storm_sky(ctx, t)
    for i, x in enumerate((200, 760, 1350, 1800)): cloud_paper((0.30, 0.32, 0.40)).blit(ctx, (x - t * 40) % (W + 300) - 150, 200 + (i % 2) * 100, scale=1.5)
    br = ease(prog(t, T * 0.68, T * 0.9))
    sh = 8 * math.sin(t * 40) * prog(t, 0, 0.3) * (1 - prog(t, 0.6, 1.2))
    for half in (0, 1):
        ctx.save()
        ctx.rectangle(0 if half == 0 else 960 + sh, 0, 960 + sh if half == 0 else W, H); ctx.clip()
        dx = (-1 if half == 0 else 1) * br * 140; dy = br * (40 if half else 90)
        plane_paper().blit(ctx, 960 + sh + dx, 560 + dy, rot=-0.04 + (-0.25 if half == 0 else 0.3) * br, scale=1.7)
        ctx.restore()
    if br > 0:
        rnd = random.Random(3)
        for k in range(14):
            ang = rnd.uniform(0, 6.28); d = br * rnd.uniform(80, 360)
            ctx.save(); ctx.translate(960 + d * math.cos(ang), 560 + d * math.sin(ang)); ctx.rotate(ang + br * 3)
            ctx.rectangle(-12, -6, 24, 12); rgb(ctx, PAPER if k % 2 else GRAY); ctx.fill(); ctx.restore()
    bolt_paper().blit(ctx, 1150, 330, rot=0.2, scale=1.4 * back(prog(t, 0.05, 0.25)), alpha=1 - prog(t, 0.9, 1.4))
    flash(ctx, 0.75 * (1 - prog(t, 0.1, 0.6)))
    rain(ctx, t, 140, 0.25)
    if T * 0.25 < t < T * 0.66:
        bubble_sprite("«esto es el fin»", 54).blit(ctx, 520, 250, scale=back(prog(t, T * 0.25, T * 0.32)))
    tag(ctx, "un rayo", 1400, 120, t, 0.2, size=44)

def s10(ctx, t, T):
    p = t / T
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, lerp(0.35, 0.50, p), lerp(0.48, 0.68, p), lerp(0.62, 0.78, p)); g.add_color_stop_rgb(1, 0.70, 0.82, 0.86)
    ctx.set_source(g); ctx.paint()
    for k in range(18):
        x = (k * 131) % W; y = (k * 293 - t * 1500) % (H + 300) - 150
        ctx.move_to(x, y); ctx.line_to(x, y + 120); ctx.set_line_width(4); rgb(ctx, PAPER, 0.35); ctx.stroke()
    cs = lerp(0.35, 2.4, p * p)
    ctx.save(); ctx.translate(W / 2, H + 120 - 200 * p); ctx.scale(cs, cs)
    for k in range(13):
        tree_paper(k % 2, (0.18, 0.48, 0.28) if k % 3 else (0.24, 0.56, 0.32)).blit(ctx, (k - 6) * 150, (k % 3) * 20, scale=0.9)
    ctx.restore()
    for k in range(4): cloud_paper(PAPER).blit(ctx, (k * 600 + 200) % W, (k * 380 - t * 900) % (H + 400) - 200, scale=1.3, alpha=0.7)
    seated(ctx, JULIANE, 960 + 40 * math.sin(t * 1.7), 440, 0.95, t, expr="scared", rot=t * 2.2)
    altimeter(ctx, 1700, 540, 3000 * (1 - ease_io(p * 0.98)), 700)
    if T * 0.35 < t < T * 0.8:
        bubble_sprite("«como brócolis gigantes»", 44).blit(ctx, 560, 220, scale=back(prog(t, T * 0.35, T * 0.42)))
    blackout(ctx, ease(prog(t, T * 0.84, T * 0.98)))

def s11(ctx, t, T):
    jungle_bg(ctx, t, dark=0.2)
    JULIANE.draw(ctx, 620, 700, 1.15, t, "swollen" if t < T * 0.8 else "determined", arm_l=8, arm_r=-30)
    jungle_fg(ctx, t)
    marks = [("clavícula rota", (600, 640), (980, 320)), ("herida en el brazo", (690, 690), (1040, 470)), ("un ojo hinchado", (650, 600), (1060, 200))]
    for i, (lab, a, b) in enumerate(marks):
        t0 = T * (0.25 + i * 0.12)
        if t > t0:
            pp = ease(prog(t, t0, t0 + 0.4)); ctx.move_to(*a); ctx.line_to(lerp(a[0], b[0], pp), lerp(a[1], b[1], pp)); ctx.set_line_width(4); rgb(ctx, PAPER); ctx.stroke()
            ctx.arc(*a, 8, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
        tag(ctx, lab, b[0] + 140, b[1], t, t0 + 0.3, size=36)
    stamp(ctx, "SIN GAFAS", 1500, 640, t, T * 0.62, size=60, rot=0.08)
    sticker(ctx, "pero estaba viva", 1320, 880, t, T * 0.8, style="orange", size=80)
    day_cal(ctx, 1, 1760, 170, 0.5, t, 0.3)

def s12(ctx, t, T):
    jungle_bg(ctx, t)
    calling = t < T * 0.45
    JULIANE.draw(ctx, 760, 720, 1.0, t, "shout" if calling else ("surprised" if t > T * 0.7 else "sad"), look=(-1, 0) if calling else (1, 0), arm_l=150 if calling else 15, arm_r=-30)
    if calling:
        bubble_sprite("¡MAMÁ!", 70).blit(ctx, 520, 330, scale=back(prog(t, T * 0.1, T * 0.18)))
        for k in range(3):
            r = 80 + ((t * 200 + k * 90) % 300); ctx.arc(640, 560, r, math.pi * 0.8, math.pi * 1.2); ctx.set_line_width(5); rgb(ctx, PAPER, 0.5 * (1 - r / 400)); ctx.stroke()
    bag = prog(t, T * 0.45, T * 0.6)
    if bag > 0:
        ctx.save(); ctx.translate(1060, 860); ctx.scale(back(bag), back(bag))
        rrect(ctx, -60, -80, 120, 150, 14); rgb(ctx, PAPER); ctx.fill()
        for i, c in enumerate((ORANGE, MUSTARD, TEAL, RED)): ctx.arc(-30 + i * 20, -10 + (i % 2) * 24, 14, 0, 6.283); rgb(ctx, c); ctx.fill()
        ctx.restore()
        tag(ctx, "caramelos", 1060, 720, t, T * 0.5, size=34)
    a = prog(t, T * 0.7, T * 0.8)
    if a > 0:
        for k in range(4):
            r = 60 + ((t * 140 + k * 70) % 280); ctx.arc(1600, 620, r, -0.7, 0.7); ctx.set_line_width(7); rgb(ctx, SKY, a * (1 - r / 340)); ctx.stroke()
        sticker(ctx, "agua", 1600, 420, t, T * 0.74, style="orange", size=90)
    jungle_fg(ctx, t)

def s13(ctx, t, T):
    bg_room(ctx, 0, 900)
    spotlight(ctx, 960, 0, width=1500, length=920, alpha=0.14)
    tag(ctx, "la frase de su padre", 960, 90, t, 0.2, size=44)
    cards = [("BUSCA AGUA", ic_drop, TEAL), ("RÍO ABAJO", ic_arrow, ORANGE), ("AHÍ VIVE GENTE", ic_house, MUSTARD)]
    for i, (lab, ic, col) in enumerate(cards):
        t0 = T * (0.12 + i * 0.25)
        _, dy, p = slide_in(t, t0, dy=500)
        card(lab, ic, col).blit(ctx, 420 + i * 540, 500 + dy + bob(t, i, 4), rot=(-1) ** i * 0.03)
        if i < 2:
            pp = prog(t, t0 + 0.6, t0 + 1.0)
            x1 = 600 + i * 540; x2 = lerp(x1, x1 + 140, pp)
            if pp > 0:
                ctx.move_to(x1, 500); ctx.line_to(x2, 500); ctx.set_line_width(8); rgb(ctx, PAPER); ctx.stroke()
    HANS.draw(ctx, 1780, 820, 0.6, t, "happy")

def s14(ctx, t, T):
    camx = t * 70
    jungle_bg(ctx, t, camx)
    river(ctx, t, 820, 260, 120)
    JULIANE.draw(ctx, 820, 790 + 6 * math.sin(t * 3), 0.85, t, "determined", walk=t * 0.9, look=(1, 0))
    ctx.rectangle(0, 900, W, 180); rgb(ctx, (0.22, 0.45, 0.55), 0.55); ctx.fill()
    rx = (1700 - t * 260) % (W + 400) - 200
    ctx.save(); ctx.translate(rx, 990); ctx.scale(1.6, 0.8); ctx.arc(0, 0, 50, 0, 6.283); ctx.restore(); rgb(ctx, (0.10, 0.20, 0.25), 0.55); ctx.fill()
    jungle_fg(ctx, t, camx)
    sticker(ctx, "río abajo", 600, 200, t, T * 0.12, style="orange", size=80)
    sticker(ctx, "arrastra los pies", 1300, 260, t, T * 0.62, size=70, rot=0.03)
    day_cal(ctx, 2 if t < T * 0.5 else 3, 1760, 170, 0.5, t, 0.2)

def s15(ctx, t, T):
    jungle_bg(ctx, t, rays=False)
    hx = lerp(-300, W + 300, prog(t, 0.3, T * 0.75))
    helicopter().blit(ctx, hx, 170 + 10 * math.sin(t * 2), rot=0.05)
    ctx.move_to(hx - 160 * math.cos(t * 25), 105); ctx.line_to(hx + 160 * math.cos(t * 25), 105); ctx.set_line_width(8); rgb(ctx, INK); ctx.stroke()
    JULIANE.draw(ctx, 960, 900, 0.55, t, "shout", arm_l=160, arm_r=-160, look=(0, -1), alpha=0.95)
    for i in range(7): tree_paper(i % 2, (0.12, 0.34, 0.22)).blit(ctx, i * 300 - 60, 1060, scale=1.6)
    jungle_fg(ctx, t)
    sticker(ctx, "nadie podía verla", 960, 520, t, T * 0.55, style="orange", size=84)
    day_cal(ctx, 3, 1760, 170, 0.5, t, 0.2)

def s16(ctx, t, T):
    jungle_bg(ctx, t, dark=0.5, rays=False)
    seat_paper().blit(ctx, 760, 820, rot=-0.35, scale=1.4)
    JULIANE.draw(ctx, 1320, 760, 0.95, t, "sad", look=(-1, 0.2))
    jungle_fg(ctx, t)
    ctx.rectangle(0, 0, W, H); rgb(ctx, (0.05, 0.08, 0.12), 0.25); ctx.fill()
    sticker(ctx, "ninguno era su madre", 960, 200, t, T * 0.35, size=70)
    day_cal(ctx, 4, 1760, 170, 0.5, t, 0.2)

def s17(ctx, t, T):
    camx = t * 45
    jungle_bg(ctx, t, camx, dark=0.3)
    river(ctx, t, 830, 250, 80)
    JULIANE.draw(ctx, 900, 800, 0.85, t, "hurt", walk=t * 0.5, look=(1, 0.3), tilt=0.06)
    jungle_fg(ctx, t, camx)
    energy(ctx, 120, 140, 1 - 0.75 * prog(t, 0, T))
    n = 5 - int(5 * prog(t, T * 0.15, T * 0.45))
    for i in range(5):
        ctx.arc(150 + i * 50, 260, 16, 0, 6.283); rgb(ctx, (ORANGE, MUSTARD, TEAL, RED, ORANGE)[i] if i < n else (0.3, 0.35, 0.3)); ctx.fill()
    sticker(ctx, "siguió caminando", 960, 330, t, T * 0.7, style="orange", size=80)
    d = 5 + int(3 * prog(t, 0, T))
    day_cal(ctx, d, 1760, 170, 0.5, t, 0.2)

def s18(ctx, t, T):
    jungle_bg(ctx, t)
    river(ctx, t, 860, 220, 60)
    _, _, p = slide_in(t, T * 0.12, dx=0)
    ctx.save(); ctx.translate(520, 880); ctx.scale(back(prog(t, T * 0.12, T * 0.3)), back(prog(t, T * 0.12, T * 0.3)))
    ctx.move_to(-220, 0); ctx.curve_to(-120, 70, 120, 70, 220, 0); ctx.close_path(); rgb(ctx, WOOD_D); ctx.fill(); ctx.restore()
    hut_paper().blit(ctx, 1240, 720, scale=1.25 * back(prog(t, T * 0.25, T * 0.4)))
    JULIANE.draw(ctx, 860, 790, 0.8, t, "surprised" if t < T * 0.55 else "determined", look=(1, -0.3))
    gp = prog(t, T * 0.5, T * 0.6)
    if gp > 0:
        ctx.save(); ctx.translate(1600, 760); ctx.scale(back(gp), back(gp)); ctx.rotate(-0.4 * prog(t, T * 0.7, T * 0.8))
        rrect(ctx, -60, -80, 120, 160, 14); rgb(ctx, RED); ctx.fill(); rrect(ctx, 20, -110, 30, 40, 6); ctx.fill(); ctx.restore()
        tag(ctx, "gasolina", 1600, 600, t, T * 0.55, size=34)
    jungle_fg(ctx, t)
    sticker(ctx, "una cabaña", 960, 200, t, T * 0.3, style="orange", size=80)
    day_cal(ctx, 9, 1760, 170, 0.5, t, 0.2)

def s19(ctx, t, T):
    jungle_bg(ctx, t)
    river(ctx, t, 860, 220, 60)
    hut_paper().blit(ctx, 1560, 720, scale=1.0)
    for i in range(3):
        dx, _, _ = slide_in(t, T * 0.08 + i * 0.3, dx=-700)
        LUMBER[i].draw(ctx, 300 + i * 200 + dx, 760, 0.8, t + i, "surprised" if t < T * 0.45 else "happy", look=(1, 0))
    JULIANE.draw(ctx, 1150, 770, 0.8, t, "sad" if t < T * 0.45 else "happy", look=(-1, 0))
    if T * 0.25 < t < T * 0.6:
        bubble_sprite("¿un espíritu del agua?", 42).blit(ctx, 500, 330, scale=back(prog(t, T * 0.25, T * 0.32)))
    jungle_fg(ctx, t)
    a = ease(prog(t, T * 0.78, T * 0.86))
    if a > 0:
        ctx.rectangle(0, 0, W, H); rgb(ctx, NAVY_D, 0.8 * a); ctx.fill()
        sticker(ctx, "11 DÍAS", 960, 500, t, T * 0.8, style="orange", size=200)
    else:
        day_cal(ctx, 10, 1760, 170, 0.5, t, 0.2)

def s20(ctx, t, T):
    bg_plain(ctx, 0, 0, NAVY)
    rrect(ctx, 260, 330, 1400, 420, 210); rgb(ctx, PAPER); ctx.fill()
    ctx.move_to(1620, 420); ctx.line_to(1800, 540); ctx.line_to(1620, 660); ctx.close_path(); ctx.fill()
    k = 0
    for col in range(23):
        for row in range(4):
            x = 420 + col * 52; y = 410 + row * 72 + (30 if row >= 2 else 0)
            sole = (col, row) == (11, 2)
            show = prog(t, 0.2 + k * 0.01, 0.3 + k * 0.01)
            gone = prog(t, T * 0.4 + (k % 23) * 0.02, T * 0.45 + (k % 23) * 0.02) if not sole else 0
            c = ORANGE if sole and t > T * 0.4 else lerp_c(TEAL, GRAY, gone)
            if show > 0:
                rrect(ctx, x - 18, y - 22, 36, 44, 8); rgb(ctx, c, 0.35 + 0.65 * (1 - gone * 0.6)); ctx.fill()
            k += 1
    tag(ctx, "vuelo 508 · 92 personas", 960, 220, t, 0.2, size=44)
    stamp(ctx, "1 SOBREVIVIENTE", 960, 880, t, T * 0.5, size=80)


def s21(ctx, t, T):
    bg_room(ctx, 0, 900)
    spotlight(ctx, 1500, 0, width=800, length=900, alpha=0.16)
    ctx.rectangle(120, 520, 1050 * ease(prog(t, 0.2, T * 0.7)), 10); rgb(ctx, PAPER); ctx.fill()
    steps = [("Alemania", lambda x, y, s: note(3, PAPER, 160, 120).blit(ctx, x, y, scale=s)),
             ("doctora", lambda x, y, s: cap().blit(ctx, x, y, scale=0.7 * s)),
             ("murciélagos", lambda x, y, s: bat().blit(ctx, x, y + 10 * math.sin(t * 6), scale=0.8 * s)),
             ("Panguana", lambda x, y, s: tree_paper(1, GREEN).blit(ctx, x, y + 70, scale=0.45 * s))]
    for i, (lab, f) in enumerate(steps):
        t0 = T * (0.12 + i * 0.15); x = 220 + i * 300
        s = back(prog(t, t0, t0 + 0.35))
        if s > 0:
            ctx.arc(x, 525, 16, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
            f(x, 400, s)
        tag(ctx, lab, x, 610, t, t0 + 0.2, size=34, rot=(-1) ** i * 0.04)
    JULIANE.draw(ctx, 1500, 620, 1.05, t, "happy", glasses=True)
    for k in range(3):
        bat().blit(ctx, 1500 + 300 * math.cos(t * 1.2 + k * 2.1), 260 + 60 * math.sin(t * 2.5 + k), scale=0.45, alpha=prog(t, T * 0.45, T * 0.55))
    sticker(ctx, "reserva natural protegida", 960, 950, t, T * 0.75, style="orange", size=64)

def s22(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY)
    spotlight(ctx, 620, 0, width=900, length=1000, alpha=0.18)
    clapper().blit(ctx, 620, 540, rot=-0.05, scale=1.2 * back(prog(t, 0.2, 0.55)))
    tag(ctx, "Werner Herzog", 620, 220, t, 0.5, size=46)
    ticket().blit(ctx, 1380, 500, rot=0.06, scale=1.0 * back(prog(t, T * 0.45, T * 0.55)))
    stamp(ctx, "SIN PLAZA", 1400, 520, t, T * 0.8, size=80)
    sticker(ctx, "ese mismo vuelo", 1380, 800, t, T * 0.55, style="orange", size=70)

def s23(ctx, t, T):
    bg_room(ctx, 0, 900)
    spotlight(ctx, 960, 0, width=1500, length=920, alpha=0.14)
    cards = [("CALMA", ic_heart, TEAL), ("RECORDAR", ic_bulb, MUSTARD), ("NO RENDIRSE", ic_steps, ORANGE)]
    for i, (lab, ic, col) in enumerate(cards):
        _, dy, _ = slide_in(t, T * (0.28 + i * 0.12), dy=600)
        card(lab, ic, col).blit(ctx, 420 + i * 540, 470 + dy, rot=(-1) ** i * 0.03)
    sticker(ctx, "el siguiente paso", 960, 860, t, T * 0.78, style="orange", size=80)

def s24(ctx, t, T):
    camx = t * 50
    jungle_bg(ctx, t, camx)
    river(ctx, t, 830, 250, 100)
    p = prog(t, 0, T)
    JULIANE.draw(ctx, lerp(500, 1400, p), 800, 0.85, t, "determined", walk=t * 0.9, look=(1, 0))
    jungle_fg(ctx, t, camx)
    tag(ctx, "24 de diciembre de 1971", 960, 100, t, 0.3, size=44)
    sticker(ctx, "siguiendo el agua", 960, 300, t, T * 0.7, style="orange", size=80)
    blackout(ctx, 0)

def s25(ctx, t, T):
    bg_room(ctx, 0, 900)
    spotlight(ctx, 1150, 0, width=1100, length=920, alpha=0.14)
    corkboard().blit(ctx, 1150, 460, scale=1.1 * back(prog(t, 0.1, 0.45)))
    for i, (lab, col) in enumerate((("el miedo", PAPER), ("la soledad", MUSTARD), ("seguir caminando", SKY))):
        note(1, col, 340, 170, lab).blit(ctx, 850 + i * 300, 440 + (i % 2) * 40, rot=(-1) ** i * 0.06, scale=back(prog(t, T * (0.2 + i * 0.08), T * (0.26 + i * 0.08))))
    JULIANE.draw(ctx, 340, 640, 0.9, t, "neutral", arm_r=-80)
    sticker(ctx, "¿qué habría sido lo más difícil?", 1150, 140, t, 0.3, style="orange", size=60)
    sticker(ctx, "cuéntamelo en comentarios", 1150, 860, t, T * 0.55, size=60)

def s26(ctx, t, T):
    bg_plain(ctx, t * 10, 0, NAVY)
    spotlight(ctx, 960, 0, width=1200, length=1000, alpha=0.18)
    press = 1 - 0.08 * math.sin(clamp(prog(t, T * 0.4, T * 0.5)) * math.pi)
    sub = t > T * 0.47
    sticker(ctx, "SUSCRITO" if sub else "SUSCRÍBETE", 960, 420, t, 0.3, style="paper" if sub else "orange", size=110 * press)
    sticker(ctx, "like", 760, 600, t, T * 0.2, size=70, rot=-0.05)
    sticker(ctx, "comparte", 1160, 600, t, T * 0.28, size=70, rot=0.05)
    JULIANE.draw(ctx, 1600, 700, 0.8, t, "happy", arm_r=-140 + 25 * math.sin(t * 8))
    tag(ctx, "nos vemos en la próxima historia", 960, 860, t, T * 0.55, size=46)

SCENES = {f"s{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 27)}
ORDER = list(SCENES)

wrap = make_wrap(SCENES, ORDER)
