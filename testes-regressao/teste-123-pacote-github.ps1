# Teste 123 - pacote do GitHub completo, sem nada proibido e sem o caminho deste PC (editor 2, 2026-12-13)
# Bug que ele pega: os scripts de versao (salvar/restaurar) tinham a pasta da memoria fixa com o nome do PC do editor 2
# (C--Users-PICHAU): em outro PC a memoria nao era salva nem restaurada. Agora ela vem da pasta do usuario.
# Confere tambem o pacote (Desktop\Pacote GitHub): exporta numa pasta temporaria e ve se
#   (1) tem todas as partes do Claude (instrucoes, memoria, MCP, skills, testes, cerebro, versoes, ferramentas, presets,
#       projetos finalizados, lista da biblioteca, VERSAO.md) e os arquivos da raiz (LEIA-ME, PRIMEIRA VEZ, scripts);
#   (2) nao tem nada proibido: musica com licenca (_NAO USAR, _RISCO, MIDIAS), conversas (*.jsonl), lixo (__pycache__,
#       workspace.json, .trash), skills do kepano, arquivo acima de 95 MB, e-mail;
#   (3) as instrucoes, a memoria e o MCP usam %USERPROFILE% (nunca o caminho deste PC);
#   (4) a versao do VERSAO.md e a "Versao atual" do cerebro;
#   (5) o exportar.ps1 se recusa a escrever numa pasta que nao e pacote, e o instalar.ps1 nao apaga nada;
#   (6) a nota Biblioteca de Arquivos nao tem o caminho de um PC.
# Nao simula a instalacao num PC novo (o editor 2 pediu para testar isso depois).
# Retorna 0 se passou, 1 se falhou. So le: escreve apenas numa pasta temporaria propria, apagada no fim.
param([string]$Pacote = (Join-Path $env:USERPROFILE 'Desktop\Pacote GitHub'))
$utf8 = New-Object Text.UTF8Encoding($false)
$VERSOES_PASTA = 'C' + [char]0xE9 + 'rebro - vers' + [char]0xF5 + 'es'
$VERSOES_MD = 'Vers' + [char]0xF5 + 'es.md'
$PRESET_MUSICA = 'PRESET DE M' + [char]0xDA + 'SICA'
$PROIBIDAS = @(('_N' + [char]0xC3 + 'O USAR'), '_RISCO', ('M' + [char]0xCD + 'DIAS')) | ForEach-Object { $_.Normalize([Text.NormalizationForm]::FormC).ToUpperInvariant() }
if (-not (Test-Path -LiteralPath (Join-Path $Pacote 'exportar.ps1'))) { Write-Output "aviso: pacote nao encontrado ($Pacote); nada a conferir"; exit 0 }
$falhas = @()
$casa = $env:USERPROFILE.TrimEnd('\')

# Bug da memoria fixa: o detector pega a linha antiga, e os scripts de agora nao a tem
$linhaVelha = 'o="$U\.claude\projects\C--Users-PICHAU\memory";'
if ($linhaVelha -notmatch 'projects\\C--Users-') { $falhas += 'o detector do bug nao reconhece a linha antiga' }
foreach ($s in @('salvar-versao.ps1', 'restaurar-versao.ps1')) {
  $f = Join-Path $casa ('Desktop\' + $VERSOES_PASTA + '\' + $s)
  if (Test-Path -LiteralPath $f) { if ((Get-Content -LiteralPath $f -Raw) -match 'projects\\C--Users-') { $falhas += "$s tem a pasta da memoria fixa com o nome de um PC (C--Users-...)" } }
  else { $falhas += "nao achei $f" }
}
# Nota Biblioteca de Arquivos sem caminho de um PC
$bib = Join-Path $casa 'Desktop\Editor\Biblioteca de Arquivos.md'
if ((Test-Path -LiteralPath $bib) -and ([IO.File]::ReadAllText($bib, $utf8) -match '[A-Za-z]:\\Users\\[^\\`]+\\Desktop\\Arquivos')) { $falhas += 'Biblioteca de Arquivos.md tem o caminho de um PC (C:\Users\<nome>\Desktop\Arquivos)' }

# Arquivos da raiz do pacote e scripts em ASCII, sem erro de sintaxe
foreach ($r in @('LEIA-ME.md', 'PRIMEIRA VEZ.md', 'exportar.ps1', 'instalar.ps1', 'enviar.ps1', '.gitignore', '.gitattributes', '.pacote-editor')) {
  if (-not (Test-Path -LiteralPath (Join-Path $Pacote $r))) { $falhas += "falta na raiz do pacote: $r" } }
foreach ($s in @('exportar.ps1', 'instalar.ps1', 'enviar.ps1')) {
  $f = Join-Path $Pacote $s; if (-not (Test-Path -LiteralPath $f)) { continue }
  if (@([IO.File]::ReadAllBytes($f) | Where-Object { $_ -gt 127 }).Count) { $falhas += "$s tem acento (o PowerShell 5.1 le errado): use [char]" }
  $err = $null; [void][System.Management.Automation.Language.Parser]::ParseFile($f, [ref]$null, [ref]$err)
  if ($err.Count) { $falhas += "$s tem erro de sintaxe na linha $($err[0].Extent.StartLineNumber)" }
}
if ((Get-Content -LiteralPath (Join-Path $Pacote 'instalar.ps1') -Raw) -match 'Remove-Item|rmdir|\bdel\b') { $falhas += 'instalar.ps1 apaga coisas (ele so pode guardar com outro nome)' }

$tmp = Join-Path ([IO.Path]::GetTempPath()) ('teste123-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$tmp2 = $tmp + '-naopacote'
try {
  # (5) recusa pasta que nao e pacote
  New-Item -ItemType Directory -Path $tmp2 | Out-Null
  [IO.File]::WriteAllText((Join-Path $tmp2 'nao-apagar.txt'), 'x')
  & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Pacote 'exportar.ps1') -Saida $tmp2 | Out-Null
  if ($LASTEXITCODE -ne 1 -or -not (Test-Path -LiteralPath (Join-Path $tmp2 'nao-apagar.txt')) -or (Test-Path -LiteralPath (Join-Path $tmp2 'claude'))) {
    $falhas += 'exportar.ps1 escreveu numa pasta que nao e pacote' }

  # Exporta de verdade numa pasta temporaria
  $saida = & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Pacote 'exportar.ps1') -Saida $tmp
  if ($LASTEXITCODE -ne 0) { $falhas += 'exportar.ps1 achou problema: ' + (($saida | Select-Object -First 4) -join ' / ') }

  # (1) partes obrigatorias
  $precisa = @('claude\CLAUDE.md', 'claude\memoria\MEMORY.md', 'claude\mcp-premiere-pro.json',
    'skills\longo-1-decupar\SKILL.md', 'skills\longo-2-montar\SKILL.md', 'skills\longo-3-trilhar\SKILL.md',
    'testes-regressao\rodar-testes.ps1', 'cerebro\Protocolo.md', ('cerebro\' + $VERSOES_MD),
    'versoes\salvar-versao.ps1', 'versoes\restaurar-versao.ps1', 'ferramentas\abrir-premiere.ps1',
    'ferramentas\cache-premiere\consertar_mp3_vbr.py', 'ferramentas\whisper-cpp\montar-whisper-amd.ps1',
    'premiere\PRESETS DE EFEITOS\PRESETS.prproj', 'biblioteca\Arquivos - lista.txt', 'VERSAO.md')
  foreach ($p in $precisa) { if (-not (Test-Path -LiteralPath (Join-Path $tmp $p))) { $falhas += "falta no pacote: $p" } }
  $conta = @{
    ('premiere\' + $PRESET_MUSICA + ' (*.prproj)') = @(Get-ChildItem -LiteralPath (Join-Path $tmp ('premiere\' + $PRESET_MUSICA)) -Filter '*.prproj' -File -ErrorAction SilentlyContinue).Count
    'premiere\prfpset (*.prfpset)' = @(Get-ChildItem -LiteralPath (Join-Path $tmp 'premiere\prfpset') -Recurse -Filter '*.prfpset' -File -ErrorAction SilentlyContinue).Count
    'projetos-finalizados (*.prproj)' = @(Get-ChildItem -LiteralPath (Join-Path $tmp 'projetos-finalizados') -Recurse -Filter '*.prproj' -File -ErrorAction SilentlyContinue).Count
    'projetos-finalizados (fala *.tsv)' = @(Get-ChildItem -LiteralPath (Join-Path $tmp 'projetos-finalizados') -Recurse -Filter '*.tsv' -File -ErrorAction SilentlyContinue).Count
  }
  foreach ($k in $conta.Keys) { if ($conta[$k] -lt 1) { $falhas += "falta no pacote: $k" } }

  # (2) nada proibido
  $deFora = @('json-canvas', 'obsidian-bases', 'obsidian-cli', 'obsidian-markdown')
  Get-ChildItem -LiteralPath $tmp -Recurse -Force -Directory | ForEach-Object {
    $n = $_.Name.Normalize([Text.NormalizationForm]::FormC).ToUpperInvariant()
    if ($PROIBIDAS -contains $n) { $falhas += "pasta proibida no pacote: $($_.FullName.Substring($tmp.Length + 1))" }
    if (@('__pycache__', '.trash') -contains $_.Name) { $falhas += "lixo no pacote: $($_.FullName.Substring($tmp.Length + 1))" }
    if ($_.Parent.Name -eq 'skills' -and $deFora -contains $_.Name) { $falhas += "skill de fora (kepano) no pacote: $($_.Name)" }
  }
  $arqs = @(Get-ChildItem -LiteralPath $tmp -Recurse -Force -File)
  foreach ($f in $arqs) {
    $rel = $f.FullName.Substring($tmp.Length + 1)
    if ($f.Extension -eq '.jsonl') { $falhas += "conversa do Claude no pacote: $rel" }
    if ($f.Extension -eq '.pyc' -or $f.Name -like 'workspace*.json') { $falhas += "lixo no pacote: $rel" }
    if ($f.Length -gt 95MB) { $falhas += "arquivo grande demais para o GitHub: $rel" }
  }
  $reEmail = '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
  foreach ($f in ($arqs | Where-Object { @('.md', '.ps1', '.py', '.jsx', '.js', '.json', '.txt', '.tsv', '.csv', '.canvas', '.base', '.xml') -contains $_.Extension.ToLowerInvariant() })) {
    $m = [regex]::Match([IO.File]::ReadAllText($f.FullName, $utf8), $reEmail)
    if ($m.Success) { $falhas += "e-mail no pacote: $($f.FullName.Substring($tmp.Length + 1))" }
  }

  # (3) %USERPROFILE% no lugar do caminho deste PC
  $cl = Join-Path $tmp 'claude'
  if (Test-Path -LiteralPath $cl) {
    Get-ChildItem -LiteralPath $cl -Recurse -File | ForEach-Object {
      $t = [IO.File]::ReadAllText($_.FullName, $utf8)
      if ($t.IndexOf($casa, [StringComparison]::OrdinalIgnoreCase) -ge 0 -or $t.IndexOf($casa.Replace('\', '/'), [StringComparison]::OrdinalIgnoreCase) -ge 0) {
        $falhas += "o caminho deste PC ficou em claude\$($_.Name)" } }
    foreach ($n in @('CLAUDE.md', 'mcp-premiere-pro.json')) {
      $f = Join-Path $cl $n; if ((Test-Path -LiteralPath $f) -and ([IO.File]::ReadAllText($f, $utf8) -notmatch '%USERPROFILE%')) { $falhas += "claude\$n nao usa %USERPROFILE%" } }
  }
  foreach ($s in @('salvar-versao.ps1', 'restaurar-versao.ps1')) {
    $f = Join-Path $tmp ('versoes\' + $s); if ((Test-Path -LiteralPath $f) -and ((Get-Content -LiteralPath $f -Raw) -match 'projects\\C--Users-')) { $falhas += "versoes\$s do pacote tem a pasta da memoria fixa" } }

  # (4) versao do pacote = versao atual do cerebro
  $vm = Join-Path $tmp ('cerebro\' + $VERSOES_MD); $vp = Join-Path $tmp 'VERSAO.md'
  if ((Test-Path -LiteralPath $vm) -and (Test-Path -LiteralPath $vp)) {
    $m = [regex]::Match([IO.File]::ReadAllText($vm, $utf8), 'Vers\S+ atual:\W*(v\d+(?:\.\d+)*)')
    $primeira = ([IO.File]::ReadAllLines($vp, $utf8))[0]
    if (-not $m.Success) { $falhas += 'nao achei a "Versao atual" no cerebro' }
    elseif ($primeira -notmatch ('versao ' + [regex]::Escape($m.Groups[1].Value) + '$')) { $falhas += "VERSAO.md diz '$primeira', mas o cerebro esta na $($m.Groups[1].Value)" }
  }
} finally {
  foreach ($d in @($tmp, $tmp2)) { if (Test-Path -LiteralPath $d) { Remove-Item -LiteralPath $d -Recurse -Force -ErrorAction SilentlyContinue } }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
$mb = ($arqs | Measure-Object Length -Sum).Sum / 1MB
Write-Output ('OK: pacote completo, sem nada proibido e sem o caminho deste PC ({0} arquivos, {1:N1} MB)' -f $arqs.Count, $mb); exit 0
