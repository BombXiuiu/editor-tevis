"""Densidade de edicao por minuto: quantos zooms, presets, efeitos sonoros e trocas de musica tem cada minuto.
Por que existe (editor 2, 13/12/2026, 12-12 Tevis): "nao pode acontecer o meio do video com poucos efeitos sonoros,
poucas variacoes de presets. Tem que ter essa proporcao que foi feita neste projeto." O 12-12 Tevis e a regua.
Faixas (padrao do video solo): V3-V4 pecas de zoom/webcam, V5-V7 presets, A3-A6 SFX, A7+ trilha.
Uso:
  python -I densidade.py <projeto.prproj> "<sequencia>"                     mostra a tabela por minuto
  python -I densidade.py <projeto.prproj> "<sequencia>" --salvar ref.json   grava como regua (so a parte do Claude)
  python -I densidade.py <projeto.prproj> "<sequencia>" --comparar ref.json [--ini S] [--fim S] [--etapa zooms|montagem|trilha]
     compara com a regua: 2 minutos seguidos com menos de 40% da mediana da regua (zoom, preset, SFX ou musica) = AVISO.
     --etapa zooms (fim da subetapa 2.1, editor 2, 13/12/2026) confere so os zooms; --etapa montagem (fim da 2.2)
     confere zoom, preset e SFX; trilha (padrao) confere tudo. Sai 1 se algum minuto ficou fraco, 0 se ok, 2 se nao
     leu ou se a etapa nao existe.
  --comparar a.json,b.json   regua = MEDIA das reguas (o limite de 2 minutos e a media por minuto de cada video,
     somados e divididos). Regra do editor 2 (13/12/2026): quando o 2o video for aprovado, a regua vira a media dos
     videos aprovados (regra 6 da montagem). Teste-121.
So le o arquivo do projeto (nao precisa do Premiere aberto; vale o ultimo salvamento)."""
import sys, gzip, json, statistics, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
TICKS = 254016000000
CAT = {"zoom": ("V", 3, 4), "preset": ("V", 5, 7), "sfx": ("A", 3, 6), "musica": ("A", 7, 99)}


def ler(prproj, nome):
    raw = open(prproj, "rb").read()
    try: raw = gzip.decompress(raw)
    except OSError: pass
    root = ET.fromstring(raw)
    by = {}
    for el in root:
        oid = el.get("ObjectID") or el.get("ObjectUID")
        if oid: by[oid] = el
    ref = lambda el: None if el is None else by.get(el.get("ObjectRef") or el.get("ObjectURef"))
    seqs = [e for e in root if e.tag == "Sequence" and e.findtext("Name") == nome]
    if not seqs: return None
    out = {}
    for tg in seqs[0].findall("./TrackGroups/TrackGroup"):
        grp = ref(tg.find("Second"))
        if grp is None: continue
        tipo = "A" if "Audio" in grp.tag else "V"
        for n, tr in enumerate(grp.findall("./TrackGroup/Tracks/Track")):
            track = ref(tr); lst = []
            for ti in (track.findall(".//TrackItems/TrackItem") if track is not None else []):
                it = ref(ti)
                cti = it.find("ClipTrackItem") if it is not None else None
                if cti is None: continue
                t = cti.find("TrackItem")
                s, e = t.findtext("Start"), t.findtext("End")
                if not (s and e and s.lstrip("-").isdigit() and e.lstrip("-").isdigit()): continue
                lst.append((int(s) / TICKS, int(e) / TICKS))
            out[(tipo, n + 1)] = lst
    return out


