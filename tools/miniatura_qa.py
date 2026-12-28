#!/usr/bin/env python3
"""Control de calidad de miniaturas, como lo haría un diseñador antes de entregar.

Uso:
  python3 tools/miniatura_qa.py <slug> [--texto "SE LLENA DE AGUA"] [--texto-b "¡CRAC! A 9.000 M"] [--texto-c "…"]

Lee salida/<slug>/miniatura.jpg (y miniatura_b.jpg si existe) y el título de historias/<slug>/youtube_metadata.md.
Crea salida/<slug>/qa_miniatura.jpg con:
  1) la miniatura dentro de un feed de YouTube simulado (modo oscuro y claro, tamaño escritorio ~360 px)
     junto a miniaturas anteriores del canal, con la duración abajo a la derecha y el título debajo;
  2) la vista de celular a 168x94 px (búsqueda);
  3) la prueba en blanco y negro (si se pierde la idea en gris, falta contraste de luz, no solo de color).
Y escribe un informe con avisos automáticos:
  - contraste de luminancia (RMS) a 168 px;
  - zona de la duración (abajo a la derecha) ocupada;
  - palabras de la miniatura que repiten el título (miniatura MUESTRA, título CUENTA: no se repiten);
  - demasiado rojo+blanco (colores de la propia interfaz de YouTube: la miniatura se funde).
"""
import argparse, glob, os, re, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
STOP = set("de la el los las un una y o a en con por para que del al se su sus es lo como cómo qué".split())


def norm_words(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return {w for w in re.findall(r"[a-z0-9]+", s.replace(".", "")) if w not in STOP and len(w) > 1}


def titulo(slug):
    p = os.path.join(ROOT, "historias", slug, "youtube_metadata.md")
    if not os.path.exists(p):
        return ""
    t = open(p, encoding="utf-8").read()
    m = re.search(r"## Título\n(.+)", t)
    return m.group(1).strip() if m else ""


def duracion(slug):
    p = os.path.join(ROOT, "salida", slug, "capitulos.txt")
    try:
        import subprocess
        v = glob.glob(os.path.join(ROOT, "salida", slug, f"{slug}.mp4"))
        if v:
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v[0]],
                                     capture_output=True, text=True).stdout.strip())
            return f"{int(d // 60)}:{int(d % 60):02d}"
    except Exception:
        pass
    return "12:00"


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0), m)
    return out


def card(thumb, title, dur, w, dark):
    h = int(w * 9 / 16)
    bg = (15, 15, 15) if dark else (255, 255, 255)
    fg = (241, 241, 241) if dark else (15, 15, 15)
    sub = (170, 170, 170) if dark else (96, 96, 96)
    c = Image.new("RGB", (w, h + 92), bg)
    t = rounded(thumb.convert("RGB").resize((w, h), Image.LANCZOS), 12)
    c.paste(t, (0, 0), t)
    d = ImageDraw.Draw(c)
    f = ImageFont.truetype(F_BOLD, 12)
    tw = d.textlength(dur, font=f)
    d.rounded_rectangle([w - tw - 14, h - 24, w - 6, h - 6], 4, fill=(0, 0, 0))
    d.text((w - tw - 10, h - 22), dur, font=f, fill=(255, 255, 255))
    ft = ImageFont.truetype(F_BOLD, 14)
    words, lines, cur = title.split(), [], ""
    for wd in words:
        if d.textlength(cur + " " + wd, font=ft) > w - 44 and cur:
            lines.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    if len(lines) > 2:
        lines = lines[:2]; lines[1] = lines[1][:max(0, len(lines[1]) - 1)] + "…"
    d.ellipse([0, h + 12, 32, h + 44], fill=(60, 120, 200))
    for i, ln in enumerate(lines):
        d.text((42, h + 10 + i * 19), ln, font=ft, fill=fg)
    d.text((42, h + 52), "Mente en sistema · 0 vistas · hace 1 hora", font=ImageFont.truetype(F_REG, 12), fill=sub)
    return c


