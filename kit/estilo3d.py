# -*- coding: utf-8 -*-
"""Kit gráfico 3D (desde el 2026-12-28, pedido del usuario: "mejora los personajes, son poco agradables").

- Objetos y caras 3D de Microsoft Fluent Emoji (licencia MIT, ver kit/assets3d/LICENSE-fluentui-emoji.txt):
  `icon(ctx, "floppy_disk", x, y, size)`, `pop_icon(...)` (entrada con rebote), `float_icon(...)` (flota).
  Lista de nombres: `nombres()`; los archivos están en kit/assets3d/<nombre>.png (256 px; se escalan con nitidez).
- `Guia`: el nuevo personaje guía (cabeza 3D con expresiones reales, sudadera con volumen, manos redondas,
  sombra suave y luz de borde). Misma firma que el antiguo Explicador: draw(ctx, x, y, s, t, mood, look, arm_l, arm_r, ...).
  Moods: neutral happy surprised scared think angry doubt shock cry sad wink cool.
- `bloom(ctx)`: brillo suave de las luces (lo aplica make_wrap(look="cine")).
- `rol(ctx, "detective", x, y, size, t)`: personajes de rol en 3D (detective, police_officer, judge, scientist, technologist,
  office_worker, firefighter, astronaut, pilot, health_worker, construction_worker, guard, man, woman, old_man, old_woman, child).
"""
import os, math, cairo
import numpy as np
from PIL import Image, ImageFilter

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets3d")
_cache = {}

def nombres():
    return sorted(f[:-4] for f in os.listdir(DIR) if f.endswith(".png"))

def _to_surface(im):
    a = np.asarray(im.convert("RGBA"), dtype=np.float32)
    al = a[..., 3:4] / 255.0
    rgb = a[..., :3] * al
    bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]]).astype(np.uint8)
    h, w = bgra.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8); buf[:, :w] = bgra
    s = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, stride)
    return s

def _sprite(name, px, kind="img", blur=0):
    px = max(8, int(round(px / 8.0)) * 8)              # cubos de 8 px para la caché
    k = (name, px, kind, blur)
    if k in _cache: return _cache[k]
    im = Image.open(os.path.join(DIR, name + ".png")).convert("RGBA")
    if px != im.width:
        im = im.resize((px, px), Image.LANCZOS)
        if px > 256: im = im.filter(ImageFilter.UnsharpMask(radius=max(1, px / 220), percent=70, threshold=2))
    if kind == "shadow":
        a = im.split()[3].filter(ImageFilter.GaussianBlur(blur))
        im = Image.merge("RGBA", (Image.new("L", im.size, 0),) * 3 + (a,))
        pad = int(blur * 3); big = Image.new("RGBA", (px + 2 * pad, px + 2 * pad), (0, 0, 0, 0)); big.paste(im, (pad, pad), im)
        im = big.filter(ImageFilter.GaussianBlur(blur))
    if kind == "glow":
        a = im.split()[3].filter(ImageFilter.GaussianBlur(blur))
        pad = int(blur * 3); big = Image.new("L", (px + 2 * pad, px + 2 * pad), 0); big.paste(a, (pad, pad))
        big = big.filter(ImageFilter.GaussianBlur(blur))
        im = Image.merge("RGBA", (Image.new("L", big.size, 255),) * 3 + (big,))
    s = _to_surface(im); _cache[k] = s
    if len(_cache) > 600: _cache.pop(next(iter(_cache)))
    return s

def icon(ctx, name, x, y, size, rot=0.0, alpha=1.0, shadow=True, glow=None, glow_a=0.6, flip=False):
    """dibuja el objeto 3D centrado en (x, y) con `size` px de ancho. glow=(r,g,b) añade halo de color."""
    if size <= 2 or alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if flip: ctx.scale(-1, 1)
    px = size
    if glow:
        g = _sprite(name, px, "glow", max(4, size * 0.08)); w = g.get_width()
        ctx.save(); ctx.translate(-w / 2, -w / 2); ctx.set_source_rgba(*glow, 1)
        ctx.mask_surface(g, 0, 0); ctx.restore()
        if glow_a < 1:  # segunda pasada más suave
            pass
    if shadow:
        sh = _sprite(name, px, "shadow", max(3, size * 0.05)); w = sh.get_width()
        ctx.save(); ctx.translate(-w / 2 + size * 0.03, -w / 2 + size * 0.06)
        ctx.set_source_surface(sh, 0, 0); ctx.paint_with_alpha(0.45 * alpha); ctx.restore()
    sp = _sprite(name, px); w = sp.get_width(); sc = size / w
    ctx.scale(sc, sc); ctx.set_source_surface(sp, -w / 2, -w / 2)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()

