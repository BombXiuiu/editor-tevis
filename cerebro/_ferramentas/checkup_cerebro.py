"""Check-up do cérebro (só lê; não corrige nada sozinho).

Procura:
  ERRO  link quebrado: [[nota]] que não existe (nas notas e nos Canvas)
  ERRO  Canvas com cartão de arquivo que não existe, ou JSON quebrado
  ERRO  nota sem as propriedades tipo/etapa (corrigir: propriedades.py --aplicar)
  AVISO nota solta: nenhuma nota nem Canvas aponta para ela
  AVISO frase repetida igual em duas notas (pode ser regra morando em dois lugares)
        Frase que vem de um molde (pasta _modelos ou nota com "(molde)" no nome) não conta: é texto de modelo
        copiado em cada nota nova, não regra (editor 2, 13/12/2026: 2 avisos falsos nas notas de Momentos; teste-119).

Uso: python -I checkup_cerebro.py [pasta do cérebro] [--salvar]
--salvar grava o resultado em "0 Claude/Check-up do cérebro.md".
Sai 0 se não há ERRO, 1 se há ERRO, 2 se a pasta não existe.
"""
import json
import os
import re
import sys
import unicodedata
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
PULAR = {".obsidian", ".trash", "_ferramentas"}
SEM_PROPRIEDADE = {"_modelos", "_antigo"}          # moldes e arquivo velho não precisam de tipo/etapa
NUNCA_SOLTA = {"CLAUDE", "Protocolo", "Leia-me", "Check-up do cérebro"}   # portas de entrada e o próprio relatório
SEM_REPETICAO = {"5 Projetos finalizados", "_modelos", "_antigo", "0 Claude"}  # fichas têm fala, não regra


def arquivos(cerebro):
    for raiz, pastas, arqs in os.walk(cerebro):
        pastas[:] = [p for p in pastas if p not in PULAR]
        for a in arqs:
            c = os.path.join(raiz, a)
            yield c, os.path.relpath(c, cerebro).replace("\\", "/")


def sem_codigo(t):
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", t)


def alvos(t):
    """Nomes dos [[links]] (sem #título e sem |apelido)."""
    out = []
    for m in re.finditer(r"!?\[\[([^\]]+)\]\]", sem_codigo(t)):
        alvo = m.group(1).replace("\\|", "|").split("|")[0].split("#")[0].strip()
        if alvo:
            out.append(alvo)
    return out


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def propriedades(t):
    t = t.lstrip("﻿").replace("\r\n", "\n")
    if not t.startswith("---\n") or "\n---" not in t[4:]:
        return {}
    bloco = t[4:t.index("\n---", 4)]
    return dict(re.findall(r"^([\w\-]+):\s*(.*)$", bloco, re.M))


def checar(cerebro):
    erros, avisos = [], []
    todos = list(arquivos(cerebro))
    por_nome, por_caminho = {}, set()
    for c, rel in todos:
        por_caminho.add(rel.lower())
        base = os.path.basename(rel)
        por_nome.setdefault(base.lower(), rel)
        if base.lower().endswith(".md"):
            por_nome.setdefault(base[:-3].lower(), rel)

    def existe(alvo):
        a = alvo.replace("\\", "/").lower()
        return a in por_nome or a in por_caminho or (a + ".md") in por_caminho

    apontadas = set()
    frases = {}
    frases_molde = set()
    for c, rel in todos:
        pasta = rel.split("/")[0] if "/" in rel else ""
        if rel.endswith(".md"):
            with open(c, encoding="utf-8-sig") as f:
                t = f.read()
            for a in alvos(t):
                if existe(a):
                    apontadas.add(por_nome.get(a.lower()) or por_nome.get(a.lower() + ".md") or a)
                else:
                    erros.append("link quebrado em %s: [[%s]]" % (rel, a))
            if pasta not in SEM_PROPRIEDADE:
                p = propriedades(t)
                faltam = [k for k in ("tipo", "etapa") if not p.get(k)]
                if faltam:
                    erros.append("sem propriedade %s: %s" % ("/".join(faltam), rel))
            molde = pasta == "_modelos" or "(molde)" in os.path.basename(rel).lower()
            if molde or pasta not in SEM_REPETICAO:
                for linha in sem_codigo(t).splitlines():
                    n = norm(linha)
                    if len(n) >= 70 and not linha.lstrip().startswith("|"):
                        if molde:
                            frases_molde.add(n)
                        else:
                            frases.setdefault(n, set()).add(rel)
        elif rel.endswith(".canvas"):
            try:
                with open(c, encoding="utf-8-sig") as f:
                    cv = json.load(f)
            except ValueError as e:
                erros.append("Canvas quebrado (JSON): %s (%s)" % (rel, e))
                continue
            for n in cv.get("nodes", []):
                if n.get("type") == "file":
                    if n.get("file", "").lower() in por_caminho:
                        apontadas.add(n["file"])
                    else:
                        erros.append("Canvas %s aponta para arquivo que não existe: %s" % (rel, n.get("file")))
                elif n.get("type") == "text":
                    for a in alvos(n.get("text", "")):
                        if existe(a):
                            apontadas.add(por_nome.get(a.lower()) or por_nome.get(a.lower() + ".md") or a)
                        else:
                            erros.append("link quebrado no Canvas %s: [[%s]]" % (rel, a))
    apontadas_l = {a.lower() for a in apontadas}
    for c, rel in todos:
        if not rel.endswith(".md"):
            continue
        nome = os.path.basename(rel)[:-3]
        pasta = rel.split("/")[0] if "/" in rel else ""
        if nome in NUNCA_SOLTA or pasta in ("_modelos", "_antigo"):
            continue
        if rel.lower() not in apontadas_l:
            avisos.append("nota solta (ninguém aponta para ela): %s" % rel)
    for n, onde in sorted(frases.items()):
        if len(onde) > 1 and n not in frases_molde:
            avisos.append("frase igual em %s: \"%s…\"" % (" e ".join(sorted(onde)), n[:70]))
    return erros, avisos


def main(argv):
    salvar = "--salvar" in argv
    args = [a for a in argv if not a.startswith("--")]
    cerebro = args[0] if args else os.path.dirname(AQUI)
    if not os.path.isdir(cerebro):
        print("NAO ACHEI: %s" % cerebro)
        return 2
    erros, avisos = checar(cerebro)
    linhas = ["ERRO  " + e for e in erros] + ["AVISO " + a for a in avisos]
    resumo = "Check-up: %d erro(s), %d aviso(s)" % (len(erros), len(avisos))
    print("\n".join(linhas + [resumo]))
    if salvar:
        destino = os.path.join(cerebro, "0 Claude", "Check-up do cérebro.md")
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "w", encoding="utf-8", newline="\n") as f:
            f.write("---\ntipo: gerado\netapa: geral\n---\n# Check-up do cérebro (%s)\n" % date.today().isoformat())
            f.write("Gerado por `_ferramentas\\checkup_cerebro.py`. Nada aqui é regra. Volta: [[Protocolo]]\n\n")
            f.write("**%s**\n\n" % resumo)
            f.write("".join("- %s\n" % l.replace("[[", "`[[").replace("]]", "]]`") for l in linhas) or "- tudo certo\n")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
