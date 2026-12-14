# Teste 115 - o resumo dos testes mostra os avisos (editor 2, 2026-12-13)
# Bug: o rodar-testes.ps1 mostrava so "PASSOU" para teste que passou com aviso (ex.: "aviso: projeto do ovo nao
# encontrado, so as fixtures foram conferidas"). O editor nao via que a conferencia de verdade tinha sido pulada.
# Correcao: teste que passa e escreve "aviso: ..." aparece como "PASSOU (aviso)", com as linhas do aviso embaixo, e o
# total diz quantos tiveram aviso.
# Confere: numa pasta temporaria com 3 testes falsos (um limpo, um com aviso, um que falha), roda o rodar-testes.ps1
# -Pasta <temporaria> e exige as 3 linhas certas, a linha do aviso, o total e a saida 1.
# Retorna 0 se passou, 1 se falhou. Tudo o que cria fica numa pasta temporaria.
$falhas = @()
$rodar = Join-Path (Split-Path -Parent $MyInvocation.MyCommand.Path) 'rodar-testes.ps1'
$txt = Get-Content -LiteralPath $rodar -Raw
if ($txt -notmatch 'param\(' -or $txt -notmatch '\$Pasta') {
  # sem o -Pasta ele rodaria a pasta real (e este teste de novo, sem fim)
  Write-Output 'FALHA: rodar-testes.ps1 nao aceita -Pasta (versao antiga, que esconde os avisos)'; exit 1
}
$tmp = Join-Path $env:TEMP ("teste115-" + [guid]::NewGuid().ToString('N'))
try {
  New-Item -ItemType Directory -Force $tmp | Out-Null
  Set-Content -LiteralPath (Join-Path $tmp 'teste-901-limpo.ps1') -Value 'Write-Output "OK: tudo certo"; exit 0' -Encoding ASCII
  Set-Content -LiteralPath (Join-Path $tmp 'teste-902-com-aviso.ps1') -Value 'Write-Output "aviso: faltou o projeto X, so as fixtures"; Write-Output "OK: fixtures"; exit 0' -Encoding ASCII
  Set-Content -LiteralPath (Join-Path $tmp 'teste-903-falha.ps1') -Value 'Write-Output "FALHA: quebrou"; exit 1' -Encoding ASCII
  $saida = & powershell -NoProfile -ExecutionPolicy Bypass -File $rodar -Pasta $tmp 2>&1 | Out-String
  $cod = $LASTEXITCODE
  $linhas = @($saida -split "`r?`n")
  if ($linhas -notcontains 'PASSOU  teste-901-limpo') { $falhas += 'teste limpo nao apareceu como "PASSOU"' }
  if ($linhas -notcontains 'PASSOU (aviso)  teste-902-com-aviso') { $falhas += 'teste com aviso nao apareceu como "PASSOU (aviso)"' }
  if (-not ($linhas | Where-Object { $_ -match '^\s+aviso: faltou o projeto X' })) { $falhas += 'a linha do aviso nao apareceu embaixo do teste' }
  if ($linhas -notcontains 'FALHOU  teste-903-falha') { $falhas += 'teste que falha nao apareceu como "FALHOU"' }
  if ($saida -notmatch '3 teste\(s\), 1 falha\(s\), 1 com aviso') { $falhas += 'o total nao conta os avisos' }
  if ($cod -ne 1) { $falhas += "rodar-testes.ps1 saiu $cod com um teste falhando (esperado 1)" }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: o resumo mostra PASSOU (aviso) com a linha do aviso'; exit 0
