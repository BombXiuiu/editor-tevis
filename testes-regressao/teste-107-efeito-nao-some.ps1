# Teste 107 - nenhum efeito pode sumir numa passada do Claude (editor 2, 12-12 Tevis, 2026-12-13)
# Bug: ao colocar uma camada de ajuste nova (shake do "entrei") com overwriteClip sem in/out no item, o Premiere
# colocou um clipe enorme e apagou todos os efeitos seguintes da V5 (e da V6 ao colocar o vermelho.png): 27 clipes.
# Correcao: in/out no item ANTES do overwrite + conferir que a faixa ganhou so 1 clipe, e conferir a sequencia
# inteira com _ferramentas\efeitos_sumiram.py antes de entregar.
# Fixture: CLIPs da "TIME LINE (volume 2)" (antes) e da sequencia quebrada (depois). Tem que FALHAR (codigo 1).
# Retorna 0 se passou, 1 se falhou. So le.
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\efeitos_sumiram.py'
$fx = Join-Path $PSScriptRoot 'fixtures\107'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: efeitos_sumiram.py nao existe"; exit 1 }
$o = (& python -I $script (Join-Path $fx 'antes.txt') (Join-Path $fx 'depois_erro.txt') 2>&1) -join "`n"
if ($LASTEXITCODE -ne 1) { Write-Output "FALHA: efeitos apagados deveriam falhar (codigo 1), deu $LASTEXITCODE`n$o"; exit 1 }
if ($o -notmatch 'SUMIRAM 27') { Write-Output "FALHA: contou errado:`n$o"; exit 1 }
$o2 = (& python -I $script (Join-Path $fx 'antes.txt') (Join-Path $fx 'antes.txt') 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0) { Write-Output "FALHA: sequencia igual deveria passar`n$o2"; exit 1 }
Write-Output 'OK: efeito apagado e detectado'; exit 0
