# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
"""Regra de bordas 'rente' aprendida com o editor 2 (12/12) + teste contra os cortes dele.
fim: ultimo quadro com voz >= FIM_DB (o resto do decaimento sai)
comeco: primeiro quadro >= INI_DB; volta 1 quadro se o anterior ja esta > -45 (ataque suave)"""
import subprocess, sys
import numpy as np
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
FPS = 60
FIM_DB = float(sys.argv[1]) if len(sys.argv) > 1 else -35
INI_DB = float(sys.argv[2]) if len(sys.argv) > 2 else -40
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + r"\a1.m4a", "-ac", "1", "-ar", "48000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
N = len(a) // 800
r = np.sqrt(np.mean(a[:N * 800].reshape(N, 800) ** 2, axis=1))
DB = 20 * np.log10(np.maximum(r, 1e-6))   # DB[f] = volume do quadro f (60 fps)

def novo_fim(e, lim=21):
    # e = quadro exclusivo. procura de e-lim ate e+18 o ultimo quadro >= FIM_DB "colado" ao fim
    f = e - 1
    if DB[f] >= FIM_DB:            # ainda tem voz no ultimo quadro: anda pra frente
        while f + 1 < N and DB[f + 1] >= FIM_DB and f + 1 < e + 18:
            f += 1
        return f + 1
    g = f
    while g > e - lim and DB[g] < FIM_DB:
        g -= 1
    if DB[g] < FIM_DB:
        return e
    return g + 1

def novo_ini(s, lim=18):
    f = s
    if DB[f] >= INI_DB:            # ja comeca com voz: volta enquanto tem voz
        while f - 1 > s - lim and DB[f - 1] >= INI_DB:
            f -= 1
    else:
        while f < s + lim and DB[f] < INI_DB:
            f += 1
        if DB[f] < INI_DB:
            return s
    if DB[f - 1] > -45:
        f -= 1
    return f

if __name__ == "__main__":
    his = [[float(x) for x in l.split(',')] for l in open(S + r"\editor2_v.csv", encoding="utf-8-sig") if l.strip()]
    de, di = [], []
    for c in his:
        s, e = round(c[2] * FPS), round(c[3] * FPS)
        if e > 75815: break
        de.append(novo_fim(e) - e); di.append(novo_ini(s) - s)
    for nome, d in (("FIM", de), ("COMECO", di)):
        d = np.array(d)
        print("%s: regra - editor2 (quadros): media %.2f  mediana %.0f  |0|=%d  1-2=%d  3-5=%d  >5=%d  (n=%d)  antes=%d depois=%d" % (
            nome, d.mean(), np.median(d), (d == 0).sum(), ((abs(d) >= 1) & (abs(d) <= 2)).sum(),
            ((abs(d) >= 3) & (abs(d) <= 5)).sum(), (abs(d) > 5).sum(), len(d), (d < 0).sum(), (d > 0).sum()))
