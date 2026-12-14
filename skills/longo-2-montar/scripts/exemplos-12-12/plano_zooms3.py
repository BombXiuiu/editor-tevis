# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
# Plano v3 (12-12 Tevis): revisao 2 do editor 2 (1:20-1:39). Refaz de 1:39:32 (clipe 28) em diante.
# Novidades: zoom em 2 tempos nos baloes longos, webcam rapido "spamavel" (parada -> rapido -> inteira),
# webcam entrando pela esquerda por cima de trecho longo so de jogo.
import json, re
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plano_zooms2.py"), encoding="utf-8").read().split("def tc(f)")[0])
K0 = 28  # primeiro clipe a refazer (99,533 s = 5972 quadros)

# palavras em quadros da timeline
segs = []; pos = 0
for a, b in keep: segs.append((a, b, pos)); pos += b - a
def tlf(sec):
    f = sec * 60
    for a, b, p in segs:
        if a - 3 <= f <= b + 3: return p + min(max(f - a, 0), b - a)
    return None
W = []
txt = open(S + r"\a1.srt", encoding="utf-8").read()
for m in re.finditer(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\s*\n(.+)", txt):
    g = list(map(int, m.groups()[:8]))
    t0 = g[0]*3600+g[1]*60+g[2]+g[3]/1000; t1 = g[4]*3600+g[5]*60+g[6]+g[7]/1000
    a, b = tlf(t0), tlf(t1)
    if a is not None and b is not None: W.append((a, b, m.group(9).strip()))

def ponto_split(f0, f1, palavra=None):
    ws = [w for w in W if f0 <= w[0] < f1]
    if palavra:
        for w in ws:
            if w[2].lower().startswith(palavra): return int(w[0]) - 2
    d = f1 - f0; best = None
    for x, y in zip(ws, ws[1:]):
        if not (f0 + 0.35 * d <= y[0] <= f0 + 0.7 * d) or f1 - y[0] < 90: continue
        nota = (y[0] - x[1]) + (30 if re.search(r"[.?!,]$", x[2]) else 0)
        if best is None or nota > best[0]: best = (nota, int(y[0]) - 2)
    return best[1] if best else None

def keys_tempo2(dur, s0, c, t1=0.383):
    """2o tempo (editor 2, 1:23:23): do valor atual, rapido ate x1,565 em 0,38 s, depois devagar ate x1,665"""
    ks = []
    for t in amostras(dur, rapido=t1 + 0.3, p1=1 / 30, p2=0.2):
        if t <= t1: s = lerp(s0, s0 * 1.565, bez(t / t1))
        else: s = lerp(s0 * 1.565, s0 * 1.665, bez((t - t1) / (dur - t1)))
        px, py = pos_center(clamp_fc(c, s), s)
        ks.append([t, round(s * 100, 2), round(px, 5), round(py, 5)])
    return ks

def keys_slide(dur):  # webcam entra da esquerda em 0,4 s (posicao do preset parado)
    return [[t, 53.0, round(lerp(-0.20, WP[0], bez(min(t, 0.4) / 0.4)), 5), WP[1]] for t in amostras(dur, rapido=0.6, p1=1 / 30, p2=0.5)]

SLIDE = {30: None, 215: "quase"}
C2 = {48: (0, -0.05), 56: (-0.06, -0.04), 124: (0, -0.05), 151: (0.03, -0.04), 160: (0, -0.04)}  # ajuste do 2o tempo (balao/cabecas cortados em cima)  # clipe: palavra onde a webcam entra (None = no comeco do clipe)

plano = []; lin = []
def tc(f): return "00:%02d:%02d:%02d" % (f // 3600, (f // 60) % 60, f % 60)
def add(tipo, f0, f1, faixa, esconde, ks, txt, canto=False):
    plano.append(dict(tipo=tipo, f0=f0, f1=f1, faixa=faixa, esconde=esconde, keys=ks, canto=canto))
    lin.append("%s %-6s %5.2fs  %s->%s  %s" % (tc(f0), tipo, (f1 - f0) / 60, ks[0][1], ks[-1][1], txt))

for tipo, i, j, prm, txt in Z:
    if i < K0: continue
    f0, f1 = ini[i], fim[j]; dur = (f1 - f0) / 60
    if tipo == 'cam': add('cam', f0, f1, 'w', False, keys_cam(dur, prm), txt); continue
    if tipo == 'dest': add('dest', f0, f1, 'g', False, keys_dest(dur, prm), txt); continue
    if tipo == 'din': add('din', f0, f1, 'g', True, keys_dinheiro(dur), txt); continue
    if tipo == 'botao': add('botao', f0, f1, 'g', True, keys_botao(dur, prm), txt); continue
    sp = None
    if tipo == 'leg' and dur >= 4.0: sp = ponto_split(f0, f1, SLIDE.get(i) if i in SLIDE else None)
    full = keys_suave(dur, prm)
    if sp:
        d1 = (sp - f0) / 60
        k1 = [k for k in full if k[0] < d1] + [[round(d1 - 1 / 60, 4)] + [None] * 3]
        s_at = 1.40 + 0.17 * bez(d1 / dur); fc = clamp_fc(prm, 1.40)
        k1[-1] = [k1[-1][0], round(s_at * 100, 2)] + [round(v, 5) for v in pos_center(fc, s_at)]
        add('leg1', f0, sp, 'g', True, k1, txt)
        add('leg2', sp, f1, 'g', True, keys_tempo2((f1 - sp) / 60, s_at, (prm[0] + C2.get(i, (0, 0))[0], prm[1] + C2.get(i, (0, 0))[1])), txt + " (2o tempo)")
        plano[-1]['k'] = i
    else:
        add(tipo, f0, f1, 'g', True, full, txt)
    if i in SLIDE:
        fs = sp if SLIDE[i] else f0
        add('slide', fs, f1, 'w', False, keys_slide((f1 - fs) / 60), txt + " (webcam entra)", canto=True)

# webcam rapido "spamavel": nos pedacos com webcam no canto, parada -> rapido (alternando); antes de webcam inteira, rapido
cobre = [(p['f0'], p['f1']) for p in plano if p['esconde'] or p['tipo'] in ('cam', 'dest')]
vis = [k for k in range(K0, len(ini)) if not any(a < fim[k] and ini[k] < b for a, b in cobre)]
fal = {}
for l in open(S + r"\falas_tl.txt", encoding="utf-8"):
    m = re.match(r"\s*(\d+) \S+\s+([\d.]+)s \| (.*)", l)
    if m: fal[int(m.group(1))] = m.group(3)
camini = set(p['f0'] for p in plano if p['tipo'] == 'cam')
rap = set(); prev = None
for k in vis:
    d = (fim[k] - ini[k]) / 60
    falando = len(fal.get(k, "").split()) >= 2
    antes_cam = fim[k] in camini
    if falando and d >= 0.9 and (antes_cam or prev != k - 1):
        if antes_cam and (k - 1) in rap: rap.discard(k - 1)
        rap.add(k); prev = k
RAP = []
for k in sorted(rap):
    sh = (k == 76)
    RAP.append(dict(f0=ini[k], f1=fim[k], shake=sh, keys=keys_rapido((fim[k] - ini[k]) / 60)))
    lin.append("%s wcam   %5.2fs  53->59%s  %s" % (tc(ini[k]), (fim[k] - ini[k]) / 60, " +shake" if sh else "", fal.get(k, "")[:50]))
open(S + r"\plano_zooms3.js", "w", encoding="utf-8").write("var PLANO=" + json.dumps(plano) + ";var RAP=" + json.dumps(RAP) + ";")
open(S + r"\plano_zooms3.txt", "w", encoding="utf-8").write("\n".join(sorted(lin)))
from collections import Counter
print(len(plano), dict(Counter(p['tipo'] for p in plano)), "| webcam visivel", len(vis), "rapido", len(RAP))
for l in sorted(lin):
    if 'leg2' in l or 'slide' in l: print(l)
