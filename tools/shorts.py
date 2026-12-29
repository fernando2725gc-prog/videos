# Shorts verticales (1080x1920) de una historia: python3 tools/shorts.py <slug>
# Lee historias/<slug>/shorts.py -> SHORTS = [(nombre, ["LINEA 1", "LINEA 2"], "gancho hablado", ["s09","s10"], "escena_visual_del_gancho"), ...]
import sys, os, math, subprocess, asyncio, ssl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
import cairo
import papel as P
import estilo3d as E
LABEL = "historia real"   # cada historia puede cambiarlo con LABEL en su shorts.py

VW, VH = 1080, 1920
CTA = "Cómo termina, te lo cuento en el video completo. Toca el enlace de aquí abajo."   # 2026-12-29: bucle abierto hacia el largo
TEMPO = 1.05
SLUG = None
SUBDIR = "shorts"                                   # tools/facebook.py usa "facebook"
CTA_TXT = ("el final", "en el video completo")
GUIA3D = "detective"                               # objeto 3D de la esquina (kit/estilo3d.py)     # pegatinas del cierre (7.º campo opcional por video)
# Disposición vertical. "short" = YouTube Shorts. "fb" (desde 2026-12-29) = Facebook: el feed recorta a 4:5 (y 285-1635)
# y los Reels tapan arriba, abajo (texto de la publicación) y la columna derecha de botones; todo lo que se lee va en y 300-1400.
LAYOUTS = {
    "short": dict(t1=170, t2=330, ts1=118, ts2=108, card_w=1040, card_cy=900, cap_y=1470, cap_size=74,
                  cta=((690, 1600), (690, 1735)), label=(720, 1690), guia=(165, 1690), bars=(280, 1705)),
    "fb":    dict(t1=375, t2=505, ts1=96, ts2=84, card_w=1040, card_cy=880, cap_y=1290, cap_size=82,
                  cta=((470, 1400), (470, 1515)), label=(720, 1700), guia=(165, 1700), bars=(280, 1715)),
}
LAYOUT = "short"
async def tts_words(text, out, rate):
    """voz + tiempos de cada palabra (edge-tts WordBoundary) -> out.mp3 y out.json"""
    import edge_tts, edge_tts.communicate as ec, json
    ec._SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    for a in range(4):
        try:
            com = edge_tts.Communicate(text, "es-MX-JorgeNeural", rate=rate, pitch="-3Hz", boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
            words = []
            with open(out + ".mp3", "wb") as fa:
                async for ch in com.stream():
                    if ch["type"] == "audio": fa.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        words.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
            json.dump(words, open(out + ".json", "w"), ensure_ascii=False); return
        except Exception as e:
            print("reintento tts", e); await asyncio.sleep(4)

def chunks(words, text, n=3):
    """agrupa palabras de a 3 (corta en puntuación); recupera la puntuación del texto original"""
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

def draw_caption(v, groups, ts):
    """subtítulo grande: el grupo actual, con la palabra que suena en amarillo"""
    g = None
    for k, gr in enumerate(groups):
        nxt = groups[k + 1][0][0] if k + 1 < len(groups) else gr[-1][1] + 0.6
        if gr[0][0] - 0.05 <= ts < nxt: g = gr; break
    if not g: return
    L = LAYOUTS[LAYOUT]; size = L["cap_size"]; y = L["cap_y"]
    ws = [w.upper() for _, _, w in g]
    widths = [P.text_extent(v, w, size, P.LILITA).x_advance for w in ws]
    sp = 22; tot = sum(widths) + sp * (len(ws) - 1)
    if tot > VW - 80: size = size * (VW - 80) / tot; widths = [x * (VW - 80) / tot for x in widths]; sp *= (VW - 80) / tot; tot = VW - 80
    x = VW / 2 - tot / 2
    for (a, b, _), w, wd in zip(g, ws, widths):
        on = a - 0.05 <= ts < b + 0.15
        v.select_font_face(P.LILITA); v.set_font_size(size)
        e = v.text_extents(w)
        v.move_to(x, y - e.height / 2 - e.y_bearing); v.text_path(w)
        v.set_line_width(14); v.set_line_join(cairo.LINE_JOIN_ROUND); P.rgb(v, (0.05, 0.05, 0.09)); v.stroke_preserve()
        P.rgb(v, (1.0, 0.86, 0.20) if on else (1, 1, 1)); v.fill()
        x += wd + sp

async def tts(text, out):
    import edge_tts, edge_tts.communicate as ec
    ec._SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    for a in range(4):
        try:
            await edge_tts.Communicate(text, "es-MX-JorgeNeural", rate="+4%", pitch="-3Hz", proxy=os.environ.get("HTTPS_PROXY")).save(out); return
        except Exception as e:
            print("reintento tts", e); await asyncio.sleep(4)

def make_audio(name, hook, ids, aud, hookvis, cta=CTA):
    OUT = out_dir(SLUG) + "/" + SUBDIR; d = f"{OUT}/build/{name}"; os.makedirs(d, exist_ok=True)
    if not os.path.exists(f"{d}/hook.mp3"): asyncio.run(tts(hook, f"{d}/hook.mp3"))
    if not os.path.exists(f"{OUT}/build/cta.mp3"): asyncio.run(tts(CTA, f"{OUT}/build/cta.mp3"))
    # voz con tiempos por palabra para los subtítulos (misma voz y velocidad que la narración)
    g = load(SLUG, "guion"); txt = dict(g.ESCENAS)
    items = [("hook", hook, "+4%", hookvis)] + [(s, txt[s], "-5%", s) for s in ids] + [("cta", cta, "+4%", ids[-1])]
    segs = []
    for k, text, rate, vis in items:
        base = f"{d}/w_{k}"
        if not (os.path.exists(base + ".mp3") and os.path.getsize(base + ".mp3") > 1000 and os.path.exists(base + ".json")):
            asyncio.run(tts_words(text, base, rate))
        import json
        segs.append((k, base + ".mp3", vis, round((dur(base + ".mp3") / TEMPO + 0.25) * FPS) / FPS, chunks(json.load(open(base + ".json")), text)))
    return segs

_BGV = None
def bg_vertical(ctx, t):
    global _BGV
    if _BGV is None: _BGV = P._dots_surface(VW + 200, VH + 200, P.NAVY, P.NAVY_L)
    ctx.set_source_surface(_BGV, -100 - (t * 8) % 26, -100); ctx.paint()

def vwipe(ctx, t, T, enter, leave, d=0.45):
    n = len(P.STRIPES); bh = VH / n
    for i, c in enumerate(P.STRIPES):
        if leave:
            p = P.ease_io(P.prog(t, T - d + i * 0.04, T - 0.04 * (n - 1 - i)))
            if p > 0: ctx.rectangle(VW * (1 - p), i * bh, VW * p + 2, bh + 1); P.rgb(ctx, c); ctx.fill()
        if enter:
            p = P.ease_io(P.prog(t, i * 0.04, d - 0.04 * (n - 1 - i)))
            if p < 1: ctx.rectangle(-2, i * bh, VW * (1 - p) + 2, bh + 1); P.rgb(ctx, c); ctx.fill()

def gancho_clip(slug, name):
    """clip opcional para el gancho (p. ej. hecho a mano en Higgsfield): historias/<slug>/ganchos/<nombre>.mp4"""
    p = os.path.join(ROOT, "historias", slug, "ganchos", name + ".mp4")
    return p if os.path.exists(p) else None

def clip_reader(path, w, h, T):
    """decodifica el clip recortado para cubrir w x h, en bucle, a FPS, en BGRA"""
    vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS},format=bgra"
    return subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", path, "-t", f"{T + 1:.2f}", "-an", "-vf", vf,
                             "-f", "rawvideo", "-pix_fmt", "bgra", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

