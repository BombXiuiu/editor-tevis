# Teste 002 - banco de skills na Area de Trabalho (2026-12-07)
# Motivo: as skills moraram para Desktop\ClaudeSkills e .claude\skills virou um atalho (junction).
# Se o atalho sumir ou virar pasta comum, o Claude Code para de achar as skills (ou acha copias velhas).
# Tambem garante que toda skill nova no banco tem SKILL.md com name: igual ao nome da pasta.
# Retorna 0 se passou, 1 se falhou.
$U = $env:USERPROFILE
$banco = Join-Path $U 'Desktop\ClaudeSkills'
$atalho = Join-Path $U '.claude\skills'
$falhas = @()

if (-not (Test-Path $banco)) { $falhas += "banco nao existe: $banco" }
$item = Get-Item $atalho -Force -ErrorAction SilentlyContinue
if (-not $item) { $falhas += "atalho nao existe: $atalho" }
elseif ($item.LinkType -ne 'Junction') { $falhas += ".claude\skills nao e atalho (LinkType=$($item.LinkType)); virou pasta comum?" }
else {
    $alvo = @($item.Target)[0].TrimEnd('\')
    if ($alvo -ine $banco) { $falhas += "atalho aponta para '$alvo' em vez de '$banco'" }
}

if (Test-Path $banco) {
    foreach ($d in Get-ChildItem $banco -Directory) {
        $md = Join-Path $d.FullName 'SKILL.md'
        if (-not (Test-Path $md)) { $falhas += "pasta sem SKILL.md: $($d.Name)"; continue }
        $linha = Select-String -Path $md -Pattern '^name:\s*(\S+)' | Select-Object -First 1
        if (-not $linha -or $linha.Matches[0].Groups[1].Value -ne $d.Name) { $falhas += "name: diferente da pasta em $($d.Name)" }
    }
}

if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
