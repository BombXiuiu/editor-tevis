# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Junta: trecho corrigido pelo editor 2 (ate o quadro LIM do bruto) + minha decupagem v2 depois,
com cortes novos e bordas 'rente' (regra.py). Gera cutout_v4.txt e relatorio."""
import re, sys
import xml.etree.ElementTree as ET
import numpy as np
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # regra.py fica nesta pasta
import regra
from regra import DB, novo_fim, novo_ini, N
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
XML = os.environ.get("XML_DECUPADO") or os.path.join(os.path.expanduser("~"), "Desktop", "EDITAR", "12-12 Tevis", "12-12 Tevis_decupado.xml")
FPS = 60
LIM = 75815
# cortes novos / corrigidos (segundos do bruto) -> viram quadros
CORTES = [(1404.9, 1406.0333),   # "Bem." solto antes de "Bem que sabia"
          (1568.4, 1570.6333),   # sobra "ali..." da 1a tentativa de "O que que houve ali"
          (2023.5, 2027.8)]      # sobra "...maior" da 1a tentativa de "Acabei de pegar"
CORTES = [(round(a * FPS), round(b * FPS)) for a, b in CORTES]

his = [[float(x) for x in l.split(',')] for l in open(S + r"\editor2_v.csv", encoding="utf-8-sig") if l.strip()]
parte1 = [(round(c[2] * FPS), round(c[3] * FPS)) for c in his if round(c[3] * FPS) <= LIM]
root = ET.parse(XML).getroot()
mine = [(int(ci.find('in').text), int(ci.find('out').text)) for ci in root.find('.//video/track').findall('clipitem')]
parte2 = [s for s in mine if s[0] >= LIM]

def tirar(segs, cortes):
    out = []
    for s, e in segs:
        pedacos = [(s, e)]
        for a, b in cortes:
            novo = []
            for x, y in pedacos:
                if b <= x or a >= y:
                    novo.append((x, y)); continue
                if x < a: novo.append((x, a))
                if b < y: novo.append((b, y))
            pedacos = novo
        out += [p for p in pedacos if p[1] - p[0] >= 3]
    return out
parte2 = tirar(parte2, CORTES)

# palavras do whisper
txt = open(S + r"\a1.srt", encoding="utf-8-sig").read()
ws = []
for b in txt.strip().split("\n\n"):
    l = b.split("\n")
    g = [int(x) for x in re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", l[1]).groups()]
    ws.append(((g[0]*3600+g[1]*60+g[2])*FPS + g[3]*FPS//1000, (g[4]*3600+g[5]*60+g[6])*FPS + g[7]*FPS//1000, " ".join(l[2:])))

# bordas rente
novos = []
for s, e in parte2:
    ns, ne = novo_ini(s), novo_fim(e)
    if ne - ns < 4:
        ns, ne = s, e
    novos.append([ns, ne])
# nao deixar encostar/cruzar: se a pausa ficou < 9 quadros (0,15 s), junta
j = [novos[0]]
for s, e in novos[1:]:
    if s - j[-1][1] < 9:
        j[-1][1] = max(j[-1][1], e)
    else:
        j.append([s, e])
parte2b = [tuple(x) for x in j]

def tc(f): return "%d:%02d:%02d" % (f // 3600, f // 60 % 60, f % 60)
print("ALERTAS:")
# trechos sem palavra (barulho?)
for s, e in parte2b:
    pal = [w for w in ws if w[1] > s and w[0] < e and DB[max(w[0], s):min(w[1], e)].max(initial=-99) > -40]
    if not pal:
        print("  SEM PALAVRA bruto %s-%s (%.2fs) max %.0f dB" % (tc(s), tc(e), (e - s) / FPS, DB[s:e].max()))
# voz forte logo depois do fim (palavra cortada, tipo 'maca-co')
for i, (s, e) in enumerate(parte2b):
    nxt = parte2b[i + 1][0] if i + 1 < len(parte2b) else N
    fim_busca = min(e + 18, nxt)
    burst = [f for f in range(e, fim_busca) if DB[f] >= -30]
    if len(burst) >= 3:
        w = [x[2] for x in ws if x[0] < burst[-1] and x[1] > e - 6]
        print("  VOZ DEPOIS DO FIM bruto %s (%d quadros >=-30 em 0,3 s) palavras: %s" % (tc(e), len(burst), " ".join(w)))

keep = parte1 + parte2b
for a, b in zip(keep, keep[1:]):
    assert a[1] <= b[0], (a, b)
cut = []
pos = 0
for s, e in keep:
    if s > pos: cut.append("%.4fsec,%.4fsec" % (pos / FPS, s / FPS) if pos else "0,%.4fsec" % (s / FPS))
    pos = e
cut.append("%.4fsec,end" % (pos / FPS))
open(S + r"\cutout_v4.txt", "w", encoding="utf-8").write(" ".join(cut))
open(S + r"\keep_v4.txt", "w", encoding="utf-8").write("\n".join("%d,%d" % k for k in keep))
dur1 = sum(e - s for s, e in parte1) / FPS
d_old = sum(e - s for s, e in [x for x in mine if x[0] >= LIM]) / FPS
d_new = sum(e - s for s, e in parte2b) / FPS
print("parte 1 (editor 2): %d trechos, %.2f s" % (len(parte1), dur1))
print("parte 2: antes %.2f s -> agora %.2f s (%d trechos)" % (d_old, d_new, len(parte2b)))
print("total: %.2f s = %d:%05.2f" % (dur1 + d_new, (dur1 + d_new) // 60, (dur1 + d_new) % 60))
d = [(a2 - a1, b2 - b1) for (a1, b1), (a2, b2) in zip(parte2, novos)]
print("bordas mudadas: comeco media %.1f q, fim media %.1f q" % (np.mean([x[0] for x in d]), np.mean([x[1] for x in d])))