def render_short(spec):
    global SLUG
    slug, sh = spec
    name, title, hook, ids, hookvis = sh[:5]
    ctas = sh[6] if len(sh) > 6 else CTA_TXT
    cta = sh[5] if len(sh) > 5 else CTA   # 6.º campo opcional: cierre propio (p. ej. en bucle con el gancho, 2026-12-23)
    SLUG = slug; OUT = out_dir(SLUG) + "/" + SUBDIR; aud = audio_dir(SLUG)
    M = load(SLUG, "escenas")
    import tico as A
    segs = make_audio(name, hook, ids, aud, hookvis, cta)
    total = sum(s[3] for s in segs)
    hsurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080)
    vsurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH)
    vid = f"{OUT}/build/{name}/video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    CW, CH = 1920, 1080            # escena completa (desde 2026-12-29: los recortes de 1200/1440 cortaban cifras y textos de los bordes)
    L = LAYOUTS[LAYOUT]
    sc = L["card_w"] / CW          # escala de la tarjeta
    cardw, cardh = CW * sc, CH * sc
    cx0, cy0 = (VW - cardw) / 2, L["card_cy"] - CH * sc / 2   # centrada entre el título y los subtítulos
    gt = 0.0
    clip = gancho_clip(SLUG, name)
    for si, (key, f, vis, T, groups) in enumerate(segs):
        fn = M.SCENES[vis]
        rd = clip_reader(clip, CW, CH, T) if (key == "hook" and clip) else None
        for i in range(round(T * FPS)):
            t = i / FPS
            # escena horizontal (o clip de gancho, si existe historias/<slug>/ganchos/<nombre>.mp4)
            h = cairo.Context(hsurf)
            if rd:
                buf = rd.stdout.read(CW * CH * 4)
                if len(buf) == CW * CH * 4:
                    fr = cairo.ImageSurface.create_for_data(bytearray(buf), cairo.FORMAT_ARGB32, CW, CH)
                    P.rgb(h, (0, 0, 0)); h.paint(); h.set_source_surface(fr, (1920 - CW) / 2, 0); h.paint()
                    P.tag(h, "clip generado con IA", (1920 - CW) / 2 + 200, 1030, 9, 0, size=28, rot=0.0)
            else:
                h.save(); M.push(h, t, T, 0.05); fn(h, t, T); h.restore()
            P.vignette(h, 0.30)
            hsurf.flush()
            # composicion vertical
            v = cairo.Context(vsurf)
            bg_vertical(v, gt)
            P.spotlight(v, VW / 2, 0, width=1000, length=1500, alpha=0.10)
            v.save(); v.translate(cx0 + cardw / 2, cy0 + cardh / 2); v.rotate(-0.012)
            P.rrect(v, -cardw / 2 - 16 + 12, -cardh / 2 - 16 + 18, cardw + 32, cardh + 32, 10); P.rgb(v, (0, 0, 0), 0.45); v.fill()
            P.rrect(v, -cardw / 2 - 16, -cardh / 2 - 16, cardw + 32, cardh + 32, 10); P.rgb(v, P.PAPER); v.fill()
            v.rectangle(-cardw / 2, -cardh / 2, cardw, cardh); v.clip()
            v.scale(sc, sc); v.set_source_surface(hsurf, -CW / 2 - (1920 - CW) / 2, -CH / 2); v.paint()
            v.restore()
            # titulo fijo arriba
            P.sticker(v, title[0], VW / 2, L["t1"], gt, 0.0, style="paper", size=L["ts1"], rot=-0.03)
            P.sticker(v, title[1], VW / 2, L["t2"], gt, 0.25, style="orange", size=L["ts2"], rot=0.02)
            # guia abajo
            # guía abajo: detective 3D (desde 2026-12-29 sustituye a la mascota Tico, que al usuario no le gustaba)
            E.float_icon(v, GUIA3D, *L["guia"], 210, gt, amp=8, speed=1.2)
            P.sound_bars(v, *L["bars"], gt, n=11, talking=True)
            if key == "cta":
                P.sticker(v, ctas[0], *L["cta"][0], t, 0.1, style="orange", size=66, rot=-0.02)
                P.sticker(v, ctas[1], *L["cta"][1], t, 0.4, size=66, rot=0.02)
            else:
                P.tag(v, LABEL, *L["label"], gt, 0.5, size=40, rot=0.03)
            # subtítulos palabra por palabra (mejora 2026-12-20: la mayoría ve los Shorts sin sonido al principio)
            draw_caption(v, groups, (t - 0.1) * TEMPO)
            # barra de progreso
            v.rectangle(0, VH - 14, VW * (gt / total), 14); P.rgb(v, P.ORANGE); v.fill()
            vwipe(v, t, T, enter=0 < si, leave=si < len(segs) - 1)
            P.film_grain(v, gt, 0.05)
            vsurf.flush(); ff.stdin.write(vsurf.get_data())
            gt += 1 / FPS
        if rd: rd.kill(); rd.wait()
    ff.stdin.close(); ff.wait()
    # audio
    inp, flt = [], []
    for i, (key, f, vis, T, _g) in enumerate(segs):
        inp += ["-i", f]
        flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atempo={TEMPO},adelay=100|100,apad,atrim=0:{T:.4f}[a{i}]")
    flt.append("".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5[voz]")
    voz = f"{OUT}/build/{name}/voz.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(flt), "-map", "[voz]", voz], check=True)
    final = f"{OUT}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", voz, "-stream_loop", "-1", "-i", os.path.join(ROOT, "assets", "musica.mp3"), "-filter_complex",
                    f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total:.3f},volume=0.22,afade=t=out:st={total - 1.5:.2f}:d=1.5[m];"
                    f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=500[md];[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
    return f"{name} {total:.1f}s"

if __name__ == "__main__":
    from multiprocessing import Pool
    SLUG = sys.argv[1]
    _mod = load(SLUG, "shorts")
    LABEL = getattr(_mod, "LABEL", "historia real")
    solo = set(sys.argv[2:])  # opcional: nombres de Shorts a rehacer
    specs = [(SLUG, s) for s in _mod.SHORTS if not solo or s[0] in solo]
    os.makedirs(out_dir(SLUG) + "/shorts/build", exist_ok=True)
    cta = out_dir(SLUG) + "/shorts/build/cta.mp3"
    if not (os.path.exists(cta) and os.path.getsize(cta) > 1000): asyncio.run(tts(CTA, cta))
    with Pool(min(4, len(specs))) as p:
        for r in p.imap_unordered(render_short, specs): print("listo", r, flush=True)
