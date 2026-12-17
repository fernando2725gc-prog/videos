# Kit de graficos "papel recortado" para videos verticales (y horizontales).
# Objetos planos con grano de papel y sombra suave, etiquetas con chincheta,
# pegatinas de papel rasgado, focos de luz, transiciones de franjas y camara.
import cairo, math, random, os, subprocess
import numpy as np
from scipy.ndimage import gaussian_filter

W, H, FPS = 1080, 1920, 30

# ---------- paleta ----------
NAVY = (0.17, 0.21, 0.34); NAVY_D = (0.11, 0.14, 0.24); NAVY_L = (0.24, 0.29, 0.44)
CREAM = (0.96, 0.93, 0.84); PAPER = (0.98, 0.97, 0.93); INK = (0.12, 0.14, 0.22)
ORANGE = (0.93, 0.45, 0.17); TEAL = (0.28, 0.56, 0.60); SKY = (0.64, 0.79, 0.88)
MUSTARD = (0.88, 0.66, 0.26); WOOD = (0.80, 0.48, 0.22); WOOD_D = (0.55, 0.32, 0.16)
RED = (0.80, 0.26, 0.21); GRAY = (0.55, 0.58, 0.66); SKIN = (0.96, 0.80, 0.64)
GREEN = (0.30, 0.55, 0.36); GREEN_D = (0.16, 0.36, 0.24); SCREEN = (0.12, 0.22, 0.20)
LILITA, ARCHIVO, RUBIK = "Lilita One", "Archivo Black", "Rubik"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / max(1e-6, b - a))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x, c=1.7):
    x = clamp(x); return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def rgb(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2); ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

# ---------- conversion cairo <-> numpy ----------
def surf_to_np(s):
    s.flush(); w, h = s.get_width(), s.get_height()
    return np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :].copy()

def np_to_surf(a):
    h, w = a.shape[:2]
    a = np.ascontiguousarray(a)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())
    buf[:, :w, :] = a; s.mark_dirty(); return s

_RNG = np.random.default_rng(3)
def _grain(h, w, strength):
    n = _RNG.normal(0, 1, (h, w)).astype(np.float32)
    n = gaussian_filter(n, 0.7) * strength
    fib = gaussian_filter(_RNG.normal(0, 1, (h, w)).astype(np.float32), (0.6, 6)) * strength * 0.8
    return 1.0 + n + fib

# ---------- sprites con grano y sombra ----------
_SPRITES = {}
class Sprite:
    """Dibuja un objeto una sola vez (draw(ctx) con origen en el centro), le aplica grano de papel,
    luz suave y sombra difuminada. Luego se pega en cada fotograma con posicion, giro y escala."""
    def __init__(self, draw, w, h, shadow=(10, 16), blur=12, shadow_alpha=0.38, grain=0.05, pad=60):
        w, h = int(math.ceil(w)), int(math.ceil(h))
        self.w, self.h, self.pad = w, h, pad
        sw, sh = w + 2 * pad, h + 2 * pad
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
        c = cairo.Context(s); c.translate(sw / 2, sh / 2); draw(c)
        a = surf_to_np(s).astype(np.float32)
        alpha = a[..., 3:4] / 255.0
        g = _grain(sh, sw, grain)[..., None]
        light = np.linspace(1.04, 0.94, sh, dtype=np.float32)[:, None, None]
        a[..., :3] = np.clip(a[..., :3] * g * light, 0, 255) * (alpha > 0)
        a[..., :3] = np.minimum(a[..., :3], a[..., 3:4])
        # sombra
        sa = gaussian_filter(alpha[..., 0], blur)
        sh2 = np.zeros_like(sa); dy_, dx_ = shadow[1], shadow[0]
        sh2[max(0, dy_):sa.shape[0] + min(0, dy_), max(0, dx_):sa.shape[1] + min(0, dx_)] = sa[max(0, -dy_):sa.shape[0] - max(0, dy_), max(0, -dx_):sa.shape[1] - max(0, dx_)]
        sa = sh2 * shadow_alpha
        out = np.zeros_like(a)
        out[..., 3] = sa * 255
        out[..., :3] = (np.array([0.04, 0.05, 0.10]) * 255 * sa[..., None])
        fa = a[..., 3:4] / 255.0
        out = a + out * (1 - fa)
        self.surf = np_to_surf(np.clip(out, 0, 255).astype(np.uint8))
        self.cx, self.cy = sw / 2, sh / 2

    def blit(self, ctx, x, y, rot=0.0, scale=1.0, alpha=1.0, sx=None, sy=None):
        if alpha <= 0.002 or scale <= 0.002: return
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
        ctx.scale(scale * (sx or 1), scale * (sy or 1))
        ctx.set_source_surface(self.surf, -self.cx, -self.cy)
        ctx.get_source().set_filter(cairo.FILTER_GOOD)
        ctx.paint_with_alpha(alpha); ctx.restore()

