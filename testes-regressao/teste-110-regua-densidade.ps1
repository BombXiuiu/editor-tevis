# Teste 110 - regua de densidade (editor 2, 12-12 Tevis, 2026-12-13)
# Pedido: o proximo video nao pode ter "o meio com poucos efeitos sonoros, poucas variacoes de presets". O 12-12 Tevis
# e a regua (Editor\_ferramentas\regua_12-12_Tevis.json). Confere com densidade.py:
#   1. a TIME LINE (final 13-12) passa na propria regua (codigo 0);
#   2. a TIME LINE so com a base (sem zoom/preset/SFX) falha (codigo 1) - o caso "video vazio";
#   3. a TIME LINE (zooms 5) (sem presets e sem SFX) falha.
# Precisa do projeto 12-12 Tevis; sem ele so avisa. Retorna 0 se passou, 1 se falhou. So le.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\12-12 Tevis\12-12 Tevis.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\densidade.py'
$ref = Join-Path $PSScriptRoot 'fixtures\110\regua.json'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: densidade.py nao existe"; exit 1 }
if (-not (Test-Path -LiteralPath $Projeto)) { Write-Output "aviso: projeto 12-12 Tevis nao encontrado, teste pulado"; exit 0 }
$falhas = @()
function Run-D($s, $etapa) { $o = & python -I $script $Projeto $s --ini 71 --comparar $ref --etapa $etapa 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-D 'TIME LINE (final 13-12)' 'trilha'; if ($r.code -ne 0) { $falhas += "final deveria passar:`n$($r.out)" }
$r = Run-D 'TIME LINE' 'montagem'; if ($r.code -ne 1) { $falhas += "base sem edicao deveria falhar (deu $($r.code))" }
$r = Run-D 'TIME LINE (zooms 5)' 'montagem'; if ($r.code -ne 1 -or $r.out -notmatch 'preset') { $falhas += "so zooms deveria falhar por preset:`n$($r.out)" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: regua de densidade pega video com pouca edicao e aceita o 12-12 Tevis'; exit 0
