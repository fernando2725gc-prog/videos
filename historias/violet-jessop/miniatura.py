# Miniatura: python3 historias/violet-jessop/miniatura.py  -> salida/violet-jessop/miniatura.jpg
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
from escenas import *
from miniatura import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
sky(c, night=True); sea(c, 1.0, 700, SEA_D)
glow(c, 1400, 520, 650, (1.0, 0.75, 0.4), 0.22)
c.save(); c.rectangle(0, 0, W, 715); c.clip()
liner("TITANIC").blit(c, 1380, 760, rot=-0.42, scale=1.05)
c.restore()
iceberg().blit(c, 1820, 720, scale=0.9)
VIOLET.draw(c, 1180, 700, 1.55, 0.5, "scared", look=(-1, -0.2), arm_l=40, arm_r=-30)
big_text(c, "SOBREVIVIÓ", 570, 260, 180, (1.0, 0.85, 0.15), rot=-0.04)
big_text(c, "3 VECES", 540, 480, 200, PAPER, rot=-0.04)
sticker(c, "Titanic · Britannic · Olympic", 540, 700, 9, 0, style="orange", size=64, rot=0.03)
arrow(c, [(930, 420), (1000, 450), (1040, 520), (1060, 600)], color=(0.95, 0.30, 0.22))
vignette(c, 0.45); film_grain(c, 0, 0.05)
out = os.path.join(ROOT, "salida", "violet-jessop"); os.makedirs(out, exist_ok=True); save(s, os.path.join(out, "miniatura.jpg"))
