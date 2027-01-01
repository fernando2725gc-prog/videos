# -*- coding: utf-8 -*-
# 3 miniaturas para "Probar y comparar" (fórmula v7 + v6 de casos reales).
# Promesa: "rodearon el banco con 300 policías y ya no había nadie adentro".
# El TÍTULO cuenta el cerco policial y el banco vacío; las miniaturas MUESTRAN
# lo que el título calla, sin repetir ni una palabra:
#   A: la salida por el desagüe (bote iluminado bajo la calle con las sirenas arriba)
#   B: la pistola de juguete gigante delante de la caja fuerte
#   C: el teléfono que los delató, con las fichas de dominó cayendo
import sys, os, math, random, cairo
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "kit"))
from miniatura import (bg_burst, big_text, glow, ring, arrow, corner_tag, silueta, save_v2,
                       hero3d, bloom_img, safe_zone, YELLOW, HOT)
import iconos as IC

W, H = 1920, 1080
ANTON = "Anton"
AQUI = os.path.dirname(os.path.abspath(__file__))

def realce(surf, k=0.46, vig=0.62, cx=0.42):
    """curva en S y viñeta: tiene que leerse a 168 px de ancho."""
    import numpy as np
    surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data(), strides=(surf.get_stride(), 4, 1))
    v = a[..., :3].astype(np.float32) / 255.0
    v = np.clip(v + k * (v - 0.5) * (1 - np.abs(v - 0.5) * 1.3), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * cx) / (W * 0.72)) ** 2 + ((yy - H * 0.5) / (H * 0.80)) ** 2)
    v *= np.clip(1 - vig * np.clip(r - 0.55, 0, None) ** 1.5 * 2.2, 0.12, 1)[..., None]
    a[..., :3] = (np.clip(v, 0, 1) * 255).astype(np.uint8)
    surf.mark_dirty()

def lienzo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.arc(x + w - r, y + r, r, 1.5 * math.pi, 0)
    c.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); c.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi)
    c.close_path()

def fondo_tinta(c, foco=(620, 520), calido=(1.0, 0.66, 0.24)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.12, 0.16, 0.29); g.add_color_stop_rgb(1, 0.04, 0.06, 0.13)
    c.set_source(g); c.paint()
    glow(c, foco[0], foco[1], 1150, calido, 0.50)
    glow(c, foco[0], foco[1], 540, calido, 0.40)
    glow(c, foco[0], foco[1], 240, (1, 1, 1), 0.18)

def texto(c, l1, l2, x, y, s1=148, s2=148, c1=(1, 1, 1), c2=YELLOW, sep=140):
    big_text(c, l1, x, y, s1, c1, (0.03, 0.03, 0.06), ow=28, font=ANTON)
    big_text(c, l2, x, y + sep, s2, c2, (0.03, 0.03, 0.06), ow=28, font=ANTON)

def panel(c, x, y, w, h):
    """oscurece detrás de una columna de texto, para que el blanco no se pierda."""
    g = cairo.RadialGradient(x + w / 2, y + h / 2, 40, x + w / 2, y + h / 2, max(w, h) * 0.72)
    g.add_color_stop_rgba(0, 0.02, 0.03, 0.07, 0.82)
    g.add_color_stop_rgba(1, 0.02, 0.03, 0.07, 0.0)
    c.rectangle(x - 120, y - 120, w + 240, h + 240); c.set_source(g); c.fill()

