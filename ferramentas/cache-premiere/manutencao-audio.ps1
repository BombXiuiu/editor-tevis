# Manutencao automatica do audio do Premiere (11/12/2026).
# Roda pela tarefa agendada "Tevis - Audio Premiere" (ao entrar no Windows e a cada 2 horas).
# 1) conserta MP3 VBR sem cabecalho Xing (causa da onda cortada/listrada) - sem recodificar, com backup
# 2) tira do caminho caches de audio cortados (o Premiere refaz)
# Log: Tools\cache-premiere\manutencao.log
$ErrorActionPreference = 'Continue'
$pasta = Split-Path -Parent $MyInvocation.MyCommand.Path
$log = Join-Path $pasta 'manutencao.log'
$env:PYTHONIOENCODING = 'utf-8'
$py = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $py) { "$(Get-Date -f 'yyyy-MM-dd HH:mm') ERRO: python nao encontrado" | Out-File $log -Append -Encoding utf8; exit 1 }
$saida1 = & $py -I (Join-Path $pasta 'consertar_mp3_vbr.py') --consertar 2>&1 | Out-String
$saida2 = & $py -I (Join-Path $pasta 'verificar_cache_audio.py') --mover 2>&1 | Out-String
"== $(Get-Date -f 'yyyy-MM-dd HH:mm')`r`n$($saida1.Trim())`r`n$($saida2.Trim())" | Out-File $log -Append -Encoding utf8
