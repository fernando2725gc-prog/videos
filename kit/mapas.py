# Mapas REALES a partir de datos geográficos libres (añadido el 2026-12-30, pedido del usuario:
# "mejora totalmente los gráficos con recursos que puedes encontrar en GitHub").
# Datos: Natural Earth (dominio público) vía github.com/martynafford/natural-earth-geojson
#        y condados de EE. UU. vía github.com/plotly/datasets (geojson-counties-fips.json).
# Nada de siluetas dibujadas a ojo: fronteras, costas, lagos y condados de verdad.
import os, json, math, cairo

_HERE = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(_HERE, "assets", "geo")
_CACHE = {}

def _load(nombre):
    if nombre not in _CACHE:
        with open(os.path.join(GEO, nombre), encoding="utf-8") as f:
            _CACHE[nombre] = json.load(f)
    return _CACHE[nombre]

# ------------------------------------------------------------------ selección
def paises(*nombres):
    d = _load("ne_50m_admin_0_countries.json")["features"]
    if not nombres: return d
    ns = {n.lower() for n in nombres}
    return [f for f in d if str(f["properties"].get("NAME", f["properties"].get("name", ""))).lower() in ns]

def estados(*nombres, pais=None):
    d = _load("ne_50m_admin_1_states_provinces.json")["features"]
    out = []
    for f in d:
        p = f["properties"]
        if pais and str(p.get("admin", "")).lower() != pais.lower(): continue
        if nombres and str(p.get("name", "")).lower() not in {n.lower() for n in nombres}: continue
        out.append(f)
    return out

FIPS = {"california": "06", "texas": "48", "florida": "12", "nueva york": "36", "new york": "36",
        "kansas": "20", "oregon": "41", "washington": "53", "arizona": "04", "nevada": "32"}

def condados(estado):
    """condados de un estado de EE. UU. (nombre en español o inglés)"""
    code = FIPS.get(estado.lower(), estado)
    return [f for f in _load("us_counties.json")["features"] if f["properties"]["STATE"] == code]

def costas(): return _load("ne_50m_coastline.json")["features"]
def lagos():  return _load("ne_50m_lakes.json")["features"]

