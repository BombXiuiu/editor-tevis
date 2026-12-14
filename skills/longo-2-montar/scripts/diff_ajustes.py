"""Mostra o que o usuario mudou depois da minha edicao, em poucas linhas.
Uso: python -I diff_ajustes.py <pasta> [inicio_s]
A pasta precisa ter: map_old.csv (V1 antes, "start,end,in"), map_new.csv (V1 agora), rec.tsv (o que eu apliquei,
gerado por L$.dump), act.tsv (clipes atuais, gerado por L$.dump) e words.tsv (palavras no tempo antigo, opcional).
Saida: cortes de fala (com o texto), efeitos que sumiram, mudancas de nivel/duracao e clipes novos dele.
Trilha (A3/A4) casa pelo inicio independente da faixa, porque a alternancia A3/A4 pode trocar."""
import sys, os

P = sys.argv[1]
T0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0


def load(n):
    return [tuple(map(float, l.split(","))) for l in open(os.path.join(P, n), encoding="utf-8-sig") if l.strip()]


old, new = load("map_old.csv"), load("map_new.csv")


def mp(t):
    for s, e, i in old:
        if s <= t < e:
            sr = i + t - s
            for s2, e2, i2 in new:
                if i2 - 0.02 <= sr < i2 + (e2 - s2) + 0.02:
                    return s2 + sr - i2
            return None
    return None


def tc(s):
    f = round(s * 60); S = f // 60
    return f"{S // 3600:02d}:{S // 60 % 60:02d}:{S % 60:02d}:{f % 60:02d}"


end = max(e for s, e, i in old)
cuts, a, t = [], None, T0
while t < end:
    ok = mp(t) is not None
    if not ok and a is None:
        a = t
    if ok and a is not None:
        cuts.append((a, t)); a = None
    t += 0.05
W = []
wp = os.path.join(P, "words.tsv")
if os.path.exists(wp):
    W = [l.rstrip("\n").split("\t") for l in open(wp, encoding="utf-8-sig")]
print(f"CORTES DE FALA ({len(cuts)}, {sum(b - a for a, b in cuts):.1f}s):")
for a, b in cuts:
    ws = " ".join(w[2] for w in W if len(w) > 2 and a - 0.05 <= float(w[0]) < b)
    print(f"  {tc(a)} {b - a:.2f}s: {ws[:120]}")

rec = [l.rstrip("\n").split("\t") for l in open(os.path.join(P, "rec.tsv"), encoding="utf-8-sig") if l.strip()]
act = [l.rstrip("\n").split("\t") for l in open(os.path.join(P, "act.tsv"), encoding="utf-8-sig") if l.strip()]
MUS = {2, 3}
used, miss, chg = set(), [], []
for r in rec:
    typ, ti, t, d, name, db = r[0], int(r[1]), float(r[2]), float(r[3]), r[4], r[5]
    n = mp(t + 0.06)
    if n is None:
        miss.append(f"{typ}{ti + 1} {tc(t)} {name[:20]} (fala cortada)"); continue
    n -= 0.06
    hit = None
    for j, x in enumerate(act):
        same = (x[0] == typ and (int(x[1]) == ti or (typ == "A" and ti in MUS and int(x[1]) in MUS)))
        if same and j not in used and abs(float(x[2]) - n) < 0.08 and x[4][:10] == name[:10]:
            hit = j; break
    if hit is None:
        miss.append(f"{typ}{ti + 1} {tc(n)} {name[:20]}"); continue
    used.add(hit); x = act[hit]; dd = float(x[3]) - float(x[2]); s = ""
    if abs(dd - d) > 0.1: s += f" dur {d:.1f}->{dd:.1f}"
    if x[5]: s += " DESLIGADO"
    if typ == "A" and db != "" and x[6] not in ("kf", "") and abs(float(x[6]) - float(db)) > 0.3: s += f" nivel {db}->{x[6]}"
    if s: chg.append(f"{typ}{ti + 1} {tc(n)} {name[:20]}{s}")
print(f"SUMIRAM ({len(miss)}):"); [print("  " + m) for m in miss]
print(f"MUDARAM ({len(chg)}):"); [print("  " + c) for c in chg]
t0n = mp(T0) or T0
nov = []
for j, x in enumerate(act):
    if j in used or float(x[3]) < t0n: continue
    if x[0] == "V" and int(x[1]) == 1: continue  # webcam (V2): conferir a parte se precisar
    nov.append(f"  {x[0]}{int(x[1]) + 1} {tc(float(x[2]))} {float(x[3]) - float(x[2]):.1f}s {x[4][:24]} {x[5]} {x[6]}")
print(f"NOVOS DELE ({len(nov)}):"); [print(n) for n in nov]
