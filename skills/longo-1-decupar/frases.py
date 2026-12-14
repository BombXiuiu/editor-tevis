"""Agrupa a legenda palavra-a-palavra em frases (pausa > GAP) e marca candidatos a repetição."""
import re
import sys
import unicodedata

srt = sys.argv[1]
GAP = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6

def t(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

txt = open(srt, encoding="utf-8").read()
words = [(t(a), t(b), w.strip()) for a, b, w in re.findall(r"(\S+) --> (\S+)\n(.+)", txt)]

def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in w if not unicodedata.combining(c)))

frases, cur = [], [words[0]]
for w in words[1:]:
    if w[0] - cur[-1][1] > GAP:
        frases.append(cur)
        cur = [w]
    else:
        cur.append(w)
frases.append(cur)

def mmss(x):
    return f"{int(x // 60):02}:{x % 60:05.2f}"

prev = None
for i, f in enumerate(frases):
    n = [norm(w[2]) for w in f]
    mark = ""
    if prev is not None:
        p = prev
        k = 0
        while k < min(len(n), len(p)) and n[k] == p[k]:
            k += 1
        if k >= 3 or (k >= 2 and len(n) <= 3):
            mark = f"  <<REPETE {k}"
    print(f"{i:4} [{mmss(f[0][0])}-{mmss(f[-1][1])}] {' '.join(w[2] for w in f)}{mark}")
    prev = n