# ------------------------------------------------------------------ geometría
def _anillos(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon": return [c[0]] + list(c[1:])
    if t == "MultiPolygon": return [r for poly in c for r in poly]
    if t == "LineString": return [c]
    if t == "MultiLineString": return list(c)
    return []

def bbox(features, margen=0.10):
    xs, ys = [], []
    for f in features:
        for r in _anillos(f["geometry"]):
            for p in r:
                xs.append(p[0]); ys.append(p[1])
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    mx, my = (x1 - x0) * margen, (y1 - y0) * margen
    return (x0 - mx, y0 - my, x1 + mx, y1 + my)

def proyeccion(bb, x, y, w, h, zoom=1.0, cx=None, cy=None):
    """equirectangular con corrección por latitud; devuelve proj(lon, lat) -> (px, py)"""
    lo0, la0, lo1, la1 = bb
    k = math.cos(math.radians((la0 + la1) / 2)) or 1.0
    gw, gh = (lo1 - lo0) * k, (la1 - la0)
    s = min(w / gw, h / gh) * zoom
    ccx = cx if cx is not None else (lo0 + lo1) / 2
    ccy = cy if cy is not None else (la0 + la1) / 2
    ox, oy = x + w / 2, y + h / 2
    def proj(lon, lat):
        return (ox + (lon - ccx) * k * s, oy - (lat - ccy) * s)
    proj.escala = s
    return proj

def _path(ctx, feature, proj, cerrar=True):
    for r in _anillos(feature["geometry"]):
        if len(r) < 2: continue
        ctx.move_to(*proj(r[0][0], r[0][1]))
        for p in r[1:]: ctx.line_to(*proj(p[0], p[1]))
        if cerrar: ctx.close_path()

def dibuja(ctx, features, proj, relleno=None, borde=None, lw=2.0, cerrar=True, a=1.0):
    for f in features:
        ctx.new_path(); _path(ctx, f, proj, cerrar)
        if relleno:
            ctx.set_source_rgba(*relleno[:3], (relleno[3] if len(relleno) > 3 else 1.0) * a)
            ctx.fill_preserve() if borde else ctx.fill()
        if borde:
            ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_source_rgba(*borde[:3], (borde[3] if len(borde) > 3 else 1.0) * a); ctx.stroke()
        ctx.new_path()

# ------------------------------------------------------------------ lugares reales (lon, lat)
LUGARES = {
    # Caso K12 (fuga del Altiplano y recaptura), coordenadas reales
    "Almoloya de Juárez": (-99.787, 19.368), "Altiplano": (-99.787, 19.368),
    "Puente Grande": (-103.199, 20.618), "Mazatlán": (-106.411, 23.249),
    "Tamazula": (-106.961, 24.971), "Los Mochis": (-108.995, 25.793),
    "Juan José Ríos": (-108.826, 25.757), "Culiacán": (-107.394, 24.809),
    "Florence (Colorado)": (-105.108, 38.389),
    "Sacramento": (-121.494, 38.582), "Rancho Cordova": (-121.303, 38.589),
    "Citrus Heights": (-121.281, 38.707), "Roseville": (-121.288, 38.752),
    "Auburn": (-121.077, 38.897), "Exeter": (-119.142, 36.296),
    "Visalia": (-119.292, 36.330), "Davis": (-121.740, 38.545),
    "Modesto": (-120.997, 37.639), "Stockton": (-121.290, 37.958),
    "Santa Bárbara": (-119.698, 34.421), "Goleta": (-119.827, 34.436),
    "Ventura": (-119.229, 34.275), "Irvine": (-117.826, 33.684),
    "Dana Point": (-117.698, 33.467), "Los Ángeles": (-118.243, 34.052),
    "San Francisco": (-122.419, 37.775), "San Diego": (-117.161, 32.716),
    "Wichita": (-97.336, 37.692), "Vallejo": (-122.257, 38.104),
    "Ciudad de México": (-99.133, 19.433), "Bogotá": (-74.073, 4.711),
    # México (añadidos el 2026-12-30 para el caso del Museo Nacional de Antropología)
    "Museo de Antropología": (-99.186, 19.426), "Chapultepec": (-99.181, 19.420),
    "Naucalpan": (-99.239, 19.478), "Ciudad Satélite": (-99.237, 19.510),
    "Jardines de San Mateo": (-99.246, 19.517), "Acapulco": (-99.890, 16.853),
    "Palenque": (-91.981, 17.484), "Monte Albán": (-96.768, 17.044),
    "Chichén Itzá": (-88.569, 20.683), "Oaxaca": (-96.727, 17.062),
    "Guadalajara": (-103.349, 20.659), "Veracruz": (-96.134, 19.174),
    "Mérida": (-89.592, 20.967), "Tijuana": (-117.038, 32.522),
    "Buenos Aires": (-58.382, -34.604), "Madrid": (-3.703, 40.417),
    "Acassuso": (-58.499, -34.476),
    "San Isidro": (-58.507, -34.472),
    "Villa Gesell": (-57.041, -37.264),
    "San Juan (Argentina)": (-68.536, -31.537),
    "Montevideo": (-56.181, -34.901),
}

def pin(ctx, proj, lugar, t=0.0, t0=0.0, color=(0.95, 0.22, 0.18), r=13, label=None,
        dx=0, dy=-26, size=26, font="Oswald", glow_f=None, anim=True):
    lon, lat = LUGARES[lugar] if isinstance(lugar, str) else lugar
    x, y = proj(lon, lat)
    p = 1.0
    if anim:
        q = max(0.0, min(1.0, (t - t0) / 0.5))
        p = 1 - (1 - q) ** 3
        if p <= 0.01: return (x, y)
    if glow_f: glow_f(ctx, x, y, 110 * p, color, 0.45)
    pulso = 1 + 0.12 * math.sin((t - t0) * 4.0)
    ctx.arc(x, y - 44 * (1 - p), r * p * pulso + 5, 0, 2 * math.pi)
    ctx.set_source_rgba(0.03, 0.03, 0.06, 0.85); ctx.fill()
    ctx.arc(x, y - 44 * (1 - p), r * p * pulso, 0, 2 * math.pi)
    ctx.set_source_rgba(*color, 0.98); ctx.fill()
    ctx.arc(x, y - 44 * (1 - p), r * p * 0.42, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    if label and p > 0.55:
        s = label if label is not True else (lugar if isinstance(lugar, str) else "")
        ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(size); e = ctx.text_extents(s)
        tx, ty = x + dx - e.width / 2 - e.x_bearing, y + dy
        ctx.move_to(tx, ty); ctx.text_path(s)
        ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(0.02, 0.02, 0.05, 0.92); ctx.stroke_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.98); ctx.fill()
    return (x, y)

def hilo(ctx, proj, lugares, p=1.0, color=(0.95, 0.20, 0.16), lw=4, curva=0.22, punteado=False):
    """hilo rojo de investigación entre lugares, con curvatura y animación de avance"""
    pts = [proj(*(LUGARES[l] if isinstance(l, str) else l)) for l in lugares]
    if len(pts) < 2 or p <= 0: return
    total = len(pts) - 1; hasta = total * max(0.0, min(1.0, p))
    ctx.save()
    if punteado: ctx.set_dash([14, 10])
    ctx.set_line_width(lw + 4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(total):
        f = max(0.0, min(1.0, hasta - i))
        if f <= 0: break
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0) * curva, (x1 - x0) * curva
        for col, width in (((0.02, 0.02, 0.05, 0.6), lw + 5), (color + (0.95,), lw)):
            ctx.set_line_width(width); ctx.set_source_rgba(*col)
            ctx.move_to(x0, y0)
            ctx.curve_to(mx + nx, my + ny, mx + nx, my + ny,
                         x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
            ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ mapa listo para usar
PAL = {
    "mar":    (0.045, 0.060, 0.095),
    "tierra": (0.135, 0.165, 0.225),
    "tierra2":(0.175, 0.215, 0.285),
    "foco":   (0.225, 0.300, 0.400),
    "borde":  (0.520, 0.680, 0.880),
    "linea":  (0.300, 0.380, 0.520),
}

def mapa_estado(ctx, x, y, w, h, estado="California", pais="United States of America",
                con_condados=True, t=0.0, zoom=1.0, aparicion=1.0, pal=None, lw=2.0):
    """Dibuja el estado con sus condados reales dentro del rectángulo dado y devuelve proj."""
    P = dict(PAL); P.update(pal or {})
    foco = estados(estado, pais=pais)
    vecinos = estados(pais=pais)
    bb = bbox(foco, 0.06)
    proj = proyeccion(bb, x, y, w, h, zoom)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source_rgba(*P["mar"]); ctx.paint()
    dibuja(ctx, vecinos, proj, relleno=P["tierra"], borde=P["linea"] + (0.35,), lw=1.2)
    dibuja(ctx, foco, proj, relleno=P["foco"])
    if con_condados:
        cs = condados(estado)
        n = max(1, len(cs))
        vis = cs if aparicion >= 1 else cs[:int(n * aparicion)]
        dibuja(ctx, vis, proj, borde=P["borde"] + (0.28,), lw=1.0)
    dibuja(ctx, lagos(), proj, relleno=P["mar"] + (0.9,))
    dibuja(ctx, foco, proj, borde=P["borde"] + (0.95,), lw=lw + 1.5)
    ctx.restore()
    return proj

_MX = None
def estados_mx(*nombres):
    """Estados de México reales (Natural Earth 10m, dominio público). Sin nombres, todos."""
    global _MX
    if _MX is None:
        _MX = _load("mx_estados.json")["features"]
    if not nombres: return [f for f in _MX if f["properties"].get("name")]
    n = {x.lower() for x in nombres}
    return [f for f in _MX if (f["properties"].get("name") or "").lower() in n]

def mapa_mexico(ctx, x, y, w, h, destacar=(), t=0.0, zoom=1.0, aparicion=1.0, pal=None, lw=2.0,
                centro=None):
    """México con sus 32 estados; `destacar` los pinta con el color de foco. Devuelve proj."""
    P = dict(PAL); P.update(pal or {})
    todos = estados_mx()
    bb = bbox(todos, 0.04)
    cx, cy = centro if centro else (None, None)
    proj = proyeccion(bb, x, y, w, h, zoom, cx=cx, cy=cy)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source_rgba(*P["mar"]); ctx.paint()
    dibuja(ctx, paises(), proj, relleno=P["tierra"], borde=P["linea"] + (0.30,), lw=1.0)
    n = max(1, len(todos))
    vis = todos if aparicion >= 1 else todos[:int(n * aparicion)]
    dibuja(ctx, vis, proj, relleno=P["tierra2"], borde=P["borde"] + (0.30,), lw=1.0)
    if destacar: dibuja(ctx, estados_mx(*destacar), proj, relleno=P["foco"], borde=P["borde"], lw=lw)
    dibuja(ctx, paises("Mexico"), proj, borde=P["borde"] + (0.95,), lw=lw + 1.0)
    ctx.restore()
    return proj

def mapa_mundo(ctx, x, y, w, h, centro=(-60, 20), zoom=1.0, pal=None, destacar=()):
    P = dict(PAL); P.update(pal or {})
    bb = (-180, -60, 180, 80)
    proj = proyeccion(bb, x, y, w, h, zoom, cx=centro[0], cy=centro[1])
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source_rgba(*P["mar"]); ctx.paint()
    dibuja(ctx, paises(), proj, relleno=P["tierra"], borde=P["linea"] + (0.30,), lw=1.0)
    if destacar: dibuja(ctx, paises(*destacar), proj, relleno=P["foco"], borde=P["borde"], lw=2)
    ctx.restore()
    return proj
