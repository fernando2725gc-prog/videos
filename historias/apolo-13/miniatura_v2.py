# Miniatura v2 (reemplazo para el video publicado): python3 historias/apolo-13/miniatura_v2.py
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "apolo-13"); os.makedirs(out, exist_ok=True)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
space_bg(c, 0.3)
earth(c, 1780, 1010, 260, 0.3)
glow(c, 1420, 640, 520, (1.0, 0.35, 0.15), 0.45)
spacecraft(c, 1420, 650, 1.6, 0.3, rot=-0.15, damaged=True)
gas_cloud(c, 1540, 600, 0.6, amt=1.0, n=22)
glow(c, 520, 500, 640, (0.55, 0.75, 1.0), 0.35)
def astro(cc):
    hero_face(cc, 245, expr="terror", look=(1, -0.1), skin=SKIN, hair=HAIR_BROWN, style="short", outfit=SUIT, sweat=True)
    # casco de cristal
    cc.arc(0, 0, 245 * 1.42, 0, 6.283); rgb(cc, (0.75, 0.88, 1.0), 0.18); cc.fill_preserve()
    cc.set_line_width(16); rgb(cc, (0.85, 0.88, 0.92)); cc.stroke()
    cc.arc(-120, -150, 90, 3.6, 4.6); cc.set_line_width(22); rgb(cc, (1, 1, 1), 0.7); cc.stroke()
cutout(c, astro, 520, 470, 245 * 3.4, 245 * 5.4, border=18, rot=0.04)
big_text(c, "SIN OXÍGENO", 1350, 160, 150, YELLOW, rot=-0.03)
tape_text(c, "A 300.000 KM", 1350, 345, 108, rot=-0.03)
ring(c, 1530, 610, 190, 130)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_v2.jpg"))
