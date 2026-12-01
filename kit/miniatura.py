# Ayudas para miniaturas llamativas (lienzo 1920x1080, se guarda en 1280x720)
import math, cairo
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

