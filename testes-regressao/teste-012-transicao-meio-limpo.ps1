# Teste 012 - transicao da propaganda com o meio limpo (2026-12-09)
# Bug: a transicao chroma key foi posta por cima da cena; o jogo/webcam e o audio da voz continuavam tocando no meio
# dela (tela coberta). O usuario corrigiu a de 3:26 e pediu as outras (5:59 e 8:29) antes da trilhagem.
# Certo: cena ate o 1o corte da transicao, nada em V1/V2/A1/A2 no meio, continuacao no 2o corte (empurra o resto).
# Confere (com Editor\_ferramentas\transicao_meio.py): fixture com o bug FALHA, a boa passa, e o projeto do ovo passa.
# Retorna 0 se passou, 1 se falhou. So le: nao mexe no projeto do Premiere.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\transicao_meio.py'
$fx = Join-Path $PSScriptRoot 'fixtures\012'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: transicao_meio.py nao existe em $script"; exit 1 }
function Run-Check($p) { $o = & python -I $script $p 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-Check (Join-Path $fx 'boa.prproj.xml'); if ($r.code -ne 0) { $falhas += "fixture boa deveria passar:`n$($r.out)" }
$r = Run-Check (Join-Path $fx 'com_bug.prproj.xml')
if ($r.code -ne 1) { $falhas += "fixture com_bug deveria falhar (codigo 1) e deu $($r.code):`n$($r.out)" }
elseif ($r.out -notmatch 'meio da transicao') { $falhas += "fixture com_bug falhou pelo motivo errado:`n$($r.out)" }
if (Test-Path -LiteralPath $Projeto) {
  $r = Run-Check $Projeto
  if ($r.code -ne 0) { $falhas += "projeto real:`n$($r.out)" } else { Write-Output $r.out }
} else { Write-Output "aviso: projeto do ovo nao encontrado, so as fixtures foram conferidas" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: meio das transicoes limpo'; exit 0
