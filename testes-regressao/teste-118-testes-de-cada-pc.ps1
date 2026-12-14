# Teste 118 - testes que dependem do PC: nao quebram no outro PC e nao pulam a conferencia neste (editor 2, 2026-12-13)
# Bugs: (1) o teste-112 falhava num PC sem Obsidian (o do editor 1 pode nao ter); (2) o teste-032 procurava so a pasta
# "PACOTE EDITOR 2" e, neste PC (o pacote se chama "PACOTE EDITOR BOLSONARO"), pulava sem conferir nada.
# Confere, com PCs e Areas de Trabalho falsas numa pasta temporaria:
#   1. teste-112 num PC sem Obsidian (sem comando, sem obsidian.json, CLAUDE.md sem o CLI): sai 0 com "aviso";
#   2. teste-112 num PC cujo CLAUDE.md diz que tem o Obsidian.com, mas sem o comando: sai 1 (nao pode pular);
#   3. teste-032 numa Area de Trabalho com "PACOTE EDITOR FULANO" (nome diferente de "PACOTE EDITOR 2") completo:
#      confere de verdade (sai 0, sem aviso). O instalador falso e copiado do pacote real; sem pacote real, pula com aviso;
#   4. teste-032 numa Area de Trabalho sem pacote: sai 0 com "aviso".
# Retorna 0 se passou, 1 se falhou. So le; tudo o que cria fica numa pasta temporaria.
$falhas = @(); $avisos = @()
$T = Split-Path -Parent $MyInvocation.MyCommand.Path
$t112 = Join-Path $T 'teste-112-obsidian-cli-e-skills.ps1'
$t032 = Join-Path $T 'teste-032-pacote-incompleto-nao-instala.ps1'
$tmp = Join-Path $env:TEMP ("teste118-" + [guid]::NewGuid().ToString('N'))
try {
  New-Item -ItemType Directory -Force $tmp | Out-Null
  $nada = Join-Path $tmp 'nao-existe'
  # 1. PC sem Obsidian
  $g1 = Join-Path $tmp 'CLAUDE-sem-obsidian.md'
  Set-Content -LiteralPath $g1 -Value "# outro PC`nsem programas de notas" -Encoding UTF8
  $s = & powershell -NoProfile -ExecutionPolicy Bypass -File $t112 -Global $g1 -Config "$nada\obsidian.json" -Clis "$nada\Obsidian.com" -Banco $nada 2>&1 | Out-String
  if ($LASTEXITCODE -ne 0) { $falhas += "teste-112 num PC sem Obsidian falhou (esperado: passar com aviso): $($s.Trim())" }
  elseif ($s -notmatch '(?m)^aviso') { $falhas += 'teste-112 num PC sem Obsidian passou sem dizer "aviso"' }
  # 2. PC que diz ter Obsidian, mas sem o comando
  $g2 = Join-Path $tmp 'CLAUDE-com-obsidian.md'
  Set-Content -LiteralPath $g2 -Value "Comando: D:\obsidian\Obsidian.com vault=Editor" -Encoding UTF8
  $s = & powershell -NoProfile -ExecutionPolicy Bypass -File $t112 -Global $g2 -Config "$nada\obsidian.json" -Clis "$nada\Obsidian.com" -Banco $nada 2>&1 | Out-String
  if ($LASTEXITCODE -ne 1) { $falhas += 'teste-112 pulou num PC cujo CLAUDE.md diz que tem Obsidian (o comando sumiu e ele nao falhou)' }
  # 3. pacote com outro nome
  $real = Get-ChildItem -LiteralPath (Join-Path $env:USERPROFILE 'Desktop') -Directory -Filter 'PACOTE EDITOR*' -ErrorAction SilentlyContinue |
    Where-Object { (Test-Path -LiteralPath (Join-Path $_.FullName '_instalador\INSTALAR.ps1')) -and (Test-Path -LiteralPath (Join-Path $_.FullName '_instalador\COMPLETAR.ps1')) } |
    Select-Object -First 1
  if (-not $real) { $avisos += 'sem pacote real na Area de Trabalho para copiar o instalador; caso 3 pulado' }
  else {
    $desk = Join-Path $tmp 'desk'; $pac = Join-Path $desk 'PACOTE EDITOR FULANO'
    New-Item -ItemType Directory -Force (Join-Path $pac '_instalador'), (Join-Path $pac 'Desktop\Arquivos') | Out-Null
    Copy-Item -LiteralPath (Join-Path $real.FullName '_instalador\INSTALAR.ps1'), (Join-Path $real.FullName '_instalador\COMPLETAR.ps1') (Join-Path $pac '_instalador')
    Set-Content -LiteralPath (Join-Path $pac 'Desktop\Arquivos\veio.txt') -Value 'ok' -Encoding ASCII -NoNewline
    [IO.File]::WriteAllLines((Join-Path $pac '_instalador\LISTA-DO-PACOTE.txt'), [string[]]@("2`tDesktop\Arquivos\veio.txt"), (New-Object Text.UTF8Encoding($false)))
    $s = & powershell -NoProfile -ExecutionPolicy Bypass -File $t032 -Desktop $desk 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { $falhas += "teste-032 falhou no pacote falso completo: $($s.Trim())" }
    elseif ($s -match '(?m)^aviso') { $falhas += 'teste-032 nao achou "PACOTE EDITOR FULANO" (so procura "PACOTE EDITOR 2"?) e pulou a conferencia' }
    elseif ($s -notmatch 'PACOTE EDITOR FULANO') { $falhas += 'teste-032 nao disse qual pacote conferiu' }
  }
  # 4. Area de Trabalho sem pacote
  $vazia = Join-Path $tmp 'desk-vazia'; New-Item -ItemType Directory -Force $vazia | Out-Null
  $s = & powershell -NoProfile -ExecutionPolicy Bypass -File $t032 -Desktop $vazia 2>&1 | Out-String
  if ($LASTEXITCODE -ne 0 -or $s -notmatch '(?m)^aviso') { $falhas += 'teste-032 sem pacote nenhum nao saiu 0 com aviso' }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
$avisos | ForEach-Object { Write-Output "aviso: $_" }
Write-Output 'OK: teste-112 e teste-032 avisam no PC sem Obsidian/pacote e conferem de verdade quando tem'; exit 0
