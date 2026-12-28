# Ayudas para miniaturas llamativas (lienzo 1920x1080, se guarda en 1280x720)
# v2 (2026-12-11, según métricas del canal): cara GRANDE con emoción fuerte, borde blanco de recorte,
# fondo saturado con halo, máximo 3-4 palabras, nada en la esquina inferior derecha (ahí va la duración).
import math, cairo
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter
from comun import *
from PIL import Image

def arrow(c, pts, color=(1.0, 0.85, 0.15), w=26):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col, a in ((w + 16, (0, 0, 0), 0.35), (w, color, 1)):
        c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.set_line_width(lw); rgb(c, col, a); c.stroke()
    x, y = pts[3]; px, py = pts[2]; ang = math.atan2(y - py, x - px)
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(30, 0); c.line_to(-40, -42); c.line_to(-40, 42); c.close_path(); rgb(c, color); c.fill(); c.restore()

def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 10, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 6.283); c.fill()

def big_text(c, s, x, y, size, fill, outline=(0.05, 0.05, 0.1), ow=22, rot=0.0, font=LILITA):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face(font); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(-e.width / 2 - e.x_bearing + 8, -e.height / 2 - e.y_bearing + 12); c.text_path(s); rgb(c, (0, 0, 0), 0.45); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.text_path(s)
    c.set_line_width(ow); c.set_line_join(cairo.LINE_JOIN_ROUND); rgb(c, outline); c.stroke_preserve(); rgb(c, fill); c.fill()
    c.restore()

def save(s, path_jpg):
    s.flush(); im = Image.frombuffer("RGBA", (s.get_width(), s.get_height()), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    im.resize((1280, 720), Image.LANCZOS).save(path_jpg, quality=94)

# ------------------------------------------------------------------ v2
YELLOW = (1.0, 0.88, 0.12)
HOT = (0.93, 0.18, 0.16)
TEAR = (0.55, 0.80, 1.0)

def bg_burst(c, inner, outer, cx=960, cy=540, rays=True, ray_alpha=0.10, n=18):
    """fondo saturado: degradado radial + rayos suaves desde (cx, cy). Siempre claro detrás de la cara."""
    g = cairo.RadialGradient(cx, cy, 40, cx, cy, 1400)
    g.add_color_stop_rgb(0, *inner); g.add_color_stop_rgb(1, *outer)
    c.set_source(g); c.paint()
    if rays:
        c.save(); c.translate(cx, cy)
        for k in range(n):
            a0 = k * 2 * math.pi / n
            c.move_to(0, 0); c.arc(0, 0, 2400, a0, a0 + math.pi / n); c.close_path()
        rgb(c, (1, 1, 1), ray_alpha); c.fill(); c.restore()

def cutout(c, draw, x, y, w, h, border=16, border_col=PAPER, shadow=(14, 18), blur=14, shadow_alpha=0.45, rot=0.0, scale=1.0):
    """dibuja draw(ctx) (origen en el centro) como recorte de papel: borde blanco + sombra + grano.
    Hace que la figura se lea en el celular sobre cualquier fondo."""
    pad = border + blur * 3 + max(abs(shadow[0]), abs(shadow[1]))
    sw, sh = int(w + 2 * pad), int(h + 2 * pad)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh); cc = cairo.Context(s); cc.translate(sw / 2, sh / 2); draw(cc)
    s.flush()
    a = np.ndarray((sh, sw, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32)
    al = a[..., 3] / 255.0
    # borde: dilatación circular del alfa
    r = int(border); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; disk = (xx * xx + yy * yy) <= r * r
    dil = maximum_filter(al, footprint=disk) if r > 0 else al
    dil = gaussian_filter(dil, 0.8)
    sha = gaussian_filter(dil, blur); sha = np.roll(np.roll(sha, shadow[1], 0), shadow[0], 1) * shadow_alpha
    out = np.zeros_like(a)
    # sombra
    out[..., 3] = sha * 255; out[..., :3] = np.array([0.03, 0.03, 0.08]) * 255 * sha[..., None]
    # borde blanco encima de la sombra (premultiplicado BGRA)
    bc = np.array([border_col[2], border_col[1], border_col[0]]) * 255
    out[..., :3] = bc * dil[..., None] + out[..., :3] * (1 - dil[..., None]); out[..., 3] = 255 * dil + out[..., 3] * (1 - dil)
    # figura con grano de papel
    rng = np.random.default_rng(7); gr = (1 + rng.normal(0, 0.035, al.shape)).astype(np.float32)[..., None]
    fig = a.copy(); fig[..., :3] = np.minimum(np.clip(fig[..., :3] * gr, 0, 255), fig[..., 3:4])
    out = fig + out * (1 - al[..., None])
    s2 = cairo.ImageSurface.create_for_data(bytearray(np.clip(out, 0, 255).astype(np.uint8).tobytes()), cairo.FORMAT_ARGB32, sw, sh, sw * 4)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale)
    c.set_source_surface(s2, -sw / 2, -sh / 2); c.paint(); c.restore()

