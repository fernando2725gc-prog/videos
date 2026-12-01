# Motor de animacion 2D (cairo) para "¿Por qué el día tiene 24 horas?"
import cairo, math, random, os, subprocess, sys, json
from PIL import Image

W, H, FPS = 1920, 1080, 30
BG1, BG2 = (0.055, 0.086, 0.19), (0.11, 0.16, 0.32)
GOLD, CORAL, TEAL, CHALK, INK = (0.95, 0.76, 0.31), (1.0, 0.42, 0.36), (0.25, 0.82, 0.79), (0.96, 0.95, 0.91), (0.10, 0.10, 0.18)
NIGHT, PURPLE, GREEN, PINK = (0.30, 0.42, 0.85), (0.62, 0.45, 0.95), (0.45, 0.85, 0.45), (1.0, 0.55, 0.75)
TITLE, BODY = "Anton", "Baloo 2"

random.seed(7)
STARS = [(random.random() * W, random.random() * H, random.random() * 1.8 + 0.4, random.random() * 6.28) for _ in range(170)]

# ---------- utilidades ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / max(1e-6, b - a))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = clamp(x); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def rgba(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def background(ctx, t, night=False, mode=None):
    g = cairo.LinearGradient(0, 0, 0, H)
    if mode == "jungle":
        g.add_color_stop_rgb(0, 0.04, 0.14, 0.10); g.add_color_stop_rgb(1, 0.02, 0.07, 0.05)
        ctx.set_source(g); ctx.paint()
        v = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H)
        v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, 0.6); ctx.set_source(v); ctx.paint(); return
    if mode == "storm":
        g.add_color_stop_rgb(0, 0.10, 0.11, 0.15); g.add_color_stop_rgb(1, 0.20, 0.22, 0.28)
        ctx.set_source(g); ctx.paint()
        random.seed(11)
        for i in range(140):
            x = (random.random() * W + t * 120) % W; y = (random.random() * H + t * 900 * (0.7 + random.random() * 0.6)) % H
            ctx.move_to(x, y); ctx.line_to(x - 8, y + 34); ctx.set_line_width(2); rgba(ctx, CHALK, 0.25); ctx.stroke()
        return
    if mode == "sky":
        g.add_color_stop_rgb(0, 0.30, 0.55, 0.85); g.add_color_stop_rgb(1, 0.70, 0.85, 0.95)
        ctx.set_source(g); ctx.paint(); return
    if night:
        g.add_color_stop_rgb(0, 0.02, 0.03, 0.10); g.add_color_stop_rgb(1, 0.08, 0.10, 0.28)
    else:
        g.add_color_stop_rgb(0, *BG1); g.add_color_stop_rgb(1, *BG2)
    ctx.set_source(g); ctx.paint()
    for x, y, r, ph in STARS:
        a = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * 1.3 + ph))
        xx = (x + t * 6 * r) % W
        ctx.arc(xx, y, r, 0, 6.283); rgba(ctx, CHALK, a * (1.3 if night else 0.8)); ctx.fill()
    v = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.95)
    v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.set_source(v); ctx.paint()

def text(ctx, s, x, y, size, color=CHALK, font=TITLE, align="c", alpha=1.0, scale=1.0, bold=False, glow=None):
    if alpha <= 0.001 or scale <= 0.001: return
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    ctx.translate(x, y); ctx.scale(scale, scale)
    dx = {"c": -ext.width / 2 - ext.x_bearing, "l": -ext.x_bearing, "r": -ext.width - ext.x_bearing}[align]
    dy = -ext.height / 2 - ext.y_bearing
    if glow:
        for w_, a_ in ((18, 0.10), (10, 0.18)):
            ctx.move_to(dx, dy); ctx.text_path(s); ctx.set_line_width(w_); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgba(ctx, glow, a_ * alpha); ctx.stroke()
    ctx.move_to(dx + 3, dy + 4); ctx.text_path(s); rgba(ctx, (0, 0, 0), 0.35 * alpha); ctx.fill()
    ctx.move_to(dx, dy); ctx.text_path(s); rgba(ctx, color, alpha); ctx.fill()
    ctx.restore()
    return ext.width * scale

def pop(t, t0, d=0.45): return back(prog(t, t0, t0 + d))
def fade(t, t0, d=0.4): return ease(prog(t, t0, t0 + d))

