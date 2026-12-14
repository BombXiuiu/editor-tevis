# Teste 117 - catalogo de sons gerado da pasta Arquivos e em dia (editor 2, 2026-12-13)
# Bug: a nota "Catalogo de sons e musicas" do cerebro era feita a mao (10/12) e ficou velha: o minecraft_click e uns 60
# sons novos da pasta geral EFEITOS SONOROS nao estavam nela, e o Claude escolhe som pelo catalogo.
# Correcao: _ferramentas\catalogo_sons.py gera a nota (--gravar) e confere se ela esta em dia (sem --gravar).
# Confere:
#   1. numa pasta Arquivos falsa: o catalogo gerado tem os sons dos momentos e da pasta geral, e NAO tem os das pastas
#      que nunca entram (MUSICA GERAL\_NAO USAR, _RISCO), dos presets (tem notas proprias) nem arquivos que nao sao som;
#   2. som novo na pasta: a conferencia sai 1 e diz qual falta; depois de regerar, sai 0;
#   3. o catalogo de verdade: se estiver velho, so AVISA (som novo nao e erro; basta regerar).
# Retorna 0 se passou, 1 se falhou. So le o cerebro; tudo o que cria fica numa pasta temporaria.
$falhas = @(); $avisos = @()
$py = Join-Path $env:USERPROFILE 'Tools\whisper-gpu\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $py)) { $py = 'python' }
$script = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\catalogo_sons.py'
if (-not (Test-Path -LiteralPath $script)) { Write-Output 'FALHA: _ferramentas\catalogo_sons.py nao existe'; exit 1 }
$env:PYTHONIOENCODING = 'utf-8'
$E = [char]0xC9; $U = [char]0xDA; $A = [char]0xC3
$tmp = Join-Path $env:TEMP ("teste117-" + [guid]::NewGuid().ToString('N'))
try {
  $arq = Join-Path $tmp 'Arquivos'; $nota = Join-Path $tmp 'catalogo.md'
  $arquivos = @(
    "COM${E}DIA\01 Momento engracado\EFEITOS SONOROS\Bamboo Hit.mp3",
    "EFEITOS SONOROS\minecraft_click.mp3",
    "EFEITOS SONOROS\LEIA-ME.txt",
    "M${U}SICA GERAL\_N${A}O USAR (musica de jogo)\TENS${A}O\Proibida.mp3",
    "M${U}SICA GERAL\_RISCO (origem nao confirmada)\CALMA\Arriscada.mp3",
    "PRESETS DE EFEITOS\ARQUIVOS DOS PRESETS\EFEITOS SONOROS\SomDePreset.mp3",
    "PRESET DE M${U}SICA\M${A}DIAS\MusicaDoPreset.mp3")
  foreach ($f in $arquivos) { $p = Join-Path $arq $f; New-Item -ItemType Directory -Force (Split-Path -Parent $p) | Out-Null; Set-Content -LiteralPath $p -Value 'x' -Encoding ASCII }
  $s = & $py -I $script --arquivos $arq --nota $nota --gravar 2>&1 | Out-String
  if ($LASTEXITCODE -ne 0) { $falhas += "gerar o catalogo falhou: $($s.Trim())" }
  else {
    $t = [IO.File]::ReadAllText($nota, (New-Object Text.UTF8Encoding($false)))
    foreach ($ok in 'Bamboo Hit', 'minecraft_click') { if ($t -notmatch [regex]::Escape($ok)) { $falhas += "o catalogo nao tem '$ok'" } }
    foreach ($nao in 'Proibida', 'Arriscada', 'SomDePreset', 'MusicaDoPreset', 'LEIA-ME') { if ($t -match $nao) { $falhas += "o catalogo tem '$nao' (pasta ou arquivo que nao entra)" } }
    $s = & $py -I $script --arquivos $arq --nota $nota 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { $falhas += "catalogo recem-gerado nao saiu em dia: $($s.Trim())" }
    Set-Content -LiteralPath (Join-Path $arq 'EFEITOS SONOROS\Som Novo.wav') -Value 'x' -Encoding ASCII
    $s = & $py -I $script --arquivos $arq --nota $nota 2>&1 | Out-String
    if ($LASTEXITCODE -ne 1) { $falhas += 'som novo na pasta e a conferencia nao acusou (esperado sair 1)' }
    elseif ($s -notmatch 'Som Novo') { $falhas += 'a conferencia nao disse qual som falta' }
    & $py -I $script --arquivos $arq --nota $nota --gravar | Out-Null
    $null = & $py -I $script --arquivos $arq --nota $nota 2>&1
    if ($LASTEXITCODE -ne 0) { $falhas += 'depois de regerar, a conferencia ainda acusa diferenca' }
  }
  $s = & $py -I $script 2>&1 | Out-String
  if ($LASTEXITCODE -eq 1) { $avisos += "catalogo de sons desatualizado; rode: python -I Desktop\Editor\_ferramentas\catalogo_sons.py --gravar ($((($s.Trim() -split "`n")[1]).Trim()))" }
  elseif ($LASTEXITCODE -eq 2) { $avisos += 'pasta Desktop\Arquivos nao encontrada; o catalogo de verdade nao foi conferido' }
  elseif ($LASTEXITCODE -ne 0) { $falhas += "conferir o catalogo de verdade deu erro: $($s.Trim())" }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
$avisos | ForEach-Object { Write-Output "aviso: $_" }
Write-Output 'OK: catalogo de sons gerado da pasta Arquivos, sem as pastas proibidas, e acusa som novo'; exit 0