def _shade(col, k): return tuple(max(0.0, min(1.0, v * k)) for v in col)

def hero_face(c, R, expr="terror", skin=SKIN, hair=HAIR_BROWN, style="short", outfit=(0.85, 0.25, 0.22),
              look=(0, 0), tears=False, sweat=False, cap=None, helmet=None, beard=None, explicador=False, shoulders=True):
    """cara grande (radio R) en vector, para miniaturas. Origen = centro de la cabeza.
    expr: terror, llanto, shock, alivio, decidido, duda. explicador=True dibuja al guía blanco del formato 'cómo funciona'."""
    OUTL = INK; lw = R * 0.045
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if explicador: skin, hair, style = (1, 1, 1), None, "none"
    # pelo de atrás
    if style == "long":
        c.move_to(-R * 1.08, -R * 0.1); c.curve_to(-R * 1.35, -R * 1.6, R * 1.35, -R * 1.6, R * 1.08, -R * 0.1)
        c.curve_to(R * 1.25, R * 0.7, R * 1.3, R * 1.25, R * 1.05, R * 1.5); c.curve_to(R * 0.6, R * 1.62, -R * 0.6, R * 1.62, -R * 1.05, R * 1.5)
        c.curve_to(-R * 1.3, R * 1.25, -R * 1.25, R * 0.7, -R * 1.08, -R * 0.1); c.close_path(); rgb(c, hair); c.fill()
    if style == "bun":
        c.arc(0, -R * 1.18, R * 0.42, 0, 6.283); rgb(c, hair); c.fill()
    # hombros / torso
    if shoulders:
        if not explicador:
            rrect(c, -R * 0.3, R * 0.7, R * 0.6, R * 0.5, R * 0.1); rgb(c, _shade(skin, 0.9)); c.fill()
        c.move_to(-R * 1.4, R * 2.6); c.curve_to(-R * 1.38, R * 1.45, -R * 0.95, R * 1.08, -R * 0.35, R * 1.02)
        c.line_to(R * 0.35, R * 1.02); c.curve_to(R * 0.95, R * 1.08, R * 1.38, R * 1.45, R * 1.4, R * 2.6); c.close_path()
        rgb(c, (1, 1, 1) if explicador else outfit); c.fill_preserve(); c.set_line_width(lw); rgb(c, OUTL); c.stroke()
        if not explicador:
            c.move_to(-R * 0.34, R * 1.02); c.line_to(0, R * 1.36); c.line_to(R * 0.34, R * 1.02); c.close_path(); rgb(c, _shade(skin, 0.92)); c.fill()
    # orejas
    if not explicador:
        for sx in (-1, 1):
            c.arc(sx * R * 0.97, R * 0.08, R * 0.18, 0, 6.283); rgb(c, skin); c.fill_preserve(); c.set_line_width(lw * 0.7); rgb(c, OUTL); c.stroke()
    # cabeza
    c.save(); c.scale(1, 1.06); c.arc(0, 0, R, 0, 6.283); c.restore(); rgb(c, skin); c.fill_preserve(); c.set_line_width(lw); rgb(c, OUTL); c.stroke()
    # pelo de arriba
    if style in ("long", "bun"):
        c.move_to(-R * 1.04, -R * 0.1); c.curve_to(-R * 1.1, -R * 1.52, R * 1.1, -R * 1.52, R * 1.04, -R * 0.1)
        c.curve_to(R * 0.75, -R * 0.62, R * 0.3, -R * 0.95, -R * 0.05, -R * 0.78)
        c.curve_to(-R * 0.35, -R * 0.66, -R * 0.8, -R * 0.62, -R * 1.04, -R * 0.1); c.close_path()
        rgb(c, hair); c.fill_preserve(); c.set_line_width(lw * 0.6); rgb(c, _shade(hair, 0.7)); c.stroke()
    elif style == "short":
        c.move_to(-R * 1.03, -R * 0.05); c.curve_to(-R * 1.15, -R * 1.5, R * 1.15, -R * 1.5, R * 1.03, -R * 0.05)
        c.curve_to(R * 0.85, -R * 0.42, R * 0.4, -R * 0.62, R * 0.1, -R * 0.55)
        c.curve_to(-R * 0.2, -R * 0.66, -R * 0.75, -R * 0.5, -R * 1.03, -R * 0.05); c.close_path()
        rgb(c, hair); c.fill_preserve(); c.set_line_width(lw * 0.6); rgb(c, _shade(hair, 0.7)); c.stroke()
    if beard:
        c.move_to(-R * 0.9, R * 0.2); c.curve_to(-R * 0.85, R * 1.3, R * 0.85, R * 1.3, R * 0.9, R * 0.2)
        c.curve_to(R * 0.5, R * 0.62, -R * 0.5, R * 0.62, -R * 0.9, R * 0.2); rgb(c, beard); c.fill()
    if cap:
        c.move_to(-R * 1.03, -R * 0.35); c.curve_to(-R * 1.03, -R * 1.55, R * 1.03, -R * 1.55, R * 1.03, -R * 0.35); c.close_path()
        rgb(c, cap); c.fill_preserve(); c.set_line_width(lw); rgb(c, OUTL); c.stroke()
        rrect(c, -R * 1.1, -R * 0.52, R * 2.2, R * 0.34, R * 0.15); rgb(c, _shade(cap, 0.8)); c.fill()
    if helmet:
        c.move_to(-R * 1.12, -R * 0.3); c.curve_to(-R * 1.12, -R * 1.62, R * 1.12, -R * 1.62, R * 1.12, -R * 0.3); c.close_path()
        rgb(c, helmet); c.fill_preserve(); c.set_line_width(lw); rgb(c, OUTL); c.stroke()
        rrect(c, -R * 1.3, -R * 0.42, R * 2.6, R * 0.22, R * 0.1); rgb(c, _shade(helmet, 0.8)); c.fill()
        c.arc(0, -R * 0.95, R * 0.2, 0, 6.283); rgb(c, (1, 0.97, 0.75)); c.fill_preserve(); c.set_line_width(lw * 0.7); rgb(c, OUTL); c.stroke()
    lx, ly = look[0] * R * 0.06, look[1] * R * 0.05
    big = expr in ("terror", "shock")
    # ojos
    for sx in (-1, 1):
        ex, ey = sx * R * 0.36, -R * 0.02
        if expr == "alivio":
            c.arc(ex, ey + R * 0.05, R * 0.14, math.pi + 0.3, 2 * math.pi - 0.3); c.set_line_width(lw * 1.1); rgb(c, OUTL); c.stroke(); continue
        if explicador:
            c.save(); c.translate(ex + lx, ey + ly); c.scale(1, 1.3 if big else 1.1); c.arc(0, 0, R * (0.16 if big else 0.12), 0, 6.283); c.restore(); rgb(c, OUTL); c.fill()
            c.arc(ex + lx + R * 0.05, ey + ly - R * 0.07, R * 0.04, 0, 6.283); rgb(c, (1, 1, 1)); c.fill(); continue
        rx, ry = (R * 0.22, R * 0.27) if big else (R * 0.18, R * 0.2)
        c.save(); c.translate(ex, ey); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.283); c.restore()
        rgb(c, (1, 1, 1)); c.fill_preserve(); c.set_line_width(lw * 0.7); rgb(c, OUTL); c.stroke()
        pr = R * (0.075 if expr == "terror" else 0.11)
        c.arc(ex + lx, ey + ly, pr, 0, 6.283); rgb(c, OUTL); c.fill()
        c.arc(ex + lx + pr * 0.45, ey + ly - pr * 0.45, pr * 0.38, 0, 6.283); rgb(c, (1, 1, 1)); c.fill()
        if expr in ("llanto",):   # lagrimal brillante
            c.save(); c.translate(ex, ey + ry * 0.7); c.scale(rx * 0.9, ry * 0.25); c.arc(0, 0, 1, 0, math.pi); c.restore(); rgb(c, TEAR, 0.85); c.fill()
    # cejas
    brow = (hair if hair and not explicador else OUTL)
    brow = _shade(brow, 0.6) if brow != OUTL else OUTL
    c.set_line_width(R * 0.09); rgb(c, brow)
    for sx in (-1, 1):
        if expr in ("terror", "llanto", "duda"):      # interior arriba
            c.move_to(sx * R * 0.12, -R * 0.50); c.curve_to(sx * R * 0.26, -R * 0.50, sx * R * 0.44, -R * 0.40, sx * R * 0.58, -R * 0.28)
        elif expr == "shock":
            c.move_to(sx * R * 0.18, -R * 0.48); c.curve_to(sx * R * 0.3, -R * 0.6, sx * R * 0.48, -R * 0.6, sx * R * 0.58, -R * 0.5)
        elif expr == "decidido":                       # interior abajo
            c.move_to(sx * R * 0.14, -R * 0.24); c.line_to(sx * R * 0.56, -R * 0.4)
        else:
            c.move_to(sx * R * 0.16, -R * 0.36); c.line_to(sx * R * 0.54, -R * 0.38)
        c.stroke()
    # mejillas
    if not explicador:
        for sx in (-1, 1):
            c.save(); c.translate(sx * R * 0.58, R * 0.33); c.scale(R * 0.16, R * 0.1); c.arc(0, 0, 1, 0, 6.283); c.restore()
            rgb(c, (0.98, 0.45, 0.42), 0.45); c.fill()
    # boca
    my = R * 0.52
    if expr == "terror":   # boca abierta en forma de grito: arco de arriba hacia arriba (comisuras caídas)
        def mpath():
            c.move_to(-R * 0.34, my + R * 0.16)
            c.curve_to(-R * 0.26, my - R * 0.16, R * 0.26, my - R * 0.16, R * 0.34, my + R * 0.16)
            c.curve_to(R * 0.3, my + R * 0.36, -R * 0.3, my + R * 0.36, -R * 0.34, my + R * 0.16); c.close_path()
        mpath(); rgb(c, (0.30, 0.05, 0.08)); c.fill()
        c.save(); mpath(); c.clip()
        c.save(); c.translate(0, my + R * 0.36); c.scale(R * 0.2, R * 0.1); c.arc(0, 0, 1, 0, 6.283); c.restore(); rgb(c, (0.85, 0.35, 0.38)); c.fill()
        c.restore()
        mpath(); c.set_line_width(lw * 0.8); rgb(c, OUTL); c.stroke()
    elif expr == "shock":
        c.save(); c.translate(0, my + R * 0.05); c.scale(R * 0.15, R * 0.21); c.arc(0, 0, 1, 0, 6.283); c.restore()
        rgb(c, (0.35, 0.06, 0.09)); c.fill_preserve(); c.set_line_width(lw * 0.8); rgb(c, OUTL); c.stroke()
    elif expr == "llanto":
        c.move_to(-R * 0.28, my + R * 0.14); c.curve_to(-R * 0.15, my - R * 0.12, R * 0.15, my - R * 0.12, R * 0.28, my + R * 0.14)
        c.curve_to(R * 0.1, my + R * 0.05, -R * 0.1, my + R * 0.05, -R * 0.28, my + R * 0.14); c.close_path()
        rgb(c, (0.35, 0.06, 0.09)); c.fill_preserve(); c.set_line_width(lw * 0.8); rgb(c, OUTL); c.stroke()
    elif expr == "alivio":
        c.move_to(-R * 0.32, my - R * 0.06); c.curve_to(-R * 0.15, my + R * 0.3, R * 0.15, my + R * 0.3, R * 0.32, my - R * 0.06); c.close_path()
        rgb(c, (0.40, 0.08, 0.10)); c.fill_preserve(); c.set_line_width(lw * 0.8); rgb(c, OUTL); c.stroke()
    elif expr == "decidido":
        c.move_to(-R * 0.22, my + R * 0.02); c.line_to(R * 0.22, my - R * 0.02); c.set_line_width(lw * 1.2); rgb(c, OUTL); c.stroke()
    else:  # duda
        c.move_to(-R * 0.22, my + R * 0.04); c.curve_to(-R * 0.05, my - R * 0.06, R * 0.08, my + R * 0.1, R * 0.24, my - R * 0.02); c.set_line_width(lw * 1.1); rgb(c, OUTL); c.stroke()
    # lágrimas
    if tears or expr == "llanto":
        for sx in (-1, 1):
            x0 = sx * R * 0.36
            c.move_to(x0 - R * 0.05, R * 0.18); c.curve_to(x0 - R * 0.08, R * 0.5, x0 + R * 0.06, R * 0.62, x0 + sx * R * 0.02, R * 0.8)
            c.curve_to(x0 + R * 0.12, R * 0.6, x0 + R * 0.08, R * 0.4, x0 + R * 0.06, R * 0.18); c.close_path(); rgb(c, TEAR, 0.92); c.fill()
            c.save(); c.translate(x0 + sx * R * 0.02, R * 0.9); c.scale(R * 0.06, R * 0.08); c.arc(0, 0, 1, 0, 6.283); c.restore(); rgb(c, TEAR); c.fill()
    if sweat:
        sx_, sy_ = R * 0.78, -R * 0.62
        c.move_to(sx_, sy_ - R * 0.25); c.curve_to(sx_ + R * 0.16, sy_, sx_ + R * 0.14, sy_ + R * 0.14, sx_, sy_ + R * 0.14)
        c.curve_to(sx_ - R * 0.14, sy_ + R * 0.14, sx_ - R * 0.16, sy_, sx_, sy_ - R * 0.25); rgb(c, TEAR); c.fill_preserve(); c.set_line_width(lw * 0.5); rgb(c, OUTL); c.stroke()

