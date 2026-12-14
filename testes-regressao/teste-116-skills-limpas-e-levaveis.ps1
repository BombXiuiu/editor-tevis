# Teste 116 - skills de video longo limpas e levaveis para o outro PC (editor 2, 2026-12-13)
# Bugs achados na varredura de 13/12: marcadores <ASSIM> ainda nao preenchidos na longo-2 (pasta das trilhas, sons de
# certo/errado, projetos de presets); 14 exemplos do 12-12 lendo a pasta temporaria do Claude (scratchpad, que e
# apagada); caminhos com C:\Users\PICHAU (no outro PC o usuario pode ter outro nome); e a longo-2 com 50 KB, com o
# aviso velho de MCP "desinstalado" e as receitas da dupla misturadas com as do video solo.
# Confere nas skills longo-* do banco:
#   1. nenhum marcador de configuracao <MAIUSCULAS_COM_TRACO> em .md, .py, .jsx, .js, .ps1;
#   2. nenhum caminho da pasta temporaria do Claude (AppData\Local\Temp\claude) em nenhum arquivo de texto;
#   3. nenhum C:\Users\<nome> em .md, .py, .jsx, .js, .ps1 (arquivos de dados .txt/.json/.csv dos exemplos podem ter);
#   4. longo-2-montar: SKILL.md com menos de 30 KB, historico.md existe, sem "desinstalado" no SKILL.md;
#   5. exemplos do 12-12: plano_zooms5.py com as dependencias do lado (plano_zooms2.py e plano_zooms3.py) e os 3
#      LEIA-ME explicando que "12-12" e o nome do projeto.
# Retorna 0 se passou, 1 se falhou. So le.
param([string]$Banco = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills'))
$falhas = @()
$utf8 = New-Object Text.UTF8Encoding($false)
$codigo = '.md', '.py', '.jsx', '.js', '.ps1'
$texto = $codigo + '.txt', '.json', '.csv'
$skills = Get-ChildItem -LiteralPath $Banco -Directory -Filter 'longo-*'
if ($skills.Count -lt 3) { Write-Output "FALHA: esperava 3 skills longo-* em $Banco, achei $($skills.Count)"; exit 1 }
foreach ($s in $skills) {
  foreach ($f in Get-ChildItem -LiteralPath $s.FullName -Recurse -File | Where-Object { $texto -contains $_.Extension.ToLower() -and $_.FullName -notmatch '\\__pycache__\\' }) {
    $t = [IO.File]::ReadAllText($f.FullName, $utf8)
    $rel = $f.FullName.Substring($Banco.Length + 1)
    if ($t -match 'AppData\\{1,2}Local\\{1,2}Temp\\{1,2}claude') { $falhas += "caminho da pasta temporaria do Claude em $rel" }
    if ($codigo -contains $f.Extension.ToLower()) {
      $m = [regex]::Match($t, '<[A-Z]+_[A-Z_0-9]+>')
      if ($m.Success) { $falhas += "marcador $($m.Value) nao preenchido em $rel" }
      $m = [regex]::Match($t, '(?i)\b[a-z]:\\{1,2}users\\{1,2}(?![<%$])\w+')
      if ($m.Success) { $falhas += "caminho fixo deste PC ($($m.Value)) em $rel; use %USERPROFILE% / expanduser" }
    }
  }
}
$l2 = Join-Path $Banco 'longo-2-montar'
$sk = Get-Item -LiteralPath (Join-Path $l2 'SKILL.md')
if ($sk.Length -ge 30KB) { $falhas += ("longo-2-montar\SKILL.md com {0:N0} KB (limite 30 KB; historico vai no historico.md)" -f ($sk.Length / 1KB)) }
if (-not (Test-Path -LiteralPath (Join-Path $l2 'historico.md'))) { $falhas += 'longo-2-montar sem historico.md' }
if ([IO.File]::ReadAllText($sk.FullName, $utf8) -match 'desinstalado') { $falhas += 'longo-2-montar\SKILL.md ainda fala do MCP "desinstalado"' }
$ex = Join-Path $l2 'scripts\exemplos-12-12'
foreach ($n in 'plano_zooms2.py', 'plano_zooms3.py') { if (-not (Test-Path -LiteralPath (Join-Path $ex $n))) { $falhas += "exemplos-12-12 da longo-2 sem $n (o plano_zooms5.py precisa dele)" } }
foreach ($s in 'longo-1-decupar', 'longo-2-montar', 'longo-3-trilhar') {
  $lm = Join-Path $Banco "$s\scripts\exemplos-12-12\LEIA-ME.txt"
  if (-not (Test-Path -LiteralPath $lm)) { $falhas += "$s sem exemplos-12-12\LEIA-ME.txt" }
  elseif ([IO.File]::ReadAllText($lm, $utf8) -notmatch '(?i)nome do projeto') { $falhas += "$s\scripts\exemplos-12-12\LEIA-ME.txt nao explica o que e o 12-12" }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: skills longo-* sem marcador, sem pasta temporaria, sem caminho fixo do PC; longo-2 enxuta; exemplos completos'; exit 0
