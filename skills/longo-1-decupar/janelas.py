"""Mostra palavras (tempo + volume RMS em dB) em janelas de tempo. Uso: janelas.py srt audio ini-fim ini-fim ..."""
import re
import subprocess
import sys

import numpy as np

srt, audio = sys.argv[1], sys.argv[2]
wins = [tuple(float(x) for x in w.split("-")) for w in sys.argv[3:]]

def t(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

words = [(t(a), t(b), w.strip()) for a, b, w in
         re.findall(r"(\S+) --> (\S+)\n(.+)", open(srt, encoding="utf-8").read())]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)

def db(s, e):
    seg = a[int(s * 16000):max(int(e * 16000), int(s * 16000) + 160)]
    r = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0
    return 20 * np.log10(r) if r > 0 else -99

for s0, e0 in wins:
    print(f"--- {int(s0//60):02}:{s0%60:05.2f} ---")
    print("  ".join(f"{w[2]}[{w[0]:.2f}-{w[1]:.2f}|{db(w[0], w[1]):.0f}]"
                    for w in words if w[1] > s0 and w[0] < e0))
