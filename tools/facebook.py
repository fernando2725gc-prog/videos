# Series para Facebook (desde 2026-12-28, pedido del usuario: "otro canal, más pegue"): python3 tools/facebook.py <slug> [nombres]
# Lee historias/<slug>/facebook.py -> PARTES = [(nombre, ["LÍNEA 1", "LÍNEA 2"], "gancho hablado", ["s01", ...], "escena_del_gancho",
#                                              "cierre hablado", ("pegatina 1", "pegatina 2")), ...]
# Cada parte dura 2-3 min, vertical 1080x1920, mismo motor que los Shorts (subtítulos palabra a palabra, voz Jorge),
# y termina en suspenso ("parte 2 mañana") para que la gente siga la página. Salida: salida/<slug>/facebook/<nombre>.mp4
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shorts as SH
from _base import load, out_dir

if __name__ == "__main__":
    from multiprocessing import Pool
    slug = sys.argv[1]; solo = set(sys.argv[2:])
    mod = load(slug, "facebook")
    SH.SLUG = slug; SH.SUBDIR = "facebook"; SH.LAYOUT = "fb"; SH.LABEL = getattr(mod, "LABEL", "caso real")
    SH.CTA = getattr(mod, "CTA", "Sigue la página para ver la siguiente parte.")
    os.makedirs(out_dir(slug) + "/facebook/build", exist_ok=True)
    specs = [(slug, p) for p in mod.PARTES if not solo or p[0] in solo]
    with Pool(min(4, len(specs))) as pool:
        for r in pool.imap_unordered(SH.render_short, specs): print("listo", r, flush=True)
