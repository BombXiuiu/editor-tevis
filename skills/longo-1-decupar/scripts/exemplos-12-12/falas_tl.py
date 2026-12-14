# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
import re, sys
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
keep = [tuple(map(int, l.split(','))) for l in open(S + r"\keep_v6.txt") if l.strip()]
segs = []; pos = 0
for a, b in keep:
    segs.append((a / 60, b / 60, pos / 60)); pos += b - a
def tl(t):
    for a, b, p in segs:
        if a - 0.05 <= t <= b + 0.05:
            return p + min(max(t - a, 0), b - a)
    return None
txt = open(S + r"\a1.srt", encoding="utf-8").read()
words = []
for m in re.finditer(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\s*\n(.+)", txt):
    g = m.groups(); t0 = int(g[0])*3600+int(g[1])*60+int(g[2])+int(g[3])/1000
    t1 = int(g[4])*3600+int(g[5])*60+int(g[6])+int(g[7])/1000
    mid = (t0 + t1) / 2; x = tl(mid)
    if x is not None:
        words.append((tl(max(t0, mid-0.3)) or x, x, g[8].strip()))
cuts = [p for _, _, p in segs]
ini = float(sys.argv[1]) if len(sys.argv) > 1 else 71
out = open(S + r"\falas_tl.txt", "w", encoding="utf-8")
# one line per decupagem clip (corte a corte)
for i, (a, b, p) in enumerate(segs):
    e = p + (b - a)
    if e < ini: continue
    ws = [w for s0, x, w in words if p <= x < e]
    def tc(t):
        f = round(t*60); return "%02d:%02d:%02d" % (f//3600, (f//60) % 60, f % 60)
    out.write("%3d %s-%s %5.2fs | %s\n" % (i, tc(p), tc(e), e-p, " ".join(ws)))
out.close()
print(len(segs), "clipes; escrito falas_tl.txt")
