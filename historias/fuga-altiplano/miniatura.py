# -*- coding: utf-8 -*-
# 3 miniaturas para "Probar y comparar" (fórmula v7 + v6 de casos reales).
# Promesa: "entraron a la cárcel más vigilada de México por debajo, y aun así lo atraparon".
# El título CUENTA el túnel de 1,5 km; las miniaturas MUESTRAN el hueco, la moto y la película.
# A: el hueco bajo la regadera  ·  B: la moto sobre rieles en el túnel  ·  C: la claqueta que lo delató
import sys, os, math, random, cairo
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "kit"))
from miniatura import (bg_burst, big_text, glow, ring, arrow, corner_tag, silueta, save_v2,
                       hero3d, bloom_img, safe_zone, YELLOW, HOT)
from papel import ARCHIVO
import iconos as IC
import importlib.util
_sp = importlib.util.spec_from_file_location("esc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "escenas.py"))
E = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(E)

W, H = 1920, 1080
ANTON = "Anton"
AQUI = os.path.dirname(os.path.abspath(__file__))

def realce(surf, k=0.46, vig=0.62):
    """sube el contraste de luz (curva en S) y cierra los bordes: tiene que leerse a 168 px."""
    import numpy as np
    surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data(), strides=(surf.get_stride(), 4, 1))
    v = a[..., :3].astype(np.float32) / 255.0
    v = np.clip(v + k * (v - 0.5) * (1 - np.abs(v - 0.5) * 1.3), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.42) / (W * 0.72)) ** 2 + ((yy - H * 0.5) / (H * 0.80)) ** 2)
    v *= np.clip(1 - vig * np.clip(r - 0.55, 0, None) ** 1.5 * 2.2, 0.12, 1)[..., None]
    a[..., :3] = (np.clip(v, 0, 1) * 255).astype(np.uint8)
    surf.mark_dirty()

def lienzo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def fondo_tinta(c, foco=(600, 500), calido=(1.0, 0.68, 0.26)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.12, 0.16, 0.29); g.add_color_stop_rgb(1, 0.04, 0.06, 0.13)
    c.set_source(g); c.paint()
    glow(c, foco[0], foco[1], 1150, calido, 0.50)
    glow(c, foco[0], foco[1], 540, calido, 0.40)
    glow(c, foco[0], foco[1], 240, (1, 1, 1), 0.18)

def texto(c, l1, l2, x, y, s1=140, s2=140, c1=(1, 1, 1), c2=YELLOW, sep=132):
    big_text(c, l1, x, y, s1, c1, (0.03, 0.03, 0.06), ow=26, font=ANTON)
    big_text(c, l2, x, y + sep, s2, c2, (0.03, 0.03, 0.06), ow=26, font=ANTON)

def tierra(c, y0, alto=460, x0=0, ancho=W):
    g = cairo.LinearGradient(0, y0, 0, y0 + alto)
    g.add_color_stop_rgb(0, 0.30, 0.22, 0.16); g.add_color_stop_rgb(1, 0.13, 0.10, 0.08)
    c.rectangle(x0, y0, ancho, alto); c.set_source(g); c.fill()
    random.seed(4)
    for i in range(14):
        c.set_source_rgba(0.08, 0.06, 0.05, 0.22); c.set_line_width(random.uniform(2, 5))
        yy = y0 + 20 + alto * i / 14.0
        c.move_to(x0, yy)
        for x in range(x0, x0 + ancho + 1, 140): c.line_to(x, yy + random.uniform(-9, 9))
        c.stroke()