def glow_line(ctx, pts, color, width, p=1.0, alpha=1.0, close=False):
    """dibuja una polilinea progresivamente (p de 0 a 1) con brillo"""
    if p <= 0 or len(pts) < 2: return
    segs = list(zip(pts, pts[1:] + ([pts[0]] if close else [])))
    lens = [math.dist(a, b) for a, b in segs]; total = sum(lens); goal = total * clamp(p)
    path = [pts[0]]; acc = 0
    for (a, b), L in zip(segs, lens):
        if acc + L >= goal:
            f = (goal - acc) / L if L else 0
            path.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); break
        path.append(b); acc += L
    for w_, a_ in ((width * 4, 0.08), (width * 2.2, 0.16), (width, 1.0)):
        ctx.move_to(*path[0])
        for q in path[1:]: ctx.line_to(*q)
        ctx.set_line_width(w_); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        rgba(ctx, color, a_ * alpha); ctx.stroke()

def circle_pts(cx, cy, r, a0=-math.pi / 2, sweep=2 * math.pi, n=90):
    return [(cx + r * math.cos(a0 + sweep * i / n), cy + r * math.sin(a0 + sweep * i / n)) for i in range(n + 1)]

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def pill(ctx, s, x, y, size, fill, fg=INK, scale=1.0, alpha=1.0, font=BODY):
    if scale <= 0.001 or alpha <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    ctx.select_font_face(font, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    e = ctx.text_extents(s); pw, ph = e.width + size * 1.2, size * 1.55
    rrect(ctx, -pw / 2 + 4, -ph / 2 + 6, pw, ph, ph / 2); rgba(ctx, (0, 0, 0), 0.3 * alpha); ctx.fill()
    rrect(ctx, -pw / 2, -ph / 2, pw, ph, ph / 2); rgba(ctx, fill, alpha); ctx.fill()
    ctx.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); rgba(ctx, fg, alpha); ctx.show_text(s)
    ctx.restore()

