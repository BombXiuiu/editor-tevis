# Teste 024 - copia do nest (zoom/preset) mostra o mesmo momento que esta embaixo (2026-12-11)
# Bug (montagem de 09/12, achado por ele em 11/12): uma copia do _nest gameplay na V3 (ovo 2:47) ficou com o in-point
# 4,13 s atrasado: por cima da cena aparecia outro momento do gameplay. Passou da montagem para a trilha e ele teve
# de apagar a mao. Causa provavel: script que mexia em start/inPoint das copias ao esticar zooms ate o corte.
# Confere (com Editor\_ferramentas\nest_sincronia.py):
#   1. fixture com o bug (copia 4,13 s fora) FALHA e a fixture boa passa; nas duas, uma copia de "outro momento"
#      (diferenca >= 10 s, ex.: previa no comeco) so gera aviso;
#   2. o projeto real do ovo nao tem copia fora de sincronia nas sequencias "TIME LINE...".
#   (o ovo ja esta no ar desde 2026-12-11: os pontos dele listados em conhecidos\ovo-publicado.txt nao contam.)
# Retorna 0 se passou, 1 se falhou. So le: nao mexe no projeto do Premiere.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\nest_sincronia.py'
$fx = Join-Path $PSScriptRoot 'fixtures\024'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: nest_sincronia.py nao existe em $script"; exit 1 }
function Run-Check($p) { $o = & python -I $script $p 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-Check (Join-Path $fx 'boa.prproj.xml')
if ($r.code -ne 0) { $falhas += "fixture boa deveria passar:`n$($r.out)" }
elseif ($r.out -notmatch 'outro momento') { $falhas += "fixture boa deveria avisar a copia de outro momento:`n$($r.out)" }
$r = Run-Check (Join-Path $fx 'com_bug.prproj.xml')
if ($r.code -ne 1) { $falhas += "fixture com_bug deveria falhar (codigo 1) e deu $($r.code):`n$($r.out)" }
elseif ($r.out -notmatch '0:10\.00.*-4\.13 s') { $falhas += "fixture com_bug falhou pelo motivo errado:`n$($r.out)" }
if (Test-Path -LiteralPath $Projeto) {
  $r = Run-Check $Projeto
  if ($r.code -eq 1) {
    # o ovo ja esta no ar (2026-12-11): pontos conhecidos dele nao contam; ponto novo falha (conhecidos\ovo-publicado.txt)
    . (Join-Path $PSScriptRoot 'conhecidos\Filtrar-Conhecidos.ps1')
    $f = Filtrar-Conhecidos '024' $r.out
    if ($f.novos.Count) { $falhas += "projeto real:`n" + ($f.novos -join "`n") }
    elseif ($f.ignorados -eq 0) { $falhas += "projeto real:`n$($r.out)" }
    else { Write-Output "aviso: $($f.ignorados) ponto(s) conhecido(s) do ovo publicado ignorado(s)" }
  } elseif ($r.code -ne 0) { $falhas += "projeto real:`n$($r.out)" } else { Write-Output $r.out }
} else { Write-Output "aviso: projeto do ovo nao encontrado, so as fixtures foram conferidas" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: copias de nest em sincronia'; exit 0
