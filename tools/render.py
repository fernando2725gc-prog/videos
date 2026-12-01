# Renderiza las escenas en paralelo: python3 tools/render.py <slug> [ids...]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
from multiprocessing import Pool
SLUG = sys.argv[1]
def job(sid):
    d = os.path.join(out_dir(SLUG), "escenas"); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, sid + ".mp4")
    if os.path.exists(out) and abs(dur(out) - seg_dur(SLUG, sid)) < 0.05: return sid + " (ya estaba)"  # se rehace si cambió la voz
    E = load(SLUG, "escenas"); import papel as P
    P.render(E.wrap(sid), seg_dur(SLUG, sid), out + ".tmp.mp4", size=(1920, 1080)); os.rename(out + ".tmp.mp4", out); return sid
if __name__ == "__main__":
    ids = sys.argv[2:] or load(SLUG, "escenas").ORDER
    with Pool(4) as p:
        for r in p.imap_unordered(job, ids): print("listo", r, flush=True)
