# Teste 112 - Obsidian CLI + skills do kepano + cerebro aberto como cofre (editor 2, 2026-12-13)
# Fase 1 da melhoria do Obsidian. E de CADA PC (cada um liga o CLI e instala as skills; nao vem no pacote).
# Achado: o cerebro (Desktop\Editor) nao era um cofre do Obsidian; os Canvas abriam como "arquivo de fora" dentro de
# um cofre vazio (Documents\Obsidian Vault), entao links, CLI e Bases nao funcionavam nele.
# Confere:
#   1. as 4 skills (obsidian-markdown, obsidian-bases, json-canvas, obsidian-cli) no banco, com SKILL.md e name certo;
#   2. o comando do Obsidian (Obsidian.com) existe;
#   3. o cerebro esta registrado como cofre no Obsidian (obsidian.json);
#   4. o cerebro tem CLAUDE.md na raiz apontando para o Protocolo, e os modelos (_modelos) ligados no Obsidian;
#   5. o CLAUDE.md do .claude explica como usar o CLI (vault=Editor) e onde ele fica.
# PC sem Obsidian (13/12/2026: o teste falhava no PC do editor 1, que pode nao ter o Obsidian): se nao ha comando,
# nem obsidian.json, e o CLAUDE.md do .claude nao fala do Obsidian.com, so o item 4 (CLAUDE.md do cerebro) e
# conferido e sai um "aviso". Se o CLAUDE.md do PC diz que tem Obsidian, tudo e conferido (nao pode pular). Teste-118.
# Os parametros so servem para o teste-118 simular outro PC.
# Retorna 0 se passou, 1 se falhou. So le.
param(
  [string]$Global = (Join-Path $env:USERPROFILE '.claude\CLAUDE.md'),
  [string]$Config = (Join-Path $env:APPDATA 'obsidian\obsidian.json'),
  [string]$Clis = ('D:\obsidian\Obsidian.com;' + (Join-Path $env:LOCALAPPDATA 'Programs\Obsidian\Obsidian.com') + ';C:\Program Files\Obsidian\Obsidian.com'),
  [string]$Banco = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills'),
  [string]$Cerebro = (Join-Path $env:USERPROFILE 'Desktop\Editor')
)
$falhas = @()
$cli = $null
foreach ($c in ($Clis -split ';')) { if ($c -and (Test-Path -LiteralPath $c)) { $cli = $c; break } }
$g = ''
if (Test-Path -LiteralPath $Global) { $g = Get-Content -LiteralPath $Global -Raw -Encoding UTF8 }
$temObsidian = [bool]$cli -or (Test-Path -LiteralPath $Config) -or ($g -match 'Obsidian\.com')

$raiz = Join-Path $Cerebro 'CLAUDE.md'
if (-not (Test-Path -LiteralPath $raiz)) { $falhas += 'cerebro sem CLAUDE.md na raiz' }
elseif ((Get-Content -LiteralPath $raiz -Raw -Encoding UTF8) -notmatch '\[\[Protocolo\]\]') { $falhas += 'CLAUDE.md do cerebro nao aponta para [[Protocolo]]' }

if (-not $temObsidian) {
  if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
  Write-Output 'aviso: Obsidian nao instalado neste PC (sem comando, sem obsidian.json, CLAUDE.md sem o CLI); so o CLAUDE.md do cerebro foi conferido'
  exit 0
}
foreach ($k in 'obsidian-markdown','obsidian-bases','json-canvas','obsidian-cli') {
  $md = Join-Path $Banco "$k\SKILL.md"
  if (-not (Test-Path -LiteralPath $md)) { $falhas += "skill $k nao instalada"; continue }
  if ((Get-Content -LiteralPath $md -TotalCount 3 -Encoding UTF8) -notcontains "name: $k") { $falhas += "skill ${k}: name diferente da pasta" }
}
if (-not $cli) { $falhas += 'Obsidian.com (comando do Obsidian) nao encontrado' }
if (-not (Test-Path -LiteralPath $Config)) { $falhas += 'obsidian.json nao existe' }
else {
  $v = (Get-Content -LiteralPath $Config -Raw -Encoding UTF8 | ConvertFrom-Json).vaults
  $caminhos = @($v.PSObject.Properties | ForEach-Object { $_.Value.path })
  if ($caminhos -notcontains $Cerebro) { $falhas += "o cerebro ($Cerebro) nao esta registrado como cofre no Obsidian" }
}
$tpl = Join-Path $Cerebro '.obsidian\templates.json'
if (-not (Test-Path -LiteralPath $tpl) -or ((Get-Content -LiteralPath $tpl -Raw) -notmatch '_modelos')) { $falhas += 'modelos (_modelos) nao ligados no Obsidian' }
if ($g -notmatch 'Obsidian\.com' -or $g -notmatch 'vault=Editor') { $falhas += 'CLAUDE.md do .claude nao explica o Obsidian CLI (Obsidian.com, vault=Editor)' }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: Obsidian CLI, skills do kepano e cofre do cerebro'; exit 0
