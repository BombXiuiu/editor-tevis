"""Para cada arquivo: duracao e o 1o instante em que a energia (janela 4 s) chega a 2 dB do maximo
(inicio do trecho cheio/apice). Uso: python apice.py arq1 arq2 ..."""
import sys, subprocess, numpy as np

for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    y = np.frombuffer(raw, dtype=np.float32)
    sec = y[: len(y) // 8000 * 8000].reshape(-1, 8000)
    rms = np.sqrt((sec ** 2).mean(axis=1) + 1e-12)
    w = np.convolve(rms, np.ones(4) / 4, mode="valid")
    db = 20 * np.log10(w + 1e-9)
    mx = db.max()
    first = int(np.argmax(db >= mx - 2))
    name = p.replace("\\", "/").split("/")[-1][:40]
    print(f"{name}\tdur={len(rms)}\tapice={first}s\tinicio_db={db[0]-mx:.1f}")
