# Abre o Premiere com a pasta privada de ligacao do MCP (editor 2, 2026-12-12).
# Motivo: o Claude roda num processo que nao enxerga a variavel PREMIERE_TEMP_DIR do Windows.
# O Premiere aberto por ele herdava isso, o painel MCP usava a pasta Temp e a ligacao nao funcionava.
# Este script le a pasta do .claude.json (MCP premiere-pro) e abre o Premiere com ela.
$cfg = Get-Content (Join-Path $env:USERPROFILE '.claude.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$dir = $cfg.mcpServers.'premiere-pro'.env.PREMIERE_TEMP_DIR
if (-not $dir) { $dir = [Environment]::GetEnvironmentVariable('PREMIERE_TEMP_DIR', 'User') }
if (-not $dir) { Write-Output 'ERRO: PREMIERE_TEMP_DIR nao configurado'; exit 1 }
$env:PREMIERE_TEMP_DIR = $dir
if (Get-Process 'Adobe Premiere Pro' -ErrorAction SilentlyContinue) { Write-Output 'JA ABERTO'; exit 0 }
$exe = Get-ChildItem 'C:\Program Files\Adobe' -Directory -Filter 'Adobe Premiere Pro*' |
    Sort-Object Name -Descending | ForEach-Object { Join-Path $_.FullName 'Adobe Premiere Pro.exe' } |
    Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $exe) { Write-Output 'ERRO: Premiere nao encontrado'; exit 1 }
Start-Process $exe
Write-Output "ABRINDO: $exe (pasta de ligacao: $dir)"
