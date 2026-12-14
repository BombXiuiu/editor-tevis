# Teste 108 - impacto fecha em opacidade 0, shake sem esticar/borda preta, flash com uma cor so (editor 2, 12-12 Tevis, 2026-12-13)
# Bug: o Claude fazia o IMPACTO com opacidade 0 -> 100 (acabava seco: 4:41, 6:11, 12:39), o SHAKE com Transform
# esticando so a altura e sem zoom (borda preta e imagem esticada: 4:48, 5:17, 14:03) e o FLASH da transicao com
# duas cores solidas coladas (8:08).
# Fixture: dump da "TIME LINE (revisao 13-12)" antes das correcoes (tem que FALHAR) e da "revisao 2" (tem que passar).
# Retorna 0 se passou, 1 se falhou. So le.
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\conferir_efeitos.py'
$fx = Join-Path $PSScriptRoot 'fixtures\108'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: conferir_efeitos.py nao existe"; exit 1 }
$o = (& python -I $script (Join-Path $fx 'antes_erro.txt') 2>&1) -join "`n"
if ($LASTEXITCODE -ne 1) { Write-Output "FALHA: os erros deveriam ser achados (codigo 1), deu $LASTEXITCODE`n$o"; exit 1 }
if ($o -notmatch 'ERROS: 16') { Write-Output "FALHA: contou errado:`n$o"; exit 1 }
$o2 = (& python -I $script (Join-Path $fx 'corrigido.txt') 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0) { Write-Output "FALHA: a sequencia corrigida deveria passar`n$o2"; exit 1 }
Write-Output 'OK: impacto, shake e flash conferidos'; exit 0
