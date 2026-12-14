# Teste 122 - versoes do cerebro sem __pycache__ nem layout do Obsidian (editor 2, 2026-12-13)
# Bug: o salvar-versao.ps1 tirava o __pycache__ das skills e dos testes, mas nao do Editor (_ferramentas\__pycache__
# foi parar nas versoes v2.3 e v2.4), e guardava o workspace.json (layout das janelas do Obsidian), que nao e resultado
# da edicao. As skills do kepano continuam nas versoes deste PC (so nao vao na exportacao para o editor 1).
# Confere: (1) salvar-versao.ps1 tira __pycache__ e workspace.json do Editor; (2) restaurar-versao.ps1 nao apaga os de
# agora (deixa __pycache__ e workspace.json fora do /MIR); (3) a versao salva mais nova nao tem __pycache__ nem
# workspace.json.
# Retorna 0 se passou, 1 se falhou. So le.
param([string]$Versoes = (Join-Path $env:USERPROFILE ('Desktop\C' + [char]0xE9 + 'rebro - vers' + [char]0xF5 + 'es')))
if (-not (Test-Path -LiteralPath $Versoes)) { Write-Output "aviso: pasta de versoes nao encontrada ($Versoes); nada a conferir"; exit 0 }
$falhas = @()
$sal = Get-Content -LiteralPath (Join-Path $Versoes 'salvar-versao.ps1') -Raw
$ed = [regex]::Match($sal, "(?m)^.*d='Editor'.*$").Value
if ($ed -notmatch '__pycache__') { $falhas += 'salvar-versao.ps1 nao tira o __pycache__ do Editor' }
if ($ed -notmatch 'workspace\.json') { $falhas += 'salvar-versao.ps1 nao tira o workspace.json do Obsidian' }
if ($sal -notmatch "'/XF'") { $falhas += 'salvar-versao.ps1 nao passa /XF para o robocopy' }
$res = Get-Content -LiteralPath (Join-Path $Versoes 'restaurar-versao.ps1') -Raw
$ed = [regex]::Match($res, "(?m)^.*s='Editor'.*$").Value
if ($ed -notmatch '__pycache__' -or $ed -notmatch 'workspace\.json' -or $res -notmatch "'/XF'") { $falhas += 'restaurar-versao.ps1 apagaria o __pycache__/workspace.json de agora no /MIR' }
$nova = Get-ChildItem -LiteralPath $Versoes -Directory | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'VERSAO.md') } | Sort-Object CreationTime | Select-Object -Last 1
if ($nova) {
  $pc = @(Get-ChildItem -LiteralPath $nova.FullName -Recurse -Directory -Filter '__pycache__' -ErrorAction SilentlyContinue)
  if ($pc.Count) { $falhas += "a versao '$($nova.Name)' guardou $($pc.Count) pasta(s) __pycache__" }
  $ws = @(Get-ChildItem -LiteralPath (Join-Path $nova.FullName 'Editor\.obsidian') -Filter 'workspace*.json' -ErrorAction SilentlyContinue)
  if ($ws.Count) { $falhas += "a versao '$($nova.Name)' guardou o layout do Obsidian (workspace.json)" }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output "OK: versoes sem __pycache__ nem workspace.json (mais nova: $($nova.Name))"; exit 0
