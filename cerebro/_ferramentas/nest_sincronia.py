"""Confere se as COPIAS de um nest (_nest gameplay / _nest webcam) em faixas de cima estao em sincronia com o nest
que esta embaixo delas no mesmo tempo.
Bug de 09/12/2026 (achado em 11/12): no passo dos presets, uma copia do _nest gameplay na V3 (ovo 2:47) ficou com o
in-point 4,13 s atrasado: aparecia outro momento do gameplay por cima da cena. Ele teve de apagar a mao.
Regra: copia de zoom/preset mostra O MESMO momento que esta embaixo (in - inicio igual, tolerancia de 1 quadro).
Diferenca de 1 quadro a 10 s = FORA DE SINCRONIA (erro). Diferenca de 10 s ou mais = "outro momento" (ex.: previa
de outras partes no comeco do video): so avisa, porque costuma ser de proposito.
Uso: python -I nest_sincronia.py <projeto.prproj> [prefixo do nome da sequencia, padrao "TIME LINE"]
Sai 0 se nao ha copia fora de sincronia; 1 se ha (lista onde); 2 se nao leu o arquivo. So le."""
import sys, gzip, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
QUADRO = 1 / 60 + 0.004   # tolerancia: 1 quadro a 60 fps
LIMITE_OUTRO = 10.0       # a partir daqui e "outro momento" (aviso)


def mmss(s):
    return "%d:%05.2f" % (int(s // 60), s % 60)


def main():
    if len(sys.argv) < 2:
        print("uso: nest_sincronia.py <projeto.prproj> [prefixo]"); return 2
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

    def ref(el):
        if el is None: return None
        return by.get(el.get("ObjectRef") or el.get("ObjectURef"))

    def num(el, path):
        x = el.find(path) if el is not None else None
        return int(x.text) / TICKS if x is not None and x.text and x.text.lstrip("-").isdigit() else None

    erros, avisos, copias = [], [], 0
    for seq in [e for e in root if e.tag == "Sequence"]:
        nome = seq.findtext("Name") or ""
        if not nome.startswith(pref): continue
        clips = []
        for tg in seq.findall("./TrackGroups/TrackGroup"):
            grp = ref(tg.find("Second"))
            if grp is None or "Video" not in grp.tag: continue
            for n, tr in enumerate(grp.findall("./TrackGroup/Tracks/Track")):
                track = ref(tr)
                if track is None: continue
                for ti in track.findall(".//TrackItems/TrackItem"):
                    it = ref(ti)
                    cti = it.find("ClipTrackItem") if it is not None else None
                    if cti is None: continue
                    t = cti.find("TrackItem")
                    s, e = num(t, "Start"), num(t, "End")
                    if s is None and e is not None and t.find("Start") is None:
                        s = 0.0  # o Premiere nao grava <Start> quando o clipe comeca no 0:00 (teste-106)
                    sub = ref(cti.find("SubClip"))
                    clip = ref(sub.find("Clip")) if sub is not None else None
                    src = ref(clip.find(".//Source")) if clip is not None else None
                    if src is None or "SequenceSource" not in src.tag: continue
                    nest = ref(src.find(".//Sequence"))
                    if nest is None: continue
                    cin = num(clip, ".//InPoint") or 0.0
                    if s is None or e is None: continue
                    clips.append(dict(faixa=n + 1, s=s, e=e, desloc=cin - s, nest=nest.findtext("Name") or "?"))
        for b in clips:
            embaixo = [a for a in clips if a["nest"] == b["nest"] and a["faixa"] < b["faixa"]
                       and min(a["e"], b["e"]) - max(a["s"], b["s"]) > QUADRO]
            if not embaixo: continue
            copias += 1
            a = max(embaixo, key=lambda x: x["faixa"])  # o mais perto embaixo
            d = b["desloc"] - a["desloc"]
            if abs(d) <= QUADRO: continue
            txt = "%s: %s na V%d em %s-%s esta %+.2f s (%d quadros) do que a V%d mostra embaixo" % (
                nome, b["nest"], b["faixa"], mmss(b["s"]), mmss(b["e"]), d, round(d * 60), a["faixa"])
            (avisos if abs(d) >= LIMITE_OUTRO else erros).append(txt)
    if copias == 0 and not erros:
        print("ok: nenhuma copia de nest em cima de outra (sequencias '%s...')" % pref)
    for a in avisos:
        print("aviso (outro momento, conferir se e de proposito): " + a)
    if erros:
        print("COPIA DE NEST FORA DE SINCRONIA (%d):" % len(erros))
        for r in erros: print("  " + r)
        return 1
    print("ok: %d copias de nest conferidas, todas em sincronia (sequencias '%s...')" % (copias, pref))
    return 0


sys.exit(main())