def checks(img, texto, title, nombre):
    av = []
    small = img.convert("RGB").resize((168, 94), Image.LANCZOS)
    g = np.asarray(small.convert("L"), dtype=float) / 255.0
    rms = g.std()
    av.append(f"[{nombre}] contraste de luz (RMS a 168 px): {rms:.2f} " + ("OK" if rms >= 0.20 else "BAJO: falta separar claros y oscuros"))
    a = np.asarray(img.convert("L").resize((640, 360)), dtype=float)
    edges = np.abs(np.diff(a, axis=1))[:, :-0 or None]
    zone = edges[int(360 * 0.82):, int(640 * 0.80):]
    dens_zone, dens_all = (zone > 40).mean(), (edges > 40).mean()
    av.append(f"[{nombre}] zona de la duración (abajo a la derecha): " +
              ("libre" if dens_zone <= max(0.06, dens_all * 1.2) else "OCUPADA: ahí YouTube pone la duración; no pongas texto ni la pieza clave"))
    rgb = np.asarray(small, dtype=float) / 255.0
    r, gg, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    red = ((r > 0.75) & (gg < 0.35) & (b < 0.35)).mean()
    white = ((r > 0.9) & (gg > 0.9) & (b > 0.9)).mean()
    if red + white > 0.45:
        av.append(f"[{nombre}] AVISO: {int((red + white) * 100)} % rojo/blanco: se confunde con la interfaz de YouTube")
    if texto:
        rep = norm_words(texto) & norm_words(title)
        n = len(texto.split())
        av.append(f"[{nombre}] texto: {n} palabras " + ("OK" if n <= 4 else "DEMASIADAS (máximo 4)"))
        av.append(f"[{nombre}] " + (f"REPITE el título: {', '.join(sorted(rep))} (la miniatura muestra, el título cuenta)" if rep else "no repite el título: OK"))
    return av


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("--texto", default=""); ap.add_argument("--texto-b", default=""); ap.add_argument("--texto-c", default="")
    a = ap.parse_args()
    out = os.path.join(ROOT, "salida", a.slug)
    files = [("A", os.path.join(out, "miniatura.jpg"), a.texto)]
    if os.path.exists(os.path.join(out, "miniatura_b.jpg")):
        files.append(("B", os.path.join(out, "miniatura_b.jpg"), a.texto_b))
    if os.path.exists(os.path.join(out, "miniatura_c.jpg")):   # 3.ª versión para "Probar y comparar" (YouTube admite 3)
        files.append(("C", os.path.join(out, "miniatura_c.jpg"), a.texto_c))
    title, dur = titulo(a.slug) or a.slug, duracion(a.slug)
    vecinos = [p for p in sorted(glob.glob(os.path.join(ROOT, "salida", "*", "miniatura.jpg")), key=os.path.getmtime, reverse=True)
               if f"/{a.slug}/" not in p][:2]
    rows, informe = [], []
    for nombre, path, texto in files:
        img = Image.open(path)
        informe += checks(img, texto, title, nombre)
        for dark in (True, False):
            cs = [card(img, title, dur, 360, dark)] + [card(Image.open(v), os.path.basename(os.path.dirname(v)), "12:00", 360, dark) for v in vecinos]
            row = Image.new("RGB", (len(cs) * 380 + 20, cs[0].size[1] + 20), (15, 15, 15) if dark else (255, 255, 255))
            for i, cc in enumerate(cs):
                row.paste(cc, (20 + i * 380, 10))
            rows.append(row)
        mob = Image.new("RGB", (560, 130), (15, 15, 15))
        mob.paste(img.convert("RGB").resize((168, 94), Image.LANCZOS), (10, 18))
        mob.paste(ImageOps.grayscale(img).convert("RGB").resize((168, 94), Image.LANCZOS), (190, 18))
        d = ImageDraw.Draw(mob)
        d.text((370, 30), f"{nombre}: celular 168 px", font=ImageFont.truetype(F_BOLD, 14), fill=(240, 240, 240))
        d.text((370, 54), "y prueba en gris", font=ImageFont.truetype(F_REG, 13), fill=(180, 180, 180))
        rows.append(mob)
    W = max(r.size[0] for r in rows); H = sum(r.size[1] for r in rows)
    sheet = Image.new("RGB", (W, H), (40, 40, 40)); y = 0
    for r in rows:
        sheet.paste(r, (0, y)); y += r.size[1]
    sheet.save(os.path.join(out, "qa_miniatura.jpg"), quality=90)
    print("Título:", title)
    print("\n".join(informe))
    print("Hoja:", os.path.join(out, "qa_miniatura.jpg"))


if __name__ == "__main__":
    main()
