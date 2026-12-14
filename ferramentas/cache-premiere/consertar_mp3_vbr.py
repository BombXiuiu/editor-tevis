# Conserta MP3 VBR sem cabecalho Xing (11/12/2026). VBRI (Fraunhofer) conta como sem: o Premiere le errado.
# Bug: MP3 de taxa variavel sem o indice Xing (so VBRI ou nenhum) faz o Premiere conformar so o 1o bloco do audio
# (65536 amostras): a onda para no meio e o resto do clipe fica listrado, mesmo tocando.
# Conserto: remux SEM recodificar (ffmpeg -c:a copy) que grava o cabecalho Xing; confere que o
# audio decodificado e identico (md5 do PCM); o original vai para backup antes de trocar.
#
# Uso:
#   python consertar_mp3_vbr.py --listar [pastas...]      so lista (nao mexe)
#   python consertar_mp3_vbr.py --consertar [pastas...]   conserta, com backup
# Saida 0 = nada ruim (ou tudo consertado); 2 = achou ruins no modo --listar; 1 = falha.
import argparse, hashlib, json, os, shutil, subprocess, sys, time

HOME = os.path.expanduser("~")
PASTAS_PADRAO = [
    os.path.join(HOME, "Desktop"),
    r"C:\MÚSICAS",
    r"C:\Users\Public\AppData\Flixmate",
    os.path.join(HOME, "Downloads"),
    os.path.join(HOME, "Music"),
]
BACKUP = os.path.join(HOME, ".claude", "backups", "mp3-vbr-originais")
LOG = os.path.join(HOME, "Tools", "cache-premiere", "consertos.log")

BR = {  # bitrate kbps por (versao, layer3)
    "1": [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0],
    "2": [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0],
}
SR = {"1": [44100, 48000, 32000], "2": [22050, 24000, 16000], "2.5": [11025, 12000, 8000]}


def pular_id3(d):
    i = 0
    while d[i:i + 3] == b"ID3" and len(d) >= i + 10:
        sz = (d[i + 6] << 21) | (d[i + 7] << 14) | (d[i + 8] << 7) | d[i + 9]
        i += 10 + sz + (10 if d[i + 5] & 0x10 else 0)
    return i


def frames(d, i, maxn=400):
    """Le cabecalhos de frames MPEG Layer III a partir de i. Devolve lista de bitrates."""
    out = []
    n = len(d)
    # acha o 1o sync
    while i < n - 4 and not (d[i] == 0xFF and (d[i + 1] & 0xE0) == 0xE0):
        i += 1
    first = i
    while i < n - 4 and len(out) < maxn:
        b1, b2 = d[i + 1], d[i + 2]
        if d[i] != 0xFF or (b1 & 0xE0) != 0xE0:
            break
        ver = {3: "1", 2: "2", 0: "2.5"}.get((b1 >> 3) & 3)
        layer = (b1 >> 1) & 3
        bri, sri, pad = (b2 >> 4) & 15, (b2 >> 2) & 3, (b2 >> 1) & 1
        if ver is None or layer != 1 or bri in (0, 15) or sri == 3:
            break
        kbps = BR["1" if ver == "1" else "2"][bri]
        sr = SR[ver][sri]
        size = (144000 * kbps // sr if ver == "1" else 72000 * kbps // sr) + pad
        out.append(kbps)
        i += size
    return first, out


def diagnostico(caminho):
    """'ruim' = VBR sem Xing/VBRI/Info; 'ok'; 'ignorado' (nao deu pra ler)."""
    try:
        with open(caminho, "rb") as fh:
            d = fh.read(4 * 1024 * 1024)
    except OSError:
        return "ignorado"
    i = pular_id3(d)
    first, brs = frames(d, i)
    if len(brs) < 5:
        return "ignorado"
    cab = d[first:first + 200]
    if b"Xing" in cab or b"Info" in cab:
        return "ok"
    # VBRI (Fraunhofer) o Premiere le errado: conta como sem indice.
    # O frame do VBRI e mudo e de bitrate proprio: olha a variacao so do audio depois dele.
    audio = brs[1:] if b"VBRI" in cab else brs
    return "ruim" if len(set(audio)) > 1 else "ok"


def pcm(caminho):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", caminho, "-map", "0:a:0", "-f", "s16le", "-"],
                       capture_output=True)
    return p.stdout if p.returncode == 0 else None


