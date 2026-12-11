# Miniatura v2 (propuesta para cambiar la del video ya publicado): python3 historias/violet-jessop/miniatura_v2.py
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "violet-jessop"); os.makedirs(out, exist_ok=True)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
sky(c, night=True); sea(c, 1.0, 760, SEA_D)
glow(c, 520, 520, 720, (1.0, 0.78, 0.45), 0.50)
c.save(); c.rectangle(0, 0, W, 775); c.clip()
liner("TITANIC").blit(c, 1500, 820, rot=-0.42, scale=1.0)
c.restore()
iceberg().blit(c, 1880, 780, scale=0.8)
face_cut(c, 520, 470, 255, rot=0.04, expr="terror", look=(1, -0.2), skin=SKIN, hair=HAIR_BROWN, style="bun", outfit=UNIF)
big_text(c, "3 DESASTRES", 1340, 170, 160, YELLOW, rot=-0.04)
tape_text(c, "SOBREVIVIÓ", 1340, 360, 120, rot=-0.04)
vignette(c, 0.30); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_v2.jpg"))
