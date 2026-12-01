# Vista previa: python3 tools/preview.py <slug> <fraccion 0-1> [ids...]  -> salida/<slug>/preview.jpg
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
import cairo
from PIL import Image
slug, frac = sys.argv[1], float(sys.argv[2])
E = load(slug, "escenas"); import papel as P
ids = sys.argv[3:] or E.ORDER; th = []
for sid in ids:
    T = seg_dur(slug, sid); t = T * frac
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); E.wrap(sid)(c, t, T); P.film_grain(c, t)
    buf = s.get_data(); im = Image.frombuffer("RGBA", (1920, 1080), bytes(buf), "raw", "BGRA", 0, 1).convert("RGB")
    th.append(im.resize((480, 270)))
cols = 4; rows = (len(th) + cols - 1) // cols
sh = Image.new("RGB", (480 * cols, 270 * rows))
for i, im in enumerate(th): sh.paste(im, ((i % cols) * 480, (i // cols) * 270))
out = os.path.join(out_dir(slug), "preview.jpg"); sh.save(out); print(out)
