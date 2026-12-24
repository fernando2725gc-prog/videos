# Une escenas + voz + musica: python3 tools/ensamblar.py <slug>  -> salida/<slug>/<slug>.mp4 y capitulos.txt
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
slug = sys.argv[1]; g = load(slug, "guion"); o = out_dir(slug); ad = audio_dir(slug)
ids = [s for s, _ in g.ESCENAS]
lst = os.path.join(o, "escenas", "all.txt")
open(lst, "w").write("".join(f"file '{s}.mp4'\n" for s in ids))
vid = os.path.join(o, "solo_video.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
inp, flt, starts, acc = [], [], {}, 0.0
for i, s in enumerate(ids):
    T = seg_dur(slug, s); starts[s] = acc; acc += T; inp += ["-i", os.path.join(ad, s + ".mp3")]
    flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=400|400,apad,atrim=0:{T:.4f}[a{i}]")
flt.append("".join(f"[a{i}]" for i in range(len(ids))) + f"concat=n={len(ids)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[voz]")
voz = os.path.join(o, "voz.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(flt), "-map", "[voz]", voz], check=True)
TOT = dur(vid); mus = os.path.join(ROOT, "assets", "musica.mp3"); final = os.path.join(o, slug + ".mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", voz, "-stream_loop", "-1", "-i", mus, "-filter_complex",
    f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOT:.3f},volume=0.24,afade=t=in:d=2,afade=t=out:st={TOT-4:.2f}:d=4[m];"
    f"[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=600[md];[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
# subtítulos palabra a palabra (si tools/tts.py guardó los tiempos de las palabras); SUBS = False en guion.py los quita
from subtitulos import build_ass
ass = os.path.join(o, "subs.ass"); durs = {s: seg_dur(slug, s) for s in ids}
if getattr(g, "SUBS", True) and build_ass(g.ESCENAS, ad, starts, 0.4, ass, durs):
    tmp = final[:-4] + "_subs.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-vf", f"ass={ass}:fontsdir={os.path.join(ROOT, 'assets', 'fonts')}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, final); print("subtítulos palabra a palabra: sí")
f = lambda x: f"{int(x//60)}:{int(x%60):02d}"
open(os.path.join(o, "capitulos.txt"), "w").write("\n".join(f"{f(starts[s])}  {s}" for s in ids))
print(final, f(TOT))
