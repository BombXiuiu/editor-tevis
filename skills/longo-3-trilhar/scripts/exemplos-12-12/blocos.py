import sys
p, t0, passo = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
ws = []
for l in open(p, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 3:
        ws.append((float(f[0]), f[2]))
cur, txt = None, []
for t, w in ws:
    if t < t0:
        continue
    b = int((t - t0) // passo)
    if b != cur:
        if txt:
            s = t0 + cur * passo
            print('%d:%02d %s' % (s // 60, s % 60, ' '.join(txt)))
        cur, txt = b, []
    txt.append(w)
if txt:
    s = t0 + cur * passo
    print('%d:%02d %s' % (s // 60, s % 60, ' '.join(txt)))
