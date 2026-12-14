"""Gera Canvas do Obsidian a partir do cérebro (para o editor VER; nada aqui é regra).

  python -I canvas_cerebro.py situacoes [--saida <arquivo.canvas>]
      Mapa situação → edição → sons, lido das notas de "4 Situações" (situacoes.py).
      Padrão: "Mapa situação-edição-som.canvas" na raiz do cérebro.
  python -I canvas_cerebro.py projeto <ficha.md> [--regua <regua.json>] [--saida <arquivo.canvas>]
      Um cartão por minuto do vídeo: quantos zooms, presets, SFX e músicas + começo da fala.
      Com --regua: verde = minuto cheio como o vídeo modelo; amarelo = algum tipo abaixo de 40% da mediana dele.
      Padrão: "<ficha>.canvas" ao lado da ficha.

Gera de novo do zero toda vez (pode apagar o .canvas e rodar outra vez). Sai 0 se gerou, 2 se não achou a entrada.
"""
import json
import os
import re
import sys
import zlib

AQUI = os.path.dirname(os.path.abspath(__file__))
CEREBRO = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
TIPOS = ["zoom", "preset", "sfx", "musica"]


def nid(*partes):
    """ID estável de 16 hex (o mesmo conteúdo gera o mesmo id)."""
    s = "|".join(str(p) for p in partes).encode("utf-8")
    return "%08x%08x" % (zlib.crc32(s), zlib.crc32(s[::-1] + b"#"))


def texto(i, x, y, w, h, t, cor=None):
    n = {"id": i, "type": "text", "x": x, "y": y, "width": w, "height": h, "text": t}
    if cor:
        n["color"] = cor
    return n


def aresta(a, b, rotulo=None):
    e = {"id": nid("e", a, b), "fromNode": a, "fromSide": "right", "toNode": b, "toSide": "left", "toEnd": "arrow"}
    if rotulo:
        e["label"] = rotulo
    return e


def curto(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def gravar(caminho, nos, arestas):
    ids = [n["id"] for n in nos] + [e["id"] for e in arestas]
    assert len(ids) == len(set(ids)), "id repetido no canvas"
    validos = {n["id"] for n in nos}
    assert all(e["fromNode"] in validos and e["toNode"] in validos for e in arestas), "aresta sem nó"
    with open(caminho, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"nodes": nos, "edges": arestas}, f, ensure_ascii=False, indent="\t")
    print("OK: %s (%d cartões, %d setas)" % (caminho, len(nos), len(arestas)))


def situacoes(saida):
    import situacoes as S
    pasta = os.path.join(CEREBRO, "4 Situações")
    if not os.path.isdir(pasta):
        print("NAO ACHEI: %s" % pasta)
        return 2
    fichas = sorted(x for x in os.listdir(pasta) if x.endswith(".md") and x != S.INDICE)
    nos, ars = [], []
    nos.append(texto(nid("titulo"), 0, -260, 1180, 200,
                     "# Mapa: situação → edição → som\nGerado de [[Situações]] por `_ferramentas\\canvas_cerebro.py`. "
                     "Não edite aqui: mude a nota da situação e gere de novo.\n"
                     "🟩 ativa (já tem caso aprovado) · 🟨 proposta (ainda sem caso)", "6"))
    y = 0
    for f in fichas:
        s = S.ler(os.path.join(pasta, f))
        cor = "4" if s["estado"] == "ativa" else "3"
        edic = curto(" ".join(s["secoes"].get("Edição", [])), 420)
        sons = ", ".join(s["sons"]) if s["sons"] else "(nenhum)"
        gat = ", ".join('"%s"' % g for g in s["gatilhos"][:6]) or "(sem gatilhos)"
        a = texto(nid("s", s["nome"]), 0, y, 340, 220,
                  "## [[%s]]\n**%s** · %d caso(s)\nGatilhos: %s" % (s["nome"], s["estado"], len(s["casos"]), gat), cor)
        b = texto(nid("e", s["nome"]), 420, y, 480, 220, "### Edição\n" + edic)
        c = texto(nid("o", s["nome"]), 980, y, 200, 220, "### Sons\n" + sons)
        nos += [a, b, c]
        ars += [aresta(a["id"], b["id"]), aresta(b["id"], c["id"])]
        y += 280
    gravar(saida, nos, ars)
    return 0


