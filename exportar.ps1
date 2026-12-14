# Pacote do editor para o GitHub (editor 2, 13/12/2026; teste-123).
# Junta "o Claude do editor": instrucoes (CLAUDE.md), memoria, skills, testes, cerebro (Obsidian), scripts das versoes,
# scripts das ferramentas, presets-molde do Premiere e projetos finalizados. Os PROGRAMAS nao vem (Premiere, Obsidian,
# Python, ffmpeg, auto-editor, Whisper, Git, MCP do Premiere): o LEIA-ME.md diz como instalar cada um.
# Nunca entram: musica com licenca, _NAO USAR, _RISCO, MIDIAS, conversas do Claude, senhas ou e-mails.
# Uso (nesta pasta):  powershell -NoProfile -ExecutionPolicy Bypass -File exportar.ps1
#   -Saida <pasta>        onde montar (padrao: esta pasta)
#   -Casa <pasta>         pasta do usuario de onde copiar (padrao: a deste PC)
#   -SemMidiaDosPresets   deixa de fora os sons e videos dos presets (pasta ARQUIVOS DOS PRESETS)
# So escreve dentro da pasta de saida. Nao mexe em nada do PC. Sai 0 se ok, 1 se achou problema.
param([string]$Saida = $PSScriptRoot, [string]$Casa = $env:USERPROFILE, [switch]$SemMidiaDosPresets)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object Text.UTF8Encoding($false)
# Nomes com acento montados por codigo: este arquivo fica em ASCII (o PowerShell 5.1 le .ps1 sem BOM como ANSI).
$VERSOES_PASTA = 'C' + [char]0xE9 + 'rebro - vers' + [char]0xF5 + 'es'
$VERSOES_MD    = 'Vers' + [char]0xF5 + 'es.md'
$PRESET_MUSICA = 'PRESET DE M' + [char]0xDA + 'SICA'
$PROIBIDAS     = @(('_N' + [char]0xC3 + 'O USAR'), '_RISCO', ('M' + [char]0xCD + 'DIAS'))
$DE_FORA       = @('json-canvas', 'obsidian-bases', 'obsidian-cli', 'obsidian-markdown')  # skills do kepano: cada PC instala
$LIXO_D        = @('__pycache__', '.trash', 'Adobe Premiere Pro Audio Previews', 'Adobe Premiere Pro Auto-Save')
$LIXO_F        = @('workspace.json', 'workspace-mobile.json', '*.pyc')
$PARTES        = @('claude', 'skills', 'testes-regressao', 'cerebro', 'versoes', 'ferramentas', 'premiere', 'projetos-finalizados', 'biblioteca')