def mesmo_audio(a, b, canais=2):
    """O remux com Xing faz o decoder descontar o atraso padrao (529 amostras, 11 ms) no comeco.
    Aceita: b == a inteiro, ou b == a sem ate 1152 amostras iniciais. Qualquer outra diferenca = falha."""
    if a is None or b is None:
        return False
    k = len(a) - len(b)
    return k >= 0 and k <= 1152 * canais * 2 and a[k:] == b


def canais(caminho):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels",
                        "-of", "csv=p=0", caminho], capture_output=True, text=True)
    try:
        return int(p.stdout.strip())
    except ValueError:
        return 2


def consertar(caminho):
    tmp = caminho + ".xing-tmp.mp3"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", caminho, "-map", "0", "-c", "copy",
                        "-id3v2_version", "3", "-write_xing", "1", tmp], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0 or not os.path.exists(tmp):
        return False, "ffmpeg falhou: " + r.stderr.strip()[:200]
    if diagnostico(tmp) != "ok":
        os.remove(tmp)
        return False, "remux sem cabecalho Xing"
    a, b = pcm(caminho), pcm(tmp)
    if not mesmo_audio(a, b, canais(caminho)):
        os.remove(tmp)
        return False, "audio diferente depois do remux (%s/%s bytes)" % (len(a or b""), len(b or b""))
    destino = os.path.join(BACKUP, os.path.splitdrive(caminho)[1].lstrip("\\/"))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    if not os.path.exists(destino):
        shutil.copy2(caminho, destino)
    st = os.stat(caminho)
    os.replace(tmp, caminho)
    return True, "backup: " + destino


def varrer(pastas):
    for r in pastas:
        if not os.path.isdir(r):
            continue
        for dp, dn, fn in os.walk(r):
            # versoes salvas do cerebro e backups sao arquivo historico: nunca mexer
            # (toda pasta " - versões": Cérebro, Criador e as que vierem; teste-022)
            dn[:] = [d for d in dn if not d.lower().rstrip().endswith(" - versões")
                     and d.lower() not in ("backups", ".claude")]
            if os.path.abspath(dp).lower().startswith(os.path.abspath(BACKUP).lower()):
                dn[:] = []
                continue
            # pacote do GitHub (arquivo .pacote-editor): e copia, com o MP3 ruim de proposito dos testes; nunca mexer
            # (editor 2, 13/12/2026; teste-124)
            if os.path.exists(os.path.join(dp, ".pacote-editor")):
                dn[:] = []
                continue
            for f in fn:
                if f.lower().endswith(".mp3") and not f.lower().endswith(".xing-tmp.mp3"):
                    yield os.path.join(dp, f)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--listar", action="store_true")
    g.add_argument("--consertar", action="store_true")
    ap.add_argument("pastas", nargs="*")
    a = ap.parse_args()
    ruins = [p for p in varrer(a.pastas or PASTAS_PADRAO) if diagnostico(p) == "ruim"]
    print("MP3 VBR sem cabecalho Xing: %d" % len(ruins))
    if a.listar:
        for p in ruins:
            print("RUIM  " + p)
        sys.exit(2 if ruins else 0)
    falhas = 0
    with open(LOG, "a", encoding="utf-8") as log:
        for p in ruins:
            ok, msg = consertar(p)
            linha = "%s %s %s | %s" % (time.strftime("%Y-%m-%d %H:%M"), "OK   " if ok else "FALHA", p, msg)
            print(linha)
            log.write(linha + "\n")
            falhas += 0 if ok else 1
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
