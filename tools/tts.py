# Genera la narracion de cada escena: python3 tools/tts.py <slug> [velocidad, ej. -3%]
import sys, os, ssl, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import *
import edge_tts, edge_tts.communicate as ec
ca = "/root/.ccr/ca-bundle.crt"
if os.path.exists(ca): ec._SSL_CTX = ssl.create_default_context(cafile=ca)

async def one(text, out, rate, voz=VOZ):
    for a in range(5):
        try:
            # voz + tiempos de cada palabra (out.json) para los subtítulos palabra a palabra del largo (desde 2026-12-24)
            com = edge_tts.Communicate(text, voz, rate=rate, pitch=TONO if voz == VOZ else "-3Hz", boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
            words = []
            with open(out, "wb") as fa:
                async for ch in com.stream():
                    if ch["type"] == "audio": fa.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        words.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
            if os.path.getsize(out) > 1000:
                json.dump(words, open(out[:-4] + ".json", "w"), ensure_ascii=False); pulir(out); return
        except Exception as e:
            print("reintento", os.path.basename(out), e)
        await asyncio.sleep(5)
    raise SystemExit(f"no se pudo generar {out}")

async def main(slug, rate):
    g = load(slug, "guion"); d = audio_dir(slug)
    for sid, text in g.ESCENAS:
        f = os.path.join(d, sid + ".mp3")
        if os.path.exists(f) and os.path.getsize(f) > 1000: continue
        await one(text, f, rate, getattr(g, "VOZ", VOZ)); print("voz", sid, flush=True)
    tot = sum(dur(os.path.join(d, s + ".mp3")) + pad(slug) for s, _ in g.ESCENAS)
    print(f"DURACION TOTAL: {tot/60:.2f} min ({int(tot//60)}:{int(tot%60):02d})")

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "-3%"))
