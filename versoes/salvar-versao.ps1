# Salva uma versao completa do cerebro do editor (tudo que define o resultado da edicao).
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File salvar-versao.ps1 -Nome "v1" -Descricao "texto"
param([Parameter(Mandatory=$true)][string]$Nome, [string]$Descricao = "")
$ErrorActionPreference = 'Stop'
$U = $env:USERPROFILE
$raiz = $PSScriptRoot
$destino = Join-Path $raiz ("{0} - {1}" -f $Nome, (Get-Date -Format 'yyyy-MM-dd'))
if (Test-Path -LiteralPath $destino) { Write-Host "JA EXISTE: $destino (escolha outro nome)"; exit 1 }
New-Item -ItemType Directory -Path $destino | Out-Null

# parte -> (origem, destino, pastas fora, arquivos fora)
# 13/12/2026 (editor 2): o Editor tambem sem __pycache__ (o Python refaz) e sem o layout das janelas do Obsidian
# (workspace.json): nao sao resultado da edicao. Teste-122.
# 13/12/2026 (editor 2, pacote do GitHub): a pasta da memoria vem do nome do usuario deste PC (ex.: C:\Users\Fulano ->
# C--Users-Fulano), nao fica mais fixa com o nome do PC do editor 2. Teste-123.
$mem = Join-Path $U ('.claude\projects\' + ($U -replace '[^A-Za-z0-9]', '-') + '\memory')
$partes = @(
  @{n='Editor (Obsidian)';      o="$U\Desktop\Editor";                                d='Editor';             x=@('.trash','__pycache__'); xf=@('workspace.json','workspace-mobile.json')},
  @{n='Skills';                 o="$U\Desktop\ClaudeSkills";                          d='ClaudeSkills';       x=@('__pycache__'); xf=@()},
  @{n='Testes de regressao';    o="$U\.claude\testes-regressao";                      d='testes-regressao';   x=@('__pycache__'); xf=@()},
  @{n='Memoria do Claude';      o=$mem;                                               d='memoria';            x=@(); xf=@()},
  @{n='Presets (molde)';        o="$U\Desktop\Arquivos\PRESETS DE EFEITOS";           d='PRESETS DE EFEITOS'; x=@('Adobe Premiere Pro Audio Previews','Adobe Premiere Pro Auto-Save'); xf=@()}
)
# 2026-12-11: ClaudeSkills tem atalhos (junction) para as skills do Criador (Desktop\Criador Skills).
# /XJ = nao seguir atalhos (senao copia as skills do Criador em toda versao do Editor). A contagem tambem pula atalhos.
function Get-ArquivosSemAtalho([string]$pasta) {
  Get-ChildItem -LiteralPath $pasta -Force | ForEach-Object {
    if ($_.PSIsContainer) { if (-not ($_.Attributes -band [IO.FileAttributes]::ReparsePoint)) { Get-ArquivosSemAtalho $_.FullName } }
    else { $_ }
  }
}
$res = @()
foreach ($p in $partes) {
  $alvo = Join-Path $destino $p.d
  $ra = @($p.o, $alvo, '/E', '/XJ', '/R:1', '/W:1', '/NFL', '/NDL', '/NJH', '/NJS', '/NP')
  if ($p.x.Count) { $ra += '/XD'; $ra += $p.x }
  if ($p.xf.Count) { $ra += '/XF'; $ra += $p.xf }
  & robocopy @ra | Out-Null
  if ($LASTEXITCODE -ge 8) { Write-Host "FALHOU ao copiar $($p.n) (robocopy $LASTEXITCODE)"; exit 1 }
  $nO = @(Get-ArquivosSemAtalho $p.o | Where-Object { $f=$_.FullName; $nm=$_.Name; -not ($p.x | Where-Object { $f -like "*\$_\*" }) -and ($p.xf -notcontains $nm) }).Count
  $nD = (Get-ChildItem -LiteralPath $alvo -Recurse -File -Force).Count
  if ($nO -ne $nD) { Write-Host "FALHOU: $($p.n) tem $nO arquivos e a copia $nD"; exit 1 }
  $res += "{0}: {1} arquivos" -f $p.n, $nD
}
Copy-Item -LiteralPath "$U\.claude\CLAUDE.md" -Destination $destino
$pf = Get-ChildItem -LiteralPath "$U\Documents\Adobe\Premiere Pro" -Recurse -Filter '*.prfpset' -ErrorAction SilentlyContinue
if ($pf) { $dp = Join-Path $destino 'premiere-presets'; New-Item -ItemType Directory $dp | Out-Null; $pf | Copy-Item -Destination $dp; $res += "Presets salvos do Premiere (.prfpset): $($pf.Count)" }
# Biblioteca Arquivos: grande demais para copiar a cada versao; guarda a lista (caminho e tamanho).
$arq = "$U\Desktop\Arquivos"
$lista = Get-ChildItem -LiteralPath $arq -Recurse -File | Where-Object { $_.FullName -notlike "*\PRESETS DE EFEITOS\*" } |
  ForEach-Object { "{0}`t{1}" -f $_.FullName.Substring($arq.Length + 1), $_.Length }
$lista | Set-Content -LiteralPath (Join-Path $destino 'Arquivos - lista.txt') -Encoding UTF8
$res += "Biblioteca Arquivos (so a lista): $($lista.Count) arquivos"
$info = @("# Versao $Nome", "", "Salva em: $(Get-Date -Format 'yyyy-MM-dd HH:mm')", "", $Descricao, "", "## O que tem aqui") + ($res | ForEach-Object { "- $_" }) + @("- CLAUDE.md (instrucoes globais)")
$info | Set-Content -LiteralPath (Join-Path $destino 'VERSAO.md') -Encoding UTF8
Write-Host "OK: versao salva em $destino"
$res | ForEach-Object { Write-Host "  $_" }
exit 0
