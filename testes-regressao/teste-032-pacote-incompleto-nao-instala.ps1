# Teste 032 - instalador do pacote do editor 2 nao instala pacote incompleto (2026-12-11)
# Problema: o pacote foi pelo Google Drive, que divide pastas grandes em varios .zip. O editor 2 baixou so a 1a
# parte: faltaram os modelos do Whisper e musicas, e nada avisava (o INSTALAR.ps1 seguia com o que tinha).
# Correcao: _instalador\LISTA-DO-PACOTE.txt (caminho + tamanho de cada arquivo) e _instalador\COMPLETAR.ps1;
# o INSTALAR.ps1 confere a lista antes de tudo e para, sem criar nada, se faltar arquivo.
# Confere: (1) monta um pacote falso numa pasta temporaria, com a lista pedindo um arquivo que nao veio, roda o
# INSTALAR.ps1 -SoArquivos e exige que ele pare (saida 1) sem criar a Area de Trabalho da casa de teste;
# (2) se o pacote real existe na Area de Trabalho, ele tem que estar completo pela propria lista.
# Retorna 0 se passou, 1 se falhou. So le o pacote; tudo o que cria fica numa pasta temporaria.
# 13/12/2026 (editor 2): o teste procurava so "Desktop\PACOTE EDITOR 2", mas neste PC o pacote se chama "PACOTE EDITOR
# BOLSONARO": ele pulava sem conferir nada. Agora procura qualquer "PACOTE EDITOR*" da Area de Trabalho que tenha o
# _instalador\INSTALAR.ps1 (o mais novo). -Desktop: outra Area de Trabalho (o teste-118 usa uma falsa).
param([string]$Pacote = '', [string]$Desktop = (Join-Path $env:USERPROFILE 'Desktop'))
$falhas = @()
if (-not $Pacote) {
  $achado = Get-ChildItem -LiteralPath $Desktop -Directory -Filter 'PACOTE EDITOR*' -ErrorAction SilentlyContinue |
    Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName '_instalador\INSTALAR.ps1') } |
    Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if ($achado) { $Pacote = $achado.FullName }
}
if (-not $Pacote -or -not (Test-Path -LiteralPath (Join-Path $Pacote '_instalador\INSTALAR.ps1'))) {
  Write-Output "aviso: nenhum pacote do editor (Desktop\PACOTE EDITOR* com _instalador\INSTALAR.ps1); nada a conferir"; exit 0
}
$tmp = Join-Path $env:TEMP ("teste032-" + [guid]::NewGuid().ToString('N'))
try {
  $fake = Join-Path $tmp 'pacote'; $casa = Join-Path $tmp 'casa'
  New-Item -ItemType Directory -Force (Join-Path $fake '_instalador'), (Join-Path $fake 'Desktop\Arquivos'), $casa | Out-Null
  Copy-Item -LiteralPath (Join-Path $Pacote '_instalador\INSTALAR.ps1') (Join-Path $fake '_instalador\')
  $comp = Join-Path $Pacote '_instalador\COMPLETAR.ps1'
  if (Test-Path -LiteralPath $comp) { Copy-Item -LiteralPath $comp (Join-Path $fake '_instalador\') }
  else { $falhas += 'falta _instalador\COMPLETAR.ps1 no pacote' }
  Set-Content -LiteralPath (Join-Path $fake 'Desktop\Arquivos\veio.txt') -Value 'ok' -Encoding ASCII -NoNewline
  [IO.File]::WriteAllLines((Join-Path $fake '_instalador\LISTA-DO-PACOTE.txt'),
    [string[]]@("2`tDesktop\Arquivos\veio.txt", "1617884929`twhisper-modelos\hub\model.bin"), (New-Object Text.UTF8Encoding($false)))
  $saida = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $fake '_instalador\INSTALAR.ps1') -Casa $casa -SoArquivos 2>&1 | Out-String
  $cod = $LASTEXITCODE
  if ($cod -eq 0) { $falhas += 'INSTALAR.ps1 terminou com sucesso num pacote incompleto' }
  if (Test-Path -LiteralPath (Join-Path $casa 'Desktop')) { $falhas += 'INSTALAR.ps1 comecou a instalar (criou a Area de Trabalho) com o pacote incompleto' }
  if ($saida -notmatch 'model\.bin') { $falhas += 'INSTALAR.ps1 nao disse qual arquivo falta' }

  if (Test-Path -LiteralPath $comp) {
    $r = & powershell -NoProfile -ExecutionPolicy Bypass -File $comp -Pacote $Pacote -SoConferir 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { $falhas += "o pacote da Area de Trabalho esta incompleto pela propria lista: $(($r.Trim() -split "`n")[-1])" }
  }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output ("OK: pacote incompleto nao instala; o pacote '{0}' esta completo" -f (Split-Path -Leaf $Pacote))
exit 0