def _back(p):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

def pop_icon(ctx, name, x, y, size, t, t0, d=0.45, **k):
    """entra con rebote en t0 y luego respira suavemente"""
    p = min(1.0, max(0.0, (t - t0) / d))
    if p <= 0: return
    s = _back(p) * (1 + 0.025 * math.sin((t - t0) * 2.2))
    icon(ctx, name, x, y - 4 * math.sin((t - t0) * 1.6), size * s, **k)

def float_icon(ctx, name, x, y, size, t, amp=10, speed=1.3, phase=0.0, rot_amp=0.05, **k):
    icon(ctx, name, x, y + amp * math.sin(t * speed + phase), size, rot=rot_amp * math.sin(t * speed * 0.8 + phase), **k)

def rol(ctx, name, x, y, size, t, t0=0.0, **k):
    """personaje de rol 3D (detective, policía, jueza…) con entrada y respiración"""
    pop_icon(ctx, name, x, y, size, t, t0, **k)

# ------------------------------------------------------------------ personaje guía
SKIN = (1.0, 0.78, 0.24)   # amarillo de las caras Fluent
MOODS = {
    "neutral": "slightly_smiling_face", "happy": "grinning_face_with_big_eyes", "surprised": "astonished_face",
    "scared": "face_screaming_in_fear", "think": "face_with_monocle", "angry": "face_with_steam_from_nose",
    "doubt": "face_with_raised_eyebrow", "shock": "exploding_head", "cry": "loudly_crying_face", "sad": "disappointed_face",
    "wink": "winking_face", "cool": "smiling_face_with_sunglasses", "worried": "anxious_face_with_sweat",
    "fearful": "fearful_face", "nerd": "nerd_face", "relieved": "relieved_face",
}
BLINK = {"neutral": "smiling_face_with_smiling_eyes", "happy": "beaming_face_with_smiling_eyes"}

def _ball(ctx, x, y, r, col, light=(-0.35, -0.4)):
    g = cairo.RadialGradient(x + light[0] * r, y + light[1] * r, r * 0.1, x, y, r * 1.05)
    g.add_color_stop_rgb(0, *[min(1, c * 1.25 + 0.08) for c in col]); g.add_color_stop_rgb(0.6, *col)
    g.add_color_stop_rgb(1, *[c * 0.62 for c in col])
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()

def _tube(ctx, x1, y1, x2, y2, w, col):
    ang = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(ang), math.cos(ang)
    g = cairo.LinearGradient(x1 + nx * w, y1 + ny * w, x1 - nx * w, y1 - ny * w)
    g.add_color_stop_rgb(0, *[c * 0.68 for c in col]); g.add_color_stop_rgb(0.55, *[min(1, c * 1.15) for c in col]); g.add_color_stop_rgb(1, *[c * 0.8 for c in col])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(2 * w); ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.set_source(g); ctx.stroke()

