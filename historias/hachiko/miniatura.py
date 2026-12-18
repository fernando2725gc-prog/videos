# Miniaturas de Hachiko: python3 historias/hachiko/miniatura.py -> salida/hachiko/miniatura.jpg (+ _b)
# A = fórmula v3 (escena ancha al atardecer, el perro pequeño y solo frente a la estación, luz detrás, duración enorme).
# B = fórmula v2 (cara grande del perro recortada, mirada triste hacia la estación, "SOLO" en tira roja).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, HERE)
import escenas as E
from escenas import *
from miniatura import *
out = os.path.join(ROOT, "salida", "hachiko"); os.makedirs(out, exist_ok=True)

# ---------- A: v3
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
E.shibuya_old(c, 0.0, dusk=1.0, lit=1.0, camx=420, people=False)
c.rectangle(0, 0, 1920, 1080); rgb(c, (0.25, 0.10, 0.20), 0.18); c.fill()
glow(c, 560, 700, 560, (1.0, 0.82, 0.50), 0.55)
E.shadow(c, 560, 1040, 180, 0.35)
cutout(c, lambda cc: E.dog(cc, 0, 230, 1.05, 0.0, look=-0.08, eyes="sad", wag=0.0, blink=False, droop=0.0), 560, 790, 520, 520, border=12, rot=0.0)
big_text(c, "10 AÑOS", 1390, 330, 230, YELLOW, rot=-0.03)
big_text(c, "ESPERANDO", 1390, 540, 120, PAPER, rot=-0.03, ow=18)
corner_tag(c)
vignette(c, 0.35); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura.jpg"))

# ---------- B: v2
def face(cc):
    cc.save(); cc.scale(2.9, 2.9); E._head(cc, -30, 10, 0.05, COAT, COAT_S, COAT_D, 0.0, 0.0, "sad", "closed", True, blink=False); cc.restore()
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
bg_burst(c, (0.98, 0.62, 0.36), (0.35, 0.12, 0.18))
glow(c, 600, 560, 560, (1.0, 0.90, 0.60), 0.55)
cutout(c, face, 560, 580, 760, 720, border=18, rot=-0.03)
def st(cc):
    cc.save(); cc.scale(0.62, 0.62); E.station(cc, 0, 300, 1.0, 0.0, lit=1.0); cc.restore()
cutout(c, st, 1450, 700, 700, 400, border=14, rot=0.04)
ring(c, 1450, 660, 360, 230)
big_text(c, "9 AÑOS", 1420, 250, 200, YELLOW, rot=-0.03)
tape_text(c, "SIN ÉL", 1450, 960, 100)
vignette(c, 0.3); film_grain(c, 0, 0.04)
save_v2(s, os.path.join(out, "miniatura_b.jpg"))
print("ok")
