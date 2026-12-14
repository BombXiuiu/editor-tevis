# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""v6 = sequencia do editor 2 ate o 6:59 (com a correcao do 2:42) + v5 depois, com as correcoes da 2a revisao:
7:01 comeco 4 quadros depois, vozes de fundo fora (7:34 e 12:51), comeco 'mais tarde' quando o chao de ruido e alto."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # regra.py fica nesta pasta
from regra import DB
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
LIM = 75815
r2 = [[float(x) for x in l.split(',')] for l in open(S + r"\editor2_r2.csv", encoding="utf-8-sig") if l.strip()]
k5 = [tuple(map(int, l.split(','))) for l in open(S + r"\keep_v5.txt") if l.strip()]
p1 = [(round(c[2] * 60), round(c[3] * 60)) for c in r2 if round(c[3] * 60) <= LIM]
p2 = [list(x) for x in k5 if x[0] >= LIM]
FUNDO = [(round(1334.55 * 60), round(1336.40 * 60)), (round(2043.45 * 60), round(2043.983 * 60))]
p2 = [x for x in p2 if not any(x[0] >= a - 1 and x[1] <= b + 1 for a, b in FUNDO)]

def ini2(s, lim=18, on=-30, back=-38):
    f = s - lim
    while f < s + lim and DB[f] < on: f += 1
    if DB[f] < on: return s
    while f - 1 > s - lim and DB[f - 1] >= back: f -= 1
    return f
mud = []
for x in p2:
    n = ini2(x[0])
    if x[0] < n <= x[0] + 5 and n < x[1] - 6 and DB[x[0]:n].max() < -37:
        mud.append((x[0] / 60, n - x[0])); x[0] = n
for x in p2:
    if 76231 <= x[0] <= 76235:
        x[0] = 76233
keep = p1 + [tuple(x) for x in p2]
for a, b in zip(keep, keep[1:]): assert a[1] <= b[0]
cut = []; pos = 0
for s, e in keep:
    if s > pos: cut.append("%.4fsec,%.4fsec" % (pos / 60, s / 60) if pos else "0,%.4fsec" % (s / 60))
    pos = e
cut.append("%.4fsec,end" % (pos / 60))
open(S + r"\cutout_v6.txt", "w").write(" ".join(cut))
open(S + r"\keep_v6.txt", "w").write("\n".join("%d,%d" % x for x in keep))
print("trechos", len(keep), "duracao %.2f" % (sum(e - s for s, e in keep) / 60))
print("comecos atrasados pela regra nova:", ["%.2f(+%d)" % m for m in mud])
print("7:01 ok:", any(x[0] == 76233 for x in p2))

