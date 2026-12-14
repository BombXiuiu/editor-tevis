# Teste 111 - ficha de projeto finalizado (editor 2, 2026-12-13)
# Ideia dele: pasta com os projetos finalizados para o Claude consultar sem abrir projeto por projeto.
# Confere (Editor\_ferramentas\ficha_projeto.py):
#   1. fixture do teste 025 (boa.prproj.xml): gera ficha (codigo 0) e sequencia que nao existe da codigo 2;
#   2. com a copia do 12-12 Tevis em PROJETOS FINALIZADOS: a ficha mostra a DOOM curta (correcao dele, 11:37, 2.9 s)
#      e os 3 Banido (2:30, 5:28, 11:26), com a fala junto.
# Retorna 0 se passou, 1 se falhou. So le (a ficha de teste vai para a Temp).
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\ficha_projeto.py'
$pf = Join-Path $env:USERPROFILE 'Desktop\PROJETOS FINALIZADOS\12-12 Tevis'
$tmp = Join-Path $env:TEMP 'teste111_ficha.md'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path $script)) { Write-Output "FALHA: ficha_projeto.py nao existe"; exit 1 }
$falhas = @()
$fx = Join-Path $PSScriptRoot 'fixtures\025\boa.prproj.xml'
& python -I $script $fx 'TIME LINE (trilha)' --saida $tmp | Out-Null; if ($LASTEXITCODE -ne 0) { $falhas += "fixture deveria gerar ficha" }
& python -I $script $fx 'NAO EXISTE' --saida $tmp | Out-Null; if ($LASTEXITCODE -ne 2) { $falhas += "sequencia inexistente deveria dar 2" }
$prj = Join-Path $pf '12-12 Tevis (final).prproj'
if (Test-Path -LiteralPath $prj) {
  & python -I $script $prj 'TIME LINE (final 13-12)' --fala (Join-Path $pf 'fala.tsv') --saida $tmp | Out-Null
  $t = Get-Content $tmp -Raw -Encoding utf8
  if ($t -notmatch '11:37\.0 MUSICA Mick Gordon[^\n]*\(2\.9 s') { $falhas += "ficha sem a DOOM curta em 11:37" }
  if (([regex]::Matches($t, 'SFX Banido')).Count -ne 3) { $falhas += "ficha deveria ter 3 Banido" }
  if ($t -notmatch 'interesseiras') { $falhas += "ficha sem a fala" }
} else { Write-Output "aviso: copia do 12-12 Tevis nao encontrada, so a fixture foi conferida" }
Remove-Item $tmp -ErrorAction SilentlyContinue
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: ficha de projeto finalizado'; exit 0
