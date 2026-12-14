"""Bordas pela voz: acerta o comeco e o fim de cada trecho do corte seco pela voz real.

Uso (python do venv whisper-gpu, -I):
  bordas_pela_voz.py <xml_seco> <audio_voz> <duracao_total_s> [--cortes cuts.txt] > cutout.txt

- xml_seco: XML do auto-editor com --margin 0s,0s (limiar padrao da skill).
- audio_voz: a faixa de voz extraida (m4a/wav).
- --cortes: arquivo com os --cut-out manuais (recomecos, bastidor...) no formato "0,21.1sec 37.7sec,47.3sec".
  As bordas nunca entram neles.
Saida (stdout): a lista para o auto-editor --edit none --cut-out <lista>. Resumo no stderr.

Regras (gosto do canal, revisao do 1o video oficial, 2026-12-08; borda rente do editor 2, 2026-12-12):
- fim: estende ate a voz cair abaixo de -42 dB, no maximo 0,3 s ("secretas" nao vira "secret-", teste-007;
  -45 deixava 1-3 quadros de cauda, teste-102);
- comeco: volta ate a voz sumir (-38 dB), no maximo 0,3 s ("Entrei" nao perde o "En"; respiro e ruido de
  fundo antes da fala ficam fora, teste-103);
- se a palavra ja acabou, nao sobra silencio (folga fixa deixava 35 s de silencio num video de 13 min);
- pausa menor que 0,15 s entre trechos nao e cortada (sem micro-corte no meio da frase).
Alertas no stderr (o Claude confere e decide, o script nao corta sozinho):
- "VOZ DE FUNDO?": trecho com pico 15 dB ou mais abaixo do pico normal da voz (75% dos trechos) (teste-104);
- "SOBRA DA 1a TENTATIVA?": logo depois de um corte manual ainda tem voz, uma pausa e um recomeco: o corte
  devia ir ate o recomeco (teste-105).
"""
import sys, subprocess, argparse
import numpy as np
import xml.etree.ElementTree as ET

LIM_FIM, LIM_INI, MAX, JUNTA = -42.0, -38.0, 0.3, 0.15
FUNDO_DB = 15.0
PASSO = 0.01   # passo de 10 ms e janela de 20 ms: borda com precisao de quadro (60 fps)

ap = argparse.ArgumentParser()
ap.add_argument("xml"); ap.add_argument("audio"); ap.add_argument("dur", type=float)
ap.add_argument("--cortes")
g = ap.parse_args()

r = ET.parse(g.xml).getroot()
tb = int(r.find('.//sequence/rate/timebase').text)
trilha = r.find('.//sequence/media/video/track')
if trilha is None or not trilha.findall('clipitem'):  # arquivo so de audio (ex.: teste)
    trilha = r.find('.//sequence/media/audio/track')
clips = [[int(c.find('in').text) / tb, int(c.find('out').text) / tb] for c in trilha.findall('clipitem')]
manual = []
if g.cortes:
    manual = [tuple(float(x.replace('sec', '')) for x in c.split(',')) for c in open(g.cortes).read().split()]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", g.audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32); H = 320

def db(t):
    i = int(t * 16000); s = a[max(i, 0):max(i, 0) + H]
    v = float(np.sqrt(np.mean(s ** 2))) if len(s) else 0.0
    return 20 * np.log10(v) if v > 0 else -99.0

def dentro_manual(t):
    return any(ms <= t <= me for ms, me in manual)

ganho_fim, ganho_ini = [], []
for k, c in enumerate(clips):
    teto = min(c[1] + MAX, clips[k + 1][0] if k + 1 < len(clips) else g.dur)
    for ms, me in manual:
        if c[1] <= ms + 0.05 < teto: teto = min(teto, ms)
    e = c[1]
    while e < teto and db(e) > LIM_FIM: e += PASSO
    ganho_fim.append(min(e, teto) - c[1]); c[1] = min(e, teto)
for k, c in enumerate(clips):
    piso = max(c[0] - MAX, clips[k - 1][1] if k > 0 else 0.0)
    for ms, me in manual:
        if piso < me - 0.05 <= c[0]: piso = max(piso, me)
    s = c[0]
    while s - PASSO >= piso and db(s - PASSO) > LIM_INI: s -= PASSO
    ganho_ini.append(c[0] - s); c[0] = s

junto = []
for i, o in clips:
    if junto and i - junto[-1][1] < JUNTA and not dentro_manual((i + junto[-1][1]) / 2):
        junto[-1][1] = max(junto[-1][1], o)
    else:
        junto.append([i, o])

fora, pos = [], 0.0
for i, o in junto:
    if i - pos > 0.005: fora.append(f"{pos:.3f}sec,{i:.3f}sec")
    pos = max(pos, o)
if g.dur - pos > 0.005: fora.append(f"{pos:.3f}sec,{g.dur:.3f}sec")
print(" ".join(fora))

# alertas
def pico(i, o):
    v = [db(t) for t in np.arange(i, max(o - PASSO, i + 0.001), PASSO)]
    return max(v) if v else -99.0
picos = [pico(i, o) for i, o in junto]
if picos:
    normal = float(np.percentile(picos, 75))
    for (i, o), p in zip(junto, picos):
        if p < normal - FUNDO_DB:
            sys.stderr.write("ALERTA VOZ DE FUNDO? trecho %.2f-%.2f s (pico %.0f dB; voz normal %.0f dB)\n" % (i, o, p, normal))
for ms, me in manual:
    if me >= g.dur - 0.05: continue
    voz = [t for t in np.arange(me, me + 0.15, PASSO) if db(t) > -35]
    if voz:                                           # ainda tem voz logo depois do corte
        t = voz[0]
        while t < me + 0.8 and db(t) > -45: t += PASSO
        if t < me + 0.8:                              # achou a pausa
            fim_voz = t
            while t < fim_voz + 0.4 and db(t) <= -40: t += PASSO
            if fim_voz + 0.06 <= t < fim_voz + 0.4:    # pausa de verdade (nao so o vao entre duas silabas)
                sys.stderr.write("ALERTA SOBRA DA 1a TENTATIVA? corte manual termina em %.2f s mas a voz segue ate %.2f s "
                                 "e recomeca em %.2f s: estender o corte ate %.2f s\n" % (me, fim_voz, t, t))
sys.stderr.write("trechos %d -> %d | fim +%.1f s | comeco +%.1f s | total %.1f s\n" % (
    len(clips), len(junto), sum(ganho_fim), sum(ganho_ini), sum(o - i for i, o in junto)))
