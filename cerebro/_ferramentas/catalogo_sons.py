"""Gera a nota "Catalogo de sons e musicas" do cerebro a partir da pasta Desktop\\Arquivos.
Por que existe (editor 2, 13/12/2026): o catalogo era feito a mao e ficou velho. O minecraft_click e uns 60 sons
novos da pasta geral EFEITOS SONOROS nao estavam nele, e o Claude escolhe som pelo catalogo.
Uso:
  python -I catalogo_sons.py            confere: sai 0 se a nota esta em dia, 1 se falta ou sobra som (lista o que mudou)
  python -I catalogo_sons.py --gravar   regera a nota
  [--arquivos <pasta>] [--nota <arquivo.md>]   outra pasta ou outra nota (os testes usam)
Fora do catalogo: PRESET DE MUSICA e PRESETS DE EFEITOS (tem notas proprias) e as pastas MUSICA GERAL\\_NAO USAR e
_RISCO (nunca usar; so existem no PC do editor 1)."""
import os, sys, re, datetime, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
AUDIO = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".aac", ".aif", ".aiff", ".wma"}
FORA = ("PRESET DE MÚSICA", "PRESETS DE EFEITOS")
NUNCA = ("_NÃO USAR", "_RISCO")
AQUI = os.path.dirname(os.path.abspath(__file__))
CEREBRO = os.path.dirname(AQUI)


def chave(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").casefold()


def secoes(arquivos):
    out = {}
    for pasta, subs, nomes in os.walk(arquivos):
        rel = os.path.relpath(pasta, arquivos)
        partes = [] if rel == "." else [unicodedata.normalize("NFC", p) for p in rel.split(os.sep)]
        if partes and partes[0] in FORA:
            subs[:] = []; continue
        if any(p.startswith(NUNCA) for p in partes):
            subs[:] = []; continue
        sons = [os.path.splitext(n)[0] for n in nomes if os.path.splitext(n)[1].lower() in AUDIO]
        if sons and partes:
            out[" / ".join(partes)] = sorted(
                (unicodedata.normalize("NFC", s) for s in sons), key=chave)
    return dict(sorted(out.items(), key=lambda kv: chave(kv[0])))


def texto(sec, data):
    total = sum(len(v) for v in sec.values())
    l = ["---", "tipo: catálogo", "etapa: geral", "---", "# Catálogo de sons e músicas",
         "Gerado da pasta `Desktop\\Arquivos` em %s pelo `_ferramentas\\catalogo_sons.py` (%d sons). É o \"HD\" do cérebro: o que" % (data, total),
         "existe em cada momento. Volta para [[Biblioteca de Arquivos]].",
         "Para atualizar: `python -I _ferramentas\\catalogo_sons.py --gravar` (o teste-117 avisa quando ficou velho).",
         "Fora daqui: `PRESET DE MÚSICA` e `PRESETS DE EFEITOS` (têm notas próprias) e as pastas `MÚSICA GERAL\\_NÃO USAR` e",
         "`_RISCO` (nunca usar; só existem no PC do editor 1).", ""]
    for nome, sons in sec.items():
        l += ["## %s (%d)" % (nome, len(sons)), " · ".join(sons), ""]
    return "\n".join(l)


def ler_nota(nota):
    """secoes da nota atual: {nome: [sons]}"""
    sec = {}
    if not os.path.exists(nota): return sec
    linhas = open(nota, encoding="utf-8").read().split("\n")
    for i, l in enumerate(linhas):
        m = re.match(r"^## (.+) \((\d+)\)$", l)
        if m:
            corpo = linhas[i + 1] if i + 1 < len(linhas) else ""
            sec[unicodedata.normalize("NFC", m.group(1))] = [unicodedata.normalize("NFC", s) for s in corpo.split(" · ") if s]
    return sec


def main():
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    arquivos = opt("--arquivos", os.path.join(os.path.expanduser("~"), "Desktop", "Arquivos"))
    nota = opt("--nota", os.path.join(CEREBRO, "Catálogo de sons e músicas.md"))
    if not os.path.isdir(arquivos):
        print("nao achei a pasta", arquivos); return 2
    novo = secoes(arquivos)
    if "--gravar" in a:
        with open(nota, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto(novo, datetime.date.today().strftime("%d/%m/%Y")))
        print("catalogo regerado: %d secoes, %d sons -> %s" % (len(novo), sum(len(v) for v in novo.values()), nota))
        return 0
    velho = ler_nota(nota)
    dif = []
    for nome in sorted(set(novo) | set(velho), key=chave):
        n, v = set(novo.get(nome, [])), set(velho.get(nome, []))
        if n - v: dif.append("falta no catalogo (%s): %s" % (nome, ", ".join(sorted(n - v, key=chave))))
        if v - n: dif.append("sobra no catalogo (%s): %s" % (nome, ", ".join(sorted(v - n, key=chave))))
    if dif:
        print("catalogo desatualizado (%d diferenca(s)); rode: python -I catalogo_sons.py --gravar" % len(dif))
        for d in dif[:30]: print("  " + d)
        if len(dif) > 30: print("  ... e mais %d" % (len(dif) - 30))
        return 1
    print("ok: catalogo em dia (%d secoes, %d sons)" % (len(novo), sum(len(v) for v in novo.values())))
    return 0


sys.exit(main())