def sprite(key, draw, w, h, **kw):
    if key not in _SPRITES: _SPRITES[key] = Sprite(draw, w, h, **kw)
    return _SPRITES[key]

# ---------- fondos ----------
_BG = {}
def _dots_surface(w, h, base, dot, step=26):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    rgb(c, base); c.paint()
    for y in range(0, h, step):
        for x in range((y // step) % 2 * step // 2, w, step):
            c.new_sub_path(); c.arc(x, y, 1.6, 0, 6.283)
    rgb(c, dot, 0.35); c.fill()
    a = surf_to_np(s).astype(np.float32)
    n = gaussian_filter(_RNG.normal(0, 1, (h, w)).astype(np.float32), 0.8) * 0.03
    a[..., :3] *= (1 + n)[..., None]
    return np_to_surf(np.clip(a, 0, 255).astype(np.uint8))

def bg_plain(ctx, camx=0.0, camy=0.0, color=NAVY):
    key = ("plain", color, W, H)
    if key not in _BG: _BG[key] = _dots_surface(W + 400, H + 400, color, NAVY_L)
    ctx.set_source_surface(_BG[key], -200 - (camx % 200), -200 - (camy % 200)); ctx.paint()

def bg_room(ctx, camx=0.0, floor_y=None, wall=NAVY, stripes=True, trim=True):
    floor_y = floor_y or H * 0.70
    bg_plain(ctx, camx, 0, wall)
    if stripes:
        x0 = -(camx % 90)
        for i in range(int(W / 90) + 3):
            ctx.rectangle(x0 + i * 90, 0, 44, floor_y); rgb(ctx, (0, 0, 0), 0.07); ctx.fill()
    ctx.rectangle(0, floor_y - 120, W, 120); rgb(ctx, WOOD_D); ctx.fill()
    ctx.rectangle(0, floor_y - 128, W, 12); rgb(ctx, WOOD); ctx.fill()
    ctx.rectangle(0, floor_y, W, H - floor_y); rgb(ctx, NAVY_D); ctx.fill()
    if trim:
        ctx.rectangle(0, floor_y + 40, W, 70); rgb(ctx, TEAL); ctx.fill()
        x0 = -(camx % 120)
        for i in range(int(W / 120) + 3):
            cx = x0 + i * 120 + 60; cy = floor_y + 75
            ctx.move_to(cx, cy - 22); ctx.line_to(cx + 22, cy); ctx.line_to(cx, cy + 22); ctx.line_to(cx - 22, cy); ctx.close_path()
            rgb(ctx, MUSTARD); ctx.fill()

def spotlight(ctx, x, top=0, length=None, width=520, alpha=0.20, lamp=True):
    length = length or H * 0.75
    g = cairo.LinearGradient(0, top, 0, top + length)
    g.add_color_stop_rgba(0, 1, 0.95, 0.80, alpha); g.add_color_stop_rgba(1, 1, 0.95, 0.80, 0)
    ctx.move_to(x - 40, top + 20); ctx.line_to(x + 40, top + 20); ctx.line_to(x + width / 2, top + length); ctx.line_to(x - width / 2, top + length); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    if lamp:
        ctx.move_to(x - 46, top + 26); ctx.line_to(x + 46, top + 26); ctx.line_to(x + 26, top); ctx.line_to(x - 26, top); ctx.close_path(); rgb(ctx, MUSTARD); ctx.fill()
        ctx.arc(x, top + 28, 16, 0, math.pi); rgb(ctx, (1, 0.95, 0.75)); ctx.fill()

_GRAIN = None
def film_grain(ctx, t, alpha=0.06):
    global _GRAIN
    if _GRAIN is None:
        n = _RNG.normal(128, 40, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)
        a = np.zeros((H // 2, W // 2, 4), np.uint8); a[..., 0] = a[..., 1] = a[..., 2] = n; a[..., 3] = 255
        _GRAIN = np_to_surf(a)
    ctx.save(); ctx.scale(2, 2)
    ox = int(t * 37) % 7; oy = int(t * 53) % 9
    ctx.set_source_surface(_GRAIN, -ox, -oy); ctx.get_source().set_extend(cairo.EXTEND_REPEAT)
    ctx.set_operator(cairo.OPERATOR_OVERLAY); ctx.paint_with_alpha(alpha); ctx.restore()

def vignette(ctx, a=0.45):
    v = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.35, W / 2, H / 2, max(W, H) * 0.75)
    v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, a); ctx.set_source(v); ctx.paint()

# ---------- acabado v2 (desde el 2026-12-17): luz cálida + textura de papel + viñeta suave ----------
_PAPER_TEX = {}
def _paper_texture(w, h):
    """textura de papel estática: manchas suaves + fibras finas, gris medio (para OVERLAY)"""
    key = (w, h)
    if key not in _PAPER_TEX:
        rng = np.random.default_rng(7)
        low = gaussian_filter(rng.normal(0, 1, (h // 4, w // 4)), 18)
        low = np.kron(low / (np.abs(low).max() + 1e-6), np.ones((4, 4)))[:h, :w] * 10
        fib = gaussian_filter(rng.normal(0, 1, (h, w)), (0.6, 3.0)) * 9
        g = np.clip(128 + low + fib, 0, 255).astype(np.uint8)
        a = np.zeros((h, w, 4), np.uint8); a[..., 0] = a[..., 1] = a[..., 2] = g; a[..., 3] = 255
        _PAPER_TEX[key] = np_to_surf(a)
    return _PAPER_TEX[key]

def finish(ctx, t, light=(0.40, 0.20), vig=0.22, paper=0.45):
    """capa final de cada cuadro: luz cálida arriba y sombra fría abajo (soft light),
    textura de papel y una viñeta más suave que la antigua (0.40), para un look más limpio y cálido"""
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, 1.0, 0.86, 0.62, light[0]); g.add_color_stop_rgba(0.55, 0.5, 0.5, 0.5, 0.0)
    g.add_color_stop_rgba(1, 0.20, 0.26, 0.48, light[1])
    ctx.save(); ctx.set_operator(cairo.OPERATOR_SOFT_LIGHT); ctx.set_source(g); ctx.paint(); ctx.restore()
    if paper > 0:
        ctx.save(); ctx.set_operator(cairo.OPERATOR_OVERLAY); ctx.set_source_surface(_paper_texture(W, H), 0, 0); ctx.paint_with_alpha(paper); ctx.restore()
    v = cairo.RadialGradient(W / 2, H * 0.45, min(W, H) * 0.45, W / 2, H * 0.45, max(W, H) * 0.80)
    v.add_color_stop_rgba(0, 0.10, 0.06, 0.12, 0); v.add_color_stop_rgba(1, 0.10, 0.06, 0.12, vig); ctx.set_source(v); ctx.paint()
    grade(ctx)

# curva de color: negros levantados hacia azul tinta (no negro puro), contraste suave en S y +18 % de saturacion
_LUT = None
def _grade_lut():
    global _LUT
    if _LUT is None:
        x = np.arange(256) / 255.0
        s = x + 0.10 * np.sin(2 * np.pi * x) * (x * (1 - x)) * 4 * 0.6      # S suave
        base = {0: 0.065, 1: 0.050, 2: 0.042}                                 # B, G, R (BGRA): sombras azul tinta
        _LUT = [np.clip(255 * (base[k] + (1 - base[k]) * s), 0, 255).astype(np.uint8) for k in range(3)]
    return _LUT

def grade(ctx, sat=1.18):
    surf = ctx.get_target(); surf.flush()
    if surf.get_width() != W or surf.get_height() != H: return
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    rgb = a[..., :3].astype(np.float32)
    lum = rgb @ np.array([0.114, 0.587, 0.299], np.float32)
    rgb = lum[..., None] + (rgb - lum[..., None]) * sat
    rgb = np.clip(rgb, 0, 255).astype(np.uint8)
    lut = _grade_lut()
    for k in range(3): a[..., k] = lut[k][rgb[..., k]]
    surf.mark_dirty()

# ---------- texto ----------
def text_extent(ctx, s, size, font):
    ctx.select_font_face(font); ctx.set_font_size(size); return ctx.text_extents(s)

def draw_text(ctx, s, x, y, size, color=INK, font=LILITA, align="c"):
    e = text_extent(ctx, s, size, font)
    dx = {"c": -e.width / 2 - e.x_bearing, "l": -e.x_bearing, "r": -e.width - e.x_bearing}[align]
    ctx.move_to(x + dx, y - e.height / 2 - e.y_bearing); rgb(ctx, color); ctx.show_text(s)

def torn_poly(ctx, w, h, seed, jag=7):
    rnd = random.Random(seed); pts = []
    for i in range(0, int(w) + 1, 14): pts.append((-w / 2 + i, -h / 2 + rnd.uniform(-jag, jag) * 0.5))
    for i in range(0, int(h) + 1, 12): pts.append((w / 2 + rnd.uniform(-jag, jag), -h / 2 + i))
    for i in range(0, int(w) + 1, 14): pts.append((w / 2 - i, h / 2 + rnd.uniform(-jag, jag) * 0.5))
    for i in range(0, int(h) + 1, 12): pts.append((-w / 2 + rnd.uniform(-jag, jag), h / 2 - i))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()

def sticker_sprite(s, style="paper", size=78):
    """pegatina de papel rasgado con palabra clave: style 'paper' (crema/negro) u 'orange' (naranja/blanco)"""
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
    e = text_extent(tmp, s, size, LILITA)
    w, h = e.width + size * 0.9, size * 1.45
    def d(c):
        torn_poly(c, w, h, hash(s) % 999)
        rgb(c, ORANGE if style == "orange" else PAPER); c.fill()
        draw_text(c, s, 0, 2, size, PAPER if style == "orange" else INK, LILITA)
    return sprite(("st", s, style, size), d, w + 30, h + 30, shadow=(6, 10), blur=8, shadow_alpha=0.45)

def sticker(ctx, s, x, y, t, t0, style="paper", size=78, rot=-0.03, t1=None):
    p = prog(t, t0, t0 + 0.35)
    if p <= 0: return
    out = 1 - ease(prog(t, t1, t1 + 0.25)) if t1 else 1
    sp = sticker_sprite(s, style, size)
    sp.blit(ctx, x, y, rot=rot + (1 - ease(p)) * 0.25, scale=back(p) * out)

def tag_sprite(s, size=34):
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
    e = text_extent(tmp, s, size, ARCHIVO)
    w, h = e.width + size * 1.0, size * 1.6
    def d(c):
        c.rectangle(-w / 2, -h / 2, w, h); rgb(c, PAPER); c.fill()
        draw_text(c, s, 0, 3, size, INK, ARCHIVO)
        c.arc(0, -h / 2 + 4, 6, 0, 6.283); rgb(c, RED); c.fill()
    return sprite(("tag", s, size), d, w + 20, h + 20, shadow=(4, 7), blur=5, shadow_alpha=0.4)

def tag(ctx, s, x, y, t, t0, rot=-0.04, size=34):
    p = prog(t, t0, t0 + 0.3)
    if p <= 0: return
    tag_sprite(s, size).blit(ctx, x, y - (1 - ease(p)) * 40, rot=rot, alpha=ease(p))

def stamp(ctx, s, x, y, t, t0, size=90, rot=-0.12, color=RED):
    p = prog(t, t0, t0 + 0.25)
    if p <= 0: return
    def d(c):
        e = text_extent(c, s, size, ARCHIVO); w, h = e.width + 60, size * 1.5
        rrect(c, -w / 2, -h / 2, w, h, 10); c.set_line_width(9); rgb(c, color); c.stroke()
        draw_text(c, s, 0, 4, size, color, ARCHIVO)
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
    e = text_extent(tmp, s, size, ARCHIVO)
    sp = sprite(("stamp", s, size, color), d, e.width + 100, size * 1.9, shadow=(0, 0), shadow_alpha=0.0, grain=0.15)
    sp.blit(ctx, x, y, rot=rot, scale=lerp(1.8, 1.0, ease(p)), alpha=ease(p))

# ---------- transiciones ----------
STRIPES = [CREAM, TEAL, SKY, MUSTARD, CREAM]
def stripe_wipe(ctx, t, T, d=0.45, enter=True, leave=True):
    """franjas de colores que tapan el final de una escena y destapan el principio de la siguiente"""
    n = len(STRIPES); bh = H / n
    for i, c in enumerate(STRIPES):
        if leave:
            p = ease_io(prog(t, T - d + i * 0.04, T - 0.04 * (n - 1 - i)))
            if p > 0: ctx.rectangle(W * (1 - p), i * bh, W * p + 2, bh + 1); rgb(ctx, c); ctx.fill()
        if enter:
            p = ease_io(prog(t, i * 0.04, d - 0.04 * (n - 1 - i)))
            if p < 1: ctx.rectangle(-2, i * bh, W * (1 - p) + 2, bh + 1); rgb(ctx, c); ctx.fill()

def cam_whip(t, T, d=0.35, dist=900):
    """desplazamiento de camara rapido al entrar y salir (barrido)"""
    return dist * (1 - ease(prog(t, 0, d))) - dist * ease_io(prog(t, T - d, T)) * 0

# ---------- utilidades de animacion ----------
def slide_in(t, t0, dx=0, dy=0, d=0.5):
    p = back(prog(t, t0, t0 + d), 1.3); return (1 - p) * dx, (1 - p) * dy, p
def bob(t, ph=0.0, a=4): return math.sin(t * 2.2 + ph) * a

def sound_bars(ctx, x, y, t, n=9, talking=True, color=PAPER):
    for i in range(n):
        h = 10 + (abs(math.sin(t * 9 + i * 1.7)) * 46 if talking else 4) * (1 - abs(i - n / 2) / n)
        rrect(ctx, x + i * 12, y - h / 2, 6, h, 3); rgb(ctx, color, 0.85); ctx.fill()

# ---------- render ----------
def render(fn, dur, out, size=(W, H)):
    global W, H
    W, H = size
    frames = round(dur * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(frames):
        t = i / FPS; ctx = cairo.Context(surf)
        fn(ctx, t, dur)
        film_grain(ctx, t)
        surf.flush(); ff.stdin.write(surf.get_data())
    ff.stdin.close(); ff.wait()
