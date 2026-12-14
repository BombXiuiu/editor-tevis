# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Acha recomecos colados nas palavras do a1.srt a partir de um tempo do bruto:
mesma palavra (ou prefixo) repetida em ate 3 palavras, e trechos de 2+ palavras repetidos em ate 6 s."""
import sys, re, unicodedata
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
T0 = float(sys.argv[1])
def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in t if unicodedata.category(c) != "Mn"))
txt = open(S + r"\a1.srt", encoding="utf-8-sig").read()
ws = []
for b in txt.strip().split("\n\n"):
    l = b.split("\n")
    g = [int(x) for x in re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", l[1]).groups()]
    s = g[0]*3600+g[1]*60+g[2]+g[3]/1000
    if s >= T0:
        ws.append((s, " ".join(l[2:]), norm(" ".join(l[2:]))))
vistos = set()
for i in range(len(ws)):
    for k in (2, 3, 4):   # trecho de k palavras repetido
        a = [w[2] for w in ws[i:i+k]]
        for j in range(i + 1, min(len(ws) - k, i + 14)):
            if ws[j][0] - ws[i][0] > 6: break
            if [w[2] for w in ws[j:j+k]] == a and all(a):
                key = (i, j)
                if key not in vistos:
                    vistos.add(key)
                    ctx = " ".join(w[1] for w in ws[max(0, i-2):j+k+3])
                    print("%d:%05.2f  [%d palavras] %s" % (ws[i][0]//60, ws[i][0]%60, k, ctx))
    for j in (i + 1, i + 2):
        if j < len(ws) and ws[i][2] and len(ws[i][2]) >= 2 and ws[j][2].startswith(ws[i][2]) and ws[j][0]-ws[i][0] < 2.5:
            if (i, j) not in vistos:
                vistos.add((i, j))
                print("%d:%05.2f  [palavra] %s" % (ws[i][0]//60, ws[i][0]%60, " ".join(w[1] for w in ws[max(0,i-3):j+4])))
