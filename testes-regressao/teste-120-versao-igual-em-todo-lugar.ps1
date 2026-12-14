# Teste 120 - versao do cerebro igual em todo lugar e historico completo (editor 2, 2026-12-13)
# Bug: em 13/12 o Protocolo dizia v2.4, o desenho se chamava "Cerebro v2.1 - edicao longo.canvas", 4 notas de
# Momentos linkavam com o apelido "Cerebro v2.1", a tabela do Versoes.md estava fora de ordem e sem 4 versoes salvas,
# e duas notas davam regras diferentes para quando salvar. O editor pediu: "a versao atual e a 3.0".
# Confere:
#   1. o titulo do Protocolo e a linha "Versao **vX.Y**" dizem a mesma versao;
#   2. ha um so desenho "Cerebro vX.Y - edicao longo.canvas" na raiz, com a mesma versao, e o CLAUDE.md do cerebro e o
#      Protocolo apontam para ele;
#   3. nenhum link para o desenho (fora de _antigo) usa outra versao, nem no nome nem no apelido ("|Cerebro vA.B]]");
#   4. Versoes.md: "Versao atual: vX.Y" igual; a ultima linha da tabela e a vX.Y; as datas da tabela em ordem;
#   5. toda pasta salva em Desktop\Cerebro - versoes (menos antes-de-restaurar-*) tem linha na tabela, e a vX.Y tem pasta;
#   6. a regra de quando salvar mora so no Versoes.md (nenhuma outra nota com "Mudou muito o cerebro").
# Retorna 0 se passou, 1 se falhou. So le.
param([string]$Cerebro = (Join-Path $env:USERPROFILE 'Desktop\Editor'),
      [string]$Versoes = (Join-Path $env:USERPROFILE ('Desktop\C' + [char]0xE9 + 'rebro - vers' + [char]0xF5 + 'es')))
$falhas = @(); $avisos = @()
$utf8 = New-Object Text.UTF8Encoding($false)
function Ler([string]$p) { [IO.File]::ReadAllText($p, $utf8) }
$prot = Ler (Join-Path $Cerebro 'Protocolo.md')
$v1 = [regex]::Match($prot, '(?m)^# .*C.rebro v(\d+\.\d+)').Groups[1].Value
$v2 = [regex]::Match($prot, '(?m)^Vers.o \*\*v(\d+\.\d+)\*\*').Groups[1].Value
if (-not $v1 -or $v1 -ne $v2) { Write-Output "FALHA: Protocolo com versoes diferentes no titulo (v$v1) e na linha Versao (v$v2)"; exit 1 }
$V = $v1
# 2. desenho
$des = @(Get-ChildItem -LiteralPath $Cerebro -File -Filter '*.canvas' | Where-Object { $_.Name -match '^C.rebro v\d+(\.\d+)? - edi..o longo\.canvas$' })
if ($des.Count -ne 1) { $falhas += "esperava 1 desenho 'Cerebro vX.Y - edicao longo.canvas' na raiz, achei $($des.Count)" }
elseif ($des[0].Name -notmatch "^C.rebro v$([regex]::Escape($V)) - ") { $falhas += "o desenho se chama '$($des[0].Name)', mas o Protocolo diz v$V" }
foreach ($n in 'CLAUDE.md', 'Protocolo.md') {
  if ((Ler (Join-Path $Cerebro $n)) -notmatch "\[\[C.rebro v$([regex]::Escape($V)) - edi..o longo\.canvas") { $falhas += "$n nao aponta para o desenho v$V" }
}
# 3. links e apelidos
$notas = Get-ChildItem -LiteralPath $Cerebro -Recurse -File -Include '*.md', '*.canvas' | Where-Object { $_.FullName -notmatch '\\(_antigo|\.obsidian|\.trash)\\' }
foreach ($f in $notas) {
  $t = Ler $f.FullName
  foreach ($m in [regex]::Matches($t, '\[\[C.rebro v(\d+(?:\.\d+)?) - edi..o longo\.canvas(?:\|([^\]]*))?\]\]')) {
    if ($m.Groups[1].Value -ne $V) { $falhas += "$($f.Name) aponta para o desenho v$($m.Groups[1].Value) (atual: v$V)" }
    $ap = [regex]::Match($m.Groups[2].Value, 'v(\d+(?:\.\d+)?)')
    if ($ap.Success -and $ap.Groups[1].Value -ne $V) { $falhas += "$($f.Name): apelido do link com v$($ap.Groups[1].Value) (atual: v$V)" }
  }
}
# 4. Versoes.md
$nv = 'Vers' + [char]0xF5 + 'es.md'
$vt = Ler (Join-Path $Cerebro $nv)
$atual = [regex]::Match($vt, 'Vers.o atual: v(\d+\.\d+)').Groups[1].Value
if ($atual -ne $V) { $falhas += "Versoes.md diz 'Versao atual: v$atual' (Protocolo: v$V)" }
$linhas = @($vt -split "`r?`n" | Where-Object { $_ -match '^\|' -and $_ -notmatch '^\|\s*Vers' -and $_ -notmatch '^\|\s*-' })
$rotulos = @(); $ant = [datetime]::MinValue
foreach ($l in $linhas) {
  $c = $l.Trim().Trim('|').Split('|')
  $rotulos += $c[0].Trim()
  try { $d = [datetime]::ParseExact($c[1].Trim(), 'dd/MM/yyyy', $null) } catch { $falhas += "data estranha na tabela: $($c[1].Trim())"; continue }
  if ($d -lt $ant) { $falhas += "tabela do Versoes.md fora de ordem em '$($c[0].Trim())'" }
  $ant = $d
}
if (-not $rotulos.Count) { $falhas += 'tabela do Versoes.md vazia' }
elseif ($rotulos[-1] -ne "v$V") { $falhas += "a ultima linha da tabela e '$($rotulos[-1])', nao v$V" }
# 5. pastas salvas
if (-not (Test-Path -LiteralPath $Versoes)) { $avisos += "pasta de versoes nao encontrada ($Versoes); item 5 nao conferido" }
else {
  $pastas = @(Get-ChildItem -LiteralPath $Versoes -Directory | Where-Object { $_.Name -notlike 'antes-de-restaurar-*' })
  $nomes = @()
  foreach ($p in $pastas) {
    $m = [regex]::Match($p.Name, '^(.+) - \d{4}-\d{2}-\d{2}$')
    if (-not $m.Success) { continue }
    $nomes += $m.Groups[1].Value
    if ($rotulos -notcontains $m.Groups[1].Value) { $falhas += "a pasta salva '$($p.Name)' nao tem linha na tabela do Versoes.md" }
  }
  if ($nomes -notcontains "v$V") { $falhas += "a versao v$V nao foi salva (sem pasta 'v$V - data' em Cerebro - versoes)" }
}
# 6. regra de salvar num lugar so
foreach ($f in $notas | Where-Object { $_.Extension -eq '.md' -and $_.Name -ne $nv -and $_.Name -notlike 'Caixa de aprendizados*' }) {
  if ((Ler $f.FullName) -match 'Mudou muito o c.rebro') { $falhas += "$($f.Name) repete a regra de quando salvar versao (ela mora no Versoes.md)" }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
$avisos | ForEach-Object { Write-Output "aviso: $_" }
Write-Output "OK: versao v$V igual no Protocolo, no desenho, nos links e no Versoes.md; historico completo e em ordem"; exit 0
