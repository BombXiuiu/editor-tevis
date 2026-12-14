"""Ficha de um projeto finalizado: linha do tempo legivel do video, lida direto do .prproj (sem abrir o Premiere).
Ideia do editor 2 (13/12/2026): pasta com os projetos finalizados e verificados por ele, para o Claude consultar
como a edicao foi feita. A ficha e pequena (~25 KB por video) e da para procurar por palavra.
A cada 15 s: o que foi falado (se tiver a fala com tempo) + o que a edicao pos (zoom, preset, SFX, musica).
Faixas (padrao do video solo): V1/V2/A1/A2 base (nao entram), V3-V4 zoom/webcam, V5+ presets, A3-A6 SFX, A7+ musica.
Uso: python -I ficha_projeto.py <projeto.prproj> "<sequencia final>" --saida <nota.md> [--fala <words.tsv>]
     [--titulo "12-12 Tevis"] [--cabecalho <arquivo.md com o texto do topo>]
words.tsv: 1a coluna = segundo NA TIMELINE final, ultima coluna = palavra.
Sai 0 se gravou; 2 se nao leu o projeto/sequencia. So le o projeto."""
import sys, gzip, os, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
BLOCO = 15.0


def mm(x):
    return "%d:%04.1f" % (x // 60, x % 60)


def eventos(prproj, seq):
    raw = open(prproj, "rb").read()
    try: raw = gzip.decompress(raw)
    except OSError: pass
    root = ET.fromstring(raw)
    by = {}
    for el in root:
        oid = el.get("ObjectID") or el.get("ObjectUID")
        if oid: by[oid] = el
    ref = lambda el: None if el is None else by.get(el.get("ObjectRef") or el.get("ObjectURef"))
    seqs = [e for e in root if e.tag == "Sequence" and e.findtext("Name") == seq]
    if not seqs: return None
    ev = []
    for tg in seqs[0].findall("./TrackGroups/TrackGroup"):
        grp = ref(tg.find("Second"))
        if grp is None: continue
        tp = "A" if "Audio" in grp.tag else "V"
        for n, tr in enumerate(grp.findall("./TrackGroup/Tracks/Track"), 1):
            if n <= 2: continue  # base: jogo/webcam e jogo/voz
            track = ref(tr)
            for ti in (track.findall(".//TrackItems/TrackItem") if track is not None else []):
                it = ref(ti); cti = it.find("ClipTrackItem") if it is not None else None
                if cti is None: continue
                t = cti.find("TrackItem")
                s, e = t.findtext("Start"), t.findtext("End")
                if not (s and e and s.lstrip("-").isdigit() and e.lstrip("-").isdigit()): continue
                s, e = int(s) / TICKS, int(e) / TICKS
                sub = ref(cti.find("SubClip")); nome = (sub.findtext("Name") if sub is not None else "") or "?"
                nome = os.path.splitext(nome)[0]
                if tp == "V" and n <= 4:
                    cat = "ZOOM"; nome = {"_nest gameplay": "zoom no jogo", "_nest webcam": "webcam"}.get(nome, nome)
                elif tp == "V": cat = "PRESET"
                elif n <= 6: cat = "SFX"
                else: cat = "MUSICA"
                ev.append((s, e, cat, "%s%d" % (tp, n), nome[:45]))
    return sorted(ev)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or "--saida" not in a: print(__doc__); return 2
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    try: ev = eventos(a[0], a[1])
    except Exception as x: print("nao li o projeto:", x); return 2
    if ev is None: print("nao achei a sequencia", a[1]); return 2
    W = []
    if opt("--fala"):
        for l in open(opt("--fala"), encoding="utf-8"):
            p = l.rstrip("\n").split("\t")
            try: W.append((float(p[0]), p[-1]))
            except (ValueError, IndexError): pass
    fim = max([e for s, e, *_ in ev] + [w[0] for w in W] + [0])
    L = []
    if opt("--cabecalho"): L.append(open(opt("--cabecalho"), encoding="utf-8").read().rstrip() + "\n")
    else: L.append("# %s\n" % (opt("--titulo") or a[1]))
    cont = {c: sum(1 for x in ev if x[2] == c) for c in ("ZOOM", "PRESET", "SFX", "MUSICA")}
    L.append("Gerada por `_ferramentas\\ficha_projeto.py` de `%s`, sequência `%s`. Duração %s. Peças: %s.\n" % (
        os.path.basename(a[0]), a[1], mm(fim), ", ".join("%s %d" % (k.lower(), v) for k, v in cont.items())))
    L.append("Como ler: a cada 15 s, `>` = o que foi falado; cada linha = algo que a edição pôs (tempo, tipo, nome, faixa).\n")
    t = 0.0
    while t < fim:
        L.append("## %s" % mm(t))
        fala = " ".join(w for s, w in W if t <= s < t + BLOCO)
        if fala: L.append("> " + fala)
        for s, e, c, tr, nm in ev:
            if t <= s < t + BLOCO: L.append("- %s %s %s (%.1f s, %s)" % (mm(s), c, nm, e - s, tr))
        L.append(""); t += BLOCO
    open(opt("--saida"), "w", encoding="utf-8", newline="\n").write("\n".join(L))
    print("ok: ficha com %d pecas, %d blocos de 15 s, %d bytes -> %s" % (len(ev), int(fim // BLOCO) + 1,
          os.path.getsize(opt("--saida")), opt("--saida")))
    return 0


sys.exit(main())
