# Teste 101 - Premiere aberto pelo Claude usa a pasta privada de ligacao (2026-12-12, editor 2)
# Problema: o Claude abriu o Premiere direto (Start-Process). O processo do Claude nao tem a variavel
# PREMIERE_TEMP_DIR, o painel MCP abriu na pasta Temp, ficou "stopped" e nada chegava ao Premiere.
# Correcao: abrir sempre por Tools\abrir-premiere.ps1 (le a pasta do .claude.json e passa ao Premiere),
# e o CLAUDE.md manda usar esse script.
# Confere: o script existe, le o PREMIERE_TEMP_DIR do MCP, define a variavel antes de abrir,
# e o CLAUDE.md aponta para ele. So le. 0 = passou, 1 = falhou.
$falhas = @()
$script = Join-Path $env:USERPROFILE 'Tools\abrir-premiere.ps1'
if (-not (Test-Path $script)) { $falhas += "nao existe: $script" }
else {
    $t = Get-Content $script -Raw -Encoding UTF8
    if ($t -notmatch "mcpServers\.'premiere-pro'\.env\.PREMIERE_TEMP_DIR") { $falhas += 'o script nao le a pasta do MCP no .claude.json' }
    $iVar = $t.IndexOf('$env:PREMIERE_TEMP_DIR =')
    $iStart = $t.IndexOf('Start-Process')
    if ($iVar -lt 0) { $falhas += 'o script nao define PREMIERE_TEMP_DIR' }
    elseif ($iStart -lt 0 -or $iVar -gt $iStart) { $falhas += 'PREMIERE_TEMP_DIR precisa ser definido antes de abrir o Premiere' }
}
$md = Join-Path $env:USERPROFILE '.claude\CLAUDE.md'
if (-not ((Get-Content $md -Raw -Encoding UTF8) -match 'abrir-premiere\.ps1')) { $falhas += 'CLAUDE.md nao manda abrir o Premiere pelo abrir-premiere.ps1' }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: o Premiere aberto pelo Claude recebe a pasta privada de ligacao'
exit 0
