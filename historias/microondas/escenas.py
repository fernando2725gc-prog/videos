# Cómo funciona el microondas (formato explicativo, kit/explicar.py)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
from comun import *
from explicar import *
from chars import Char, HAIR_DARK

YEL = (0.99, 0.83, 0.42); TEALBG = (0.55, 0.82, 0.84); PEACH = (0.98, 0.72, 0.58)
MINT = (0.70, 0.88, 0.74); LILAC = (0.78, 0.74, 0.92); SKYB = (0.62, 0.82, 0.96)
KITCHEN = (0.93, 0.86, 0.74); COPPER = (0.80, 0.50, 0.28); STEEL = (0.78, 0.80, 0.84)
WAVE = (0.98, 0.78, 0.15); CHOC = (0.42, 0.24, 0.14); CHOC_L = (0.62, 0.38, 0.22)
SOUP = (0.95, 0.55, 0.25); ICE = (0.80, 0.93, 1.0)
GUIA = Explicador(acc=ORANGE)
SPENCER = Char("spencer", outfit=(0.32, 0.30, 0.28), hair=(0.55, 0.55, 0.55), style="short", glasses=True, skirt=False)

# ------------------------------------------------------------ piezas
def wave(ctx, x1, y, x2, amp, wl, t, color=WAVE, lw=8, speed=1.5, alpha=1.0, p=1.0):
    """onda senoidal que avanza de x1 a x2 (p recorta su avance)"""
    xe = lerp(x1, x2, clamp(p))
    if xe <= x1 + 2: return
    ctx.new_path(); ctx.move_to(x1, y + amp * math.sin(-t * speed * 6.283))
    x = x1
    while x < xe:
        x += 6
        ctx.line_to(x, y + amp * math.sin((x - x1) / wl * 6.283 - t * speed * 6.283))
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, color, alpha); ctx.stroke()