# ------------------------------------------------------------------ A: el hueco bajo la regadera
def a():
    s, c = lienzo()
    fondo_tinta(c, (620, 430), (1.0, 0.62, 0.22))
    # muro de azulejo y suelo
    c.save(); c.translate(0, 0)
    c.rectangle(170, 90, 900, 560)
    g = cairo.LinearGradient(170, 90, 1070, 650)
    g.add_color_stop_rgb(0, 0.26, 0.31, 0.33); g.add_color_stop_rgb(1, 0.10, 0.13, 0.16)
    c.set_source(g); c.fill()
    for i in range(11):
        for j in range(7):
            c.set_source_rgba(1, 1, 1, 0.05 if (i + j) % 2 else 0.11)
            c.rectangle(176 + i * 82, 96 + j * 80, 76, 74); c.fill()
    c.restore()
    tierra(c, 650, 430, 170, 900)
    # el hueco, enorme y con luz saliendo
    cx, cy, wq = 610, 700, 620
    glow(c, cx, cy + 40, 760, (1.0, 0.50, 0.14), 0.70)
    glow(c, cx, cy + 10, 330, (1.0, 0.82, 0.42), 0.55)
    c.move_to(cx - wq * 0.44, cy - 70); c.line_to(cx + wq * 0.44, cy - 70)
    c.line_to(cx + wq * 0.60, cy + 120); c.line_to(cx - wq * 0.60, cy + 120); c.close_path()
    c.set_source_rgb(0.012, 0.012, 0.02); c.fill()
    c.save()
    c.move_to(cx - wq * 0.44, cy - 70); c.line_to(cx + wq * 0.44, cy - 70)
    c.line_to(cx + wq * 0.60, cy + 120); c.line_to(cx - wq * 0.60, cy + 120); c.close_path(); c.clip()
    g = cairo.LinearGradient(0, cy - 70, 0, cy + 120)
    g.add_color_stop_rgba(0, 1.00, 0.68, 0.26, 1.0); g.add_color_stop_rgba(0.38, 0.42, 0.20, 0.06, 1)
    g.add_color_stop_rgba(1, 0, 0, 0, 1); c.set_source(g); c.paint(); c.restore()
    c.move_to(cx - wq * 0.44, cy - 70); c.line_to(cx + wq * 0.44, cy - 70)
    c.line_to(cx + wq * 0.60, cy + 120); c.line_to(cx - wq * 0.60, cy + 120); c.close_path()
    c.set_source_rgba(1.0, 0.86, 0.55, 0.9); c.set_line_width(9); c.stroke()
    random.seed(9)
    for k in range(10):
        ang = k * 0.63; rr = wq * (0.62 + 0.26 * random.random())
        c.save(); c.translate(cx + math.cos(ang) * rr, cy + 30 + math.sin(ang) * rr * 0.42)
        c.rotate(random.uniform(-0.7, 0.7)); c.set_source_rgba(0.42, 0.48, 0.50, 0.92)
        c.rectangle(-34, -24, 68, 48); c.fill(); c.restore()
    ring(c, cx, cy + 10, 440, 270, HOT, w=18, rot=0.0)
    arrow(c, [(1370, 790), (1230, 800), (1090, 790), (cx + 310, cy + 70)], HOT, w=26)
    texto(c, "DEBAJO DE", "LA REGADERA", 1320, 240)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.74, 0.60); realce(s, 0.52, 0.72)
    save_v2(s, os.path.join(AQUI, "miniatura.jpg"))

