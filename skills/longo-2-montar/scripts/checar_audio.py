"""Confere clipping e trechos altos de um WAV exportado, imprimindo so o que tem problema.
Uso: python -I checar_audio.py <wav> [inicio_s] [fim_s] [limite_db=-15]"""
import sys, wave
import numpy as np

w = wave.open(sys.argv[1]); sr = w.getframerate(); ch = w.getnchannels(); n = w.getnframes()
a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
b = float(sys.argv[3]) if len(sys.argv) > 3 else n / sr
lim = float(sys.argv[4]) if len(sys.argv) > 4 else -15.0
w.setpos(int(a * sr)); y = np.frombuffer(w.readframes(int((b - a) * sr)), dtype=np.int16).reshape(-1, ch)
pk = np.abs(y).max(axis=1); m = y.astype(float).mean(axis=1); secs = len(pk) // sr


def tc(s):
    f = round(s * 60); S = f // 60
    return f"{S // 3600:02d}:{S // 60 % 60:02d}:{S % 60:02d}:{f % 60:02d}"


cl = [(a + s, int((pk[s * sr:(s + 1) * sr] >= 32600).sum())) for s in range(secs)]
cl = [(t, c) for t, c in cl if c]
hi = []
for s in range(0, secs - 4, 4):
    seg = m[s * sr:(s + 4) * sr]; d = 20 * np.log10(np.sqrt((seg ** 2).mean()) / 32768 + 1e-9)
    if d > lim: hi.append((a + s, round(d, 1)))
print("clipping:", ", ".join(f"{tc(t)}({c})" for t, c in cl) or "nenhum")
print(f"acima de {lim} dB (janela 4 s):", ", ".join(f"{tc(t)} {d}" for t, d in hi) or "nenhum")
