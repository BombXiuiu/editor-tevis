# Teste 025 - a fala da trilha e a mesma da montagem (2026-12-11)
# Bug (trilha de 10/12, achado por ele em 11/12): na TIME LINE (trilha) do ovo sumiu 1,53 s da fala em 0:08 (ripple
# delete cortou a fonte 69,97-71,50 s em todas as faixas). Parte importante do video; ninguem conferiu antes de
# entregar. "Erro muito grave."
# Confere (com Editor\_ferramentas\fala_trilha.py):
#   1. fixture com o bug (1,53 s da fala faltando) FALHA e a fixture boa passa; a boa tem um video inserido no meio
#      (empurra a timeline) e um corte a mais na voz, que nao podem contar como diferenca;
#   2. no projeto real do ovo, a fala da TIME LINE (trilha) e igual a da TIME LINE (teste presets).
# Retorna 0 se passou, 1 se falhou. So le: nao mexe no projeto do Premiere.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\fala_trilha.py'
$fx = Join-Path $PSScriptRoot 'fixtures\025'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: fala_trilha.py nao existe em $script"; exit 1 }
function Run-Check($p, $faixas) { $o = & python -I $script $p 'TIME LINE (teste presets)' 'TIME LINE (trilha)' $faixas 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-Check (Join-Path $fx 'boa.prproj.xml') '1'
if ($r.code -ne 0) { $falhas += "fixture boa deveria passar:`n$($r.out)" }
$r = Run-Check (Join-Path $fx 'com_bug.prproj.xml') '1'
if ($r.code -ne 1) { $falhas += "fixture com_bug deveria falhar (codigo 1) e deu $($r.code):`n$($r.out)" }
elseif ($r.out -notmatch 'Falta na trilha: fonte 8\.60-10\.13') { $falhas += "fixture com_bug falhou pelo motivo errado:`n$($r.out)" }
if (Test-Path -LiteralPath $Projeto) {
  $r = Run-Check $Projeto '1,2'
  if ($r.code -ne 0) { $falhas += "projeto real:`n$($r.out)" } else { Write-Output $r.out }
} else { Write-Output "aviso: projeto do ovo nao encontrado, so as fixtures foram conferidas" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: fala da trilha igual a da montagem'; exit 0
