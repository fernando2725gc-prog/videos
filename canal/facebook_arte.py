# Arte de la página de Facebook (2026-12-28): foto de perfil 1080x1080 y portada 1640x924.
# Portada: en el móvil se ve entera (16:9); en la computadora solo la franja central (1640x624, y=150-774).
import sys, os, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "kit"))
from miniatura import big_text, bloom_img
from miniatura import glow as mglow
from papel import vignette
import estilo3d as E
A = "Anton"; GOLD = (1.0, 0.82, 0.15); WHITE = (1, 1, 1); RED = (0.92, 0.12, 0.14)
out = os.path.join(ROOT, "salida", "canal"); os.makedirs(out, exist_ok=True)

def fondo(c, w, h, cx, cy, r):
    g = cairo.RadialGradient(cx, cy, 30, cx, cy, r)
    g.add_color_stop_rgb(0, 0.98, 0.58, 0.22); g.add_color_stop_rgb(0.33, 0.30, 0.12, 0.18); g.add_color_stop_rgb(1, 0.02, 0.04, 0.10)
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()

def guardar(s, nombre):
    s.write_to_png("/tmp/_fb.png")
    from PIL import Image
    Image.open("/tmp/_fb.png").convert("RGB").save(os.path.join(out, nombre), quality=93)

# Perfil: se ve en círculo y muy pequeño, así que solo la lupa grande que brilla.
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1080); c = cairo.Context(s)
fondo(c, 1080, 1080, 540, 500, 760)
E.icon(c, "magnifying_glass_tilted_left", 540, 520, 720, rot=-0.08, glow=(1.0, 0.75, 0.3), glow_a=0.5)
vignette(c, 0.35); bloom_img(s, 0.72, 0.5); guardar(s, "facebook_perfil.jpg")

# Portada
W, H = 1640, 924
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
fondo(c, W, H, 1180, 450, 1300)
for name, x, y, sz, r in [("newspaper", 1000, 330, 230, -0.15), ("dna", 1460, 300, 210, 0.2),
                          ("old_key", 1450, 640, 190, -0.3), ("magnifying_glass_tilted_left", 1190, 470, 380, -0.08)]:
    E.icon(c, name, x, y, sz, rot=r, glow=(1.0, 0.75, 0.3) if "magn" in name else None, glow_a=0.45)
big_text(c, "CASOS REALES", 470, 360, 150, WHITE, ow=18, font=A)
big_text(c, "CÓMO LOS ATRAPARON", 470, 500, 92, GOLD, ow=14, font=A)
c.select_font_face("Anton"); c.set_font_size(40); txt = "HISTORIAS NUEVAS CADA DÍA"
e = c.text_extents(txt); pad = 22; x0 = 470 - e.width / 2 - pad; y0 = 600
c.rectangle(x0, y0, e.width + 2 * pad, 64); c.set_source_rgb(*RED); c.fill()
c.move_to(470 - e.width / 2 - e.x_bearing, y0 + 32 - e.height / 2 - e.y_bearing); c.set_source_rgb(*WHITE); c.show_text(txt)
vignette(c, 0.3); bloom_img(s, 0.74, 0.45); guardar(s, "facebook_portada.jpg")
print("ok")
