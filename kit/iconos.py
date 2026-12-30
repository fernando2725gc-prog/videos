# Iconos vectoriales nítidos de Lucide (licencia ISC, github.com/lucide-icons/lucide),
# añadidos el 2026-12-30 para que los gráficos dejen de ser figuras dibujadas a mano.
# Se rasterizan con cairosvg al tamaño exacto y se guardan en caché (memoria + disco).
import os, io, math, cairo, hashlib

_HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(_HERE, "assets", "lucide")
CACHE_DIR = os.path.join(_HERE, "assets", ".cache_lucide")
os.makedirs(CACHE_DIR, exist_ok=True)
_MEM = {}

def existe(nombre): return os.path.exists(os.path.join(DIR, nombre + ".svg"))

def nombres(filtro=""):
    return sorted(f[:-4] for f in os.listdir(DIR) if f.endswith(".svg") and filtro in f)

def _surface(nombre, size, color, grosor):
    key = (nombre, int(size), tuple(round(c, 3) for c in color), round(grosor, 2))
    if key in _MEM: return _MEM[key]
    h = hashlib.md5(repr(key).encode()).hexdigest()[:16]
    png = os.path.join(CACHE_DIR, h + ".png")
    if not os.path.exists(png):
        import cairosvg
        with open(os.path.join(DIR, nombre + ".svg"), encoding="utf-8") as f:
            svg = f.read()
        rgb = "#%02x%02x%02x" % tuple(max(0, min(255, int(c * 255))) for c in color[:3])
        svg = svg.replace('stroke="currentColor"', 'stroke="%s"' % rgb)
        svg = svg.replace('stroke-width="2"', 'stroke-width="%.2f"' % grosor)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=png,
                         output_width=int(size), output_height=int(size))
    surf = cairo.ImageSurface.create_from_png(png)
    _MEM[key] = surf
    return surf

def icono(ctx, nombre, x, y, size=120, color=(1, 1, 1), alpha=1.0, grosor=2.0, rot=0.0, sombra=True):
    """Dibuja un icono de Lucide centrado en (x, y). Devuelve False si no existe."""
    if not existe(nombre): return False
    s = _surface(nombre, max(8, int(size)), color, grosor)
    w = s.get_width()
    ctx.save(); ctx.translate(x, y)
    if rot: ctx.rotate(rot)
    if sombra:
        ctx.save(); ctx.translate(4, 6)
        ctx.set_source_surface(s, -w / 2, -w / 2); ctx.paint_with_alpha(0.35 * alpha); ctx.restore()
    ctx.set_source_surface(s, -w / 2, -w / 2); ctx.paint_with_alpha(alpha)
    ctx.restore()
    return True

def icono_glow(ctx, nombre, x, y, size=120, color=(0.35, 0.85, 1.0), alpha=1.0, grosor=2.2, r=None):
    """Icono con halo de neón del mismo color: se lee a 168 px y en un celular."""
    rr = r or size * 1.5
    g = cairo.RadialGradient(x, y, 1, x, y, rr)
    g.add_color_stop_rgba(0, *color, 0.45 * alpha); g.add_color_stop_rgba(1, *color, 0)
    ctx.set_source(g); ctx.arc(x, y, rr, 0, 2 * math.pi); ctx.fill()
    return icono(ctx, nombre, x, y, size, color, alpha, grosor, sombra=False)

def chip(ctx, nombre, texto, x, y, w=620, h=130, color=(0.35, 0.85, 1.0), p=1.0,
         size=44, font="Oswald", icon_size=76):
    """Tarjeta con icono + texto, en el estilo del canal pero con icono vectorial."""
    if p <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    r = 20
    ctx.new_path()
    ctx.arc(-w/2 + r, -h/2 + r, r, math.pi, 1.5*math.pi); ctx.arc(w/2 - r, -h/2 + r, r, 1.5*math.pi, 0)
    ctx.arc(w/2 - r, h/2 - r, r, 0, 0.5*math.pi);        ctx.arc(-w/2 + r, h/2 - r, r, 0.5*math.pi, math.pi)
    ctx.close_path()
    ctx.set_source_rgba(*color, 0.13); ctx.fill_preserve()
    ctx.set_source_rgba(*color, 0.85); ctx.set_line_width(3); ctx.stroke()
    icono(ctx, nombre, -w/2 + 70, 0, icon_size, color, grosor=2.3, sombra=False)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size); e = ctx.text_extents(texto)
    ctx.move_to(-w/2 + 130, e.height / 2); ctx.text_path(texto)
    ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(0.02, 0.02, 0.05, 0.85); ctx.stroke_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.98); ctx.fill()
    ctx.restore()
