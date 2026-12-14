"""Mapa de volume (dB) a cada 30 ms em janelas. Uso: rms.py audio ini-fim ..."""
import subprocess
import sys

import numpy as np

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
H = 480  # 30 ms
for w in sys.argv[2:]:
    s, e = (float(x) for x in w.split("-"))
    out = []
    for i in range(int(s * 16000), int(e * 16000), H):
        r = float(np.sqrt(np.mean(a[i:i + H] ** 2)))
        out.append(f"{i/16000:.2f}:{20*np.log10(r) if r > 0 else -99:.0f}")
    print(f"--- {w} ---\n" + "  ".join(out))
