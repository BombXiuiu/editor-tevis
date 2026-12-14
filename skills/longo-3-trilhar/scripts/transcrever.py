"""Transcreve um áudio localmente com faster-whisper e imprime linhas curtas 'mm:ss texto'.
Uso: python transcrever.py arquivo.wav [modelo]"""
import sys
from faster_whisper import WhisperModel

path = sys.argv[1]
model = WhisperModel(sys.argv[2] if len(sys.argv) > 2 else "small", device="cpu", compute_type="int8")
import soundfile as sf, soxr, numpy as np
y, sr = sf.read(path, dtype="float32", always_2d=True)
y = soxr.resample(y.mean(axis=1), sr, 16000).astype(np.float32)
segs, _ = model.transcribe(y, language="pt", vad_filter=True, word_timestamps=True)
out, words = [], []
for s in segs:
    m, sec = divmod(s.start, 60)
    out.append(f"{int(m)}:{sec:05.2f} {s.text.strip()}")
    words += [f"{w.start:.2f}\t{w.end:.2f}\t{w.word.strip()}" for w in (s.words or [])]
txt = "\n".join(out)
base = path.rsplit(".", 1)[0]
with open(base + ".txt", "w", encoding="utf-8") as f:
    f.write(txt)
# palavra a palavra (segundos): para achar "certo"/"errado", frases do zoom e pausas
with open(base + ".words.tsv", "w", encoding="utf-8") as f:
    f.write("\n".join(words))
print(txt)
