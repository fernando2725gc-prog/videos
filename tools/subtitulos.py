# Subtítulos palabra a palabra para el video LARGO (desde 2026-12-24, referencia del usuario: canal "Hola, Humano").
# Usa los tiempos de cada palabra que guarda tools/tts.py (salida/<slug>/audio/sNN.json) y crea un .ass:
# grupos de 3 palabras en Anton, abajo al centro, la palabra que suena en amarillo.
# Lo llama tools/ensamblar.py (lo quema en el video) si existen los .json de todas las escenas.
import os, json
FONT = "Anton"; SIZE = 100; YEL = "&H0033DBFF&"

def chunks(words, text, n=3):
    out, cur, pos = [], [], 0
    for (a, b, w) in words:
        i = text.find(w, pos)
        if i >= 0:
            j = i + len(w)
            while j < len(text) and text[j] in ",.;:?!»”)…": j += 1
            w2 = text[i:j]; pos = j
        else: w2 = w
        cur.append((a, b, w2))
        if len(cur) >= n or w2[-1:] in ",.;:?!…":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass(escenas, audio_dir, starts, delay, out, durs):
    """escenas: [(sid, texto)]; starts: inicio de cada escena en el video; delay: retraso de la voz (s)"""
    ev = []
    for sid, text in escenas:
        jf = os.path.join(audio_dir, sid + ".json")
        if not os.path.exists(jf): return False
        words = [tuple(w) for w in json.load(open(jf))]
        if not words: continue
        base = starts[sid] + delay; end_scene = starts[sid] + durs[sid] - 0.05
        groups = chunks(words, text)
        for k, g in enumerate(groups):
            g_end = groups[k + 1][0][0] if k + 1 < len(groups) else g[-1][1] + 0.5
            g_end = min(g_end, g[-1][1] + 0.9)
            for i, (a, b, w) in enumerate(g):
                t0 = g[0][0] if i == 0 else a
                t1 = g[i + 1][0] if i + 1 < len(g) else g_end
                parts = []
                for j, (_, _, w2) in enumerate(g):
                    w2 = w2.upper().replace("{", "(").replace("}", ")")
                    parts.append("{\\c" + YEL + "}" + w2 + "{\\c&H00FFFFFF&}" if j == i else w2)
                ev.append((min(base + t0, end_scene), min(base + t1, end_scene), " ".join(parts)))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pal,{FONT},{SIZE},&H00FFFFFF,&H00FFFFFF,&H00100808,&H96000000,0,0,0,0,100,100,1,0,1,7,3,2,80,80,46,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(out, "w", encoding="utf-8") as f:
        f.write(head)
        for a, b, t in ev:
            if b > a: f.write(f"Dialogue: 0,{ts(a)},{ts(b)},Pal,,0,0,0,,{t}\n")
    return True
