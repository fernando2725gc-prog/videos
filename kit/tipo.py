# Tipografía y rótulos de documental (2026-12-30). Fuentes OFL de github.com/google/fonts:
# Archivo Black (títulos), Bebas Neue (cifras), Oswald (rótulos), Special Elite (expediente).
import math, cairo

NEGRA = "Archivo Black"; CIFRA = "Bebas Neue"; ROTULO = "Oswald"; MAQUINA = "Special Elite"
BLANCO = (1, 1, 1); TINTA = (0.03, 0.03, 0.06)
ORO = (1.0, 0.78, 0.18); ROJO = (0.93, 0.21, 0.17); CIAN = (0.35, 0.85, 1.0)

def _txt(ctx, s, x, y, size, font, col, align="c", ow=0, owcol=TINTA, bold=True, track=0.0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    if track:
        total = sum(ctx.text_extents(ch).x_advance + track for ch in s) - track
        cx = x - total / 2 if align == "c" else (x - total if align == "r" else x)
        for ch in s:
            e = ctx.text_extents(ch)
            ctx.move_to(cx, y); ctx.text_path(ch)
            cx += e.x_advance + track
    else:
        e = ctx.text_extents(s)
        ox = -e.width / 2 - e.x_bearing if align == "c" else (-e.width - e.x_bearing if align == "r" else 0)
        ctx.move_to(x + ox, y); ctx.text_path(s)
    if ow:
        ctx.set_line_width(ow); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*owcol, 0.95); ctx.stroke_preserve()
    ctx.set_source_rgba(*col); ctx.fill()

def titulo(ctx, s, x, y, size=86, col=BLANCO, ow=10, align="c", track=0.0):
    _txt(ctx, s, x, y, size, NEGRA, col, align, ow, track=track)

def rotulo(ctx, s, x, y, size=34, col=(0.85, 0.88, 0.95), align="c", track=3.0, ow=6):
    _txt(ctx, s, x, y, size, ROTULO, col, align, ow, track=track)

def cifra(ctx, s, x, y, size=200, col=ORO, align="c", ow=10):
    _txt(ctx, s, x, y, size, CIFRA, col, align, ow)

def expediente(ctx, s, x, y, size=30, col=(0.88, 0.86, 0.80), align="l", ow=0):
    _txt(ctx, s, x, y, size, MAQUINA, col, align, ow, bold=False)

def _rr(ctx, x, y, w, h, r):
    ctx.new_path()
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi)
    ctx.close_path()

def chyron(ctx, titulo_s, sub_s="", x=120, y=700, t=0.0, t0=0.3, col=ORO, w=None, dur=0.55):
    """Rótulo de documental que entra deslizando por la izquierda (lower third).
    Ojo: los subtítulos quemados van abajo al centro, así que nada por debajo de y≈850."""
    p = max(0.0, min(1.0, (t - t0) / dur))
    if p <= 0: return
    p = 1 - (1 - p) ** 3
    ctx.save(); ctx.translate(-60 * (1 - p), 0); ctx.push_group()
    ctx.select_font_face(NEGRA, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    tw = ctx.text_extents(titulo_s).width
    ctx.select_font_face(ROTULO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(30)
    sw = ctx.text_extents(sub_s).width + len(sub_s) * 2.2 if sub_s else 0
    ww = w or max(tw, sw) + 90
    hh = 118 if sub_s else 86
    _rr(ctx, x, y, ww, hh, 10); ctx.set_source_rgba(0.04, 0.05, 0.09, 0.90); ctx.fill()
    ctx.rectangle(x, y, 9, hh); ctx.set_source_rgba(*col, 0.98); ctx.fill()
    _txt(ctx, titulo_s, x + 34, y + 52, 46, NEGRA, BLANCO, "l", 0)
    if sub_s: _txt(ctx, sub_s, x + 34, y + 94, 30, ROTULO, col, "l", 0, bold=False, track=2.2)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(p); ctx.restore()

def ficha(ctx, lineas, x, y, w=620, t=0.0, t0=0.2, titulo_s="EXPEDIENTE", col=ORO):
    """Tarjeta tipo expediente policial con texto de máquina de escribir."""
    p = max(0.0, min(1.0, (t - t0) / 0.5)); p = 1 - (1 - p) ** 3
    if p <= 0.01: return
    h = 96 + 46 * len(lineas)
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(p, p); ctx.translate(-w / 2, -h / 2)
    _rr(ctx, 0, 0, w, h, 8); ctx.set_source_rgba(0.93, 0.91, 0.85, 0.96); ctx.fill()
    ctx.rectangle(0, 0, w, 54); ctx.set_source_rgba(*col, 0.92); ctx.fill()
    _txt(ctx, titulo_s, 24, 38, 30, ROTULO, TINTA, "l", 0, track=4)
    for i, l in enumerate(lineas):
        expediente(ctx, l, 26, 96 + i * 46, 28, (0.14, 0.13, 0.16))
        ctx.rectangle(26, 106 + i * 46, w - 52, 1); ctx.set_source_rgba(0.1, 0.1, 0.12, 0.12); ctx.fill()
    ctx.restore()
