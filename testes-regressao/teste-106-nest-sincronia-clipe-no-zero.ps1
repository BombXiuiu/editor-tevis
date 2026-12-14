# Teste 106 - nest_sincronia confere copias em cima de um clipe que comeca no 0:00 (editor 2, 12-12 Tevis, 2026-12-12)
# Bug: o Premiere nao grava <Start> quando o clipe comeca no 0:00. O nest_sincronia.py pulava esse clipe; como a base
# (V1 _nest gameplay) e um clipe so desde o 0:00, nenhuma copia de zoom na V3 era conferida (12-12 Tevis: conferiu
# 14 copias e pulou 48). Um zoom fora de sincronia passaria sem aviso.
# Fixture: V1 com o nest desde o 0:00 sem <Start>; copia na V3 4,13 s fora. Tem que FALHAR (codigo 1).
# Retorna 0 se passou, 1 se falhou. So le.
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\nest_sincronia.py'
$fx = Join-Path $PSScriptRoot 'fixtures\106\comeco_zero.prproj.xml'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: nest_sincronia.py nao existe"; exit 1 }
$o = (& python -I $script $fx 2>&1) -join "`n"
if ($LASTEXITCODE -ne 1) { Write-Output "FALHA: copia fora de sincronia sobre clipe no 0:00 deveria falhar (codigo 1), deu $LASTEXITCODE`n$o"; exit 1 }
if ($o -notmatch '-4\.13 s') { Write-Output "FALHA: falhou pelo motivo errado:`n$o"; exit 1 }
Write-Output 'OK: clipe no 0:00 tambem e conferido'; exit 0
