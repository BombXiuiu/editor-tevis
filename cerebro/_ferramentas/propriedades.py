"""Propriedades (etiquetas do topo da nota) do cérebro.

Cada nota ganha `tipo` e `etapa`; as Bases do Obsidian usam isso para montar as tabelas.
Nas situações, a linha solta `estado: ativa|proposta` sobe para as propriedades (situacoes.py continua lendo).
Não muda o texto das regras: só acrescenta o bloco --- ... --- no topo.

Uso: python -I propriedades.py [pasta do cérebro] [--aplicar]
Sem --aplicar só lista o que faria. Sai 0 se nada falta, 1 se falta propriedade em alguma nota.
"""
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CEREBRO = os.path.dirname(AQUI)
PULAR = {".obsidian", ".trash", "_ferramentas", "_modelos"}
ETAPAS = {"1 Decupagem": "decupagem", "2 Montagem": "montagem", "3 Trilhagem": "trilhagem"}


def classificar(rel):
    """rel = caminho relativo com '/'. Devolve dict de propriedades."""
    partes = rel.split("/")
    nome = os.path.splitext(partes[-1])[0]
    pasta = partes[0] if len(partes) > 1 else ""
    p = {"etapa": ETAPAS.get(pasta, "geral")}
    if pasta == "":
        p["tipo"] = {"Protocolo": "protocolo", "Caixa de aprendizados": "registro", "CLAUDE": "guia",
                     "Biblioteca de Arquivos": "catálogo", "Catálogo de sons e músicas": "catálogo"}.get(nome, "guia")
    elif pasta in ETAPAS:
        if nome in ("Decupagem", "Montagem", "Trilhagem"):
            p["tipo"] = "etapa"
        elif "Catálogo" in nome or nome in ("Preset de músicas", "Músicas por momento"):
            p["tipo"] = "catálogo"
        elif len(partes) > 2 and partes[1] == "Momentos":
            p["tipo"] = "momento"
        elif len(partes) > 2 and partes[1] == "Músicas":
            p["tipo"] = "música"
        else:
            p["tipo"] = "regras"
    elif pasta == "4 Situações":
        p["tipo"] = "índice" if nome == "Situações" else "situação"
    elif pasta == "5 Projetos finalizados":
        p["tipo"] = "índice" if nome == "Projetos finalizados" else "projeto"
        if p["tipo"] == "projeto":
            p["video"] = nome
    elif pasta == "0 Claude":
        p["tipo"] = "gerado"
    elif pasta == "_antigo":
        p["tipo"] = "antigo"
    else:
        p["tipo"] = "guia"
    return p


def tem_fm(texto):
    return texto.startswith("---\n") and "\n---" in texto[4:]


def ler_fm(texto):
    if not tem_fm(texto):
        return {}
    fim = texto.index("\n---", 4)
    d = {}
    for linha in texto[4:fim].splitlines():
        m = re.match(r"^([\w\-À-ÿ]+):\s*(.*)$", linha)
        if m:
            d[m.group(1)] = m.group(2).strip()
    return d


def notas(cerebro):
    for raiz, pastas, arqs in os.walk(cerebro):
        pastas[:] = [x for x in pastas if x not in PULAR]
        for a in arqs:
            if a.endswith(".md"):
                c = os.path.join(raiz, a)
                yield c, os.path.relpath(c, cerebro).replace("\\", "/")


def novo_texto(texto, props):
    """Acrescenta as propriedades que faltam. Situação: a linha 'estado:' do corpo sobe para o topo."""
    texto = texto.lstrip("﻿").replace("\r\n", "\n")
    atuais = ler_fm(texto)
    corpo = texto
    linhas_fm = []
    if tem_fm(texto):
        fim = texto.index("\n---", 4)
        linhas_fm = texto[4:fim].splitlines()
        corpo = texto[fim + 4:].lstrip("\n")
    if props.get("tipo") == "situação" and "estado" not in atuais:
        m = re.search(r"^estado:[ \t]*(\S+)[ \t]*\n", corpo, re.M)
        if m:
            props = dict(props, estado=m.group(1))
            corpo = corpo[:m.start()] + corpo[m.end():]
    ordem = ["tipo", "etapa", "estado", "video"]
    faltam = sorted([(k, v) for k, v in props.items() if k not in atuais],
                    key=lambda kv: ordem.index(kv[0]) if kv[0] in ordem else 99)
    if not faltam:
        return None
    linhas_fm += ["%s: %s" % (k, v) for k, v in faltam]
    return "---\n" + "\n".join(linhas_fm) + "\n---\n" + corpo


def main(argv):
    aplicar = "--aplicar" in argv
    args = [a for a in argv if not a.startswith("--")]
    cerebro = args[0] if args else CEREBRO
    faltando = 0
    for c, rel in notas(cerebro):
        with open(c, encoding="utf-8-sig") as f:
            t = f.read()
        n = novo_texto(t, classificar(rel))
        if n is None:
            continue
        faltando += 1
        print(("APLICADO  " if aplicar else "FALTA     ") + rel)
        if aplicar:
            fim_linha = "\r\n" if "\r\n" in t else "\n"  # mantém o fim de linha que a nota já usava
            with open(c, "w", encoding="utf-8", newline=fim_linha) as f:
                f.write(n)
    print("%d nota(s) %s" % (faltando, "atualizadas" if aplicar else "sem propriedades completas"))
    return 1 if faltando and not aplicar else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
