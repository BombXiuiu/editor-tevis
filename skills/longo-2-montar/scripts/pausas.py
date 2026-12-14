"""Pausas de voz >= 0,4 s que sobraram, ja mapeadas para a timeline (corte = pausa - 0,12 s de cada lado).
Uso: python -I pausas.py <midia_fonte> <map.csv V1 "start,end,in"> [inicio_s]
Imprime so a lista de cortes sugeridos (para ripple_remove_timeline_ranges)."""
import sys, re, subprocess

src, mp = sys.argv[1], sys.argv[2]
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
clips = [tuple(map(float, l.split(","))) for l in open(mp, encoding="utf-8-sig") if l.strip()]
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af",
                    "highpass=f=200,lowpass=f=3500,silencedetect=noise=-30dB:d=0.4", "-f", "null", "-"],
                   capture_output=True, text=True, errors="ignore").stderr


def tl(x):
    for s, e, i in clips:
        if i <= x <= i + (e - s):
            return s + x - i


out = []
for m in re.finditer(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", r):
    e = float(m.group(1)); s = e - float(m.group(2)); a, b = tl(s), tl(e)
    if a is None or b is None or a < T0: continue
    if b - a - 0.24 >= 0.2: out.append((round(a + 0.12, 2), round(b - 0.12, 2)))
print(len(out), "pausas,", round(sum(b - a for a, b in out), 2), "s:", out)
