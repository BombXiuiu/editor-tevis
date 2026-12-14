"""Confere se algum som (faixas de audio A3 em diante) de uma timeline toca so silencio.
Bug de 09/12/2026: os presets foram levados do molde para a timeline sem o ponto de entrada no arquivo (in point).
Os arquivos tem silencio no comeco (Swoosh 02/03, Mouse Click, Minecraft Morrendo, Stone Sliding), e o clipe
curto ficava todo no silencio. O usuario: "nao consigo escutar alguns efeitos sonoros".
Uso: python -I sfx_silencio.py <projeto.prproj> [prefixo da sequencia, padrao "TIME LINE"] [limite dB, padrao -40]
Sai 0 se todo som tem som; 1 se algum clipe toca so silencio (lista onde); 2 se nao leu.
So le o projeto e os arquivos de som (ffmpeg)."""
import sys, os, gzip, math, struct, subprocess, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
def main():
    if len(sys.argv) < 2: print(__doc__); return 2
    proj = sys.argv[1]; pref = sys.argv[2] if len(sys.argv) > 2 else "TIME LINE"
    lim = float(sys.argv[3]) if len(sys.argv) > 3 else -40.0
    try:
        raw = open(proj, "rb").read()
        try: raw = gzip.decompress(raw)
        except OSError: pass
        root = ET.fromstring(raw)
    except Exception as e:
        print("nao li o projeto:", e); return 2
    base = os.path.dirname(os.path.abspath(proj))
    by = {}
    for el in root:
        o = el.get("ObjectID") or el.get("ObjectUID")
        if o: by[o] = el
    def kids(el, tag):
        out = []
        for x in el.iter():
            r = x.get("ObjectRef") or x.get("ObjectURef")
            if r in by and by[r].tag == tag: out.append(by[r])
        return out
    def caminho(med):
        for tag in ("FilePath", "RelativePath"):
            p = med.findtext(tag)
            if not p: continue
            if tag == "RelativePath": p = os.path.normpath(os.path.join(base, p))
            if os.path.exists(p): return p
        return None
    ruins = []; vistos = 0
    for seq in [e for e in root if e.tag == "Sequence"]:
        nome = seq.findtext("Name") or ""
        if not nome.startswith(pref): continue
        for grp in kids(seq.find("TrackGroups"), "AudioTrackGroup"):
            for n, tr in enumerate(kids(grp, "AudioClipTrack")):
                if n < 2: continue  # A1 jogo, A2 voz
                for ti in kids(tr, "AudioClipTrackItem"):
                    st = int(ti.findtext(".//Start") or 0); en = int(ti.findtext(".//End") or 0)
                    for sub in kids(ti, "SubClip"):
                        for clip in kids(sub, "AudioClip"):
                            srcs = kids(clip, "AudioMediaSource")
                            if not srcs: continue
                            meds = kids(srcs[0], "Media")
                            p = caminho(meds[0]) if meds else None
                            nm = sub.findtext("Name") or "?"
                            if not p: continue
                            ip = int(clip.find("Clip").findtext("InPoint") or 0) / TICKS
                            dur = max((en - st) / TICKS, 0.01)
                            vistos += 1
                            pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % ip, "-t", "%.4f" % dur, "-i", p,
                                                  "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
                            s = struct.unpack("<%dh" % (len(pcm) // 2), pcm) if pcm else ()
                            pk = max((abs(x) for x in s), default=0)
                            db = 20 * math.log10(pk / 32768) if pk else -99.0
                            if db < lim:
                                ruins.append("%s: A%d em %.2f s, %s (entra em %.2f s do arquivo, %.2f s): pico %.1f dB"
                                             % (nome, n + 1, st / TICKS, nm, ip, dur, db))
    if vistos == 0:
        print("nao achei som nenhum em sequencias '%s...' (leitura falhou?)" % pref); return 2
    if ruins:
        print("SOM TOCANDO SO SILENCIO (%d):" % len(ruins))
        for r in ruins: print("  " + r)
        return 1
    print("ok: %d sons conferidos, todos tocam som (sequencias '%s...')" % (vistos, pref))
    return 0
sys.exit(main())
