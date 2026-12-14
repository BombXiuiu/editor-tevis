"""Biblioteca de situações do cérebro (Obsidian: Editor\\4 Situações).

Uso:
  python situacoes.py conferir [pasta_situacoes] [pasta_arquivos]
      Confere a biblioteca. Sai com 0 se está tudo certo e 1 se achou problema (imprime cada um).
  python situacoes.py sugerir <words_tl.tsv> [pasta_situacoes]
      Lista os momentos da transcrição (tempo<TAB>fim<TAB>palavra) que caem em alguma situação.

Só lê arquivos: nunca altera fichas, projeto ou gravações.
"""
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_PADRAO = os.path.join(os.path.dirname(AQUI), "4 Situações")
ARQ_PADRAO = os.path.join(os.path.expanduser("~"), "Desktop", "Arquivos")
INDICE = "Situações.md"
SECOES = ["Contexto", "Como reconhecer", "Edição", "Alternativas", "Gatilhos", "Sons", "Casos"]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip() + " "


def ler(caminho):
    with open(caminho, encoding="utf-8-sig") as f:
        t = f.read()
    sec, atual = {}, None
    for linha in t.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", linha)
        if m:
            atual = m.group(1)
            sec[atual] = []
        elif atual:
            sec[atual].append(linha)
    est = re.search(r"^estado:\s*(\S+)", t, re.M)
    gat = re.findall(r'"([^"]+)"', "\n".join(sec.get("Gatilhos", [])))
    sons_txt = " ".join(sec.get("Sons", [])).strip()
    sons = [] if not sons_txt or sons_txt.startswith("(") else [s.strip() for s in sons_txt.split(",") if s.strip()]
    casos = []
    for linha in sec.get("Casos", []):
        cel = [c.strip() for c in linha.strip().strip("|").split("|")]
        if len(cel) >= 3 and cel[0] and cel[0] != "fala" and not set(cel[0]) <= set("-: "):
            casos.append(cel)
    return dict(nome=os.path.splitext(os.path.basename(caminho))[0], texto=t, secoes=sec,
                estado=est.group(1) if est else None, gatilhos=gat, sons=sons, casos=casos)


def cai_em(fala, sits):
    f = norm(fala)
    return [s["nome"] for s in sits if any(norm(g) in f for g in s["gatilhos"])]


def conferir(pasta, arquivos):
    erros = []
    fichas = sorted(x for x in os.listdir(pasta) if x.endswith(".md") and x != INDICE)
    sits = [ler(os.path.join(pasta, x)) for x in fichas]
    with open(os.path.join(pasta, INDICE), encoding="utf-8-sig") as f:
        idx = f.read()
    links = set(re.findall(r"\[\[([^\]|#]+)", idx.split("## Situações", 1)[-1]))
    nomes = {s["nome"] for s in sits}
    for n in sorted(nomes - links):
        erros.append("'%s' existe mas não está no índice (Situações.md)" % n)
    for n in sorted(links - nomes):
        erros.append("o índice cita '%s', que não tem ficha" % n)
    sons_disco = set()
    for raiz, _, arqs in os.walk(arquivos):
        for a in arqs:
            sons_disco.add(norm(os.path.splitext(a)[0]))
    for s in sits:
        for sec in SECOES:
            if sec not in s["secoes"]:
                erros.append("%s: falta a parte '## %s'" % (s["nome"], sec))
        if s["estado"] not in ("ativa", "proposta"):
            erros.append("%s: estado tem que ser 'ativa' ou 'proposta' (está %r)" % (s["nome"], s["estado"]))
        if not s["gatilhos"]:
            erros.append("%s: sem gatilhos" % s["nome"])
        if s["estado"] == "ativa" and not s["casos"]:
            erros.append("%s: está ativa mas não tem nenhum caso aprovado" % s["nome"])
        for som in s["sons"]:
            if norm(som) not in sons_disco:
                erros.append("%s: o som '%s' não existe em Arquivos" % (s["nome"], som))
        for c in s["casos"]:
            onde = cai_em(c[0], sits)
            if s["nome"] not in onde:
                erros.append("%s: o caso \"%s\" (%s) não dispara a própria situação" % (s["nome"], c[0], c[1]))
            outras = [o for o in onde if o != s["nome"]]
            if outras:
                erros.append("%s: o caso \"%s\" (%s) também cai em %s (conflito)" % (s["nome"], c[0], c[1], ", ".join(outras)))
    desc = os.path.join(pasta, "_descartadas")
    if os.path.isdir(desc):
        for x in os.listdir(desc):
            if x.endswith(".md"):
                with open(os.path.join(desc, x), encoding="utf-8-sig") as f:
                    if not re.search(r"^motivo:\s*\S", f.read(), re.M):
                        erros.append("descartada '%s' sem 'motivo:'" % x[:-3])
    ativas = sum(1 for s in sits if s["estado"] == "ativa")
    ncasos = sum(len(s["casos"]) for s in sits)
    print("Situações: %d (%d ativas, %d propostas) · casos aprovados: %d" % (len(sits), ativas, len(sits) - ativas, ncasos))
    for e in erros:
        print("  FALHA: " + e)
    return 1 if erros else 0


def sugerir(words, pasta):
    fichas = [x for x in os.listdir(pasta) if x.endswith(".md") and x != INDICE]
    sits = [ler(os.path.join(pasta, x)) for x in fichas]
    W = []
    with open(words, encoding="utf-8") as f:
        for linha in f:
            p = linha.rstrip("\r\n").split("\t")
            if len(p) >= 3:
                W.append((float(p[0]), p[2]))
    for s in sits:
        for g in s["gatilhos"]:
            gw = norm(g).split()
            for i in range(len(W) - len(gw) + 1):
                if [norm(w).strip() for _, w in W[i:i + len(gw)]] == gw:
                    t = W[i][0]
                    print("%02d:%05.2f\t%s\t\"%s\"" % (t // 60, t % 60, s["nome"], g))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("conferir", "sugerir"):
        print(__doc__)
        sys.exit(2)
    if a[0] == "conferir":
        sys.exit(conferir(a[1] if len(a) > 1 else PASTA_PADRAO, a[2] if len(a) > 2 else ARQ_PADRAO))
    sugerir(a[1], a[2] if len(a) > 2 else PASTA_PADRAO)
