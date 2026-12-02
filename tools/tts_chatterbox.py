# Voz natural con Chatterbox (Resemble AI, codigo abierto, gratis, corre en CPU).
# Uso: /home/user/venv-chatterbox/bin/python tools/tts_chatterbox.py <slug> [ids...]
# Instalar (una vez por sesion, ~3 GB):  bash tools/instalar_chatterbox.sh
# Clona el timbre de assets/voz_referencia.wav (cambialo por una grabacion propia de 10-15 s si quieres otra voz).
# ~5 s de computo por cada segundo de audio en CPU: un video de 9 min tarda ~45 min.
import sys, os, re, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
import torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count())
REF = os.path.join(ROOT, "assets", "voz_referencia.wav")

def frases(text):
    parts = re.split(r"(?<=[.!?…])\s+", text.strip())
    out = []
    for p in parts:   # trozos de <= ~220 caracteres (mejor calidad)
        if out and len(out[-1]) + len(p) < 160: out[-1] += " " + p
        else: out.append(p)
    return out

def post(tmp, f):
    """recorta silencios y normaliza (en dos pasadas: areverse+loudnorm juntos cuelgan ffmpeg)"""
    mid = tmp + ".trim.wav"
    run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *a], check=True, timeout=120)
    run("-i", tmp, "-af", "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.2,areverse", mid)
    run("-i", mid, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "160k", f)
    os.remove(mid)

def speak(m, text, f):
    wavs = []
    for fr in frases(text):
        w = m.generate(fr, language_id="es", audio_prompt_path=REF, exaggeration=0.5, cfg_weight=0.5, temperature=0.7)
        wavs += [w, torch.zeros(1, int(m.sr * 0.25))]
    tmp = tempfile.mktemp(suffix=".wav"); ta.save(tmp, torch.cat(wavs[:-1], dim=1), m.sr)
    post(tmp, f)
    os.remove(tmp)

def shorts_audio(slug, m):
    """ganchos y cierre de los Shorts con la misma voz (tools/shorts.py los reutiliza)"""
    p = os.path.join(story_dir(slug), "shorts.py")
    if not os.path.exists(p): return
    S = load(slug, "shorts"); base = os.path.join(out_dir(slug), "shorts", "build")
    os.makedirs(base, exist_ok=True)
    speak(m, "La historia completa está en mi canal.", os.path.join(base, "cta.mp3"))
    for name, _t, hook, _ids, _v in S.SHORTS:
        os.makedirs(os.path.join(base, name), exist_ok=True)
        speak(m, hook, os.path.join(base, name, "hook.mp3")); print("gancho", name, flush=True)

def main(slug, only):
    g = load(slug, "guion"); d = audio_dir(slug)
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    if only == ["--shorts"]: shorts_audio(slug, m); return
    for sid, text in g.ESCENAS:
        if only and sid not in only: continue
        f = os.path.join(d, sid + ".mp3")
        if not only and os.path.exists(f + ".cb"): continue
        wavs = []
        for fr in frases(text):
            w = m.generate(fr, language_id="es", audio_prompt_path=REF, exaggeration=0.5, cfg_weight=0.5, temperature=0.7)
            wavs += [w, torch.zeros(1, int(m.sr * 0.25))]
        tmp = tempfile.mktemp(suffix=".wav"); ta.save(tmp, torch.cat(wavs[:-1], dim=1), m.sr)
        post(tmp, f)
        os.remove(tmp); open(f + ".cb", "w").close(); print("voz", sid, f"{dur(f):.1f}s", flush=True)
    if not only: shorts_audio(slug, m)
    tot = sum(dur(os.path.join(d, s + ".mp3")) + pad(slug) for s, _ in g.ESCENAS)
    print(f"DURACION TOTAL: {tot/60:.2f} min ({int(tot//60)}:{int(tot%60):02d})")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
