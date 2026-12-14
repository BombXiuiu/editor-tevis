# -*- coding: utf-8 -*-
"""Le o molde universal de presets sem abrir o Premiere e mostra, para cada preset (marcador da sequencia _MOLDE), os
sons que estao embaixo dele e a linha SOM da ficha.
Por que existe (editor 2, 13/12/2026): "cada som esta no projeto do premiere, la voce sabe qual preset e acerto, erro".
Uso: python -I molde_sons.py [PRESETS.prproj] [--json saida.json]
Padrao: %USERPROFILE%\\Desktop\\Arquivos\\PRESETS DE EFEITOS\\PRESETS.prproj. So le (vale o ultimo salvamento)."""
import sys, os, gzip, json, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
SEQ = "_MOLDE (duplique este)"


def ler(proj):
    raw = open(proj, "rb").read()
    try: raw = gzip.decompress(raw)
    except OSError: pass
    root = ET.fromstring(raw)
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
    seq = [e for e in root if e.tag == "Sequence" and (e.findtext("Name") or "") == SEQ]
    if not seq: return None, None
    sons = []
    for grp in kids(seq[0].find("TrackGroups"), "AudioTrackGroup"):
        for n, tr in enumerate(kids(grp, "AudioClipTrack")):
            for ti in kids(tr, "AudioClipTrackItem"):
                st = int(ti.findtext(".//Start") or 0) / TICKS
                for sub in kids(ti, "SubClip"):
                    sons.append((st, n + 1, sub.findtext("Name") or "?"))
    marc = []
    for el in root.iter("DVAMarker"):
        try: d = json.loads(el.text or "")
        except ValueError: continue
        mk = d.get("DVAMarker", d) if isinstance(d, dict) else None
        if not isinstance(mk, dict) or not ("mName" in mk or "mComment" in mk): continue
        st = mk.get("mStartTime", {})
        st = int(st.get("ticks", 0)) if isinstance(st, dict) else int(st or 0)
        marc.append((st / TICKS, mk.get("mName", ""), mk.get("mComment", "")))
    return sorted(marc), sorted(sons)


def main():
    a = [x for x in sys.argv[1:]]
    js = a[a.index("--json") + 1] if "--json" in a else None
    if js: a = [x for x in a if x not in ("--json", js)]
    proj = a[0] if a else os.path.join(os.path.expanduser("~"), "Desktop", "Arquivos", "PRESETS DE EFEITOS", "PRESETS.prproj")
    try: marc, sons = ler(proj)
    except Exception as e: print("nao li o molde:", e); return 2
    if marc is None: print("nao achei a sequencia", SEQ, "em", proj); return 2
    tabela = []
    for i, (t, nome, com) in enumerate(marc):
        fim = marc[i + 1][0] if i + 1 < len(marc) else 1e12
        aqui = sorted({s[2] for s in sons if t - 0.5 <= s[0] < fim - 0.5})
        ficha = " / ".join(l.strip() for l in com.split("\n") if l.upper().startswith("SOM"))
        tabela.append({"tempo": round(t, 2), "preset": nome, "sons": aqui, "ficha_som": ficha})
        print("%6.1f s  %-42s | %s%s" % (t, nome[:42], ", ".join(aqui) or "-", ("  [ficha: %s]" % ficha[:90]) if ficha else ""))
    if js:
        json.dump(tabela, open(js, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("gravado", js)
    return 0


sys.exit(main())