def face_cut(c, x, y, R, rot=0.0, border=18, **kw):
    """cara grande recortada en papel (borde blanco + sombra). R = radio de la cabeza (≥ 200 recomendado)."""
    cutout(c, lambda cc: hero_face(cc, R, **kw), x, y, R * 3.4, R * 5.4, border=border, rot=rot)

def tape_text(c, s, x, y, size, bg=HOT, fg=PAPER, rot=-0.03, pad=(34, 18), seed=3):
    """palabra sobre una tira de papel rasgada (resalta 1 palabra clave)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face(LILITA); c.set_font_size(size); e = c.text_extents(s)
    w, h = e.width + 2 * pad[0], size * 0.95 + 2 * pad[1]
    rng = random.Random(seed)
    def strip(dx, dy):
        c.move_to(-w / 2 + dx, -h / 2 + dy)
        for k in range(1, 13): c.line_to(-w / 2 + w * k / 12 + dx, -h / 2 + rng.uniform(-6, 6) + dy)
        for k in range(1, 7): c.line_to(w / 2 + rng.uniform(-7, 7) + dx, -h / 2 + h * k / 6 + dy)
        for k in range(1, 13): c.line_to(w / 2 - w * k / 12 + dx, h / 2 + rng.uniform(-6, 6) + dy)
        for k in range(1, 6): c.line_to(-w / 2 + rng.uniform(-7, 7) + dx, h / 2 - h * k / 6 + dy)
        c.close_path()
    rng.seed(seed); strip(10, 14); rgb(c, (0, 0, 0), 0.35); c.fill()
    rng.seed(seed); strip(0, 0); rgb(c, bg); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.text_path(s); rgb(c, fg); c.fill()
    c.restore()

def ring(c, x, y, rx, ry, color=HOT, w=16, rot=-0.15):
    """círculo rojo a mano alzada alrededor del objeto clave."""
    c.save(); c.translate(x, y); c.rotate(rot); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col, a in ((w + 12, (0, 0, 0), 0.30), (w, color, 1)):
        c.save(); c.scale(rx, ry); c.arc(0, 0, 1, 0.3, 0.3 + 2 * math.pi * 1.06); c.restore(); c.set_line_width(lw); rgb(c, col, a); c.stroke()
    c.restore()

def safe_zone(c, debug=False):
    """la duración del video tapa ~260x110 px abajo a la derecha (en 1920x1080). Con debug=True la marca."""
    if debug: c.rectangle(1920 - 270, 1080 - 120, 270, 120); rgb(c, (1, 0, 1), 0.5); c.fill()

def save_v2(s, path_jpg, variant=None):
    """guarda la miniatura y, al lado, la prueba de celular (tamaños reales del feed)."""
    save(s, path_jpg)
    movil(path_jpg)

def movil(path_jpg):
    """genera <nombre>_movil.jpg: la miniatura al tamaño del feed del celular (360 px) y de 'a continuación' (168 px)."""
    im = Image.open(path_jpg)
    big = im.resize((360, 202), Image.LANCZOS); small = im.resize((168, 94), Image.LANCZOS)
    canvas = Image.new("RGB", (360 + 168 + 48, 202 + 32), (15, 15, 15))
    canvas.paste(big, (16, 16)); canvas.paste(small, (360 + 32, 16))
    canvas.save(path_jpg.replace(".jpg", "_movil.jpg"), quality=92)

# ------------------------------------------------------------------ v3 (2026-12-13, benchmarking de la competencia)
# Los videos de supervivencia en español que más explotaron (x100-x2000 sobre su canal) repiten:
# escena ANCHA y dramática del lugar (isla, mar, desierto, hielo) con la persona pequeña y aislada,
# una DURACIÓN enorme como texto ("8 AÑOS SOLO", "15 MESES SOLOS") y la etiqueta roja "HISTORIA REAL" arriba a la izquierda.
def corner_tag(c, s="HISTORIA REAL", x=40, y=36, size=54, bg=HOT, fg=PAPER):
    """etiqueta roja rectangular en la esquina superior izquierda"""
    c.save(); c.select_font_face(LILITA); c.set_font_size(size); e = c.text_extents(s)
    w, h = e.x_advance + 44, size * 1.35
    rgb(c, (0, 0, 0), 0.35); c.rectangle(x + 6, y + 6, w, h); c.fill()
    rgb(c, bg); c.rectangle(x, y, w, h); c.fill()
    rgb(c, fg); c.move_to(x + 22, y + h / 2 - e.height / 2 - e.y_bearing); c.show_text(s)
    c.restore()


def silueta(c, x, y, h, col=(0.03, 0.03, 0.06), rim=(1.0, 0.75, 0.35), rim_a=0.85, hat=False):
    """Silueta genérica de busto (cabeza y hombros) para los casos reales: nunca la cara real.
    (x, y) = centro de la base; h = alto total. rim = luz de contorno cálida detrás."""
    s = h / 1000.0
    def shape():
        c.new_path()
        c.move_to(x - 430 * s, y); c.curve_to(x - 420 * s, y - 260 * s, x - 300 * s, y - 360 * s, x - 120 * s, y - 400 * s)
        c.curve_to(x - 90 * s, y - 440 * s, x - 95 * s, y - 470 * s, x - 110 * s, y - 520 * s)
        c.curve_to(x - 200 * s, y - 640 * s, x - 190 * s, y - 960 * s, x, y - 970 * s)
        c.curve_to(x + 190 * s, y - 960 * s, x + 200 * s, y - 640 * s, x + 110 * s, y - 520 * s)
        c.curve_to(x + 95 * s, y - 470 * s, x + 90 * s, y - 440 * s, x + 120 * s, y - 400 * s)
        c.curve_to(x + 300 * s, y - 360 * s, x + 420 * s, y - 260 * s, x + 430 * s, y); c.close_path()
        if hat:
            c.rectangle(x - 260 * s, y - 900 * s, 520 * s, 40 * s)
            c.rectangle(x - 170 * s, y - 1080 * s, 340 * s, 190 * s)
    shape(); c.set_line_width(26 * s); rgb(c, rim, rim_a * 0.35); c.stroke()
    shape(); c.set_line_width(10 * s); rgb(c, rim, rim_a); c.stroke()
    shape(); rgb(c, col); c.fill()

# ------------------------------------------------------------------ v7 (desde el 2026-12-28): piezas 3D (kit/estilo3d.py)
def hero3d(c, name, x, y, size, rot=0.0, border=0, border_col=(1, 1, 1), glow_col=None, glow_r=None, glow_a=0.7, shadow=True):
    """objeto o cara 3D grande y nítido (Fluent Emoji, MIT) con borde de pegatina opcional, halo de color y sombra."""
    import os
    from PIL import ImageFilter
    import estilo3d as E
    im = Image.open(os.path.join(E.DIR, name + ".png")).convert("RGBA").resize((int(size), int(size)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=max(1, size / 260), percent=80, threshold=2))
    pad = int(border + size * 0.12)
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    if border:
        a = Image.new("L", big.size, 0); a.paste(im.split()[3], (pad, pad))
        a = a.point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(int(border) * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
        col = tuple(int(v * 255) for v in border_col)
        big = Image.merge("RGBA", [Image.new("L", big.size, col[0]), Image.new("L", big.size, col[1]), Image.new("L", big.size, col[2]), a])
    big.alpha_composite(im, (pad, pad))
    if glow_col: glow(c, x, y, glow_r or size * 0.85, glow_col, glow_a)
    s2 = E._to_surface(big); w = s2.get_width()
    c.save(); c.translate(x, y); c.rotate(rot)
    if shadow:
        sh = Image.merge("RGBA", [Image.new("L", big.size, 0)] * 3 + [big.split()[3].filter(ImageFilter.GaussianBlur(size * 0.035))])
        ss = E._to_surface(sh); c.set_source_surface(ss, -w / 2 + size * 0.03, -w / 2 + size * 0.06); c.paint_with_alpha(0.55)
    c.set_source_surface(s2, -w / 2, -w / 2); c.paint(); c.restore()

def face3d(c, mood, x, y, size, rot=0.0, border=16, **k):
    """cara 3D enorme con emoción clara (mood de estilo3d.MOODS: scared, shock, surprised, think, doubt, cry…)"""
    import estilo3d as E
    hero3d(c, E.MOODS.get(mood, mood), x, y, size, rot=rot, border=border, **k)

def bloom_img(s, thr=0.70, strength=0.6):
    """brillo de las luces en la miniatura terminada"""
    import estilo3d as E
    E.bloom(cairo.Context(s), thr=thr, strength=strength, down=4, sigma=8)