def contar_ficha(caminho):
    """Lê a ficha: {minuto: {tipo: n}} e {minuto: fala}."""
    cont, fala = {}, {}
    bloco = None
    with open(caminho, encoding="utf-8-sig") as f:
        for linha in f:
            m = re.match(r"^## (\d+):(\d+(?:\.\d+)?)\s*$", linha)
            if m:
                bloco = int(m.group(1))
                continue
            if bloco is not None and linha.startswith("> "):
                fala[bloco] = (fala.get(bloco, "") + " " + linha[2:].strip()).strip()
                continue
            m = re.match(r"^- (\d+):(\d+(?:\.\d+)?) (ZOOM|PRESET|SFX|MUSICA) ", linha)
            if m:
                mi = int(m.group(1))
                d = cont.setdefault(mi, dict.fromkeys(TIPOS, 0))
                d[m.group(3).lower()] += 1
    return cont, fala


def janela(cont, mi, ultimo, t):
    """Soma de 2 minutos (este + o próximo; no último, o anterior + este)."""
    par = mi + 1 if mi < ultimo else mi - 1
    return cont.get(mi, {}).get(t, 0) + cont.get(par, {}).get(t, 0)


def projeto(ficha, regua, saida):
    if not os.path.isfile(ficha):
        print("NAO ACHEI: %s" % ficha)
        return 2
    cont, fala = contar_ficha(ficha)
    if not cont and not fala:
        print("FICHA SEM BLOCOS: %s" % ficha)
        return 2
    lim, ini = None, 0.0
    if regua:
        with open(regua, encoding="utf-8") as f:
            R = json.load(f)
        lim = {t: 0.4 * R["mediana"][t] for t in TIPOS}
        ini = float(R.get("ini", 0))
    nome = os.path.splitext(os.path.basename(ficha))[0]
    nos, ars = [], []
    nos.append(texto(nid("titulo", nome), 0, -300, 1940, 240,
                     "# %s: edição minuto a minuto\nFicha: [[%s]] · gerado por `_ferramentas\\canvas_cerebro.py`.\n"
                     "Cada cartão = 1 minuto: zoom · preset · SFX · música, e o começo da fala.\n"
                     "%s" % (nome, nome, "🟩 cheio como o vídeo modelo · 🟨 algum tipo abaixo de 40% da mediana dele · "
                                        "⬜ trecho antes da régua (gancho)" if lim else ""), "6"))
    ultimo = max(list(cont) + list(fala))
    ant = None
    for mi in range(0, ultimo + 1):
        d = cont.get(mi, dict.fromkeys(TIPOS, 0))
        cor = None
        if lim:
            if (mi + 1) * 60 <= ini:
                cor = None
            elif all(janela(cont, mi, ultimo, t) >= 2 * lim[t] for t in TIPOS):  # janela de 2 min, como densidade.py
                cor = "4"
            else:
                cor = "3"
        linha = "zoom %d · preset %d · sfx %d · música %d" % tuple(d[t] for t in TIPOS)
        x, y = (mi % 5) * 400, (mi // 5) * 300
        n = texto(nid("m", nome, mi), x, y, 360, 240,
                  "## %d:00–%d:00\n**%s**\n\n> %s" % (mi, mi + 1, linha, curto(fala.get(mi, "(sem fala)"), 160)), cor)
        nos.append(n)
        if ant:
            ars.append(aresta(ant, n["id"]))
        ant = n["id"]
    gravar(saida, nos, ars)
    return 0


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    def opt(nome):
        return argv[argv.index(nome) + 1] if nome in argv else None
    if argv[0] == "situacoes":
        return situacoes(opt("--saida") or os.path.join(CEREBRO, "Mapa situação-edição-som.canvas"))
    if argv[0] == "projeto" and len(argv) > 1:
        ficha = argv[1]
        return projeto(ficha, opt("--regua"), opt("--saida") or os.path.splitext(ficha)[0] + ".canvas")
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