def por_minuto(faixas, ini, fim):
    mins = list(range(int(ini // 60), int(fim // 60) + 1))
    tab = {m: {c: 0 for c in CAT} for m in mins}
    for c, (tp, a, b) in CAT.items():
        for (t, n), lst in faixas.items():
            if t != tp or not (a <= n <= b): continue
            for s, e in lst:  # conta pelo inicio do clipe
                if ini <= s < fim and int(s // 60) in tab: tab[int(s // 60)][c] += 1
    # minuto parcial (ultimo/primeiro) vira "por minuto" proporcional
    for m in mins:
        cobre = min(fim, (m + 1) * 60) - max(ini, m * 60)
        tab[m]["_seg"] = round(cobre, 1)
    return tab


def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); return 2
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    try: fx = ler(a[0], a[1])
    except Exception as e: print("nao li o projeto:", e); return 2
    if fx is None: print("nao achei a sequencia", a[1]); return 2
    fim_seq = max([e for l in fx.values() for s, e in l] or [0])
    ini = float(opt("--ini", 0)); fim = float(opt("--fim", fim_seq))
    tab = por_minuto(fx, ini, fim)
    print("min | zoom preset sfx musica (segundos do minuto)")
    for m, r in tab.items():
        print("%2d  | %4d %6d %3d %6d   (%ss)" % (m, r["zoom"], r["preset"], r["sfx"], r["musica"], r["_seg"]))
    cheios = [r for r in tab.values() if r["_seg"] >= 45]
    med = {c: statistics.median([r[c] for r in cheios]) if cheios else 0 for c in CAT}
    tot = {c: sum(r[c] for r in tab.values()) for c in CAT}; mins = (fim - ini) / 60
    print("por minuto (media): " + "  ".join("%s %.1f" % (c, tot[c] / mins) for c in CAT))
    print("mediana dos minutos cheios: " + "  ".join("%s %s" % (c, med[c]) for c in CAT))
    if "--salvar" in a:
        json.dump({"sequencia": a[1], "ini": ini, "fim": fim, "mediana": med,
                   "media": {c: round(tot[c] / mins, 2) for c in CAT},
                   "minutos": {str(m): r for m, r in tab.items()}}, open(opt("--salvar"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("regua salva em", opt("--salvar"))
    if "--comparar" in a:
        refs = [json.load(open(p.strip(), encoding="utf-8")) for p in opt("--comparar").split(",") if p.strip()]
        nome_ref = " + ".join(r["sequencia"] for r in refs) + (" (media de %d videos)" % len(refs) if len(refs) > 1 else "")
        etapas = {"zooms": ["zoom"], "montagem": ["zoom", "preset", "sfx"], "trilha": ["zoom", "preset", "sfx", "musica"]}
        etapa = opt("--etapa", "trilha")
        if etapa not in etapas:
            print("etapa desconhecida: %s (use zooms, montagem ou trilha)" % etapa); return 2
        cats = etapas[etapa]
        fracos = []
        # janelas de 2 minutos seguidos (um minuto calmo sozinho pode, ex.: drama do namorado no 12-12 Tevis)
        def janelas(t):
            ks = [m for m in sorted(t, key=int) if t[m]["_seg"] >= 45]
            return [(ks[i], ks[i + 1]) for i in range(len(ks) - 1) if int(ks[i + 1]) == int(ks[i]) + 1]
        def limite(ref, c):
            rj = {str(k): v for k, v in ref["minutos"].items()}
            soma_ref = [rj[x][c] + rj[y][c] for x, y in janelas(rj)]
            return statistics.median(soma_ref) * 0.4 if soma_ref else 0  # 40%: o fim limpo do 12-12 (luta/fecho) passa
        tj = {str(k): v for k, v in tab.items()}
        for c in cats:
            lim = statistics.mean(limite(r, c) for r in refs)
            for x, y in janelas(tj):
                s = tj[x][c] + tj[y][c]
                if s < lim: fracos.append("%s:00-%d:00 %s %d (regua: pelo menos %.1f em 2 min)" % (x, int(y) + 1, c, s, lim))
        for c in cats:
            media_ref = statistics.mean(r["media"][c] for r in refs)
            if tot[c] / mins < 0.7 * media_ref:
                fracos.append("video inteiro: %s %.1f/min (regua %.1f/min)" % (c, tot[c] / mins, media_ref))
        if fracos:
            print("AVISO: pouca edicao comparado com a regua (%s):" % nome_ref)
            for f in fracos: print("  " + f)
            return 1
        print("ok: densidade parecida com a regua (%s; conferido: %s)" % (nome_ref, ", ".join(cats)))
    return 0


sys.exit(main())
