# -*- coding: utf-8 -*-
# 3 miniaturas para "Probar y comparar" (fórmula v7 + v6 de casos reales).
# A: la máscara de jade dentro de un clóset  ·  B: la vitrina vacía y la cifra  ·  C: el teléfono de la cárcel
import sys, os, math, cairo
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
TINTA = (0.035, 0.055, 0.115)

def realce(surf, k=0.42, vig=0.55):
    """sube el contraste de luz (curva en S) y cierra los bordes: la miniatura tiene que leerse a 168 px."""
    import numpy as np
    surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data(), strides=(surf.get_stride(), 4, 1))
    v = a[..., :3].astype(np.float32) / 255.0
    v = np.clip(v + k * (v - 0.5) * (1 - np.abs(v - 0.5) * 1.3), 0, 1)       # curva en S
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.42) / (W * 0.72)) ** 2 + ((yy - H * 0.5) / (H * 0.80)) ** 2)
    v *= np.clip(1 - vig * np.clip(r - 0.55, 0, None) ** 1.5 * 2.2, 0.12, 1)[..., None]
    a[..., :3] = (np.clip(v, 0, 1) * 255).astype(np.uint8)
    surf.mark_dirty()

def lienzo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def fondo_tinta(c, foco=(620, 470), calido=(1.0, 0.72, 0.30)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.13, 0.17, 0.30); g.add_color_stop_rgb(1, 0.05, 0.07, 0.15)
    c.set_source(g); c.paint()
    glow(c, foco[0], foco[1], 1150, calido, 0.52)
    glow(c, foco[0], foco[1], 560, calido, 0.40)
    glow(c, foco[0], foco[1], 260, (1, 1, 1), 0.18)

def texto(c, l1, l2, x, y, s1=132, s2=132, c1=(1, 1, 1), c2=YELLOW, sep=126):
    big_text(c, l1, x, y, s1, c1, (0.03, 0.03, 0.06), ow=26, font=ANTON)
    big_text(c, l2, x, y + sep, s2, c2, (0.03, 0.03, 0.06), ow=26, font=ANTON)

# ------------------------------------------------------------------ A: la máscara en el clóset
def a():
    s, c = lienzo()
    fondo_tinta(c, (560, 500))
    c.save(); c.translate(560, 520)                      # puertas de clóset abiertas detrás
    for sx in (-1, 1):
        c.save(); c.translate(sx * 470, 0)
        c.rectangle(-150 if sx > 0 else 0, -470, 150, 940)
        g = cairo.LinearGradient(0, -470, 0, 470)
        g.add_color_stop_rgb(0, 0.42, 0.31, 0.22); g.add_color_stop_rgb(1, 0.17, 0.13, 0.10)
        c.set_source(g); c.fill(); c.restore()
    c.rectangle(-320, -470, 640, 940); c.set_source_rgba(0.02, 0.02, 0.04, 0.75); c.fill()
    c.rectangle(-320, -470, 640, 940); c.set_source_rgba(1, 0.80, 0.45, 0.10); c.fill()
    c.restore()
    glow(c, 560, 420, 520, (1.0, 0.92, 0.70), 0.42)
    E.mascara_pakal(c, 560, 500, 1.85, 1.0, brillo=1.4)
    ring(c, 560, 500, 390, 460, HOT, 20)
    arrow(c, [(1180, 760), (1010, 790), (830, 760), (700, 690)], YELLOW, 26)
    texto(c, "ESTABAN EN", "UN CLÓSET", 1340, 330, 118, 128)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.72, 0.60)
    realce(s, k=0.55, vig=0.80)
    save_v2(s, os.path.join(AQUI, "miniatura.jpg"))

# ------------------------------------------------------------------ B: la vitrina vacía y la cifra
def b():
    s, c = lienzo()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.16, 0.19, 0.32); g.add_color_stop_rgb(1, 0.04, 0.05, 0.11)
    c.set_source(g); c.paint()
    c.move_to(420, 0); c.line_to(660, 0); c.line_to(900, H); c.line_to(180, H); c.close_path()
    gg = cairo.LinearGradient(0, 0, 0, H)
    gg.add_color_stop_rgba(0, 1, 0.92, 0.72, 0.42); gg.add_color_stop_rgba(1, 1, 0.92, 0.72, 0.03)
    c.set_source(gg); c.fill()
    glow(c, 540, 520, 900, (0.80, 0.88, 1.0), 0.40)
    c.save(); c.translate(540, 520); c.scale(2.0, 2.0)   # vitrina vacía con el foco encendido
    E.vitrina(c, 0, 0, 360, 460, 1.0, vacia=True, luz=1.0)
    c.restore()
    ring(c, 540, 500, 390, 490, HOT, 20)
    big_text(c, "124", 1360, 330, 300, YELLOW, (0.03, 0.03, 0.06), ow=30, font=ANTON)
    big_text(c, "PIEZAS", 1360, 540, 132, (1, 1, 1), (0.03, 0.03, 0.06), ow=26, font=ANTON)
    big_text(c, "UNA NOCHE", 1360, 690, 118, HOT, (0.03, 0.03, 0.06), ow=24, font=ANTON)
    arrow(c, [(1120, 820), (960, 840), (800, 800), (700, 730)], YELLOW, 24)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.70, 0.55)
    realce(s)
    save_v2(s, os.path.join(AQUI, "miniatura_b.jpg"))

# ------------------------------------------------------------------ C: el teléfono de la cárcel
def c_():
    s, c = lienzo()
    fondo_tinta(c, (600, 520), (0.45, 0.80, 1.0))
    glow(c, 580, 520, 620, (0.45, 0.85, 1.0), 0.45)
    c.save(); c.translate(580, 540); c.scale(2.1, 2.1)
    E.telefono_carcel(c, 0, 0, 1.0, escuchando=True)
    c.restore()
    glow(c, 580, 480, 330, (0.70, 0.95, 1.0), 0.45)
    ring(c, 560, 500, 330, 400, HOT, 20)
    texto(c, "UNA LLAMADA", "LOS DELATÓ", 1330, 340, 116, 126)
    big_text(c, "3 AÑOS DESPUÉS", 1330, 620, 86, (0.78, 0.86, 1.0), (0.03, 0.03, 0.06), ow=20, font=ANTON)
    arrow(c, [(1160, 790), (1000, 820), (840, 780), (740, 700)], YELLOW, 24)
    corner_tag(c, "CASO REAL")
    safe_zone(c)
    bloom_img(s, 0.70, 0.55)
    realce(s)
    save_v2(s, os.path.join(AQUI, "miniatura_c.jpg"))

if __name__ == "__main__":
    a(); b(); c_(); print("miniaturas listas")
