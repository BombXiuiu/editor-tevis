# Volta o cerebro inteiro para uma versao salva. Antes, salva o estado atual como "antes-de-restaurar".
# Feche o Premiere (PRESETS.prproj) e o Obsidian antes.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File restaurar-versao.ps1 -Versao "v1 - 2026-12-09" -Confirmar
param([Parameter(Mandatory=$true)][string]$Versao, [switch]$Confirmar)
$ErrorActionPreference = 'Stop'
$U = $env:USERPROFILE
$src = Join-Path $PSScriptRoot $Versao
if (-not (Test-Path -LiteralPath (Join-Path $src 'VERSAO.md'))) { Write-Host "Versao nao encontrada: $src"; exit 1 }
if (-not $Confirmar) { Write-Host "Isto troca o cerebro atual pela versao '$Versao'. Rode de novo com -Confirmar."; exit 2 }
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'salvar-versao.ps1') -Nome ("antes-de-restaurar-" + (Get-Date -Format 'HHmm')) -Descricao "Estado antes de restaurar $Versao"
if ($LASTEXITCODE -ne 0) { Write-Host "Nao consegui salvar o estado atual. Nada foi trocado."; exit 1 }
# 13/12/2026: as versoes nao guardam __pycache__ nem o workspace.json do Obsidian; ficam fora do /MIR para nao
# apagar os de agora (salvar-versao.ps1, teste-122).
# 13/12/2026 (editor 2, pacote do GitHub): a pasta da memoria vem do nome do usuario deste PC, nao fica fixa. Teste-123.
$mem = Join-Path $U ('.claude\projects\' + ($U -replace '[^A-Za-z0-9]', '-') + '\memory')
$partes = @(
  @{s='Editor';             d="$U\Desktop\Editor";                                x=@('.trash','__pycache__'); xf=@('workspace.json','workspace-mobile.json')},
  @{s='ClaudeSkills';       d="$U\Desktop\ClaudeSkills";                          x=@()},
  @{s='testes-regressao';   d="$U\.claude\testes-regressao";                      x=@()},
  @{s='memoria';            d=$mem;                                               x=@()},
  @{s='PRESETS DE EFEITOS'; d="$U\Desktop\Arquivos\PRESETS DE EFEITOS";           x=@('Adobe Premiere Pro Audio Previews','Adobe Premiere Pro Auto-Save')}
)
foreach ($p in $partes) {
  # 2026-12-11: ClaudeSkills tem atalhos (junction) para as skills do Criador (Desktop\Criador Skills). O /MIR apagaria
  # os atalhos (e poderia entrar neles e apagar as skills do Criador). /XJ + /XD de cada atalho = atalhos ficam intactos.
  $atalhos = @(Get-ChildItem -LiteralPath $p.d -Directory -Force -ErrorAction SilentlyContinue | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint } | ForEach-Object { $_.FullName })
  $ra = @((Join-Path $src $p.s), $p.d, '/MIR', '/XJ', '/R:1', '/W:1', '/NFL', '/NDL', '/NJH', '/NJS', '/NP')
  $xd = @($p.x) + $atalhos
  if ($xd.Count) { $ra += '/XD'; $ra += $xd }
  if ($p.xf.Count) { $ra += '/XF'; $ra += $p.xf }
  & robocopy @ra | Out-Null
  if ($LASTEXITCODE -ge 8) { Write-Host "FALHOU em $($p.s) (arquivo em uso?). Feche Premiere/Obsidian e rode de novo."; exit 1 }
  Write-Host "ok: $($p.s)"
}
Copy-Item -LiteralPath (Join-Path $src 'CLAUDE.md') -Destination "$U\.claude\CLAUDE.md" -Force
Write-Host "ok: CLAUDE.md"
Write-Host "Restaurado: $Versao. A biblioteca Arquivos nao e trocada: compare com 'Arquivos - lista.txt' da versao."
exit 0
