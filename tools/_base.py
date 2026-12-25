# Utilidades compartidas por las herramientas
import os, sys, subprocess, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "kit"))
FPS = 30

def story_dir(slug): return os.path.join(ROOT, "historias", slug)
def out_dir(slug):
    d = os.path.join(ROOT, "salida", slug); os.makedirs(d, exist_ok=True); return d
def load(slug, name):
    p = os.path.join(story_dir(slug), name + ".py")
    spec = importlib.util.spec_from_file_location(f"{slug}_{name}".replace("-", "_"), p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
def audio_dir(slug):
    d = os.path.join(out_dir(slug), "audio"); os.makedirs(d, exist_ok=True); return d
def pad(slug): return getattr(load(slug, "guion"), "PAD", 1.3)
def seg_dur(slug, sid): return round((dur(os.path.join(audio_dir(slug), sid + ".mp3")) + pad(slug)) * FPS) / FPS

# Voz del canal (desde 2026-12-25, pedido del usuario: "la voz más humana"): Andrew multilingüe de edge-tts,
# con acabado ligero (calidez, compresión suave, volumen parejo) que no cambia la duración.
# Un guion puede fijar otra con VOZ = "es-MX-JorgeNeural" (la voz anterior).
VOZ = "en-US-AndrewMultilingualNeural"
TONO = "-2Hz"
PULIDO = "highpass=f=70,bass=g=2:f=150,equalizer=f=6500:t=q:w=2:g=-2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,loudnorm=I=-16:TP=-1.5"

def pulir(mp3):
    import subprocess, shutil
    tmp = mp3[:-4] + "_p.mp3"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", PULIDO, "-ar", "24000", "-ac", "1", "-b:a", "96k", tmp])
    if r.returncode == 0 and os.path.getsize(tmp) > 1000: shutil.move(tmp, mp3)
