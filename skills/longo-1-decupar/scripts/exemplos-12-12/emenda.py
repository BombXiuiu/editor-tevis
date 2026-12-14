# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Palavras + volume quadro a quadro (a cada 2 quadros) numa janela do bruto. Uso: emenda.py ini-fim ..."""
import sys, re, subprocess
import numpy as np
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + r"\a1.m4a", "-ac", "1", "-ar", "48000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
N = len(a) // 800
DB = 20 * np.log10(np.maximum(np.sqrt(np.mean(a[:N*800].reshape(N, 800) ** 2, axis=1)), 1e-6))
txt = open(S + r"\a1.srt", encoding="utf-8-sig").read()
ws = []
for b in txt.strip().split("\n\n"):
    l = b.split("\n")
    g = [int(x) for x in re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", l[1]).groups()]
    ws.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000, " ".join(l[2:])))
for w in sys.argv[1:]:
    s, e = (float(x) for x in w.split("-"))
    print("=== %s" % w)
    print("  " + " ".join("[%.2f-%.2f]%s" % x for x in ws if x[1] > s and x[0] < e))
    f0, f1 = int(s * 60), int(e * 60)
    line = []
    for f in range(f0, f1, 2):
        line.append("%.2f:%.0f" % (f / 60, max(DB[f], DB[f + 1])))
    for i in range(0, len(line), 16):
        print("   " + " ".join(line[i:i + 16]))
