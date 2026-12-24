# Miniatura v4 (2026-12-24, referencia del usuario: canal "Hola, Humano"):
# imagen fotorrealista generada con IA (Canva, sin costo extra) + texto condensado enorme (Anton), blanco arriba y amarillo abajo.
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit"))
from miniatura import *
out = os.path.join(ROOT, "salida", "tarjeta-bancaria"); os.makedirs(out, exist_ok=True)

img = cairo.ImageSurface.create_from_png if False else None
from PIL import Image
import numpy as np
def load_jpg(path):
    im = Image.open(path).convert("RGBA").resize((1920, 1080)); a = np.array(im)
    a = a[:, :, [2, 1, 0, 3]].copy()
    return cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, 1920, 1080), a

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
bg, _keep = load_jpg(os.path.join(HERE, "ia", "miniatura.jpg"))
c.set_source_surface(bg, 0, 0); c.paint()
g = cairo.LinearGradient(1100, 0, 1920, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0.7)
c.set_source(g); c.paint()
big_text(c, "APROBADO", 1500, 290, 190, (1, 1, 1), ow=20, rot=-0.04, font="Anton")
big_text(c, "SIN", 1500, 520, 250, YELLOW, ow=22, rot=-0.04, font="Anton")
big_text(c, "DINERO", 1500, 750, 250, YELLOW, ow=22, rot=-0.04, font="Anton")
vignette(c, 0.25)
save_v2(s, os.path.join(out, "miniatura_v4.jpg"))
print("ok")
