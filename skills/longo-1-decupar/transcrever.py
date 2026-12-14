"""Transcreve um vídeo na GPU (faster-whisper) e gera <video>.srt ao lado dele.

Uso: python transcrever.py <video> [--faixa N] [--modelo large-v3-turbo] [--por-palavra] [--device auto|cuda|cpu]

--device       auto (padrão): placa NVIDIA se existir; senão o processador (int8, mais lento, mesmo resultado).

--faixa N      faixa de áudio (1 = primeira). Padrão 1.
--por-palavra  uma legenda por palavra (melhor pro corte do auto-editor).
"""
import argparse
import glob
import os
import subprocess
import sys
import time

import numpy

# Bibliotecas CUDA instaladas via pip (nvidia-cublas-cu12, nvidia-cudnn-cu12)
_site = os.path.join(os.path.dirname(sys.executable), "..", "Lib", "site-packages", "nvidia")
for _bin in glob.glob(os.path.join(_site, "*", "bin")):
    os.add_dll_directory(os.path.abspath(_bin))
    os.environ["PATH"] = os.path.abspath(_bin) + os.pathsep + os.environ["PATH"]

from faster_whisper import WhisperModel  # noqa: E402


def ts(s: float) -> str:
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    sec, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{sec:02},{ms:03}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--faixa", type=int, default=1)
    ap.add_argument("--modelo", default="large-v3-turbo")
    ap.add_argument("--por-palavra", action="store_true")
    ap.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"])
    a = ap.parse_args()

    video = os.path.abspath(a.video)
    saida = os.path.splitext(video)[0] + ".srt"

    # Extrai só a faixa de áudio pedida (16 kHz mono) pra não ler o vídeo inteiro
    t0 = time.time()
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", video, "-map", f"0:a:{a.faixa - 1}",
         "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        check=True, capture_output=True,
    ).stdout
    audio = numpy.frombuffer(raw, dtype=numpy.float32)
    print(f"audio extraido em {time.time() - t0:.1f}s", flush=True)

    t0 = time.time()
    dev = a.device
    if dev == "auto":  # sem NVIDIA (ex.: placa AMD) roda no processador (teste-030)
        try:
            import ctranslate2
            dev = "cuda" if ctranslate2.get_cuda_device_count() > 0 else "cpu"
        except Exception:
            dev = "cpu"
    modelo = WhisperModel(a.modelo, device=dev, compute_type="float16" if dev == "cuda" else "int8")
    print(f"modelo carregado em {time.time() - t0:.1f}s ({dev})", flush=True)

    t0 = time.time()
    segs, info = modelo.transcribe(
        audio, language="pt", word_timestamps=True, vad_filter=False, beam_size=5
    )
    cues = []
    for s in segs:
        if a.por_palavra and s.words:
            for w in s.words:
                if w.word.strip():
                    cues.append((w.start, w.end, w.word.strip()))
        else:
            cues.append((s.start, s.end, s.text.strip()))
    print(f"transcrito em {time.time() - t0:.1f}s ({info.duration:.1f}s de audio)", flush=True)

    with open(saida, "w", encoding="utf-8") as f:
        for i, (ini, fim, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(ini)} --> {ts(fim)}\n{txt}\n\n")
    print(f"legenda: {saida} ({len(cues)} trechos)")


if __name__ == "__main__":
    main()
