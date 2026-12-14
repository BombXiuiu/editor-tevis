# Teste 010 - audio do nest nao entra nas faixas de audio da timeline (2026-12-09)
# Bug: ao colocar a webcam (nest "_nest webcam") por script na faixa de video V4, o audio do nest entrou junto
# na faixa A4 (8 pedacos). Dobrava a voz/jogo e cortou o fim do SFX que estava ali (Brilho Magico em 6:58).
# O usuario percebeu "nao consigo escutar alguns efeitos sonoros".
# Correcao: travar todas as faixas de audio antes de colocar nest no video e apagar o audio que sobrar.
# Confere (com Editor\_ferramentas\audio_nest.py):
#   1. fixture com o bug (audio de nest numa faixa) FALHA e a fixture boa passa (prova que o teste pega o bug);
#   2. o projeto real do ovo nao tem audio de nest nas sequencias "TIME LINE...".
# Retorna 0 se passou, 1 se falhou. So le: nao mexe no projeto do Premiere.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\audio_nest.py'
$fx = Join-Path $PSScriptRoot 'fixtures\010'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: audio_nest.py nao existe em $script"; exit 1 }
function Run-Check($p) { $o = & python -I $script $p 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-Check (Join-Path $fx 'boa.prproj.xml'); if ($r.code -ne 0) { $falhas += "fixture boa deveria passar:`n$($r.out)" }
$r = Run-Check (Join-Path $fx 'com_bug.prproj.xml')
if ($r.code -ne 1) { $falhas += "fixture com_bug deveria falhar (codigo 1) e deu $($r.code):`n$($r.out)" }
elseif ($r.out -notmatch '_nest webcam') { $falhas += "fixture com_bug falhou pelo motivo errado:`n$($r.out)" }
if (Test-Path -LiteralPath $Projeto) {
  $r = Run-Check $Projeto
  if ($r.code -ne 0) { $falhas += "projeto real:`n$($r.out)" } else { Write-Output $r.out }
} else { Write-Output "aviso: projeto do ovo nao encontrado, so as fixtures foram conferidas" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: nenhum audio de nest nas faixas da timeline'; exit 0