# ------------------------------------------------------------------ B: la moto sobre rieles
def b():
    s, c = lienzo()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.14, 0.10, 0.07); g.add_color_stop_rgb(1, 0.04, 0.03, 0.03)
    c.set_source(g); c.paint()
    tierra(c, 0, H)
    # fondo del túnel: el final del pasillo, muy iluminado
    c.save(); c.translate(560, 470)
    c.move_to(-520, 560); c.line_to(-520, -120)
    c.curve_to(-520, -400, 520, -400, 520, -120); c.line_to(520, 560); c.close_path()
    g = cairo.RadialGradient(0, 60, 40, 0, 60, 620)
    g.add_color_stop_rgba(0, 1.00, 0.86, 0.52, 1.0)
    g.add_color_stop_rgba(0.40, 0.92, 0.48, 0.12, 1.0)
    g.add_color_stop_rgba(1, 0.10, 0.05, 0.03, 1.0)
    c.set_source(g); c.fill(); c.restore()
    glow(c, 560, 500, 700, (1.0, 0.68, 0.22), 0.55)
    # rieles grandes en primer plano
    c.save(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for dy in (0, 34):
        c.set_source_rgba(0.08, 0.06, 0.05, 0.95); c.set_line_width(16)
        c.move_to(60, 880 + dy); c.line_to(1180, 880 + dy); c.stroke()
        c.set_source_rgba(0.95, 0.88, 0.72, 0.75); c.set_line_width(7)
        c.move_to(60, 877 + dy); c.line_to(1180, 877 + dy); c.stroke()
    for k in range(10):
        c.set_source_rgba(0.14, 0.10, 0.07, 0.9)
        c.rectangle(70 + k * 115, 868, 30, 62); c.fill()
    c.restore()
    # la moto, enorme y a contraluz
    c.save(); c.translate(620, 760); c.scale(3.1, 3.1)
    E.moto(c, 0, 0, 1.0, 1.4)
    c.restore()
    glow(c, 960, 760, 300, (1.0, 0.90, 0.55), 0.45)
    ring(c, 600, 700, 470, 290, HOT, w=18, rot=0.0)
    arrow(c, [(1480, 880), (1340, 880), (1200, 840), (1060, 790)], HOT, w=26)
    texto(c, "UNA MOTO", "AHÍ ABAJO", 1400, 220)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.74, 0.62); realce(s, 0.56, 0.72)
    save_v2(s, os.path.join(AQUI, "miniatura_b.jpg"))

# ------------------------------------------------------------------ C: la claqueta que lo delató
def c_():
    s, c = lienzo()
    fondo_tinta(c, (620, 480), (1.0, 0.74, 0.28))
    c.save(); c.translate(620, 500); c.rotate(-0.10); c.scale(1.65, 1.65)
    c.set_source_rgb(0.07, 0.08, 0.11)
    c.rectangle(-300, -110, 600, 330); c.fill()
    c.set_source_rgba(0.80, 0.84, 0.90, 0.55); c.set_line_width(5)
    for k in range(3):
        c.move_to(-280, -40 + k * 80); c.line_to(280, -40 + k * 80); c.stroke()
    for i in range(6):
        c.save(); c.translate(-250 + i * 100, -150); c.rotate(0.13 if i % 2 else -0.09)
        c.set_source_rgb(0.97, 0.97, 0.99); c.rectangle(-48, -26, 96, 54); c.fill()
        c.set_source_rgb(0.07, 0.08, 0.11); c.rectangle(-48, -26, 48, 54); c.fill()
        c.restore()
    c.restore()
    glow(c, 620, 480, 620, (1.0, 0.78, 0.32), 0.34)
    ring(c, 620, 500, 470, 300, HOT, w=15, rot=-0.10)
    arrow(c, [(1400, 820), (1270, 820), (1120, 770), (980, 700)], HOT, w=26)
    c.save()
    g = cairo.LinearGradient(1050, 0, 1920, 0)
    g.add_color_stop_rgba(0, 0.02, 0.02, 0.05, 0.0); g.add_color_stop_rgba(0.35, 0.02, 0.02, 0.05, 0.80)
    g.add_color_stop_rgba(1, 0.02, 0.02, 0.05, 0.88)
    c.rectangle(1050, 0, 870, 560); c.set_source(g); c.fill(); c.restore()
    texto(c, "LO DELATÓ", "UNA PELÍCULA", 1370, 230, s2=122)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.72, 0.58); realce(s, 0.50, 0.70)
    save_v2(s, os.path.join(AQUI, "miniatura_c.jpg"))

if __name__ == "__main__":
    a(); b(); c_()
    print("miniaturas:", AQUI)