# ---------- mascota original: "Tico" ----------
def mascot(ctx, x, y, s, t, pose="idle", look=(0, 0), arm=None, mood="smile", alpha=1.0, walk=0.0, body=None, scarf=None, beard=False, hair=None, glasses=False, bun=False):
    ctx.save(); ctx.translate(x, y + math.sin(t * 2.4) * 4 * s); ctx.scale(s, s)
    ctx.push_group()
    ol = INK
    # piernas
    sw = math.sin(walk * 8) * 12 if walk else 0
    for lx, d in ((-22, sw), (22, -sw)):
        ctx.move_to(lx, 80); ctx.line_to(lx + d, 128); ctx.set_line_width(9); rgba(ctx, ol); ctx.stroke()
        ctx.save(); ctx.translate(lx + d + 6, 132); ctx.scale(1.6, 1); ctx.arc(0, 0, 9, 0, 6.283); ctx.restore(); rgba(ctx, ol); ctx.fill()
    # brazos
    la = math.radians(115 + 6 * math.sin(t * 2.4)); ra = math.radians(arm if arm is not None else 65 - 6 * math.sin(t * 2.4))
    if pose == "wave": ra = math.radians(-60 + 25 * math.sin(t * 9))
    if pose == "think": ra = math.radians(-120)
    for ang, sx in ((la, -48), (ra, 48)):
        ex, ey = sx + 62 * math.cos(ang), 20 + 62 * math.sin(ang)
        ctx.move_to(sx, 20); ctx.line_to(ex, ey); ctx.set_line_width(10); rgba(ctx, ol); ctx.stroke()
        ctx.arc(ex, ey, 11, 0, 6.283); rgba(ctx, (0.96, 0.88, 0.74)); ctx.fill_preserve(); ctx.set_line_width(4); rgba(ctx, ol); ctx.stroke()
    # cuerpo
    ctx.move_to(-55, 90); ctx.curve_to(-62, 20, -40, -10, 0, -10); ctx.curve_to(40, -10, 62, 20, 55, 90); ctx.close_path()
    rgba(ctx, body or TEAL); ctx.fill_preserve(); ctx.set_line_width(5); rgba(ctx, ol); ctx.stroke()
    # bufanda
    rrect(ctx, -50, -18, 100, 26, 13); rgba(ctx, scarf or CORAL); ctx.fill_preserve(); ctx.set_line_width(4); rgba(ctx, ol); ctx.stroke()
    ctx.move_to(22, 4); ctx.line_to(36, 52); ctx.line_to(14, 50); ctx.close_path(); rgba(ctx, scarf or CORAL); ctx.fill_preserve(); rgba(ctx, ol); ctx.stroke()
    if hair:
        ctx.move_to(-70, -70); ctx.curve_to(-90, -160, 90, -160, 70, -70); ctx.line_to(78, 10); ctx.line_to(-78, 10); ctx.close_path(); rgba(ctx, hair); ctx.fill()
    if bun:
        ctx.arc(0, -150, 30, 0, 6.283); rgba(ctx, bun); ctx.fill()
    # cabeza
    ctx.arc(0, -78, 64, 0, 6.283); rgba(ctx, (0.97, 0.90, 0.76)); ctx.fill_preserve(); ctx.set_line_width(5); rgba(ctx, ol); ctx.stroke()
    if beard:
        ctx.move_to(-52, -64); ctx.curve_to(-50, -10, 50, -10, 52, -64); ctx.curve_to(30, -36, -30, -36, -52, -64); rgba(ctx, (0.45, 0.40, 0.38)); ctx.fill()
        ctx.arc(0, -120, 50, math.pi * 1.05, math.pi * 1.95); ctx.set_line_width(14); ctx.stroke()
    if hair:
        ctx.move_to(-66, -96); ctx.curve_to(-50, -150, 50, -150, 66, -96); ctx.curve_to(30, -118, -30, -118, -66, -96); rgba(ctx, hair); ctx.fill()
    if bun:
        ctx.move_to(-64, -90); ctx.curve_to(-50, -148, 50, -148, 64, -90); ctx.curve_to(20, -125, -20, -125, -64, -90); rgba(ctx, bun); ctx.fill()
    # mejillas
    for cx in (-38, 38):
        ctx.arc(cx, -58, 9, 0, 6.283); rgba(ctx, CORAL, 0.35); ctx.fill()
    # ojos
    blink = 1.0
    ph = (t + x * 0.001) % 3.7
    if ph < 0.13: blink = 0.12
    er = 17 if mood != "surprised" else 21
    for ex in (-24, 24):
        ctx.save(); ctx.translate(ex, -86); ctx.scale(1, blink)
        ctx.arc(0, 0, er, 0, 6.283); rgba(ctx, (1, 1, 1)); ctx.fill_preserve(); ctx.set_line_width(4); rgba(ctx, ol); ctx.stroke()
        ctx.arc(look[0] * 6, look[1] * 6, 8 if mood != "surprised" else 6, 0, 6.283); rgba(ctx, ol); ctx.fill()
        ctx.arc(look[0] * 6 + 3, look[1] * 6 - 3, 2.5, 0, 6.283); rgba(ctx, (1, 1, 1)); ctx.fill()
        ctx.restore()
    if glasses:
        for ex in (-24, 24):
            ctx.arc(ex, -86, 24, 0, 6.283); ctx.set_line_width(5); rgba(ctx, ol); ctx.stroke()
        ctx.move_to(-2, -88); ctx.line_to(2, -88); ctx.stroke()
    # cejas
    ctx.set_line_width(5); rgba(ctx, ol)
    if mood == "angry":
        ctx.move_to(-40, -116); ctx.line_to(-12, -106); ctx.move_to(40, -116); ctx.line_to(12, -106); ctx.stroke()
    elif mood in ("surprised", "think"):
        ctx.move_to(-38, -118); ctx.line_to(-12, -122); ctx.move_to(38, -118); ctx.line_to(12, -122); ctx.stroke()
    # boca
    if mood == "surprised":
        ctx.save(); ctx.translate(0, -44); ctx.scale(1, 1.25); ctx.arc(0, 0, 9, 0, 6.283); ctx.restore(); rgba(ctx, ol); ctx.fill()
    elif mood == "angry":
        ctx.move_to(-14, -42); ctx.curve_to(-5, -50, 5, -50, 14, -42); ctx.stroke()
    elif mood == "think":
        ctx.move_to(-10, -46); ctx.line_to(12, -48); ctx.stroke()
    else:
        ctx.arc(0, -56, 16, math.radians(25), math.radians(155)); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

