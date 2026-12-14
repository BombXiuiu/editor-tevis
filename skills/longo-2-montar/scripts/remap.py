"""Remapeia words.tsv (tempo da checkpoint) para a timeline atual via in-points do V1.
Uso: python remap.py words.tsv map_chk.csv map_cur.csv inicio fim saida.tsv"""
import sys

def load(p):
    return [tuple(map(float, l.split(","))) for l in open(p, encoding="utf-8-sig") if l.strip()]

words = []
for l in open(sys.argv[1], encoding="utf-8-sig"):
    p = l.rstrip("\n").split("\t")
    if len(p) >= 3:
        words.append((float(p[0].replace(",", ".")), float(p[1].replace(",", ".")), p[2]))
chk, cur = load(sys.argv[2]), load(sys.argv[3])
a, b = float(sys.argv[4]), float(sys.argv[5])

def src(t):
    for s, e, i in chk:
        if s <= t < e:
            return i + t - s
    return None

def novo(sr):
    for s, e, i in cur:
        if i <= sr < i + (e - s):
            return s + sr - i
    return None

out, linha, t0 = [], [], None
with open(sys.argv[6], "w", encoding="utf-8") as f:
    for s, e, w in words:
        sr = src(s)
        n = novo(sr) if sr is not None else None
        if n is None or not (a <= n <= b):
            if n is None and sr is not None and a <= (s - 6) <= b:
                linha.append("[X]" + w)  # palavra que nao existe mais (cortada)
            continue
        f.write(f"{n:.2f}\t{n + e - s:.2f}\t{w}\n")
        if t0 is None:
            t0 = n
        linha.append(w)
        if n - t0 >= 10:
            out.append(f"{t0:.1f} " + " ".join(linha)); linha, t0 = [], None
if linha:
    out.append(f"{t0 if t0 else 0:.1f} " + " ".join(linha))
print("\n".join(out))
