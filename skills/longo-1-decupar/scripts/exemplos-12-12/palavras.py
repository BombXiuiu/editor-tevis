# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Palavras do a1.srt (uma por legenda) entre tempos do bruto. Uso: palavras.py ini-fim ..."""
import sys, re
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
txt = open(S + r"\a1.srt", encoding="utf-8-sig").read()
ws = []
for b in txt.strip().split("\n\n"):
    l = b.split("\n")
    m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", l[1])
    g = [int(x) for x in m.groups()]
    ws.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000, " ".join(l[2:])))
for w in sys.argv[1:]:
    a, b = (float(x) for x in w.split("-"))
    print("--- %s: " % w + " ".join("[%.2f]%s" % (s, t) for s, e, t in ws if e > a and s < b))