# ---------- piezas ----------
_PHOTOS = {}
def photo_surface(key, w):
    k = (key, w)
    if k not in _PHOTOS:
        im = Image.open(f"img/{key}.jpg").convert("RGB")
        h = int(im.height * w / im.width)
        im = im.resize((w, h), Image.LANCZOS).convert("RGBA")
        b, g, r, a = im.split()[2], im.split()[1], im.split()[0], im.split()[3]
        data = bytearray(Image.merge("RGBA", (b, g, r, a)).tobytes())
        surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h, w * 4)
        _PHOTOS[k] = (surf, data, w, h)
    return _PHOTOS[k]

def photo(ctx, key, cx, cy, w, t, t0, rot=-3, maxh=None):
    if not os.path.exists(f"img/{key}.jpg"): return
    surf, _, pw, ph = photo_surface(key, w)
    if maxh and ph > maxh:
        surf, _, pw, ph = photo_surface(key, int(w * maxh / ph))
    p = ease(prog(t, t0, t0 + 0.7))
    if p <= 0: return
    ctx.save(); ctx.translate(cx + (1 - p) * 300, cy); ctx.rotate(math.radians(rot * p + (1 - p) * 12))
    z = 1 + 0.04 * max(0, t - t0) / 10
    ctx.scale(z, z)
    m = 16
    rrect(ctx, -pw / 2 - m + 10, -ph / 2 - m + 14, pw + 2 * m, ph + 2 * m, 6); rgba(ctx, (0, 0, 0), 0.45 * p); ctx.fill()
    rrect(ctx, -pw / 2 - m, -ph / 2 - m, pw + 2 * m, ph + 2 * m, 6); rgba(ctx, CHALK, p); ctx.fill()
    ctx.set_source_surface(surf, -pw / 2, -ph / 2); ctx.paint_with_alpha(p)
    # cinta adhesiva
    ctx.save(); ctx.translate(0, -ph / 2 - m); ctx.rotate(math.radians(4)); ctx.rectangle(-60, -16, 120, 32); rgba(ctx, GOLD, 0.75 * p); ctx.fill(); ctx.restore()
    ctx.restore()

def clock(ctx, cx, cy, r, n, t, draw=1.0, num_alpha=1.0, hands=True, speed=1.0, color=CHALK, labels=None, accent=GOLD):
    glow_line(ctx, circle_pts(cx, cy, r), color, 7, draw)
    if draw < 1: return
    ctx.arc(cx, cy, r - 6, 0, 6.283); rgba(ctx, (0.05, 0.08, 0.18), 0.6); ctx.fill()
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * (i + 1) / n
        x1, y1 = cx + (r - 18) * math.cos(a), cy + (r - 18) * math.sin(a)
        x2, y2 = cx + (r - 34) * math.cos(a), cy + (r - 34) * math.sin(a)
        ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.set_line_width(5); rgba(ctx, color, 0.8); ctx.stroke()
        if num_alpha > 0:
            lab = labels[i] if labels else str(i + 1)
            text(ctx, lab, cx + (r - 68) * math.cos(a), cy + (r - 68) * math.sin(a), r * 0.17, color, BODY, alpha=num_alpha, bold=True)
    if hands:
        a1 = -math.pi / 2 + t * 0.9 * speed; a2 = -math.pi / 2 + t * 0.075 * speed
        for a, L, wd, c in ((a2, r * 0.5, 12, color), (a1, r * 0.75, 7, accent)):
            ctx.move_to(cx, cy); ctx.line_to(cx + L * math.cos(a), cy + L * math.sin(a)); ctx.set_line_width(wd); ctx.set_line_cap(1); rgba(ctx, c); ctx.stroke()
        ctx.arc(cx, cy, 12, 0, 6.283); rgba(ctx, accent); ctx.fill()

def pie(ctx, cx, cy, r, parts, p, colors, gap=0.03, alpha=1.0, start=-math.pi / 2, sweep=2 * math.pi):
    for i in range(parts):
        a0 = start + sweep * i / parts + gap / 2
        a1 = start + sweep * (i + 1) / parts - gap / 2
        ff = clamp(p * parts - i)
        if ff <= 0: continue
        ctx.move_to(cx, cy); ctx.arc(cx, cy, r, a0, a0 + (a1 - a0) * ff); ctx.close_path()
        rgba(ctx, colors[i % len(colors)], alpha); ctx.fill()

