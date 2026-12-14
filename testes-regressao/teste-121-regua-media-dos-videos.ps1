# Teste 121 - regua de densidade com a media dos videos aprovados (editor 2, 2026-12-13)
# Regra nova do editor 2 (13/12): quando o 2o video for aprovado, a regua deixa de ser so o 12-12 Tevis e vira a MEDIA
# dos videos aprovados. densidade.py --comparar a.json,b.json faz a media dos limites e das medias por minuto.
# Confere, com a regua do 12-12 (fixtures\110\regua.json = A) e copias escaladas numa pasta temporaria, no 12-12 final:
#   1. --comparar A,A passa (igual a usar so A);
#   2. --comparar 2A,A falha (media 1,5A: o 12-12 fica abaixo) - pega quem usasse so a ultima regua;
#   3. --comparar 1,6A;0,2A passa (media 0,9A) - pega quem usasse so a primeira ou a maior;
#   4. a regra esta escrita na regra 6 de "Regras principais da montagem".
# Precisa do projeto 12-12 Tevis (PROJETOS FINALIZADOS ou EDITAR); sem ele so o item 4. Retorna 0 se passou, 1 se falhou.
# So le (as reguas escaladas ficam numa pasta temporaria).
$falhas = @()
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\densidade.py'
$A = Join-Path $PSScriptRoot 'fixtures\110\regua.json'
$utf8 = New-Object Text.UTF8Encoding($false)
$env:PYTHONIOENCODING = 'utf-8'
$regra = Get-ChildItem -LiteralPath (Join-Path $env:USERPROFILE 'Desktop\Editor\2 Montagem') -Filter 'Regras principais da montagem.md' | Select-Object -First 1
if (-not $regra -or [IO.File]::ReadAllText($regra.FullName, $utf8) -notmatch 'dia dos v.deos aprovados') { $falhas += 'regra 6 da montagem nao fala da regua como media dos videos aprovados' }
$proj = @((Join-Path $env:USERPROFILE 'Desktop\PROJETOS FINALIZADOS\12-12 Tevis\12-12 Tevis (final).prproj'),
          (Join-Path $env:USERPROFILE 'Desktop\EDITAR\12-12 Tevis\12-12 Tevis.prproj')) | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $proj) {
  if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
  Write-Output 'aviso: projeto 12-12 Tevis nao encontrado; so a regra escrita foi conferida'; exit 0
}
$tmp = Join-Path $env:TEMP ("teste121-" + [guid]::NewGuid().ToString('N'))
function Escalar([double]$f, [string]$nome) {
  $j = [IO.File]::ReadAllText($A, $utf8) | ConvertFrom-Json
  foreach ($c in 'zoom', 'preset', 'sfx', 'musica') { $j.media.$c = [double]$j.media.$c * $f }
  foreach ($p in $j.minutos.PSObject.Properties) { foreach ($c in 'zoom', 'preset', 'sfx', 'musica') { $p.Value.$c = [double]$p.Value.$c * $f } }
  $dst = Join-Path $tmp $nome
  [IO.File]::WriteAllText($dst, ($j | ConvertTo-Json -Depth 8), $utf8)
  return $dst
}
function Rodar([string]$reguas) {
  $o = & python -I $script $proj 'TIME LINE (final 13-12)' --ini 71 --comparar $reguas --etapa trilha 2>&1
  return @{ code = $LASTEXITCODE; out = ($o -join "`n") }
}
try {
  New-Item -ItemType Directory -Force $tmp | Out-Null
  $r = Rodar "$A,$A"
  if ($r.code -ne 0) { $falhas += "media de A com A deveria passar (deu $($r.code)):`n$($r.out)" }
  elseif ($r.out -notmatch 'media de 2 videos') { $falhas += 'a saida nao diz que a regua e a media de 2 videos' }
  $r = Rodar ((Escalar 2 'a2.json') + ',' + $A)
  if ($r.code -ne 1) { $falhas += "media de 2A com A (1,5A) deveria falhar (deu $($r.code)); usa so a ultima regua?" }
  $r = Rodar ((Escalar 1.6 'a16.json') + ',' + (Escalar 0.2 'a02.json'))
  if ($r.code -ne 0) { $falhas += "media de 1,6A com 0,2A (0,9A) deveria passar (deu $($r.code)); usa so a primeira ou a maior?`n$($r.out)" }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: densidade.py --comparar a,b usa a media das reguas; regra 6 escrita'; exit 0
