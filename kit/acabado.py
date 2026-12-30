# Acabado de cine (2026-12-30): corrección de color por LUT, halación cálida y grano fino.
# Es lo que separa un gráfico "hecho en código" de una imagen de documental: sombras azul tinta,
# luces cálidas, contraste en S y un velo de luz alrededor de los brillos.
import numpy as np, cairo

_LUT = {}

def _lut(sombra=(0.000, 0.006, 0.020), luz=(0.034, 0.014, -0.010), contraste=0.10, sat=1.0):
    key = (sombra, luz, round(contraste, 3), round(sat, 3))
    if key in _LUT: return _LUT[key]
    x = np.linspace(0, 1, 256)
    s = x + contraste * (x - 0.5) * (1 - abs(x - 0.5) * 2) * 2          # contraste en S
    s = np.clip(s, 0, 1)
    out = np.zeros((3, 256), np.uint8)
    for i in range(3):
        c = s + sombra[i] * (1 - s) ** 2 + luz[i] * s ** 2               # split toning
        out[i] = np.clip(c * 255, 0, 255).astype(np.uint8)
    _LUT[key] = (out, sat)
    return _LUT[key]

def grade(ctx, fuerza=1.0, **kw):
    """Color de cine sobre la superficie actual (~25 ms en 1080p): barato, va en cada cuadro."""
    if fuerza <= 0: return
    lut, sat = _lut(**kw)
    if fuerza < 1.0:
        x = np.arange(256, dtype=np.float32)
        lut = np.clip(x * (1 - fuerza) + lut.astype(np.float32) * fuerza, 0, 255).astype(np.uint8)
    surf = ctx.get_target(); surf.flush()
    w, h = surf.get_width(), surf.get_height(); st = surf.get_stride()
    a = np.ndarray((h, st // 4, 4), np.uint8, surf.get_data())[:, :w, :3]
    np.take(lut[2], a[:, :, 0], out=a[:, :, 0])      # BGRA: 0 = azul
    np.take(lut[1], a[:, :, 1], out=a[:, :, 1])
    np.take(lut[0], a[:, :, 2], out=a[:, :, 2])
    if sat != 1.0:
        f = a.astype(np.int16); m = f.mean(axis=2, keepdims=True, dtype=np.float32)
        a[:] = np.clip(m + (f - m) * sat, 0, 255).astype(np.uint8)
    surf.mark_dirty()

def halacion(ctx, thr=0.78, strength=0.30, tono=(1.0, 0.62, 0.38), down=6, sigma=9):
    """velo cálido alrededor de las luces, como el halo de una película en celuloide"""
    from scipy.ndimage import gaussian_filter
    surf = ctx.get_target(); surf.flush()
    w, h = surf.get_width(), surf.get_height(); st = surf.get_stride()
    a = np.ndarray((h, st // 4, 4), np.uint8, surf.get_data())[:, :w, :3]
    sm = a[::down, ::down].astype(np.float32) * (1 / 255.0)
    lum = sm.max(axis=2)
    k = np.clip((lum - thr) / max(1e-3, 1 - thr), 0, 1)
    if k.max() <= 0: return
    blur = gaussian_filter(k, sigma=sigma) * strength
    hh, ww = blur.shape
    stp = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_RGB24, ww)
    buf = np.zeros((hh, stp // 4, 4), np.uint8)
    for i, c in enumerate((tono[2], tono[1], tono[0])):                   # BGR
        buf[:, :ww, i] = np.clip(blur * c * 255, 0, 255).astype(np.uint8)
    small = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_RGB24, ww, hh, stp)
    ctx.save(); ctx.identity_matrix(); ctx.scale(down, down)
    ctx.set_source_surface(small, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
    ctx.set_operator(cairo.OPERATOR_SCREEN); ctx.paint(); ctx.restore()

_N = {}
def grano(ctx, t, fuerza=0.045, escala=2):
    """grano de película estable (6 patrones que rotan): más fino que el ruido aleatorio por cuadro"""
    surf = ctx.get_target(); w, h = surf.get_width(), surf.get_height()
    idx = int(t * 12) % 6
    key = (idx, w // escala, h // escala)
    if key not in _N:
        rng = np.random.default_rng(1000 + idx)
        hh, ww = h // escala, w // escala
        n = rng.normal(0.5, 0.17, (hh, ww)).clip(0, 1)
        stp = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_RGB24, ww)
        buf = np.zeros((hh, stp // 4, 4), np.uint8)
        v = (n * 255).astype(np.uint8)
        for i in range(3): buf[:, :ww, i] = v
        _N[key] = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_RGB24, ww, hh, stp)
    ctx.save(); ctx.identity_matrix(); ctx.scale(escala, escala)
    ctx.set_source_surface(_N[key], 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
    ctx.set_operator(cairo.OPERATOR_OVERLAY); ctx.paint_with_alpha(fuerza); ctx.restore()

def vineta(ctx, fuerza=0.42, radio=0.78):
    surf = ctx.get_target(); w, h = surf.get_width(), surf.get_height()
    g = cairo.RadialGradient(w / 2, h * 0.47, min(w, h) * 0.18, w / 2, h / 2, max(w, h) * radio)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.62, 0, 0, 0, fuerza * 0.28)
    g.add_color_stop_rgba(1, 0, 0, 0, fuerza)
    ctx.save(); ctx.identity_matrix(); ctx.set_source(g); ctx.rectangle(0, 0, w, h); ctx.fill(); ctx.restore()

def acabado_pro(ctx, t, grade_f=1.0, hal=0.30, gr=0.045, vig=0.42):
    """todo junto, en el orden correcto"""
    grade(ctx, grade_f)
    if hal: halacion(ctx, strength=hal)
    vineta(ctx, vig)
    if gr: grano(ctx, t, gr)
