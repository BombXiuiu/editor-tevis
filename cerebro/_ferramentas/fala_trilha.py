"""Confere se a FALA da trilha e a mesma da montagem (nada da voz sumiu, nada repetiu).
Bug de 10/12/2026 (achado em 11/12): na TIME LINE (trilha) do ovo sumiu 1,5 s da fala em 0:08 (um ripple delete
cortou a fonte 69,97-71,50 s em todas as faixas) e ninguem viu antes de entregar.
Como confere: nas faixas de voz (padrao A1 e A2) pega so os clipes do arquivo bruto (o arquivo mais usado na faixa
da montagem), junta os pedacos seguidos da fonte e compara a lista de trechos da fonte com a da montagem. Mudar a
posicao na timeline (ex.: video inserido no meio, que empurra tudo) nao conta; trecho da fala faltando, sobrando
ou trocado conta.
Uso: python -I fala_trilha.py <projeto.prproj> [montagem] [trilha] [faixas]
  padrao: montagem "TIME LINE (teste presets)", trilha "TIME LINE (trilha)", faixas "1,2"
Sai 0 se a fala e igual; 1 se mudou (mostra onde); 2 se nao leu o arquivo/sequencia. So le."""
import sys, gzip, xml.etree.ElementTree as ET
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
TOL = 1 / 60 + 0.004  # 1 quadro


def mmss(s):
    return "%d:%05.2f" % (int(s // 60), s % 60)


def main():
    a = sys.argv[1:]
    if not a:
        print("uso: fala_trilha.py <projeto.prproj> [montagem] [trilha] [faixas]"); return 2
    mont = a[1] if len(a) > 1 else "TIME LINE (teste presets)"
    tril = a[2] if len(a) > 2 else "TIME LINE (trilha)"
    faixas = [int(x) for x in (a[3] if len(a) > 3 else "1,2").split(",")]
    try:
        raw = open(a[0], "rb").read()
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

    def midia(clip):
        src = ref(clip.find(".//Source")) if clip is not None else None
        m = ref(src.find(".//Media")) if src is not None else None
        if m is None: return "?"
        return m.findtext(".//FilePath") or m.findtext(".//Title") or m.get("ObjectUID") or "?"

    def faixas_audio(nome):
        seqs = [e for e in root if e.tag == "Sequence" and e.findtext("Name") == nome]
        if not seqs: return None
        out = {}
        for tg in seqs[0].findall("./TrackGroups/TrackGroup"):
            grp = ref(tg.find("Second"))
            if grp is None or "Audio" not in grp.tag: continue
            for n, tr in enumerate(grp.findall("./TrackGroup/Tracks/Track")):
                track = ref(tr)
                lst = []
                for ti in (track.findall(".//TrackItems/TrackItem") if track is not None else []):
                    it = ref(ti)
                    cti = it.find("ClipTrackItem") if it is not None else None
                    if cti is None: continue
                    t = cti.find("TrackItem")
                    s, e = num(t, "Start"), num(t, "End")
                    sub = ref(cti.find("SubClip"))
                    clip = ref(sub.find("Clip")) if sub is not None else None
                    if s is None or e is None or clip is None: continue
                    cin = num(clip, ".//InPoint") or 0.0
                    lst.append(dict(s=s, e=e, i=cin, o=cin + (e - s), m=midia(clip)))
                out[n + 1] = sorted(lst, key=lambda x: x["s"])
        return out

    M, T = faixas_audio(mont), faixas_audio(tril)
    if M is None or T is None:
        print("nao achei a sequencia '%s'" % (mont if M is None else tril)); return 2

    def trechos(clips, arq):
        tr = []
        for c in clips:
            if c["m"] != arq or c["o"] - c["i"] < 0.001: continue
            if tr and abs(c["i"] - tr[-1]["o"]) <= TOL:
                tr[-1]["o"] = c["o"]; tr[-1]["fim_tl"] = c["e"]
            else:
                tr.append(dict(i=c["i"], o=c["o"], ini_tl=c["s"], fim_tl=c["e"]))
        return tr

    problemas, conferidos = [], 0
    for f in faixas:
        cm, ct = M.get(f, []), T.get(f, [])
        if not cm and not ct:
            continue  # faixa vazia nas duas (ex.: jogo mudo, A1 tirada na base; 12-12 Tevis, 13/12): nada mudou
        if not cm:
            problemas.append("A%d: a montagem nao tem clipes nessa faixa" % f); continue
        arq = Counter(c["m"] for c in cm).most_common(1)[0][0]
        tm, tt = trechos(cm, arq), trechos(ct, arq)
        conferidos += len(tm)
        for k in range(max(len(tm), len(tt))):
            x = tm[k] if k < len(tm) else None
            y = tt[k] if k < len(tt) else None
            if x and y and abs(x["i"] - y["i"]) <= TOL and abs(x["o"] - y["o"]) <= TOL: continue
            if x and y:
                msg = ("A%d: trecho %d da fala mudou. Montagem: fonte %.2f-%.2f s (timeline %s). Trilha: fonte %.2f-%.2f s "
                       "(timeline %s)." % (f, k + 1, x["i"], x["o"], mmss(x["ini_tl"]), y["i"], y["o"], mmss(y["ini_tl"])))
                if y["i"] > x["i"] + TOL: msg += " Falta na trilha: fonte %.2f-%.2f s (%.2f s)." % (x["i"], y["i"], y["i"] - x["i"])
                if y["o"] < x["o"] - TOL:
                    fim = x["o"]  # a trilha pode voltar no meio do trecho da montagem (ripple): falta so ate ali
                    if k + 1 < len(tt) and y["o"] <= tt[k + 1]["i"] < x["o"]: fim = tt[k + 1]["i"]
                    msg += " Falta na trilha: fonte %.2f-%.2f s (%.2f s), perto de %s da trilha." % (y["o"], fim, fim - y["o"], mmss(y["fim_tl"]))
                if y["i"] < x["i"] - TOL: msg += " Sobra na trilha: fonte %.2f-%.2f s." % (y["i"], x["i"])
                if y["o"] > x["o"] + TOL: msg += " Sobra na trilha: fonte %.2f-%.2f s." % (x["o"], y["o"])
            elif x:
                msg = "A%d: trecho %d da fala (fonte %.2f-%.2f s) nao existe na trilha." % (f, k + 1, x["i"], x["o"])
            else:
                msg = "A%d: a trilha tem um trecho de fala a mais (fonte %.2f-%.2f s, timeline %s)." % (
                    f, y["i"], y["o"], mmss(y["ini_tl"]))
            problemas.append(msg)
            break  # o 1o ponto que diverge basta: o resto costuma ser consequencia
        dm = sum(x["o"] - x["i"] for x in tm); dt = sum(y["o"] - y["i"] for y in tt)
        if abs(dm - dt) > TOL:
            problemas.append("A%d: fala da montagem soma %.2f s, da trilha %.2f s (diferenca %+.2f s)." % (f, dm, dt, dt - dm))
    if problemas:
        print("FALA DA TRILHA DIFERENTE DA MONTAGEM ('%s' x '%s'):" % (tril, mont))
        for p in problemas: print("  " + p)
        return 1
    print("ok: fala igual a da montagem (%d trechos nas faixas %s)" % (conferidos, ",".join("A%d" % f for f in faixas)))
    return 0


sys.exit(main())