def check(ctx, x, y, s, p, color=GREEN):
    glow_line(ctx, [(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)], color, 9, p)

def cross(ctx, x, y, s, p, color=CORAL, w=12):
    glow_line(ctx, [(x - s, y - s), (x + s, y + s)], color, w, p * 2)
    glow_line(ctx, [(x + s, y - s), (x - s, y + s)], color, w, p * 2 - 1)

def planet(ctx, x, y, r, c, ring=False, alpha=1.0):
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, min(1, c[0] + 0.3), min(1, c[1] + 0.3), min(1, c[2] + 0.3), alpha)
    g.add_color_stop_rgba(1, c[0] * 0.55, c[1] * 0.55, c[2] * 0.55, alpha)
    ctx.arc(x, y, r * 1.5, 0, 6.283); rgba(ctx, c, 0.10 * alpha); ctx.fill()
    ctx.arc(x, y, r, 0, 6.283); ctx.set_source(g); ctx.fill()
    if ring:
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 0, r * 1.7, 0, 6.283); ctx.restore()
        ctx.set_line_width(5); rgba(ctx, CHALK, 0.8 * alpha); ctx.stroke()

def moon_phase(ctx, x, y, r, ph, alpha=1.0):
    ctx.arc(x, y, r, 0, 6.283); rgba(ctx, (0.25, 0.28, 0.38), alpha); ctx.fill()
    ctx.save(); ctx.arc(x, y, r, 0, 6.283); ctx.clip()
    k = math.cos(ph * 2 * math.pi)
    ctx.new_path()
    if ph <= 0.5:
        ctx.arc(x, y, r, -math.pi / 2, math.pi / 2)
        ctx.save(); ctx.translate(x, y); ctx.scale(abs(k) + 1e-3, 1)
        if k > 0: ctx.arc(0, 0, r, math.pi / 2, -math.pi / 2)
        else: ctx.arc_negative(0, 0, r, math.pi / 2, -math.pi / 2)
        ctx.restore()
    else:
        ctx.arc(x, y, r, math.pi / 2, 3 * math.pi / 2)
        ctx.save(); ctx.translate(x, y); ctx.scale(abs(k) + 1e-3, 1)
        if k > 0: ctx.arc(0, 0, r, -math.pi / 2, math.pi / 2)
        else: ctx.arc_negative(0, 0, r, -math.pi / 2, math.pi / 2)
        ctx.restore()
    rgba(ctx, (0.98, 0.95, 0.82), alpha); ctx.fill(); ctx.restore()

def pyramid(ctx, x, y, s, c=(0.85, 0.65, 0.35), alpha=1.0):
    ctx.move_to(x - s, y); ctx.line_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.close_path(); rgba(ctx, c, alpha); ctx.fill()
    ctx.move_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.line_to(x + s * 0.25, y); ctx.close_path(); rgba(ctx, (0, 0, 0), 0.25 * alpha); ctx.fill()

def person(ctx, x, y, s, c, alpha=1.0):
    ctx.arc(x, y - 34 * s, 13 * s, 0, 6.283); rgba(ctx, c, alpha); ctx.fill()
    rrect(ctx, x - 15 * s, y - 18 * s, 30 * s, 40 * s, 12 * s); ctx.fill()

def bubble(ctx, x, y, w, h, alpha=1.0):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 30); rgba(ctx, CHALK, alpha); ctx.fill()
    ctx.move_to(x - w * 0.25, y + h / 2 - 2); ctx.line_to(x - w * 0.38, y + h / 2 + 40); ctx.line_to(x - w * 0.1, y + h / 2 - 2); ctx.close_path(); ctx.fill()

# ---------- render ----------
def render(sid, dur, fn, out):
    frames = round(dur * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(frames):
        t = i / FPS
        ctx = cairo.Context(surf)
        night = getattr(fn, "night", False)
        background(ctx, t + hash(sid) % 100, night, getattr(fn, "bg", None))
        a = ease(prog(t, 0, 0.35)) * (1 - ease(prog(t, dur - 0.35, dur)))
        ctx.push_group(); fn(ctx, t, dur); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        surf.flush(); ff.stdin.write(surf.get_data())
    ff.stdin.close(); ff.wait()
