# Verifica o cache de audio do Premiere (Media Cache Files\*.cfa).
# Bug (11/12/2026): o Premiere foi fechado no meio da conformacao (09/12 03:46) e varios .cfa
# ficaram cortados. Ele nao refaz sozinho: a onda aparece so ate o corte e o resto fica listrado.
# Como confere: o .cfa e audio float32 cru, sem cabecalho -> tamanho certo = amostras x canais x 4.
# Acha o arquivo original pelo nome, mede com ffprobe e compara.
#
# Causa raiz achada depois: MP3 VBR sem cabecalho Xing (so VBRI). Conserto: consertar_mp3_vbr.py.
# Uso: python verificar_cache_audio.py [--json saida.json] [--raiz pasta ...] [--cache pasta] [--mover]
# Sai com 0 se tudo ok, 2 se achou cache cortado. Sem --mover so le; com --mover, move os cortados
# para .claude\backups\cache-audio-cortado (nunca apaga).
import argparse, json, os, re, shutil, subprocess, sys, time

APPDATA = os.environ.get("APPDATA", "")
HOME = os.path.expanduser("~")
CACHE_PADRAO = os.path.join(APPDATA, "Adobe", "Common", "Media Cache Files")
RAIZES_PADRAO = [
    os.path.join(HOME, "Desktop"),
    r"C:\MÚSICAS",
    r"C:\Users\Public\AppData\Flixmate",
    os.path.join(HOME, "Downloads"),
    os.path.join(HOME, "Music"),
    os.path.join(HOME, "Videos"),
]
EXT = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".mp4", ".mov", ".mkv", ".aif", ".aiff", ".wma", ".webm"}
NOME_CFA = re.compile(r"^(?P<base>.+?) (?P<rate>\d{4,6})(?:[ _]\d+)?\.cfa$", re.I)
TOLERANCIA = 0.97  # abaixo de 97% do tamanho esperado = cortado


def indexar(raizes):
    idx = {}
    for r in raizes:
        if not os.path.isdir(r):
            continue
        for dp, dn, fn in os.walk(r):
            dn[:] = [d for d in dn if not d.startswith(".") and d.lower() not in ("node_modules",)]
            for f in fn:
                if os.path.splitext(f)[1].lower() in EXT:
                    idx.setdefault(f.lower(), []).append(os.path.join(dp, f))
    return idx


def medir(caminho):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
             "stream=channels,sample_rate,duration:format=duration", "-of", "json", caminho],
            capture_output=True, text=True, encoding="utf-8", timeout=60).stdout
        d = json.loads(out)
        st = d["streams"][0]
        dur = float(st.get("duration") or d["format"]["duration"])
        return int(st["channels"]), int(st["sample_rate"]), dur
    except Exception:
        return None


def verificar(cache, raizes):
    idx = indexar(raizes)
    res = []
    for f in sorted(os.listdir(cache)):
        m = NOME_CFA.match(f)
        if not m:
            continue
        cfa = os.path.join(cache, f)
        tam = os.path.getsize(cfa)
        base, rate = m.group("base"), int(m.group("rate"))
        fontes = idx.get(base.lower(), [])
        item = {"cfa": cfa, "tamanho": tam, "fonte": None, "esperado": None, "status": "sem_fonte"}
        melhor = None
        for src in fontes:
            med = medir(src)
            if not med:
                continue
            ch, sr, dur = med
            esp = int(round(dur * rate)) * ch * 4
            # varias fontes com o mesmo nome: fica com a que mais combina
            if melhor is None or abs(esp - tam) < abs(melhor[1] - tam):
                melhor = (src, esp)
        if melhor:
            item["fonte"], item["esperado"] = melhor
            item["status"] = "cortado" if tam < melhor[1] * TOLERANCIA else "ok"
        res.append(item)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=CACHE_PADRAO)
    ap.add_argument("--raiz", action="append")
    ap.add_argument("--json")
    ap.add_argument("--mover", action="store_true", help="move os cortados para backup")
    a = ap.parse_args()
    res = verificar(a.cache, a.raiz or RAIZES_PADRAO)
    cort = [r for r in res if r["status"] == "cortado"]
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(res, fh, ensure_ascii=False, indent=1)
    print("cache conferido: %d | ok: %d | sem fonte: %d | CORTADOS: %d" % (
        len(res), sum(r["status"] == "ok" for r in res),
        sum(r["status"] == "sem_fonte" for r in res), len(cort)))
    for r in cort:
        print("CORTADO %5.1f%%  %s" % (100.0 * r["tamanho"] / r["esperado"], os.path.basename(r["cfa"])))
    if a.mover and cort:
        # tira do caminho (backup, nunca apaga): o Premiere refaz o cache na proxima vez que usar o som
        destino = os.path.join(HOME, ".claude", "backups", "cache-audio-cortado",
                               time.strftime("%Y-%m-%d_%H%M"))
        peaks = os.path.join(os.path.dirname(a.cache), "Peak Files")
        os.makedirs(destino, exist_ok=True)
        for r in cort:
            nome = os.path.basename(r["cfa"])[:-4]
            try:
                shutil.move(r["cfa"], os.path.join(destino, nome + ".cfa"))
                for dp, dn, fn in os.walk(peaks):
                    if nome + ".pek" in fn:
                        shutil.move(os.path.join(dp, nome + ".pek"),
                                    os.path.join(destino, os.path.basename(dp) + "_" + nome + ".pek"))
                print("MOVIDO  " + nome)
            except OSError as e:
                print("NAO MOVEU (em uso?) %s: %s" % (nome, e))
        sys.exit(0)
    sys.exit(2 if cort else 0)


if __name__ == "__main__":
    main()