# ---------------------------------------------------------------- A: el desagüe
def miniatura_a():
    s, c = lienzo()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.11, 0.14, 0.25); g.add_color_stop_rgb(1, 0.03, 0.04, 0.09)
    c.set_source(g); c.paint()

    # ---- arriba: la calle y el operativo
    c.set_source_rgb(0.13, 0.14, 0.18); c.rectangle(0, 0, W, 300); c.fill()
    glow(c, 360, 150, 470, (0.95, 0.22, 0.20), 0.70)
    glow(c, 820, 150, 470, (0.28, 0.54, 1.00), 0.60)
    hero3d(c, "police_car", 430, 165, 420, rot=0.04)
    hero3d(c, "police_car_light", 880, 130, 250, rot=-0.10,
           glow_col=(1.0, 0.30, 0.24), glow_r=380, glow_a=0.90)
    # cinta del cordón
    c.save(); c.translate(0, 252); c.rotate(-0.012)
    c.set_source_rgb(0.98, 0.78, 0.12); c.rectangle(-40, 0, W + 80, 54); c.fill()
    c.set_source_rgba(0.08, 0.08, 0.10, 0.9)
    for k in range(-1, 26):
        x = k * 86
        c.save(); c.move_to(x, 0); c.line_to(x + 34, 0); c.line_to(x - 10, 54)
        c.line_to(x - 44, 54); c.close_path(); c.fill(); c.restore()
    c.restore()
    c.set_source_rgba(0.02, 0.02, 0.05, 0.9); c.rectangle(0, 306, W, 30); c.fill()

    # ---- abajo: la bóveda del desagüe
    c.save()
    c.move_to(-120, H + 60)
    c.curve_to(60, 360, 1860, 360, 2040, H + 60); c.close_path()
    c.save(); c.clip()
    g = cairo.RadialGradient(720, 760, 80, 720, 760, 1300)
    g.add_color_stop_rgb(0, 0.36, 0.25, 0.15); g.add_color_stop_rgb(1, 0.05, 0.05, 0.09)
    c.rectangle(0, 330, W, H); c.set_source(g); c.fill()
    random.seed(3)
    for i in range(150):
        x, y = random.uniform(0, W), random.uniform(380, H)
        c.set_source_rgba(0.64, 0.55, 0.44, random.uniform(0.04, 0.13))
        c.arc(x, y, random.uniform(3, 18), 0, 6.3); c.fill()
    for k in range(7):                        # juntas de la galería
        c.set_source_rgba(0.06, 0.05, 0.04, 0.30); c.set_line_width(9)
        c.move_to(0, 430 + k * 105); c.line_to(W, 430 + k * 105); c.stroke()
    g = cairo.LinearGradient(0, 840, 0, H)    # el agua, apagada
    g.add_color_stop_rgb(0, 0.16, 0.30, 0.39); g.add_color_stop_rgb(1, 0.03, 0.07, 0.11)
    c.rectangle(0, 840, W, H - 840); c.set_source(g); c.fill()
    glow(c, 660, 850, 700, (1.0, 0.66, 0.26), 0.34)
    c.restore()
    c.set_source_rgba(0.72, 0.66, 0.56, 0.75); c.set_line_width(14); c.stroke()
    c.restore()

    # el bote con las bolsas
    glow(c, 660, 790, 520, (1.0, 0.72, 0.30), 0.60)
    hero3d(c, "motor_boat", 650, 800, 520, rot=-0.05,
           glow_col=(1.0, 0.82, 0.36), glow_r=480, glow_a=0.80)
    hero3d(c, "money_bag", 400, 705, 195, rot=-0.18)
    hero3d(c, "money_bag", 905, 715, 180, rot=0.15)

    arrow(c, [(210, 360), (140, 520), (270, 650), (420, 720)], HOT, w=30)

    panel(c, 1140, 300, 740, 520)
    texto(c, "SALIERON", "POR ABAJO", 1500, 480, 172, 172, sep=176)
    corner_tag(c, "CASO REAL", 40, 36, 56)
    realce(s, 0.48, 0.58, cx=0.40)
    bloom_img(s, 0.70, 0.55)
    save_v2(s, os.path.join(AQUI, "miniatura.jpg"))

