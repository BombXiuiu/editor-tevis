# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
import sys, re, subprocess, math
import xml.etree.ElementTree as ET
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
XML = os.environ.get("XML_DECUPADO") or os.path.join(os.path.expanduser("~"), "Desktop", "EDITAR", "12-12 Tevis", "12-12 Tevis_decupado.xml")
FPS = 60

def tc(sec):
    f = round(sec * FPS)
    return "%02d:%02d:%02d:%02d" % (f // 216000, f // 3600 % 60, f // 60 % 60, f % 60)

# minha versao (v2): segmentos do bruto pelo video track
root = ET.parse(XML).getroot()
mine = []
vt = root.find('.//video/track')
for ci in vt.findall('clipitem'):
    mine.append((int(ci.find('in').text) / FPS, int(ci.find('out').text) / FPS))
his = []
for ln in open(S + r"\editor2_v.csv", encoding="utf-8-sig"):
    p = [float(x) for x in ln.strip().split(',')]
    his.append((p[0], p[1], p[2], p[3]))

def to_set(segs):
    return [(round(a * FPS), round(b * FPS)) for a, b in segs]
M = to_set(mine)
H = to_set([(h[2], h[3]) for h in his])
# mapa bruto->timeline dele
def tl_dele(src_f):
    for h in his:
        a, b = round(h[2] * FPS), round(h[3] * FPS)
        if a <= src_f <= b:
            return h[0] + (src_f - a) / FPS
    # proximo
    best = None
    for h in his:
        if round(h[2] * FPS) >= src_f:
            return h[0]
    return his[-1][1]

LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9  # frame bruto limite
# diferenca por frame: conjunto de frames mantidos
def frames(S_):
    s = set()
    for a, b in S_:
        s.update(range(a, b))
    return s
fm, fh = frames(M), frames(H)
removed = sorted(f for f in fm - fh if f < LIM)   # eu mantive, ele tirou
added = sorted(f for f in fh - fm if f < LIM)     # ele colocou de volta
def runs(fs):
    out = []
    for f in fs:
        if out and f == out[-1][1]:
            out[-1][1] = f + 1
        else:
            out.append([f, f + 1])
    return out
print("ELE TIROU (eu tinha deixado):")
for a, b in runs(removed):
    print("  tl %s  bruto %.3f-%.3f  %d quadros" % (tc(tl_dele(a)), a / FPS, b / FPS, b - a))
print("ELE COLOCOU DE VOLTA (eu tinha cortado):")
for a, b in runs(added):
    print("  tl %s  bruto %.3f-%.3f  %d quadros" % (tc(tl_dele(a)), a / FPS, b / FPS, b - a))