def bowl(ctx, x, y, s, t, hot_edge=0.0, ice=0.0):
    """tazón visto de frente con sopa; hot_edge burbujas en la orilla, ice centro congelado"""
    ctx.new_path(); ctx.save(); ctx.translate(x, y - 20 * s); ctx.scale(150 * s, 34 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    rgb(ctx, SOUP); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    if ice > 0:
        ctx.new_path(); ctx.save(); ctx.translate(x, y - 20 * s); ctx.scale(80 * s, 18 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        rgb(ctx, ICE, ice); ctx.fill()
        for k in range(3):
            ctx.new_path(); ctx.move_to(x - 40 * s + k * 35 * s, y - 28 * s); ctx.line_to(x - 30 * s + k * 35 * s, y - 14 * s)
            ctx.set_line_width(3); rgb(ctx, WHITE, ice); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - 150 * s, y - 20 * s); ctx.curve_to(x - 140 * s, y + 90 * s, x + 140 * s, y + 90 * s, x + 150 * s, y - 20 * s)
    ctx.curve_to(x + 100 * s, y + 10 * s, x - 100 * s, y + 10 * s, x - 150 * s, y - 20 * s)
    rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - 120 * s, y + 20 * s); ctx.curve_to(x - 60 * s, y + 46 * s, x + 60 * s, y + 46 * s, x + 120 * s, y + 20 * s)
    ctx.set_line_width(8 * s); rgb(ctx, TEAL); ctx.stroke()
    if hot_edge > 0:
        for k in range(6):
            side = -1 if k % 2 else 1
            ph = (t * 1.2 + k / 6) % 1
            bx = x + side * (110 + 18 * (k // 2)) * s
            ctx.new_path(); ctx.arc(bx, y - 30 * s - ph * 60 * s, (6 + 6 * ph) * s, 0, 6.283); rgb(ctx, WHITE, hot_edge * (1 - ph)); ctx.fill()
            heat_waves(ctx, x + side * 120 * s, y - 70 * s, t + k * 0.3, n=1, h=90 * s, alpha=hot_edge * 0.8)

def microwave(ctx, x, y, s, t, on=False, open_p=0.0, inside=None, timer=None, xray=0.0, plate_spin=None):
    """horno de microondas de frente; inside(ctx, cx, cy, s) dibuja dentro de la ventana/cámara"""
    w, h = 760 * s, 440 * s
    x0, y0 = x - w / 2, y - h / 2
    rrect(ctx, x0 + 14 * s, y0 + 18 * s, w, h, 30 * s); rgb(ctx, (0, 0, 0), 0.22); ctx.fill()
    outline_box(ctx, x0, y0, w, h, STEEL, r=30 * s)
    for (px, py) in ((x0 + 60 * s, y0 + h), (x0 + w - 100 * s, y0 + h)):
        rrect(ctx, px, py, 40 * s, 18 * s, 5 * s); rgb(ctx, OUT); ctx.fill()
    # cámara (siempre se dibuja, la puerta la tapa)
    cw, ch = 470 * s, 330 * s
    cx0, cy0 = x0 + 40 * s, y0 + 55 * s
    rrect(ctx, cx0, cy0, cw, ch, 14 * s)
    rgb(ctx, (1.0, 0.93, 0.62) if on else (0.62, 0.64, 0.66)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.save(); rrect(ctx, cx0, cy0, cw, ch, 14 * s); ctx.clip()
    if on:
        g = cairo.RadialGradient(cx0 + cw / 2, cy0, 10, cx0 + cw / 2, cy0, cw)
        g.add_color_stop_rgba(0, 1, 1, 0.85, 0.7); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0.0); ctx.set_source(g); ctx.paint()
    # plato
    pcx, pcy = cx0 + cw / 2, cy0 + ch - 50 * s
    ctx.new_path(); ctx.save(); ctx.translate(pcx, pcy); ctx.scale(190 * s, 30 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    rgb(ctx, (0.88, 0.95, 0.98)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    if plate_spin is not None:
        a = plate_spin
        ctx.new_path(); ctx.arc(pcx + 150 * s * math.cos(a), pcy + 22 * s * math.sin(a), 7 * s, 0, 6.283); rgb(ctx, ORANGE); ctx.fill()
    if inside: inside(ctx, pcx, pcy - 40 * s, s)
    ctx.restore()
    # puerta
    if open_p < 1:
        dw = w * 0.69 * (1 - ease_io(open_p))
        if dw > 4:
            wx0, wy0, ww, wh = x0 + 40 * s * (dw / (w * 0.69)), cy0, max(1, cw * (dw / (w * 0.69))), ch
            ctx.new_path(); rrect(ctx, x0, y0, dw, h, 30 * s); rrect(ctx, wx0, wy0, ww, wh, 12 * s)
            ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(ctx, (0.25, 0.27, 0.32)); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
            rrect(ctx, x0, y0, dw, h, 30 * s); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
            if xray < 1:
                ctx.save(); rrect(ctx, wx0, wy0, ww, wh, 12 * s); ctx.clip()
                rgb(ctx, (0, 0, 0), 0.35 * (1 - xray)); ctx.paint()
                # rejilla de puntos
                st = 18 * s
                yy = wy0 + st / 2
                while yy < wy0 + wh:
                    xx = wx0 + st / 2
                    while xx < wx0 + ww:
                        ctx.new_sub_path(); ctx.arc(xx, yy, 5 * s, 0, 6.283); xx += st
                    yy += st
                rgb(ctx, (0.1, 0.1, 0.12), 0.25 + 0.4 * (1 - xray)); ctx.fill()
                ctx.restore()
            rrect(ctx, wx0, wy0, ww, wh, 12 * s); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    # panel
    px0 = x0 + w * 0.70
    outline_box(ctx, px0 + 10 * s, y0 + 40 * s, w * 0.27, 80 * s, (0.12, 0.20, 0.18), r=10 * s, lw=5)
    if timer is not None:
        draw_text(ctx, timer, px0 + 10 * s + w * 0.135, y0 + 82 * s, 52 * s, (0.4, 1.0, 0.6), ARCHIVO)
    for i in range(3):
        for j in range(3):
            ctx.new_path(); ctx.arc(px0 + 60 * s + j * 62 * s, y0 + 180 * s + i * 58 * s, 20 * s, 0, 6.283)
            rgb(ctx, (0.92, 0.92, 0.94)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    rrect(ctx, px0 + 30 * s, y0 + 360 * s, w * 0.22, 46 * s, 10 * s); rgb(ctx, (0.3, 0.75, 0.45) if on else GRAY); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    draw_text(ctx, "INICIO", px0 + 30 * s + w * 0.11, y0 + 385 * s, 26 * s, WHITE, ARCHIVO)
    return (cx0, cy0, cw, ch)

def molecule(ctx, x, y, s, ang, signs=False, jitter=0.0, t=0.0):
    """molécula de agua: oxígeno rojo grande, dos hidrógenos blancos"""
    if jitter:
        x += jitter * math.sin(t * 37 + x); y += jitter * math.cos(t * 41 + y)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    for a in (-0.92, 0.92):
        hx, hy = 52 * s * math.cos(a), 52 * s * math.sin(a)
        ctx.new_path(); ctx.arc(hx, hy, 24 * s, 0, 6.283); rgb(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(4 * s + 1); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 40 * s, 0, 6.283); rgb(ctx, (0.88, 0.25, 0.22)); ctx.fill_preserve(); ctx.set_line_width(4 * s + 1); rgb(ctx, OUT); ctx.stroke()
    if signs:
        draw_text(ctx, "−", -20 * s, 2 * s, 46 * s, WHITE, ARCHIVO)
        draw_text(ctx, "+", 70 * s, 2 * s, 46 * s, OUT, ARCHIVO)
    ctx.restore()

def field_arrow(ctx, x, y, L, t, freq=0.5, label=True):
    """flecha de campo eléctrico que cambia de sentido"""
    d = 1 if math.sin(t * freq * 6.283) >= 0 else -1
    ctx.new_path(); ctx.move_to(x - L / 2 * d, y); ctx.line_to(x + L / 2 * d, y); ctx.set_line_width(12); rgb(ctx, WAVE); ctx.stroke()
    tip = x + L / 2 * d
    ctx.new_path(); ctx.move_to(tip + 30 * d, y); ctx.line_to(tip - 10 * d, y - 28); ctx.line_to(tip - 10 * d, y + 28); ctx.close_path()
    rgb(ctx, WAVE); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    if label: draw_text(ctx, "campo eléctrico", x, y - 50, 36, OUT, LILITA)
    return d

def magnetron(ctx, x, y, s, t, on=True):
    """corte del magnetrón: ánodo de cobre con cavidades y electrones en espiral"""
    R = 220 * s
    ctx.new_path(); ctx.arc(x, y, R, 0, 6.283); rgb(ctx, COPPER); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, R * 0.55, 0, 6.283); rgb(ctx, (0.15, 0.13, 0.16)); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k in range(8):
        a = k * math.pi / 4
        cx, cy = x + R * 0.72 * math.cos(a), y + R * 0.72 * math.sin(a)
        ctx.new_path(); ctx.arc(cx, cy, R * 0.13, 0, 6.283); rgb(ctx, (0.15, 0.13, 0.16)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + R * 0.53 * math.cos(a), y + R * 0.53 * math.sin(a)); ctx.line_to(cx, cy)
        ctx.set_line_width(R * 0.07); rgb(ctx, (0.15, 0.13, 0.16)); ctx.stroke()
        if on and int(t * 8 + k) % 2 == 0:
            ctx.new_path(); ctx.arc(cx, cy, R * 0.06, 0, 6.283); rgb(ctx, WAVE); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, R * 0.12, 0, 6.283); rgb(ctx, (1.0, 0.55, 0.2) if on else GRAY); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    if on:
        for k in range(10):
            ph = (t * 0.6 + k / 10) % 1
            a = ph * 6.283 * 2 + k
            r = R * (0.14 + 0.36 * ph)
            ctx.new_path(); ctx.arc(x + r * math.cos(a), y + r * math.sin(a), 7 * s + 2, 0, 6.283); rgb(ctx, (0.55, 0.85, 1.0)); ctx.fill()

def magnet_bar(ctx, x, y, w, h, top_n=True):
    outline_box(ctx, x - w / 2, y - h / 2, w, h / 2, RED if top_n else (0.25, 0.45, 0.85), r=10, lw=5)
    outline_box(ctx, x - w / 2, y, w, h / 2, (0.25, 0.45, 0.85) if top_n else RED, r=10, lw=5)
    draw_text(ctx, "N" if top_n else "S", x, y - h / 4 + 2, h * 0.28, WHITE, ARCHIVO)
    draw_text(ctx, "S" if top_n else "N", x, y + h / 4 + 2, h * 0.28, WHITE, ARCHIVO)

def bottle(ctx, x, y, s, t):
    ctx.new_path(); ctx.move_to(x - 30 * s, y - 160 * s); ctx.line_to(x - 30 * s, y - 100 * s)
    ctx.curve_to(x - 80 * s, y - 70 * s, x - 80 * s, y - 40 * s, x - 80 * s, y); ctx.line_to(x - 80 * s, y + 140 * s)
    ctx.line_to(x + 80 * s, y + 140 * s); ctx.line_to(x + 80 * s, y); ctx.curve_to(x + 80 * s, y - 40 * s, x + 80 * s, y - 70 * s, x + 30 * s, y - 100 * s)
    ctx.line_to(x + 30 * s, y - 160 * s); ctx.close_path(); rgb(ctx, (0.55, 0.80, 0.62), 0.85); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        ctx.new_path(); ctx.arc(x, y - 175 * s, (30 + 120 * ph) * s, math.pi * 1.15, math.pi * 1.85); ctx.set_line_width(5); rgb(ctx, OUT, 1 - ph); ctx.stroke()

def chocolate(ctx, x, y, s, melt=None, rot=0.0):
    """barra de chocolate (melt: lista de x relativos -1..1 donde se derrite)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    w, h = 440 * s, 140 * s
    outline_box(ctx, -w / 2, -h / 2, w, h, CHOC, r=10 * s, lw=5)
    for i in range(1, 8):
        ctx.new_path(); ctx.move_to(-w / 2 + i * w / 8, -h / 2 + 8 * s); ctx.line_to(-w / 2 + i * w / 8, h / 2 - 8 * s)
        ctx.set_line_width(4); rgb(ctx, (0.30, 0.16, 0.08)); ctx.stroke()
    ctx.new_path(); ctx.move_to(-w / 2 + 8 * s, 0); ctx.line_to(w / 2 - 8 * s, 0); ctx.set_line_width(4); ctx.stroke()
    if melt:
        for m, a in melt:
            if a <= 0: continue
            mx = m * w / 2
            ctx.new_path(); ctx.save(); ctx.translate(mx, 0); ctx.scale(38 * s * a, 52 * s * a); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
            rgb(ctx, CHOC_L); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
            ctx.new_path(); ctx.move_to(mx - 10 * s, h / 2); ctx.curve_to(mx - 12 * s, h / 2 + 40 * s * a, mx + 12 * s, h / 2 + 40 * s * a, mx + 10 * s, h / 2)
            rgb(ctx, CHOC_L); ctx.fill()
    ctx.restore()

def ruler(ctx, x, y, w, s=1.0, cm=10):
    outline_box(ctx, x, y, w, 60 * s, (0.98, 0.88, 0.45), r=6, lw=4)
    for i in range(cm * 2 + 1):
        xx = x + 10 + i * (w - 20) / (cm * 2)
        ctx.new_path(); ctx.move_to(xx, y); ctx.line_to(xx, y + (26 if i % 2 == 0 else 14) * s); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
        if i % 2 == 0 and i:
            draw_text(ctx, str(i // 2), xx, y + 42 * s, 18 * s, OUT, RUBIK)

def pencil(ctx, x, y, L, s=1.0):
    outline_box(ctx, x, y - 18 * s, L - 50 * s, 36 * s, MUSTARD, r=4, lw=4)
    outline_box(ctx, x - 26 * s, y - 18 * s, 30 * s, 36 * s, (0.95, 0.55, 0.60), r=6, lw=4)
    ctx.new_path(); ctx.move_to(x + L - 50 * s, y - 18 * s); ctx.line_to(x + L, y); ctx.line_to(x + L - 50 * s, y + 18 * s); ctx.close_path()
    rgb(ctx, (0.95, 0.85, 0.65)); ctx.fill_preserve(); ctx.set_line_width(4); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + L - 16 * s, y - 6 * s); ctx.line_to(x + L, y); ctx.line_to(x + L - 16 * s, y + 6 * s); ctx.close_path(); rgb(ctx, OUT); ctx.fill()

def spectrum(ctx, y, t, hi=1, labels=("radio", "microondas", "infrarrojo", "luz", "ultravioleta", "rayos X"), x0=170, x1=1750, cols=None):
    n = len(labels); w = (x1 - x0) / n
    cols = cols or [(0.55, 0.62, 0.90), WAVE, (0.95, 0.45, 0.35), (0.98, 0.95, 0.55), (0.70, 0.45, 0.90), (0.40, 0.40, 0.55)]
    for i, lab in enumerate(labels):
        on = (i == hi) if isinstance(hi, int) else (i in hi)
        hh = 150 if on else 110
        outline_box(ctx, x0 + i * w + 6, y - hh / 2, w - 12, hh, cols[i] if on else lerp_c(cols[i], (0.9, 0.9, 0.9), 0.5), r=14, lw=5)
        draw_text(ctx, lab, x0 + i * w + w / 2, y + 4, 40 if on else 32, OUT, LILITA)
    # ondas: largas a la izquierda, cortas a la derecha
    for i in range(n):
        wave(ctx, x0 + i * w + 20, y - 130, x0 + (i + 1) * w - 20, 22, lerp(240, 30, i / (n - 1)), t, color=OUT, lw=4, speed=0.6)

def wifi_icon(ctx, x, y, s, col=OUT):
    for k in range(3):
        ctx.new_path(); ctx.arc(x, y, (30 + k * 30) * s, math.pi * 1.25, math.pi * 1.75); ctx.set_line_width(10 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 10 * s, 0, 6.283); rgb(ctx, col); ctx.fill()

def phone(ctx, x, y, s):
    outline_box(ctx, x - 55 * s, y - 100 * s, 110 * s, 200 * s, (0.2, 0.22, 0.28), r=18 * s, lw=5)
    outline_box(ctx, x - 44 * s, y - 84 * s, 88 * s, 160 * s, SKYB, r=8 * s, lw=3)

def router(ctx, x, y, s, t):
    outline_box(ctx, x - 120 * s, y - 40 * s, 240 * s, 80 * s, WHITE, r=16 * s, lw=5)
    for k in (-1, 1):
        ctx.new_path(); ctx.move_to(x + k * 80 * s, y - 40 * s); ctx.line_to(x + k * 100 * s, y - 150 * s); ctx.set_line_width(10 * s); rgb(ctx, OUT); ctx.stroke()
    for k in range(4):
        ctx.new_path(); ctx.arc(x - 60 * s + k * 40 * s, y, 8 * s, 0, 6.283); rgb(ctx, (0.3, 0.9, 0.5) if int(t * 4 + k) % 3 else GRAY); ctx.fill()
    wifi_icon(ctx, x, y - 170 * s, 0.8 * s)

def hotspots(ctx, x0, y0, w, h, t, cols=8, rows=5, phase=0.0, alpha=1.0):
    """mapa de zonas calientes/frías de una onda estacionaria"""
    cw, ch = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            v = abs(math.sin((i + 0.5) / cols * math.pi * 3 + phase) * math.sin((j + 0.5) / rows * math.pi * 2))
            rgb(ctx, lerp_c(COLD, HEAT, v), alpha * (0.35 + 0.55 * v)); ctx.rectangle(x0 + i * cw, y0 + j * ch, cw + 1, ch + 1); ctx.fill()

def bounce_ray(ctx, x0, y0, w, h, t, color=WAVE, n=3, speed=500):
    """rayos que rebotan en las paredes de la cámara"""
    for k in range(n):
        vx, vy = speed * (1 + 0.3 * k), speed * (0.7 + 0.25 * k)
        trail = []
        for i in range(14):
            tt = t - i * 0.025
            px = (x0 + 20 + vx * tt + k * 200) % (2 * (w - 40)); py = (y0 + 20 + vy * tt + k * 130) % (2 * (h - 40))
            px = px if px < w - 40 else 2 * (w - 40) - px; py = py if py < h - 40 else 2 * (h - 40) - py
            trail.append((x0 + 20 + px, y0 + 20 + py))
        for i, (px, py) in enumerate(trail):
            ctx.new_path(); ctx.arc(px, py, 14 - i * 0.8, 0, 6.283); rgb(ctx, color, 1 - i / 14); ctx.fill()

def counter(ctx, x, y, value, label, size=150, color=OUT):
    draw_text(ctx, value, x, y, size, color, ARCHIVO)
    if label: draw_text(ctx, label, x, y + size * 0.72, size * 0.3, color, RUBIK)

def qmark(ctx, x, y, size, t, ph=0):
    draw_text(ctx, "?", x, y + 8 * math.sin(t * 3 + ph), size, ORANGE, ARCHIVO)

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

def arrow_line(ctx, x1, y1, x2, y2, col=OUT, lw=10, p=1.0):
    p = clamp(p)
    if p <= 0: return
    ex, ey = lerp(x1, x2, p), lerp(y1, y2, p)
    ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(ex, ey); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, col); ctx.stroke()
    a = math.atan2(y2 - y1, x2 - x1)
    ctx.new_path(); ctx.move_to(ex + 22 * math.cos(a), ey + 22 * math.sin(a))
    ctx.line_to(ex + 22 * math.cos(a + 2.5), ey + 22 * math.sin(a + 2.5)); ctx.line_to(ex + 22 * math.cos(a - 2.5), ey + 22 * math.sin(a - 2.5)); ctx.close_path()
    rgb(ctx, col); ctx.fill()

def kitchen(ctx, t, counter_y=760):
    bg_warm(ctx, KITCHEN, floor=None)
    for k in range(12):
        ctx.new_path(); ctx.move_to(k * 170, 0); ctx.line_to(k * 170, counter_y); ctx.set_line_width(3); rgb(ctx, OUT, 0.10); ctx.stroke()
    for k in range(5):
        ctx.new_path(); ctx.move_to(0, k * 170); ctx.line_to(W, k * 170); ctx.set_line_width(3); rgb(ctx, OUT, 0.10); ctx.stroke()
    outline_box(ctx, -20, counter_y, W + 40, 60, WOOD, r=0, lw=6)
    rgb(ctx, (0.55, 0.42, 0.34)); ctx.rectangle(0, counter_y + 60, W, H); ctx.fill()

def soup_inside(hot=1.0, ice=1.0):
    def f(ctx, cx, cy, s):
        bowl(ctx, cx, cy, s * 0.9, f.t, hot_edge=hot, ice=ice)
    f.t = 0
    return f

def grape(ctx, x, y, r, col=(0.45, 0.70, 0.30)):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(r, r * 1.15); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    rgb(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x - r * 0.35, y - r * 0.45, r * 0.2, 0, 6.283); rgb(ctx, WHITE, 0.6); ctx.fill()

def plasma(ctx, x, y, r, t, a=1.0):
    for k in range(4):
        rr = r * (1.6 - k * 0.35) * (1 + 0.12 * math.sin(t * 23 + k))
        ctx.new_path(); ctx.arc(x, y, rr, 0, 6.283); rgb(ctx, [(0.60, 0.40, 1.0), (0.85, 0.55, 1.0), (1.0, 0.85, 1.0), WHITE][k], a * (0.25 + 0.2 * k)); ctx.fill()
    for k in range(7):
        ang = k * 0.9 + t * 9
        ctx.new_path(); ctx.move_to(x, y)
        for i in range(1, 5):
            ctx.line_to(x + i * r * 0.4 * math.cos(ang + 0.4 * math.sin(i * 3 + t * 30)), y - abs(i * r * 0.45 * math.sin(ang + 0.3)) - i * 8)
        ctx.set_line_width(4); rgb(ctx, (0.95, 0.8, 1.0), a * 0.8); ctx.stroke()

def fork(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    outline_box(ctx, -14, 0, 28, 220, STEEL, r=12, lw=5)
    outline_box(ctx, -40, -60, 80, 70, STEEL, r=10, lw=5)
    for k in range(4):
        outline_box(ctx, -38 + k * 22, -150, 14, 100, STEEL, r=6, lw=4)
    ctx.restore()

def sparks(ctx, x, y, t, n=8, r=60):
    for k in range(n):
        if (int(t * 20) + k) % 3 == 0: continue
        a = k * 6.283 / n + t * 3
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + r * math.cos(a) * 0.5, y + r * math.sin(a) * 0.5 + 6); ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
        ctx.set_line_width(5); rgb(ctx, (0.75, 0.90, 1.0)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, 14, 0, 6.283); rgb(ctx, WHITE); ctx.fill()

def mug(ctx, x, y, s, water=0.8, col=WHITE):
    outline_box(ctx, x - 80 * s, y - 100 * s, 160 * s, 200 * s, col, r=18 * s)
    ctx.new_path(); ctx.arc(x + 95 * s, y, 45 * s, -1.3, 1.3); ctx.set_line_width(16 * s); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x + 95 * s, y, 45 * s, -1.3, 1.3); ctx.set_line_width(7 * s); rgb(ctx, col); ctx.stroke()
    ctx.new_path(); ctx.save(); ctx.translate(x, y - 100 * s + 14 * s); ctx.scale(70 * s, 12 * s); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); rgb(ctx, (0.60, 0.84, 0.98)); ctx.fill()

def radarange(ctx, x, base, s, t):
    """el primer horno comercial: un gabinete alto"""
    w, h = 260 * s, 560 * s
    outline_box(ctx, x - w / 2, base - h, w, h, (0.80, 0.82, 0.78), r=14 * s)
    outline_box(ctx, x - w / 2 + 30 * s, base - h + 230 * s, w - 60 * s, 170 * s, (0.30, 0.32, 0.36), r=10 * s, lw=5)
    for k in range(6):
        ctx.new_path(); ctx.move_to(x - w / 2 + 30 * s, base - h + 50 * s + k * 26 * s); ctx.line_to(x + w / 2 - 30 * s, base - h + 50 * s + k * 26 * s)
        ctx.set_line_width(4); rgb(ctx, OUT, 0.5); ctx.stroke()
    for k in range(3):
        ctx.new_path(); ctx.arc(x - 60 * s + k * 60 * s, base - h + 460 * s, 16 * s, 0, 6.283); rgb(ctx, RED if k == 1 else OUT); ctx.fill()
    draw_text(ctx, "RADARANGE", x, base - h + 25 * s, 30 * s, OUT, ARCHIVO)

def radar_dish(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4 + 0.25 * math.sin(t * 0.8))
    ctx.new_path(); ctx.arc(0, 0, 160 * s, math.pi * 0.15, math.pi * 0.85); ctx.close_path()
    rgb(ctx, STEEL); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, 60 * s); ctx.line_to(0, 150 * s); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    outline_box(ctx, x - 40 * s, y + 20 * s, 80 * s, 220 * s, (0.45, 0.48, 0.52), r=8, lw=5)
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        ctx.new_path(); ctx.arc(x, y - 40 * s, (80 + 260 * ph) * s, math.pi * 1.2, math.pi * 1.8); ctx.set_line_width(6); rgb(ctx, WAVE, 1 - ph); ctx.stroke()

def popcorn(ctx, x, y, r, t, ph=0):
    for k in range(5):
        a = k * 1.256 + ph
        ctx.new_path(); ctx.arc(x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a), r * 0.6, 0, 6.283); rgb(ctx, (1.0, 0.97, 0.85)); ctx.fill_preserve(); ctx.set_line_width(3); rgb(ctx, OUT); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r * 0.35, 0, 6.283); rgb(ctx, (0.98, 0.80, 0.30)); ctx.fill()

def icon_card(ctx, x, y, lab, draw, t, t0):
    s = back(prog(t, t0, t0 + 0.45))
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    outline_box(ctx, -150, -150, 300, 300, PAPER, r=24)
    draw(ctx)
    draw_text(ctx, lab, 0, 110, 40, OUT, LILITA)
    ctx.restore()

def ic_plate(c):
    c.new_path(); c.arc(0, -20, 80, 0, 6.283); rgb(c, WHITE); c.fill_preserve(); c.set_line_width(5); rgb(c, OUT); c.stroke()
    c.new_path(); c.arc(0, -20, 50, 0, 6.283); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(-110, -80); c.line_to(-110, 40); c.move_to(110, -80); c.line_to(110, 40); c.set_line_width(8); c.stroke()

def ic_ship(c):
    c.new_path(); c.move_to(-110, 0); c.line_to(110, 0); c.line_to(80, 50); c.line_to(-80, 50); c.close_path(); rgb(c, RED); c.fill_preserve(); c.set_line_width(5); rgb(c, OUT); c.stroke()
    outline_box(c, -50, -60, 100, 60, WHITE, r=6, lw=5)
    outline_box(c, 10, -110, 30, 50, (0.3, 0.3, 0.35), r=4, lw=4)

def ic_train(c):
    outline_box(c, -110, -80, 220, 120, TEAL, r=20, lw=5)
    for k in range(3): outline_box(c, -90 + k * 65, -60, 50, 40, SKYB, r=6, lw=4)
    for k in (-60, 60):
        c.new_path(); c.arc(k, 50, 22, 0, 6.283); rgb(c, OUT); c.fill()

def ic_radio(c):
    for k in range(3):
        c.new_path(); c.arc(0, -10, 30 + k * 28, -0.6, 0.6); c.set_line_width(8); rgb(c, OUT); c.stroke()
        c.new_path(); c.arc(0, -10, 30 + k * 28, math.pi - 0.6, math.pi + 0.6); c.stroke()
    c.new_path(); c.arc(0, -10, 14, 0, 6.283); rgb(c, OUT); c.fill()

def rad_symbol(ctx, x, y, r, crossed=True):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); rgb(ctx, (1.0, 0.85, 0.2)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    for k in range(3):
        a = -math.pi / 2 + k * 2.094
        ctx.new_path(); ctx.move_to(x + r * 0.18 * math.cos(a - 0.5), y + r * 0.18 * math.sin(a - 0.5))
        ctx.arc(x, y, r * 0.8, a - 0.5, a + 0.5); ctx.arc_negative(x, y, r * 0.22, a + 0.5, a - 0.5); ctx.close_path(); rgb(ctx, OUT); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r * 0.13, 0, 6.283); rgb(ctx, OUT); ctx.fill()
    if crossed:
        ctx.new_path(); ctx.arc(x, y, r * 1.15, 0, 6.283); ctx.set_line_width(22); rgb(ctx, RED); ctx.stroke()
        ctx.new_path(); ctx.move_to(x - r * 0.8, y - r * 0.8); ctx.line_to(x + r * 0.8, y + r * 0.8); ctx.stroke()

# ------------------------------------------------------------ escenas
def s01(ctx, t, T):
    kitchen(ctx, t)
    secs = max(0, 120 - int(t / T * 120)) if t > 0.6 else 120
    ins = soup_inside(hot=ease(prog(t, T * 0.35, T * 0.55)), ice=1.0); ins.t = t
    microwave(ctx, 900, 540, 1.25, t, on=t > 0.6, inside=ins, timer=f"{secs // 60}:{secs % 60:02d}", xray=0.85)
    GUIA.draw(ctx, 1640, 630, 0.95, t, mood="surprised" if t > T * 0.6 else "neutral", look=(-1, 0), arm_l=40, flip=True)
    tag(ctx, "sopa congelada", 640, 170, t, 0.3, size=40)
    sticker(ctx, "¿el centro, hielo?", 1080, 950, t, T * 0.6, style="orange", size=70, rot=-0.03)

def s02(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    card_box(ctx, 900, 330, 1000, 200, "de adentro hacia afuera", PAPER, t, 0.3, size=66)
    card_box(ctx, 900, 610, 1000, 200, "una frecuencia mágica del agua", PAPER, t, 0.9, size=56)
    stamp(ctx, "MITO", 1630, 330, t, T * 0.3, size=90, rot=-0.12)
    stamp(ctx, "MITO", 1630, 610, t, T * 0.5, size=90, rot=0.08)
    GUIA.draw(ctx, 300, 760, 0.85, t, mood="think", look=(1, -0.4), arm_r=-140)
    sticker(ctx, "es más interesante", 1150, 900, t, T * 0.75, style="orange", size=64, rot=0.03)

def s03(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    chocolate(ctx, 620, 440, 1.2, melt=[(-0.5, ease(prog(t, 1.0, 1.6))), (0.0, ease(prog(t, 1.3, 1.9))), (0.5, ease(prog(t, 1.6, 2.2)))], rot=-0.05)
    ruler(ctx, 340, 600, 560)
    card_box(ctx, 1380, 430, 620, 300, "velocidad\nde la luz", PAPER, t, 0.8, size=72)
    for k, (qx, qy) in enumerate([(1040, 200), (1740, 230), (1760, 700), (1060, 720)]):
        if t > 1.0 + k * 0.2: qmark(ctx, qx, qy, 100, t, k)
    sticker(ctx, "quédate hasta el final", 960, 880, t, T * 0.45, style="orange", size=70, rot=-0.03)

def s04(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    draw_text(ctx, "¿CÓMO FUNCIONA?", 960, 220 + (1 - back(prog(t, 0.1, 0.6))) * -300, 120, OUT, ARCHIVO)
    labs = ["magnetrón", "guía", "cámara", "plato", "puerta"]
    active = int((t * 1.3) % 5) if t > 2.0 else None
    step_cards(ctx, labs, 300, 540, t, 0.5, gap=330, w=290, active=active)
    sticker(ctx, "pieza por pieza", 960, 860, t, T * 0.45, style="orange", size=78, rot=0.03)

def s05(ctx, t, T):
    bg_warm(ctx, SKYB, floor=None)
    spectrum(ctx, 520, t, hi=1 if t > 1.2 else (0, 1, 2, 3, 4, 5))
    icon_card(ctx, 420, 830, "radio", ic_radio, t, T * 0.35)
    s = back(prog(t, T * 0.45, T * 0.45 + 0.4))
    if s > 0:
        ctx.save(); ctx.translate(960, 830); ctx.scale(s, s); outline_box(ctx, -150, -150, 300, 300, PAPER, r=24); wifi_icon(ctx, 0, 30, 1.2); draw_text(ctx, "wifi", 0, 110, 40, OUT, LILITA); ctx.restore()
    s = back(prog(t, T * 0.55, T * 0.55 + 0.4))
    if s > 0:
        ctx.save(); ctx.translate(1500, 830); ctx.scale(s, s); outline_box(ctx, -150, -150, 300, 300, PAPER, r=24); phone(ctx, 0, -20, 0.8); draw_text(ctx, "celular", 0, 110, 40, OUT, LILITA); ctx.restore()
    sticker(ctx, "la familia de la luz", 960, 170, t, T * 0.15, style="orange", size=72, rot=-0.03)
    tag(ctx, "invisibles", 1600, 330, t, T * 0.7, size=40)

def s06(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    wave(ctx, 160, 420, 1760, 110, 520, t, color=WAVE, lw=14, speed=0.8, p=ease(prog(t, 0.2, 1.4)))
    wave(ctx, 160, 420, 1760, 110, 520, t, color=OUT, lw=4, speed=0.8, p=ease(prog(t, 0.2, 1.4)))
    s = back(prog(t, 1.0, 1.5))
    if s > 0:
        counter(ctx, 960, 680, "2.450.000.000", "veces por segundo", size=int(130 * s))
    pencil(ctx, 560, 950, 520 * ease(prog(t, T * 0.5, T * 0.65)) + 1, 1.2)
    measure(ctx, 560, 880, 1080, 880, "≈ 12 cm", t, T * 0.55)
    sticker(ctx, "como un lápiz", 1500, 930, t, T * 0.7, style="orange", size=62, rot=0.04)

def s07(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    s = back(prog(t, 0.3, 0.8))
    if s > 0: molecule(ctx, 960, 520, 3.2 * s, math.sin(t) * 0.1, signs=t > T * 0.4)
    tag(ctx, "oxígeno", 800, 780, t, T * 0.25, size=40)
    tag(ctx, "hidrógeno", 1340, 300, t, T * 0.3, size=40)
    if t > T * 0.4:
        draw_text(ctx, "un poco negativo", 520, 520, 46, OUT, LILITA)
        draw_text(ctx, "un poco positivo", 1500, 760, 46, OUT, LILITA)
    sticker(ctx, "un pequeño imán", 960, 170, t, T * 0.65, style="orange", size=76, rot=-0.03)
    sticker(ctx, "agua", 300, 900, t, T * 0.15, size=70, rot=0.04)

def s08(ctx, t, T):
    bg_warm(ctx, (0.97, 0.90, 0.70), floor=None)
    d = field_arrow(ctx, 960, 170, 600, t, freq=0.7)
    for i in range(6):
        for j in range(3):
            x, y = 330 + i * 250, 420 + j * 210
            target = 0 if d > 0 else math.pi
            wob = 0.5 * math.sin(t * 4.4 + i + j)
            molecule(ctx, x, y, 0.95, target + wob + math.pi, jitter=6 if t > T * 0.6 else 0, t=t)
    if t > T * 0.6:
        for k in range(5):
            ph = (t * 3 + k / 5) % 1
            ctx.new_path(); ctx.arc(330 + k * 320, 420 + ph * 420, 16, 0, 6.283); rgb(ctx, HEAT, 0.5 * (1 - ph)); ctx.fill()
    sticker(ctx, "giran y chocan", 960, 990, t, T * 0.5, style="orange", size=70, rot=0.03)

def s09(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    ctx.save(); ctx.arc(700, 520, 330, 0, 6.283); rgb(ctx, (1.0, 0.75, 0.5)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke_preserve(); ctx.clip()
    for k in range(12):
        x = 470 + (k % 4) * 150; y = 330 + (k // 4) * 180
        molecule(ctx, x, y, 0.7, t * 9 + k, jitter=10, t=t)
    ctx.restore()
    for k in range(4):
        heat_waves(ctx, 520 + k * 120, 170, t + k * 0.3, n=2, h=120)
    tag(ctx, "calor = movimiento", 700, 930, t, T * 0.3, size=44)
    GUIA.draw(ctx, 1480, 650, 0.95, t, mood="happy", look=(-1, 0), arm_l=60, flip=True)
    sticker(ctx, "sin fuego", 1420, 230, t, T * 0.5, style="orange", size=80, rot=0.04)
    sticker(ctx, "se calienta sola", 1440, 1000, t, T * 0.7, size=56, rot=-0.03)

def mw_cut_inner(t, show_mag=True, guide=False, waves=False):
    def f(ctx):
        rgb(ctx, (0.30, 0.32, 0.36)); ctx.paint()
        outline_box(ctx, 380, 260, 760, 560, (0.62, 0.64, 0.66), r=12)
        if show_mag:
            outline_box(ctx, 1220, 300, 280, 260, COPPER, r=40)
            magnetron(ctx, 1360, 430, 0.45, t)
        if guide:
            outline_box(ctx, 1150, 590, 360, 90, (0.70, 0.72, 0.76), r=8, lw=6)
            outline_box(ctx, 1080, 300, 70, 380, (0.70, 0.72, 0.76), r=8, lw=6)
        if waves:
            bounce_ray(ctx, 380, 260, 760, 560, t)
    return f

def s10(ctx, t, T):
    bg_warm(ctx, KITCHEN, floor=None)
    microwave(ctx, 960, 560, 1.5, t, on=True, xray=0.9)
    reveal(ctx, 960, 540, 1500, 720, prog(t, 0.6, 1.6), mw_cut_inner(t))
    if t > 1.6:
        callout(ctx, 1360, 430, 1500, 180, "magnetrón", t, 1.7, size=48)
    sticker(ctx, "fabrica las microondas", 700, 950, t, T * 0.5, style="orange", size=64, rot=-0.03)
    tag(ctx, "pieza 1", 260, 160, t, 0.3, size=44)

def s11(ctx, t, T):
    bg_dark(ctx, t)
    magnetron(ctx, 760, 540, 1.45, t)
    magnet_bar(ctx, 760, 170, 260, 120, True)
    magnet_bar(ctx, 760, 910, 260, 120, False)
    callout(ctx, 760, 540, 380, 160, "filamento", t, T * 0.15, size=40)
    callout(ctx, 760 + 0.72 * 220 * 1.45, 540, 1240, 200, "cavidades de cobre", t, T * 0.35, size=40)
    bottle(ctx, 1530, 640, 1.2, t)
    tag(ctx, "como soplar una botella", 1530, 920, t, T * 0.65, size=38)
    sticker(ctx, "electrones en círculo", 760, 1010, t, T * 0.25, style="orange", size=54, rot=0.02)

def s12(ctx, t, T):
    bg_dark(ctx, t)
    magnetron(ctx, 380, 540, 0.9, t)
    for k in range(3):
        wave(ctx, 600, 400 + k * 140, 1500, 50, 180, t + k * 0.2, color=WAVE, lw=10, speed=1.0, p=ease(prog(t, 0.4 + k * 0.2, 1.4 + k * 0.2)))
    ctx.new_path()
    gauge(ctx, 1640, 640, 200, lerp(0.0, 0.75, ease(prog(t, T * 0.4, T * 0.7))), label="700 – 1.200 W")
    tag(ctx, "2,45 GHz", 1000, 230, t, T * 0.2, size=52)
    sticker(ctx, "potencia", 1640, 300, t, T * 0.45, style="orange", size=64, rot=0.03)

def s13(ctx, t, T):
    bg_warm(ctx, (0.85, 0.88, 0.92), floor=None)
    outline_box(ctx, 200, 260, 820, 600, (0.62, 0.64, 0.66), r=16)
    draw_text(ctx, "cámara", 610, 560, 64, OUT, LILITA)
    outline_box(ctx, 1380, 640, 360, 300, COPPER, r=40)
    magnetron(ctx, 1560, 790, 0.55, t)
    pts = [(1450, 640), (1450, 400), (1020, 400)]
    flow(ctx, pts, t, WAVE, n=10, speed=0.45, r=12, width=60, alpha=ease(prog(t, 0.4, 1.0)))
    callout(ctx, 1450, 400, 1500, 200, "guía de ondas", t, T * 0.3, size=46)
    tag(ctx, "pieza 2", 260, 160, t, 0.3, size=44)
    sticker(ctx, "tubo de metal", 1600, 1000, t, T * 0.55, style="orange", size=60, rot=0.03)

def s14(ctx, t, T):
    bg_warm(ctx, (0.85, 0.88, 0.92), floor=None)
    outline_box(ctx, 360, 220, 1200, 680, (0.70, 0.72, 0.76), r=16, lw=10)
    bounce_ray(ctx, 360, 220, 1200, 680, t, n=3, speed=520)
    ins = soup_inside(hot=0.5, ice=0.0); ins.t = t
    bowl(ctx, 960, 760, 0.9, t, hot_edge=0.6)
    tag(ctx, "pieza 3", 260, 160, t, 0.3, size=44)
    tag(ctx, "paredes de metal", 960, 960, t, T * 0.3, size=40)
    sticker(ctx, "rebotan", 1600, 180, t, T * 0.5, style="orange", size=72, rot=0.04)

def s15(ctx, t, T):
    bg_warm(ctx, (0.85, 0.88, 0.92), floor=None)
    outline_box(ctx, 360, 220, 1200, 600, (0.70, 0.72, 0.76), r=16, lw=10)
    p = ease(prog(t, 1.0, 2.2))
    if p < 1:
        wave(ctx, 380, 520, 1540, 60, 300, t, color=WAVE, lw=8, speed=1.0, alpha=1 - p)
        wave(ctx, 380, 520, 1540, 60, 300, -t, color=ORANGE, lw=8, speed=1.0, alpha=1 - p)
    ctx.save(); rrect(ctx, 365, 225, 1190, 590, 12); ctx.clip()
    hotspots(ctx, 365, 225, 1190, 590, t, alpha=p)
    ctx.restore()
    if p > 0.8:
        tag(ctx, "zona caliente", 560, 880, t, 2.3, size=40)
        tag(ctx, "zona fría", 1360, 880, t, 2.6, size=40)
    sticker(ctx, "se suman y se cancelan", 960, 140, t, T * 0.3, style="orange", size=64, rot=-0.02)

def s16(ctx, t, T):
    bg_warm(ctx, (0.85, 0.88, 0.92), floor=None)
    outline_box(ctx, 360, 160, 1200, 640, (0.70, 0.72, 0.76), r=16, lw=10)
    ctx.save(); rrect(ctx, 365, 165, 1190, 630, 12); ctx.clip()
    hotspots(ctx, 365, 165, 1190, 630, t, alpha=0.7)
    ctx.restore()
    a = t * 1.2
    ctx.new_path(); ctx.save(); ctx.translate(960, 560); ctx.scale(420, 120); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
    rgb(ctx, (0.88, 0.95, 0.98), 0.9); ctx.fill_preserve(); ctx.set_line_width(6); rgb(ctx, OUT); ctx.stroke()
    bx, by = 960 + 260 * math.cos(a), 560 + 70 * math.sin(a)
    bowl(ctx, bx, by - 40, 0.55, t)
    arrow_line(ctx, 1300, 720, 1180, 760, p=prog(t, 0.6, 1.0))
    tag(ctx, "pieza 4: plato giratorio", 960, 900, t, 0.3, size=44)
    tag(ctx, "o un ventilador de metal", 1500, 1000, t, T * 0.7, size=34)
    sticker(ctx, "reparte el calor", 520, 100, t, T * 0.4, style="orange", size=62, rot=-0.03)

def s17(ctx, t, T):
    bg_warm(ctx, KITCHEN, floor=None)
    ctx.save(); z = lerp(1.0, 1.35, ease(prog(t, 0.4, 2.0))); ctx.translate(960, 540); ctx.scale(z, z); ctx.translate(-960, -540)
    ins = soup_inside(hot=0.4, ice=0.0); ins.t = t
    microwave(ctx, 1080, 560, 1.4, t, on=True, inside=ins, timer="1:30")
    ctx.restore()
    callout(ctx, 820, 560, 380, 220, "malla metálica", t, T * 0.4, size=48)
    tag(ctx, "pieza 5: la puerta", 1500, 160, t, 0.3, size=44)
    sticker(ctx, "te protege", 1500, 960, t, T * 0.6, style="orange", size=72, rot=0.03)

def s18(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    # rejilla grande
    outline_box(ctx, 760, 180, 400, 720, (0.20, 0.22, 0.26), r=16)
    for i in range(6):
        for j in range(11):
            ctx.new_path(); ctx.arc(800 + i * 64, 220 + j * 64, 18, 0, 6.283); rgb(ctx, (0.85, 0.95, 1.0)); ctx.fill()
    # onda grande rebota
    p = prog(t, 0.4, 2.0)
    wave(ctx, 120, 400, 740, 90, 480, t, color=WAVE, lw=16, speed=0.7, p=ease(p))
    if p >= 1:
        stamp(ctx, "NO CABE", 440, 560, t, 2.1, size=70, rot=-0.1)
    tag(ctx, "onda: 12 cm", 420, 250, t, 0.6, size=40)
    tag(ctx, "agujeros: unos mm", 960, 960, t, 1.0, size=40)
    # luz pasa
    if t > T * 0.55:
        for k in range(4):
            wave(ctx, 1180, 360 + k * 110, 1800, 10, 30, t + k * 0.1, color=(1.0, 0.95, 0.5), lw=6, speed=2.0, p=ease(prog(t, T * 0.55 + k * 0.1, T * 0.7 + k * 0.1)))
        tag(ctx, "la luz sí pasa", 1500, 880, t, T * 0.65, size=40)
    sticker(ctx, "un balón por una reja", 960, 100, t, T * 0.35, style="orange", size=56, rot=-0.02)

def s19(ctx, t, T):
    kitchen(ctx, t)
    op = ease(prog(t, T * 0.3, T * 0.5))
    ins = soup_inside(hot=0.3 * (1 - op), ice=0.0); ins.t = t
    microwave(ctx, 900, 520, 1.25, t, on=op < 0.05, open_p=op, inside=ins, timer="0:45" if op < 0.05 else "OFF")
    if op > 0.5:
        stamp(ctx, "SE APAGA", 1500, 150, t, T * 0.5, size=72, rot=-0.08)
    tag(ctx, "según la FDA", 1500, 860, t, T * 0.65, size=40)
    sticker(ctx, "seguro si está en buen estado", 900, 960, t, T * 0.7, style="orange", size=52, rot=0.02)

def s20(ctx, t, T):
    bg_warm(ctx, PEACH, floor=None)
    R = 330
    ctx.new_path(); ctx.arc(760, 540, R, 0, 6.283); rgb(ctx, (0.75, 0.45, 0.30)); ctx.fill_preserve(); ctx.set_line_width(8); rgb(ctx, OUT); ctx.stroke()
    p = ease(prog(t, 0.6, 1.4))
    ctx.new_path(); ctx.arc(760, 540, R, 0, 6.283); ctx.arc_negative(760, 540, R - 70, 6.283, 0)
    rgb(ctx, HEAT, 0.8 * p); ctx.fill()
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        x1, y1 = 760 + (R + 180) * math.cos(a), 540 + (R + 180) * math.sin(a)
        x2, y2 = 760 + (R - 40) * math.cos(a), 540 + (R - 40) * math.sin(a)
        arrow_line(ctx, x1, y1, x2, y2, col=WAVE, lw=12, p=prog(t, 0.3 + k * 0.08, 0.9 + k * 0.08))
    if t > T * 0.5:
        for k in range(6):
            a = k * math.pi / 3
            ph = (t * 0.4 + k / 6) % 1
            r = lerp(R - 80, 60, ph)
            ctx.new_path(); ctx.arc(760 + r * math.cos(a), 540 + r * math.sin(a), 14, 0, 6.283); rgb(ctx, HEAT, 1 - ph * 0.6); ctx.fill()
    measure(ctx, 760 + R - 70, 540 + 400, 760 + R, 540 + 400, "1-2 cm", t, T * 0.25)
    stamp(ctx, "MITO", 1500, 300, t, T * 0.15, size=90, rot=-0.1)
    tag(ctx, "de adentro hacia afuera", 1500, 420, t, T * 0.15, size=34)
    sticker(ctx, "solo la orilla", 1500, 760, t, T * 0.45, style="orange", size=70, rot=0.03)

def s21(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    active = None
    if t > 2.0: active = min(2, int((t - 2.0) / max(0.5, (T - 2.0) / 3)))
    step_cards(ctx, ["calienta", "reposa", "revuelve"], 560, 520, t, 0.4, gap=400, w=340, h=200, active=active)
    GUIA.draw(ctx, 960, 860, 0.6, t, mood="happy", arm_r=-140 + 20 * math.sin(t * 4))
    sticker(ctx, "el reposo cuenta", 960, 180, t, T * 0.5, style="orange", size=76, rot=-0.03)

def s22(ctx, t, T):
    bg_warm(ctx, (0.82, 0.92, 0.98), floor=None)
    # hielo: red hexagonal
    for i in range(4):
        for j in range(3):
            x = 220 + i * 150 + (75 if j % 2 else 0); y = 340 + j * 150
            molecule(ctx, x, y, 0.6, 0.3 * math.sin(t * 2 + i) * 0.1)
    ctx.new_path(); rrect(ctx, 140, 230, 760, 520, 20); ctx.set_line_width(6); rgb(ctx, COLD); ctx.stroke()
    tag(ctx, "hielo: casi no giran", 520, 820, t, 0.4, size=40)
    # agua líquida
    for k in range(9):
        molecule(ctx, 1150 + (k % 3) * 200, 340 + (k // 3) * 150, 0.6, t * 8 + k, jitter=8, t=t)
    ctx.new_path(); rrect(ctx, 1020, 230, 760, 520, 20); ctx.set_line_width(6); rgb(ctx, HEAT); ctx.stroke()
    tag(ctx, "agua: se roba la energía", 1400, 820, t, 1.0, size=40)
    sticker(ctx, "por eso hierve la orilla", 960, 980, t, T * 0.55, style="orange", size=60, rot=0.02)

def s23(ctx, t, T):
    bg_warm(ctx, LILAC, floor=None)
    card_box(ctx, 420, 420, 440, 220, "DESCONGELAR", WHITE, t, 0.3, size=58)
    x0, y = 760, 620
    for k in range(8):
        on = k % 2 == 0
        p = prog(t, 0.8 + k * 0.25, 1.0 + k * 0.25)
        if p <= 0: continue
        outline_box(ctx, x0 + k * 130, y - (120 if on else 30) * p, 110, (120 if on else 30) * p, ORANGE if on else GRAY, r=8, lw=5)
    draw_text(ctx, "encendido · apagado", 1280, 700, 44, OUT, LILITA)
    sticker(ctx, "da tiempo al calor", 1280, 300, t, T * 0.5, style="orange", size=66, rot=0.03)
    bowl(ctx, 420, 800, 0.8, t, ice=1 - ease(prog(t, 1.0, T)))

def s24(ctx, t, T):
    bg_warm(ctx, (0.97, 0.92, 0.80), floor=None)
    x0, y0, w, h = 260, 220, 1300, 620
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x0, y0 + h); ctx.line_to(x0 + w, y0 + h); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
    p = ease(prog(t, 0.4, 1.8))
    ctx.new_path()
    for i in range(int(200 * p) + 1):
        u = i / 200
        f = math.log10(1 + u * 99)  # escala log aproximada
        v = math.exp(-((u - 0.62) ** 2) / 0.04)
        x, y = x0 + u * w, y0 + h - (0.12 + 0.85 * v) * h
        if i == 0: ctx.move_to(x, y)
        else: ctx.line_to(x, y)
    ctx.set_line_width(10); rgb(ctx, COLD); ctx.stroke()
    draw_text(ctx, "absorción del agua", x0 + 260, y0 - 20, 40, OUT, LILITA)
    draw_text(ctx, "frecuencia →", x0 + w - 140, y0 + h + 50, 36, OUT, LILITA)
    if t > 1.6:
        ux = x0 + 0.62 * w
        ctx.new_path(); ctx.move_to(ux, y0 + h); ctx.line_to(ux, y0 + 40); ctx.set_line_width(4); ctx.set_dash([14, 10]); rgb(ctx, OUT); ctx.stroke(); ctx.set_dash([])
        tag(ctx, "≈ 20 GHz", ux, y0 + 10, t, 1.7, size=40)
    if t > 2.2:
        mx = x0 + 0.12 * w
        ctx.new_path(); ctx.move_to(mx, y0 + h); ctx.line_to(mx, y0 + h - 0.25 * h); ctx.set_line_width(10); rgb(ctx, ORANGE); ctx.stroke()
        tag(ctx, "horno: 2,45 GHz", mx + 60, y0 + h - 0.32 * h, t, 2.3, size=36)
    stamp(ctx, "MITO", 1650, 360, t, T * 0.2, size=84, rot=0.1)
    sticker(ctx, "no es la frecuencia del agua", 960, 990, t, T * 0.55, style="orange", size=52, rot=-0.02)

def s25(ctx, t, T):
    bg_warm(ctx, TEALBG, floor=None)
    for k, (cx, lab, depth, wl) in enumerate([(480, "frecuencia muy alta", 40, 60), (1440, "2,45 GHz", 140, 180)]):
        ctx.new_path(); rrect(ctx, cx - 300, 360, 600, 420, 20); rgb(ctx, (0.75, 0.45, 0.30)); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        p = ease(prog(t, 0.5 + k * 0.6, 1.4 + k * 0.6))
        rgb(ctx, HEAT, 0.8); ctx.rectangle(cx - 300 + 4, 364, 592, depth * p); ctx.fill()
        for i in range(3):
            arrow_line(ctx, cx - 180 + i * 180, 200, cx - 180 + i * 180, 360 + depth * p * 0.9, col=WAVE, lw=10, p=p)
        tag(ctx, lab, cx, 840, t, 0.3 + k * 0.6, size=40)
    sticker(ctx, "quema la orilla", 480, 980, t, T * 0.35, size=54, rot=-0.03)
    sticker(ctx, "entra un poco más", 1440, 980, t, T * 0.45, style="orange", size=54, rot=0.03)
    if t > T * 0.7:
        router(ctx, 960, 260, 0.8, t)
        tag(ctx, "la misma banda que parte del wifi", 960, 120, t, T * 0.7, size=36)

def s26(ctx, t, T):
    bg_warm(ctx, (0.92, 0.92, 0.88), floor=None)
    spectrum(ctx, 300, t, hi=1)
    ctx.new_path(); ctx.move_to(170, 420); ctx.line_to(1750 * 0.66 + 170 * 0.34, 420); ctx.set_line_width(12); rgb(ctx, GREEN); ctx.stroke()
    ctx.new_path(); ctx.move_to(1750 * 0.66 + 170 * 0.34 + 20, 420); ctx.line_to(1750, 420); ctx.set_line_width(12); rgb(ctx, RED); ctx.stroke()
    draw_text(ctx, "no ionizante", 640, 470, 40, GREEN, LILITA)
    draw_text(ctx, "ionizante", 1530, 470, 40, RED, LILITA)
    s = back(prog(t, T * 0.3, T * 0.3 + 0.4))
    if s > 0:
        ctx.save(); ctx.translate(560, 770); ctx.scale(s, s); rad_symbol(ctx, 0, 0, 150); ctx.restore()
    sticker(ctx, "solo calientan", 1280, 720, t, T * 0.5, style="orange", size=76, rot=0.03)
    tag(ctx, "horno apagado = cero ondas", 1280, 900, t, T * 0.7, size=38)

def s27(ctx, t, T):
    bg_warm(ctx, (0.86, 0.80, 0.68), floor=880)
    radar_dish(ctx, 1450, 520, 1.3, t)
    for k in range(4):
        outline_box(ctx, 120 + k * 140, 640, 110, 240, COPPER, r=30, lw=5)
    SPENCER.draw(ctx, 800, 700, 1.05, t, "neutral", look=(1, 0), arm_r=-40)
    tag(ctx, "Raytheon · años 40", 420, 200, t, 0.3, size=44)
    tag(ctx, "Percy Spencer", 800, 960, t, T * 0.4, size=42)
    sticker(ctx, "radares de guerra", 1450, 160, t, T * 0.25, style="orange", size=64, rot=0.03)

def s28(ctx, t, T):
    bg_warm(ctx, (0.86, 0.80, 0.68), floor=880)
    radar_dish(ctx, 1550, 540, 1.0, t)
    SPENCER.draw(ctx, 700, 700, 1.15, t, "surprised" if t > T * 0.3 else "neutral", look=(0, 1) if t > T * 0.3 else (1, 0), arm_r=-30)
    m = ease(prog(t, T * 0.2, T * 0.4))
    chocolate(ctx, 930, 640, 0.35, melt=[(0, m)], rot=0.15)
    if t > T * 0.55:
        for k in range(6):
            ph = (t * 0.9 + k / 6) % 1
            popcorn(ctx, 1150 + k * 60 - 150 + 30 * math.sin(k), 760 - ph * 380, 26, t, k)
        tag(ctx, "granos de maíz", 1150, 880, t, T * 0.55, size=38)
    tag(ctx, "según la historia más conocida", 700, 160, t, 0.3, size=40)
    sticker(ctx, "chocolate derretido", 1100, 360, t, T * 0.3, style="orange", size=60, rot=0.04)

def s29(ctx, t, T):
    bg_warm(ctx, (0.95, 0.90, 0.78), floor=900)
    card_box(ctx, 470, 260, 640, 220, "PATENTE\n8 oct 1945", PAPER, t, 0.3, size=60)
    s = back(prog(t, T * 0.3, T * 0.3 + 0.5))
    if s > 0:
        ctx.save(); ctx.translate(1100, 900); ctx.scale(s, s); ctx.translate(-1100, -900)
        radarange(ctx, 1100, 900, 1.0, t)
        human_silhouette(ctx, 1340, 900, 520, (0.35, 0.36, 0.42))
        ctx.restore()
        measure(ctx, 920, 900, 920, 340, "≈ 1,8 m", t, T * 0.4)
    counter(ctx, 1640, 420, "340 kg", None, size=96) if t > T * 0.55 else None
    counter(ctx, 1640, 640, "US$ 5.000", None, size=86) if t > T * 0.7 else None
    tag(ctx, "Radarange · 1947", 470, 520, t, T * 0.35, size=40)
    sticker(ctx, "el primero", 470, 760, t, T * 0.5, style="orange", size=70, rot=-0.03)

def s30(ctx, t, T):
    bg_warm(ctx, MINT, floor=None)
    icon_card(ctx, 360, 360, "restaurantes", ic_plate, t, 0.3)
    icon_card(ctx, 760, 360, "barcos", ic_ship, t, 0.6)
    icon_card(ctx, 1160, 360, "trenes", ic_train, t, 0.9)
    s = back(prog(t, T * 0.45, T * 0.45 + 0.5))
    if s > 0:
        ctx.save(); ctx.translate(1300, 800); ctx.scale(s, s); ctx.translate(-1300, -800)
        microwave(ctx, 1300, 800, 0.6, t, timer="1967")
        ctx.restore()
        counter(ctx, 600, 780, "US$ 495", "primer modelo de mesa, 1967", size=120)
    sticker(ctx, "para casa", 1650, 600, t, T * 0.6, style="orange", size=64, rot=0.04)

def s31(ctx, t, T):
    kitchen(ctx, t)
    def ins(ctx, cx, cy, s):
        fork(ctx, cx, cy + 20 * s, 0.7 * s, rot=1.35)
        if t > T * 0.3:
            for k in range(4):
                sparks(ctx, cx - 70 * s + k * 26 * s, cy - 30 * s, t + k, n=6, r=40 * s)
    microwave(ctx, 900, 520, 1.25, t, on=True, inside=ins, timer="0:30", xray=0.9)
    stamp(ctx, "¡CHISPAS!", 1520, 160, t, T * 0.35, size=80, rot=-0.08)
    sticker(ctx, "mejor no meterlos", 900, 960, t, T * 0.6, style="orange", size=62, rot=0.02)
    tag(ctx, "puntas que concentran las ondas", 1500, 820, t, T * 0.45, size=34)

def s32(ctx, t, T):
    bg_warm(ctx, (0.85, 0.92, 0.98), floor=None)
    mug(ctx, 760, 600, 1.6)
    thermometer(ctx, 1260, 520, lerp(20, 105, ease(prog(t, 0.4, T * 0.4))), vmin=0, vmax=120, h=480)
    if t > T * 0.55:
        for k in range(10):
            ph = (t * 1.6 + k / 10) % 1
            ctx.new_path(); ctx.arc(700 + (k - 5) * 22 + 40 * math.sin(k * 3), 420 - ph * 260, 10 + 10 * ph, 0, 6.283); rgb(ctx, (0.6, 0.85, 1.0), 1 - ph); ctx.fill()
        stamp(ctx, "¡HIERVE DE GOLPE!", 760, 220, t, T * 0.55, size=56, rot=-0.06)
    tag(ctx, "taza lisa · agua sola", 760, 900, t, 0.4, size=40)
    sticker(ctx, "déjala reposar", 1550, 900, t, T * 0.7, style="orange", size=60, rot=0.03)
    tag(ctx, "FDA", 1560, 220, t, T * 0.75, size=40)

def s33(ctx, t, T):
    bg_dark(ctx, t)
    grape(ctx, 860, 600, 110); grape(ctx, 1080, 600, 110)
    if t > 1.0:
        plasma(ctx, 970, 560, 120, t, a=ease(prog(t, 1.0, 1.5)))
    tag(ctx, "PNAS · 2019", 960, 180, t, 0.3, size=48)
    sticker(ctx, "plasma", 1500, 380, t, 1.2, style="orange", size=80, rot=0.04)
    sticker(ctx, "no lo intentes", 960, 920, t, T * 0.65, size=66, rot=-0.03)
    tag(ctx, "una docena de hornos", 450, 380, t, T * 0.8, size=36)

def s34(ctx, t, T):
    kitchen(ctx, t)
    def ins(ctx, cx, cy, s):
        chocolate(ctx, cx, cy + 10 * s, 0.75 * s, melt=[(-0.6, ease(prog(t, 1.5, 2.3))), (0.0, ease(prog(t, 1.7, 2.5))), (0.6, ease(prog(t, 1.9, 2.7)))])
    microwave(ctx, 900, 520, 1.25, t, on=t > 0.8, inside=ins, timer="0:20", xray=0.9)
    stamp(ctx, "SIN PLATO GIRATORIO", 1420, 150, t, 0.4, size=42, rot=-0.05)
    sticker(ctx, "puntos calientes", 900, 960, t, T * 0.55, style="orange", size=68, rot=0.02)

def s35(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    chocolate(ctx, 960, 260, 1.6, melt=[(-0.6, 1), (0.0, 1), (0.6, 1)])
    measure(ctx, 960 - 0.6 * 352, 400, 960, 400, "≈ 6 cm", t, 0.5)
    lines = [("2 × 6 cm = 12 cm", 1.4), ("12 cm × 2.450.000.000 / s", 2.2), ("≈ 300.000 km/s", 3.0)]
    for i, (txt, t0) in enumerate(lines):
        s = back(prog(t, t0, t0 + 0.4))
        if s > 0:
            draw_text(ctx, txt, 960, 560 + i * 130, int((96 if i == 2 else 70) * s), ORANGE if i == 2 else OUT, ARCHIVO)
    sticker(ctx, "la velocidad de la luz", 960, 990, t, T * 0.6, style="orange", size=70, rot=-0.02)

def s36(ctx, t, T):
    kitchen(ctx, t)
    def ins(ctx, cx, cy, s):
        for k in range(6):
            molecule(ctx, cx - 150 * s + k * 60 * s, cy + 10 * s * math.sin(k), 0.35 * s, t * 10 + k)
    microwave(ctx, 820, 500, 1.15, t, on=True, inside=ins, timer="0:59", xray=0.9)
    GUIA.draw(ctx, 1580, 600, 0.95, t, mood="happy", look=(-1, 0), arm_l=50, flip=True)
    sticker(ctx, "moléculas girando", 820, 940, t, T * 0.5, style="orange", size=64, rot=0.02)

def s37(ctx, t, T):
    bg_warm(ctx, YEL, floor=None)
    card_box(ctx, 480, 450, 580, 380, "revuelvo\na la mitad", (0.70, 0.90, 0.72), t, 0.3, size=78)
    card_box(ctx, 1440, 450, 580, 380, "espero la\ncampanita", (0.70, 0.84, 1.0), t, 0.7, size=78)
    s = back(prog(t, 1.1, 1.5))
    if s > 0:
        ctx.new_path(); ctx.arc(960, 450, 90 * s, 0, 6.283); rgb(ctx, ORANGE); ctx.fill_preserve(); ctx.set_line_width(7); rgb(ctx, OUT); ctx.stroke()
        draw_text(ctx, "VS", 960, 455, 70 * s, WHITE, ARCHIVO)
    GUIA.draw(ctx, 960, 790, 0.7, t, mood="think", look=(math.sin(t * 1.5), -0.5), arm_r=-150)
    sticker(ctx, "¿tú qué haces?", 960, 140, t, T * 0.4, style="orange", size=76, rot=-0.03)

def s38(ctx, t, T):
    bg_plain(ctx, t * 3)
    spotlight(ctx, 960, 0, width=800, length=1000, alpha=0.2)
    GUIA.draw(ctx, 960, 700, 1.1, t, mood="happy", arm_r=-140 + 25 * math.sin(t * 6), arm_l=20)
    sticker(ctx, "dale like", 520, 360, t, 0.4, size=80, rot=-0.06)
    sticker(ctx, "suscríbete", 1400, 360, t, 0.8, style="orange", size=90, rot=0.05)
    sticker(ctx, "compártelo", 960, 140, t, 1.2, size=70)

SCENES = {k: globals()[k] for k in [f"s{i:02d}" for i in range(1, 39)]}
ORDER = list(SCENES)
wrap = make_wrap(SCENES, ORDER)
