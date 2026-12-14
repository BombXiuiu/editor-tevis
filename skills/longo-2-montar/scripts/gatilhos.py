"""Transcricao enxuta para planejar a edicao sem ler tudo: lista so os momentos-gatilho (com receita sugerida)
e um resumo de 1 linha a cada ~15 s para escolher a trilha por mini-momento.
Uso: python -I gatilhos.py <words.tsv> [inicio_s] [fim_s] [--resumo]
words.tsv = "inicio\tfim\tpalavra" no tempo da timeline atual (ver remap.py).
Saida: "HH:MM:SS:FF seg  receita?  ...contexto..."  -> revise, ajuste e monte o plano (exemplo_plano_VIDEO.txt)."""
import sys, re, unicodedata

args = [a for a in sys.argv[1:] if not a.startswith("--")]
RES = "--resumo" in sys.argv
a = float(args[1]) if len(args) > 1 else 0.0
b = float(args[2]) if len(args) > 2 else 1e9


def n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))


W = []
for l in open(args[0], encoding="utf-8-sig"):
    p = l.rstrip("\n").split("\t")
    if len(p) >= 3 and a <= float(p[0]) <= b:
        W.append((float(p[0]), p[2]))
txt = [n(w) for _, w in W]
# padrao -> receita sugerida (a mesma fala pode ter mais de um; revise)
R = [
    (r"olha o tamanho|gigante|caraca|meu deus do ceu|que loucura|olha o tanto|spawnou", "wow/wowf/zoomg"),
    (r"sera que|o que (que )?(sera|vai)|cade", "quest"),
    (r"bilhao|bilhoes|trilhao|milhao|milhoes|quadrilh|paga |pagando|robux|comprei|gastar", "money/zoom apontado"),
    (r"errado|nao vou conseguir|nao da|lascou|acabou|tristeza|me pegou|por que que eu fiz", "errado/womp/fail"),
    (r"certo|consegui|peguei|liberou|desbloque|perfeito|agora sim", "certo/impacto"),
    (r"ultima vez|prometo", "zoomW (gag Robux)/cringe"),
    (r"dia e|horas|minutos", "awk?"),
    (r"ele falou|me deu|recompensa|mandei", "zoom no chat"),
]
out, last = [], -9
for i in range(len(W)):
    win = " ".join(txt[i:i + 6])
    for rx, rec in R:
        if re.match(r"\s*(" + rx + ")", win) and W[i][0] - last > 1.5:
            ctx = " ".join(w for _, w in W[max(0, i - 4):i + 10])
            out.append((W[i][0], rec, ctx)); last = W[i][0]; break


def tc(s):
    f = round(s * 60); S = f // 60
    return f"{S // 3600:02d}:{S // 60 % 60:02d}:{S % 60:02d}:{f % 60:02d}"


for t, rec, ctx in out:
    print(f"{tc(t)} {t:.2f} [{rec}] {ctx}")
if RES:
    print("--- resumo ~15 s ---")
    t0, buf = None, []
    for t, w in W:
        if t0 is None: t0 = t
        buf.append(w)
        if t - t0 >= 15:
            print(f"{t0:.1f} " + " ".join(buf)[:110]); t0, buf = None, []