# ---------------------------------------------------------------- B: el juguete
def miniatura_b():
    s, c = lienzo()
    fondo_tinta(c, foco=(700, 560), calido=(1.0, 0.60, 0.20))

    # la caja fuerte al fondo
    c.save(); c.translate(660, 560)
    c.set_source_rgba(0.03, 0.03, 0.06, 0.55); rrect(c, -470, -400, 940, 800, 40); c.fill()
    g = cairo.LinearGradient(-440, -380, 440, 380)
    g.add_color_stop_rgb(0, 0.40, 0.43, 0.49); g.add_color_stop_rgb(1, 0.17, 0.19, 0.23)
    rrect(c, -440, -380, 880, 760, 34); c.set_source(g); c.fill()
    c.set_source_rgba(0.72, 0.76, 0.83, 0.55); c.set_line_width(10)
    rrect(c, -400, -340, 800, 680, 26); c.stroke()
    for r in range(4):                       # filas de cajas de seguridad
        for k in range(5):
            bx, by = -380 + k * 152, -320 + r * 168
            g2 = cairo.LinearGradient(bx, by, bx, by + 140)
            g2.add_color_stop_rgb(0, 0.52, 0.55, 0.61); g2.add_color_stop_rgb(1, 0.26, 0.29, 0.34)
            rrect(c, bx, by, 132, 140, 8); c.set_source(g2); c.fill()
            c.set_source_rgba(0.10, 0.11, 0.14, 0.9); c.set_line_width(4)
            rrect(c, bx, by, 132, 140, 8); c.stroke()
            c.set_source_rgba(0.85, 0.88, 0.93, 0.9)
            c.arc(bx + 100, by + 70, 12, 0, 6.3); c.fill()
    c.restore()

    # la pistola de juguete, enorme y brillando
    glow(c, 700, 620, 620, (1.0, 0.78, 0.30), 0.60)
    hero3d(c, "water_pistol", 690, 620, 760, rot=-0.10, border=0,
           glow_col=(1.0, 0.86, 0.38), glow_r=620, glow_a=0.90)
    ring(c, 690, 620, 420, 330, HOT, w=20, rot=-0.10)

    panel(c, 1180, 300, 700, 520)
    texto(c, "SIN ARMAS", "DE VERDAD", 1520, 470, 158, 158, sep=170)
    corner_tag(c, "CASO REAL", 40, 36, 56)
    realce(s, 0.46, 0.58, cx=0.38)
    bloom_img(s, 0.70, 0.60)
    save_v2(s, os.path.join(AQUI, "miniatura_b.jpg"))

# ---------------------------------------------------------------- C: la llamada
def miniatura_c():
    s, c = lienzo()
    bg_burst(c, (0.20, 0.10, 0.12), (0.04, 0.05, 0.10), cx=640, cy=520, ray_alpha=0.12, n=20)
    glow(c, 640, 520, 900, (1.0, 0.36, 0.22), 0.40)

    # las fichas de dominó cayendo: la banda entera
    c.set_source_rgb(0.12, 0.12, 0.16); c.rectangle(0, 880, 1250, 22); c.fill()
    for k in range(5):
        p = min(1.0, 0.18 + k * 0.22)
        c.save(); c.translate(200 + k * 225, 880); c.rotate(0.95 * p)
        c.set_source_rgba(0.02, 0.02, 0.04, 0.5)
        c.save(); c.translate(0, 10); c.scale(1, 0.16); c.arc(0, 0, 120, 0, 6.3); c.fill(); c.restore()
        g = cairo.LinearGradient(-66, 0, 66, 0)
        g.add_color_stop_rgb(0, 0.33, 0.35, 0.41); g.add_color_stop_rgb(1, 0.15, 0.16, 0.21)
        rrect(c, -66, -270, 132, 270, 16); c.set_source(g); c.fill()
        c.set_source_rgba(HOT[0], HOT[1], HOT[2], 0.85); c.set_line_width(6)
        rrect(c, -66, -270, 132, 270, 16); c.stroke()
        IC.icono(c, "user", 0, -200, 70, (0.90, 0.92, 0.97))
        c.restore()

    # el teléfono: la pista que lo resolvió
    glow(c, 620, 470, 560, (1.0, 0.40, 0.26), 0.70)
    hero3d(c, "telephone_receiver", 610, 460, 640, rot=-0.12,
           glow_col=(1.0, 0.46, 0.30), glow_r=540, glow_a=0.95)
    arrow(c, [(760, 660), (880, 760), (900, 830), (840, 880)], YELLOW, w=26)

    panel(c, 1180, 280, 700, 520)
    texto(c, "LOS DELATÓ", "UNA LLAMADA", 1510, 440, 126, 126, sep=150)
    corner_tag(c, "CASO REAL", 40, 36, 56)
    realce(s, 0.44, 0.56, cx=0.38)
    bloom_img(s, 0.70, 0.58)
    save_v2(s, os.path.join(AQUI, "miniatura_c.jpg"))

if __name__ == "__main__":
    miniatura_a(); miniatura_b(); miniatura_c()
    print("miniaturas A, B y C listas")
