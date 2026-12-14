"""Confere a transicao da propaganda (chroma key): no MEIO dela (tela coberta) nao pode ter jogo/webcam nem voz.
Bug de 09/12/2026: a transicao foi posta por cima da cena, e o audio do video tocava no meio dela. Certo (regra dele):
cena ate o 1o corte da transicao, nada no meio, continuacao no 2o corte.
Uso: python -I transicao_meio.py <projeto.prproj> [prefixo da sequencia, padrao "TIME LINE"]
Meio = pedaco de "Transição chroma key" com mais de 1,5 s. Confere as faixas V1, V2, A1 e A2.
Sai 0 se ok; 1 se tem cena no meio de alguma transicao; 2 se nao leu ou nao achou transicao. So le o arquivo."""
import sys, gzip, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
def main():
    if len(sys.argv) < 2: print(__doc__); return 2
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
        o = el.get("ObjectID") or el.get("ObjectUID")
        if o: by[o] = el
    def kids(el, tag):
        out = []
        for x in el.iter():
            r = x.get("ObjectRef") or x.get("ObjectURef")
            if r in by and by[r].tag == tag: out.append(by[r])
        return out
    def itens(tr, tag):
        out = []
        for ti in kids(tr, tag):
            st = int(ti.findtext(".//Start") or 0) / TICKS; en = int(ti.findtext(".//End") or 0) / TICKS
            nm = ([s.findtext("Name") for s in kids(ti, "SubClip")] or ["?"])[0] or "?"
            out.append((st, en, nm))
        return out
    ruins = []; meios = 0
    for seq in [e for e in root if e.tag == "Sequence"]:
        nome = seq.findtext("Name") or ""
        if not nome.startswith(pref): continue
        tg = seq.find("TrackGroups")
        vts = [t for g in kids(tg, "VideoTrackGroup") for t in kids(g, "VideoClipTrack")]
        ats = [t for g in kids(tg, "AudioTrackGroup") for t in kids(g, "AudioClipTrack")]
        vi = [itens(t, "VideoClipTrackItem") for t in vts]; ai = [itens(t, "AudioClipTrackItem") for t in ats]
        mids = [(s, e) for faixa in vi for (s, e, n) in faixa if n.startswith("Transição chroma key") and e - s > 1.5]
        for s, e in mids:
            meios += 1
            for rot, lista in (("V1", vi[0:1]), ("V2", vi[1:2]), ("A1", ai[0:1]), ("A2", ai[1:2])):
                for faixa in lista:
                    for (cs, ce, n) in faixa:
                        if cs < e - 0.01 and ce > s + 0.01:
                            ruins.append("%s: %s (%s) no meio da transicao %.2f-%.2f s" % (nome, rot, n, s, e))
    if meios == 0: print("nenhuma transicao achada em '%s...'" % pref); return 2
    if ruins:
        print("CENA NO MEIO DA TRANSICAO (%d):" % len(ruins))
        for r in ruins: print("  " + r)
        return 1
    print("ok: %d transicoes conferidas, meio limpo" % meios); return 0
sys.exit(main())
