# Teste 109 - fala_trilha.py aceita faixa vazia nas duas sequencias (editor 2, 12-12 Tevis, 2026-12-13)
# Bug: neste video o audio do jogo veio mudo e a A1 foi tirada na base. O fala_trilha.py dava "a montagem nao tem
# clipes nessa faixa" e saia 1 (falso erro), mesmo com a fala (A2) igual.
# Fixture: a do teste 025 (boa), conferindo uma faixa que nao tem clipes em nenhuma das duas sequencias.
# Tem que passar (codigo 0). A fixture com o bug do 025 continua falhando.
# Retorna 0 se passou, 1 se falhou. So le.
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\fala_trilha.py'
$fx = Join-Path $PSScriptRoot 'fixtures\025'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: fala_trilha.py nao existe"; exit 1 }
$o = (& python -I $script (Join-Path $fx 'boa.prproj.xml') 'TIME LINE (teste presets)' 'TIME LINE (trilha)' '9,1' 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0) { Write-Output "FALHA: faixa vazia nas duas deveria passar, deu $LASTEXITCODE`n$o"; exit 1 }
$o2 = (& python -I $script (Join-Path $fx 'com_bug.prproj.xml') 'TIME LINE (teste presets)' 'TIME LINE (trilha)' '9,1' 2>&1) -join "`n"
if ($LASTEXITCODE -ne 1) { Write-Output "FALHA: a fala com o bug ainda tem que falhar`n$o2"; exit 1 }
Write-Output 'OK: faixa vazia nas duas nao e erro, fala faltando continua sendo'; exit 0
