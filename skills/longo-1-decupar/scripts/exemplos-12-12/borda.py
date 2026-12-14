# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Mostra o volume quadro a quadro (60 fps) em volta de um corte da timeline do editor 2.
Uso: borda.py HH:MM:SS:FF ..."""
import sys, subprocess
import numpy as np
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + r"\a1.m4a", "-ac", "1", "-ar", "48000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
his = [[float(x) for x in l.split(',')] for l in open(S + r"\editor2_v.csv", encoding="utf-8-sig") if l.strip()]
def db(t):
    i = int(t * 48000); r = float(np.sqrt(np.mean(a[i:i + 800] ** 2)))
    return 20 * np.log10(r) if r > 0 else -99
def show(t0, t1, mark):
    out = []
    t = t0
    while t < t1:
        m = "|" if abs(t - mark) < 1 / 120 else ""
        out.append("%s%.0f" % (m, db(t)))
        t += 1 / 60
    return " ".join(out)
for arg in sys.argv[1:]:
    h, m, s, f = (int(x) for x in arg.split(':'))
    tl = h * 3600 + m * 60 + s + f / 60
    for i, c in enumerate(his):
        if c[0] - 1e-6 <= tl < c[1]:
            break
    c = his[i]; nxt = his[i + 1] if i + 1 < len(his) else None
    print("== %s : clipe %d  bruto %.3f-%.3f (tl %.3f-%.3f)" % (arg, i, c[2], c[3], c[0], c[1]))
    print("  FIM deste clipe (bruto %.3f), 20 quadros antes e 15 depois:" % c[3])
    print("   ", show(c[3] - 20 / 60, c[3] + 15 / 60, c[3]))
    if nxt:
        print("  COMECO do proximo (bruto %.3f), 15 antes e 15 depois:" % nxt[2])
        print("   ", show(nxt[2] - 15 / 60, nxt[2] + 15 / 60, nxt[2]))
    print("  COMECO deste (bruto %.3f):" % c[2])
    print("   ", show(c[2] - 15 / 60, c[2] + 15 / 60, c[2]))