$Casa = (Resolve-Path -LiteralPath $Casa).Path.TrimEnd('\')
$casaBarra = $Casa.Replace('\', '/')
$mem = Join-Path $Casa ('.claude\projects\' + ($Casa -replace '[^A-Za-z0-9]', '-') + '\memory')

# Seguranca: so monta numa pasta nova/vazia ou num pacote (marcador .pacote-editor). Assim nunca apaga nada fora dele.
if (Test-Path -LiteralPath $Saida) {
  $tem = @(Get-ChildItem -LiteralPath $Saida -Force)
  if ($tem.Count -and -not (Test-Path -LiteralPath (Join-Path $Saida '.pacote-editor'))) {
    Write-Output "PAREI: a pasta '$Saida' nao e um pacote do editor (falta o arquivo .pacote-editor). Nada foi feito."; exit 1 }
} else { New-Item -ItemType Directory -Path $Saida | Out-Null }
$Saida = (Resolve-Path -LiteralPath $Saida).Path.TrimEnd('\')
[IO.File]::WriteAllText((Join-Path $Saida '.pacote-editor'), "Pasta do pacote do editor (exportar.ps1). Nao apague este arquivo.`r`n", $utf8)

function Limpar-Parte($nome) {
  $p = Join-Path $Saida $nome
  if (Test-Path -LiteralPath $p) {
    $atalhos = @(Get-ChildItem -LiteralPath $p -Recurse -Force | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint })
    if ($atalhos.Count) { throw "Achei atalho dentro de $p ($($atalhos[0].FullName)). Parei para nao apagar nada fora do pacote." }
    Remove-Item -LiteralPath $p -Recurse -Force
  }
}
function Copiar([string]$origem, [string]$destino, [string[]]$arquivos = @(), [switch]$UmNivel, [string[]]$xd = @()) {
  if (-not (Test-Path -LiteralPath $origem)) { Write-Output "  (nao existe neste PC: $origem)"; return }
  $ra = @($origem, $destino) + $arquivos + @('/E', '/XJ', '/R:1', '/W:1', '/NFL', '/NDL', '/NJH', '/NJS', '/NP')
  if ($UmNivel) { $ra += '/LEV:1' }
  $ra += '/XD'; $ra += ($LIXO_D + $xd)
  $ra += '/XF'; $ra += $LIXO_F
  & robocopy @ra | Out-Null
  if ($LASTEXITCODE -ge 8) { throw "robocopy falhou ($LASTEXITCODE) copiando $origem" }
}
function Trocar-Casa([string]$texto) {
  # caminho da pasta do usuario -> %USERPROFILE% (o instalar.ps1 poe o caminho do PC novo)
  $t = [regex]::Replace($texto, [regex]::Escape($Casa), '%USERPROFILE%', 'IgnoreCase')
  return [regex]::Replace($t, [regex]::Escape($casaBarra), '%USERPROFILE%', 'IgnoreCase')
}
function Gravar-Texto([string]$origem, [string]$destino) {
  New-Item -ItemType Directory -Path (Split-Path -Parent $destino) -Force | Out-Null
  [IO.File]::WriteAllText($destino, (Trocar-Casa ([IO.File]::ReadAllText($origem, $utf8))), $utf8)
}

foreach ($p in $PARTES) { Limpar-Parte $p }

# 1. claude: instrucoes globais, memoria e a configuracao do MCP do Premiere (sem segredos)
$cl = Join-Path $Saida 'claude'
Gravar-Texto (Join-Path $Casa '.claude\CLAUDE.md') (Join-Path $cl 'CLAUDE.md')
if (Test-Path -LiteralPath $mem) { Get-ChildItem -LiteralPath $mem -File | ForEach-Object { Gravar-Texto $_.FullName (Join-Path $cl ('memoria\' + $_.Name)) } }
$cj = Join-Path $Casa '.claude.json'
if (Test-Path -LiteralPath $cj) {
  $mcp = ([IO.File]::ReadAllText($cj, $utf8) | ConvertFrom-Json).mcpServers.'premiere-pro'
  if ($mcp) {
    $o = [ordered]@{ type = $mcp.type; command = $mcp.command; args = @($mcp.args | ForEach-Object { Trocar-Casa ([string]$_) }); env = [ordered]@{} }
    if ($mcp.env) { foreach ($e in $mcp.env.PSObject.Properties) {
      $o.env[$e.Name] = if ($e.Name -match '(?i)token|key|secret|pass') { 'PREENCHER' } else { Trocar-Casa ([string]$e.Value) } } }
    [IO.File]::WriteAllText((Join-Path $cl 'mcp-premiere-pro.json'), ($o | ConvertTo-Json -Depth 5), $utf8)
  }
}
# 2. skills do editor (as do Obsidian vem de fora: cada PC instala as suas)
$sk = Join-Path $Casa 'Desktop\ClaudeSkills'
if (Test-Path -LiteralPath $sk) {
  Get-ChildItem -LiteralPath $sk -Directory -Force | Where-Object { -not ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) -and $DE_FORA -notcontains $_.Name } |
    ForEach-Object { Copiar $_.FullName (Join-Path $Saida ('skills\' + $_.Name)) }
}
# 3. testes de regressao  4. cerebro (cofre Editor do Obsidian)
Copiar (Join-Path $Casa '.claude\testes-regressao') (Join-Path $Saida 'testes-regressao')
Copiar (Join-Path $Casa 'Desktop\Editor') (Join-Path $Saida 'cerebro')
# 5. scripts das versoes (as versoes salvas ficam so no PC)
Copiar (Join-Path $Casa ('Desktop\' + $VERSOES_PASTA)) (Join-Path $Saida 'versoes') @('*.ps1', '*.md') -UmNivel
# 6. scripts proprios das ferramentas (os programas nao vem)
$T = Join-Path $Casa 'Tools'
Copiar $T (Join-Path $Saida 'ferramentas') @('*.ps1', '*.md') -UmNivel
Copiar (Join-Path $T 'cache-premiere') (Join-Path $Saida 'ferramentas\cache-premiere') @('*.ps1', '*.py', '*.md') -UmNivel
Copiar (Join-Path $T 'whisper-cpp') (Join-Path $Saida 'ferramentas\whisper-cpp') @('*.ps1', '*.md') -UmNivel
# 7. Premiere: molde de presets, preset de musicas (sem as musicas) e presets salvos (.prfpset)
$A = Join-Path $Casa 'Desktop\Arquivos'
$xdp = @(); if ($SemMidiaDosPresets) { $xdp = @('ARQUIVOS DOS PRESETS') }
Copiar (Join-Path $A 'PRESETS DE EFEITOS') (Join-Path $Saida 'premiere\PRESETS DE EFEITOS') -xd $xdp
Copiar (Join-Path $A $PRESET_MUSICA) (Join-Path $Saida ('premiere\' + $PRESET_MUSICA)) @('*.prproj', '*.xml') -UmNivel
$pp = Join-Path $Casa 'Documents\Adobe\Premiere Pro'
if (Test-Path -LiteralPath $pp) {
  Get-ChildItem -LiteralPath $pp -Recurse -Filter '*.prfpset' -File | ForEach-Object {
    $d = Join-Path $Saida ('premiere\prfpset\' + $_.FullName.Substring($pp.Length + 1).Split('\')[0])
    New-Item -ItemType Directory -Path $d -Force | Out-Null; Copy-Item -LiteralPath $_.FullName -Destination $d }
}
# 8. projetos finalizados (so o projeto e a fala; videos e sons ficam no PC)
Copiar (Join-Path $Casa 'Desktop\PROJETOS FINALIZADOS') (Join-Path $Saida 'projetos-finalizados') @('*.prproj', '*.tsv', '*.md', '*.txt')
# 9. lista da biblioteca Arquivos (os arquivos em si nao vao: muitos tem licenca)
$bl = Join-Path $Saida 'biblioteca'; New-Item -ItemType Directory -Path $bl -Force | Out-Null
if (Test-Path -LiteralPath $A) {
  $lista = Get-ChildItem -LiteralPath $A -Recurse -File -Force | Where-Object { $_.FullName -notmatch 'Adobe Premiere Pro (Audio Previews|Auto-Save)' } |
    ForEach-Object { "{0}`t{1}" -f $_.FullName.Substring($A.Length + 1), $_.Length }
  [IO.File]::WriteAllLines((Join-Path $bl 'Arquivos - lista.txt'), [string[]]$lista, $utf8)
}

# 10. Conferencias: com qualquer problema o pacote NAO pode ir para o GitHub
$erros = @()
$git = Join-Path $Saida '.git'
$todos = @(Get-ChildItem -LiteralPath $Saida -Recurse -Force -File | Where-Object { -not $_.FullName.StartsWith($git + '\') })
foreach ($f in $todos) {
  if ($f.Length -gt 95MB) { $erros += "arquivo grande demais para o GitHub (mais de 95 MB): $($f.FullName)" }
  if ($f.Extension -eq '.jsonl') { $erros += "conversa do Claude no pacote: $($f.FullName)" }
  if ($LIXO_F -contains $f.Name) { $erros += "arquivo de lixo no pacote: $($f.FullName)" }
}
$proib = $PROIBIDAS | ForEach-Object { $_.Normalize([Text.NormalizationForm]::FormC).ToUpperInvariant() }
Get-ChildItem -LiteralPath $Saida -Recurse -Force -Directory | Where-Object { $_.FullName -ne $git -and -not $_.FullName.StartsWith($git + '\') } | ForEach-Object {
  if ($proib -contains $_.Name.Normalize([Text.NormalizationForm]::FormC).ToUpperInvariant()) { $erros += "pasta proibida no pacote: $($_.FullName)" }
  if ($LIXO_D -contains $_.Name) { $erros += "pasta de lixo no pacote: $($_.FullName)" }
}
$reEmail = '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
$reSegredo = 'sk-ant-[A-Za-z0-9_-]{10,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[bp]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----'
$exts = @('.md', '.ps1', '.py', '.jsx', '.js', '.json', '.txt', '.tsv', '.csv', '.canvas', '.base', '.xml', '.yml', '.yaml')
foreach ($f in ($todos | Where-Object { $exts -contains $_.Extension.ToLowerInvariant() })) {
  $t = [IO.File]::ReadAllText($f.FullName, $utf8)
  $m = [regex]::Match($t, $reEmail); if ($m.Success) { $erros += "e-mail no pacote ($($m.Value)): $($f.FullName)" }
  if ([regex]::IsMatch($t, $reSegredo)) { $erros += "parece senha ou chave no pacote: $($f.FullName)" }
}
if (Test-Path -LiteralPath $cl) {
  Get-ChildItem -LiteralPath $cl -Recurse -File | ForEach-Object { $t = [IO.File]::ReadAllText($_.FullName, $utf8)
    if ($t.IndexOf($Casa, [StringComparison]::OrdinalIgnoreCase) -ge 0 -or $t.IndexOf($casaBarra, [StringComparison]::OrdinalIgnoreCase) -ge 0) {
      $erros += "o caminho deste PC ficou em $($_.FullName)" } }
}

# 11. VERSAO.md: versao do cerebro e o que tem em cada parte
$versao = '?'
$vm = Join-Path $Saida ('cerebro\' + $VERSOES_MD)
if (Test-Path -LiteralPath $vm) { $m = [regex]::Match([IO.File]::ReadAllText($vm, $utf8), 'Vers\S+ atual:\W*(v\d+(?:\.\d+)*)'); if ($m.Success) { $versao = $m.Groups[1].Value } }
$linhas = @("# Pacote do editor - versao $versao", '', "Montado em $(Get-Date -Format 'yyyy-MM-dd HH:mm') pelo exportar.ps1.", '', '## O que tem')
foreach ($p in $PARTES) {
  $d = Join-Path $Saida $p
  if (Test-Path -LiteralPath $d) { $fs = @(Get-ChildItem -LiteralPath $d -Recurse -File -Force); $mb = ($fs | Measure-Object Length -Sum).Sum / 1MB
    $linhas += ('- {0}: {1} arquivos, {2:N1} MB' -f $p, $fs.Count, $mb) }
}
if ($SemMidiaDosPresets) { $linhas += '- (sem os sons e videos dos presets: ARQUIVOS DOS PRESETS ficou de fora)' }
[IO.File]::WriteAllLines((Join-Path $Saida 'VERSAO.md'), [string[]]$linhas, $utf8)

if ($erros.Count) { Write-Output 'PROBLEMAS (o pacote NAO pode ir para o GitHub assim):'; $erros | ForEach-Object { Write-Output "  $_" }; exit 1 }
Write-Output "OK: pacote da versao $versao montado em $Saida"
$linhas | Select-Object -Skip 5 | ForEach-Object { Write-Output "  $_" }
exit 0