class Guia:
    """personaje guía 3D. Origen en los hombros (como el Explicador antiguo): cabeza centrada en y-78, pies en y+205."""
    def __init__(self, acc=None, hoodie=(0.16, 0.56, 0.95), pants=(0.16, 0.20, 0.32)):
        self.acc = acc; self.hoodie = hoodie; self.pants = pants

    def draw(self, ctx, x, y, s, t, mood="neutral", look=(0, 0), arm_l=-20, arm_r=20, walk=0.0, sweat=False, flip=False, prop=None, talk=False):
        bob = math.sin(t * 2.4) * 4
        ctx.save(); ctx.translate(x, y + bob * s); ctx.scale(s * (-1 if flip else 1), s)
        H, P = self.hoodie, self.pants
        # sombra en el suelo
        g = cairo.RadialGradient(0, 212, 5, 0, 212, 95); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.new_path(); ctx.save(); ctx.translate(0, 212); ctx.scale(1, 0.2); ctx.arc(0, 0, 95, 0, 2 * math.pi); ctx.restore()
        ctx.set_source(g); ctx.fill()
        # piernas y zapatos
        sw = math.sin(walk * 7) * 0.45 if walk else 0
        for lx, a in ((-24, sw), (24, -sw)):
            fx, fy = lx + 60 * math.sin(a), 118 + 78 * math.cos(a)
            _tube(ctx, lx, 112, fx, fy, 19, P)
            ctx.save(); ctx.translate(fx + 8 * (1 if lx > 0 else -1), fy + 12); ctx.scale(1.35, 0.8)
            _ball(ctx, 0, 0, 20, (0.95, 0.95, 0.97)); ctx.restore()
        # brazos detrás del cuerpo (hombros)
        hands = []; arms = []
        for side, ang in ((-1, arm_l), (1, arm_r)):
            a = math.radians(ang) * side
            sx, sy = side * 44, 26
            ex, ey = sx + 92 * math.sin(a), sy + 92 * math.cos(a)
            if side * ex < 66 and ey > 40:       # la mano no se mete delante de la barriga
                ex = side * 66
            arms.append((sx, sy, ex, ey)); hands.append((ex, ey))
        for sx, sy, ex, ey in arms: _tube(ctx, sx, sy, ex, ey, 17, H)
        # cuerpo: sudadera con volumen
        ctx.move_to(-52, 8); ctx.curve_to(-70, 50, -64, 112, -44, 126); ctx.curve_to(-15, 134, 15, 134, 44, 126)
        ctx.curve_to(64, 112, 70, 50, 52, 8); ctx.curve_to(30, -8, -30, -8, -52, 8); ctx.close_path()
        g = cairo.LinearGradient(-70, 0, 70, 0)
        g.add_color_stop_rgb(0, *[c * 0.62 for c in H]); g.add_color_stop_rgb(0.42, *[min(1, c * 1.18) for c in H]); g.add_color_stop_rgb(1, *[c * 0.72 for c in H])
        ctx.set_source(g); ctx.fill_preserve()
        gv = cairo.LinearGradient(0, -10, 0, 132); gv.add_color_stop_rgba(0, 1, 1, 1, 0.16); gv.add_color_stop_rgba(0.5, 1, 1, 1, 0); gv.add_color_stop_rgba(1, 0, 0, 0, 0.28)
        ctx.set_source(gv); ctx.fill()
        # bolsillo y cordones
        ctx.move_to(-34, 78); ctx.curve_to(-30, 104, 30, 104, 34, 78); ctx.close_path(); ctx.set_source_rgba(0, 0, 0, 0.13); ctx.fill()
        for dx in (-12, 12):
            ctx.move_to(dx, 10); ctx.line_to(dx * 1.1, 46); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.stroke()
        if self.acc:
            ctx.arc(30, 40, 12, 0, 2 * math.pi); ctx.set_source_rgb(*self.acc); ctx.fill()
        # manos
        for hx, hy in hands: _ball(ctx, hx, hy, 17, SKIN)
        # cabeza: cara 3D (parpadeo con ojos cerrados en neutral/happy)
        name = MOODS.get(mood, MOODS["neutral"])
        if mood in BLINK and (t % 3.6) < 0.13: name = BLINK[mood]
        tilt = 0.05 * math.sin(t * 1.3) + look[0] * 0.08
        sq = 1 + (0.03 * math.sin(t * 16) if talk else 0)
        ctx.save(); ctx.translate(look[0] * 6, -82 + look[1] * 4); ctx.rotate(tilt); ctx.scale(1 / sq, sq)
        icon(ctx, name, 0, 0, 196, shadow=False)
        ctx.restore()
        # sombra del cuello sobre la sudadera
        if sweat:
            icon(ctx, "sweat_droplets", 92, -140, 60, shadow=False)
        ctx.restore()
        return [(x + hx * s * (-1 if flip else 1), y + (hy + bob) * s) for hx, hy in hands]

# ------------------------------------------------------------------ efectos
def bloom(ctx, thr=0.72, strength=0.55, down=4, sigma=6):
    """brillo suave de las zonas claras (luces, neón, ventanas) sobre la superficie actual (~40 ms por cuadro 1080p)"""
    from scipy.ndimage import gaussian_filter
    surf = ctx.get_target(); surf.flush()
    w, h = surf.get_width(), surf.get_height(); st = surf.get_stride()
    a = np.ndarray((h, st // 4, 4), np.uint8, surf.get_data())[:, :w, :3]
    sm = a[::down, ::down].astype(np.float32) * (1 / 255.0)
    lum = sm.max(axis=2, keepdims=True)
    k = np.clip((lum - thr) * (1.0 / (1 - thr)), 0, 1)
    if k.max() <= 0: return
    hi = gaussian_filter(sm * k, sigma=(sigma, sigma, 0)) * (255 * strength)
    hh, ww = hi.shape[:2]
    stp = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_RGB24, ww)
    buf = np.zeros((hh, stp // 4, 4), np.uint8); buf[:, :ww, :3] = np.clip(hi, 0, 255).astype(np.uint8)
    small = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_RGB24, ww, hh, stp)
    ctx.save(); ctx.identity_matrix(); ctx.scale(down, down); ctx.set_source_surface(small, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.set_operator(cairo.OPERATOR_SCREEN); ctx.paint(); ctx.restore()
