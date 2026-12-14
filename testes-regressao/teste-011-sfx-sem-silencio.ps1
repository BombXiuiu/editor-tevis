# Teste 011 - som da timeline nao pode tocar so o silencio do comeco do arquivo (2026-12-09)
# Bug: os presets foram levados do _MOLDE para a timeline do ovo sem o ponto de entrada no arquivo (in point).
# Swoosh 02/03, Mouse Click, Minecraft Morrendo e Stone Sliding tem silencio no comeco; o clipe curto ficava todo no
# silencio (13 sons mudos). O usuario: "nao consigo escutar alguns efeitos sonoros".
# Correcao: ao copiar um preset, levar o in point de cada som igual ao molde (Vegas).
# Confere (com Editor\_ferramentas\sfx_silencio.py):
#   1. fixture com o bug (som entrando no 0 de um arquivo com silencio no comeco) FALHA e a boa passa;
#   2. o projeto real do ovo nao tem som tocando so silencio nas sequencias "TIME LINE...".
#   (o ovo ja esta no ar desde 2026-12-11: os pontos dele listados em conhecidos\ovo-publicado.txt nao contam.)
# Retorna 0 se passou, 1 se falhou. So le: nao mexe no projeto do Premiere.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj'))
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\sfx_silencio.py'
$fx = Join-Path $PSScriptRoot 'fixtures\011'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: sfx_silencio.py nao existe em $script"; exit 1 }
function Run-Check($p) { $o = & python -I $script $p 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
$r = Run-Check (Join-Path $fx 'boa.prproj.xml'); if ($r.code -ne 0) { $falhas += "fixture boa deveria passar:`n$($r.out)" }
$r = Run-Check (Join-Path $fx 'com_bug.prproj.xml')
if ($r.code -ne 1) { $falhas += "fixture com_bug deveria falhar (codigo 1) e deu $($r.code):`n$($r.out)" }
elseif ($r.out -notmatch 'Swoosh 02') { $falhas += "fixture com_bug falhou pelo motivo errado:`n$($r.out)" }
if (Test-Path -LiteralPath $Projeto) {
  $r = Run-Check $Projeto
  if ($r.code -eq 1) {
    # o ovo ja esta no ar (2026-12-11): pontos conhecidos dele nao contam; ponto novo falha (conhecidos\ovo-publicado.txt)
    . (Join-Path $PSScriptRoot 'conhecidos\Filtrar-Conhecidos.ps1')
    $f = Filtrar-Conhecidos '011' $r.out
    if ($f.novos.Count) { $falhas += "projeto real:`n" + ($f.novos -join "`n") }
    elseif ($f.ignorados -eq 0) { $falhas += "projeto real:`n$($r.out)" }
    else { Write-Output "aviso: $($f.ignorados) ponto(s) conhecido(s) do ovo publicado ignorado(s)" }
  } elseif ($r.code -ne 0) { $falhas += "projeto real:`n$($r.out)" } else { Write-Output $r.out }
} else { Write-Output "aviso: projeto do ovo nao encontrado, so as fixtures foram conferidas" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: nenhum som tocando so silencio'; exit 0
