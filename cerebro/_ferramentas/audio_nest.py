"""Confere se alguma faixa de AUDIO de uma timeline recebeu o audio de um nest (_nest webcam / _nest gameplay).
Bug de 09/12/2026: ao colocar a webcam (nest) por script na faixa de video, o audio do nest entrou junto numa faixa
de SFX: dobrava a voz/jogo e cortava o SFX que estava ali (Brilho Magico).
Uso: python -I audio_nest.py <projeto.prproj> [prefixo do nome da sequencia, padrao "TIME LINE"]
Sai 0 se nenhuma sequencia com esse prefixo tem audio vindo de nest; 1 se tem (lista onde); 2 se nao leu o arquivo.
So le o arquivo (gzip XML do Premiere)."""
import sys, gzip, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
def main():
    if len(sys.argv) < 2: print("uso: audio_nest.py <projeto.prproj> [prefixo]"); return 2
    pref = sys.argv[2] if len(sys.argv) > 2 else "TIME LINE"
    try:
        raw = open(sys.argv[1], "rb").read()
        try: raw = gzip.decompress(raw)
        except OSError: pass
        root = ET.fromstring(raw)
    except Exception as e:
        print("nao li o projeto:", e); return 2
    by = {}
    for el in root:
        oid = el.get("ObjectID") or el.get("ObjectUID")
        if oid: by[oid] = el
    def kids(el, tag=None):
        out = []
        for x in el.iter():
            r = x.get("ObjectRef") or x.get("ObjectURef")
            if r in by and (tag is None or by[r].tag == tag): out.append(by[r])
        return out
    ruins = []; vistos = 0
    for seq in [e for e in root if e.tag == "Sequence"]:
        nome = seq.findtext("Name") or ""
        if not nome.startswith(pref): continue
        for grp in kids(seq.find("TrackGroups"), "AudioTrackGroup"):
            for n, tr in enumerate(kids(grp, "AudioClipTrack")):
                for ti in kids(tr, "AudioClipTrackItem"):
                    vistos += 1
                    for sub in kids(ti, "SubClip"):
                        for clip in kids(sub, "AudioClip"):
                            if kids(clip, "AudioSequenceSource"):
                                st = ti.findtext(".//Start")
                                t = int(st) / TICKS if st and st.lstrip("-").isdigit() else 0.0
                                ruins.append("%s: faixa de audio %d em %.2f s (%s)" % (nome, n + 1, t, sub.findtext(".//Name") or "?"))
    if vistos == 0:
        print("nao achei nenhum clipe de audio em sequencias '%s...' (leitura falhou?)" % pref); return 2
    if ruins:
        print("AUDIO DE NEST NA TIMELINE (%d):" % len(ruins))
        for r in ruins: print("  " + r)
        return 1
    print("ok: %d clipes de audio conferidos, nenhum vem de nest (sequencias '%s...')" % (vistos, pref))
    return 0
sys.exit(main())
