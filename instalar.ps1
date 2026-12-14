# Instala o pacote do editor num PC (editor 2, 13/12/2026).
# AINDA NAO TESTADO num PC novo: o editor 2 pediu para testar depois. Antes de usar de verdade, rode com -Simular.
# Poe cada parte do pacote no lugar certo da pasta do usuario e troca %USERPROFILE% pelo caminho do PC.
# O que ja existir no PC e guardado antes com o nome "<nome> (antes da instalacao <data>)". Nada e apagado.
# Os programas (Premiere, Obsidian, Python, ffmpeg, auto-editor, Whisper, Git, MCP do Premiere) NAO sao instalados
# aqui: ver LEIA-ME.md e PRIMEIRA VEZ.md.
# Uso (de dentro da pasta do pacote):
#   powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1 -Simular   (so mostra o que faria)
#   powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1            (instala)
param([string]$Casa = $env:USERPROFILE, [switch]$Simular)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object Text.UTF8Encoding($false)
$P = $PSScriptRoot
# Nomes com acento montados por codigo: este arquivo fica em ASCII (o PowerShell 5.1 le .ps1 sem BOM como ANSI).
$VERSOES_PASTA = 'C' + [char]0xE9 + 'rebro - vers' + [char]0xF5 + 'es'
$PRESET_MUSICA = 'PRESET DE M' + [char]0xDA + 'SICA'
$Casa = $Casa.TrimEnd('\')
$selo = Get-Date -Format 'yyyy-MM-dd HHmm'
$memoria = Join-Path $Casa ('.claude\projects\' + ($Casa -replace '[^A-Za-z0-9]', '-') + '\memory')
if (-not (Test-Path -LiteralPath (Join-Path $P '.pacote-editor'))) { Write-Output 'PAREI: rode este script de dentro da pasta do pacote.'; exit 1 }

function Guardar([string]$alvo) {
  # o que ja existe vira "<nome> (antes da instalacao <data>)"; renomear um atalho nao mexe no que ele aponta
  if (-not (Test-Path -LiteralPath $alvo)) { return }
  $novo = "$(Split-Path -Leaf $alvo) (antes da instalacao $selo)"
  if ($Simular) { Write-Output "    guardaria o que ja existe como: $novo"; return }
  Rename-Item -LiteralPath $alvo -NewName $novo
  Write-Output "    guardado: $novo"
}
function Pasta([string]$origem, [string]$alvo) {
  if (-not (Test-Path -LiteralPath $origem)) { return }
  Write-Output "  $alvo"
  Guardar $alvo
  if ($Simular) { return }
  & robocopy $origem $alvo /E /R:1 /W:1 /NFL /NDL /NJH /NJS /NP | Out-Null
  if ($LASTEXITCODE -ge 8) { throw "falhou ao copiar para $alvo (robocopy $LASTEXITCODE)" }
}
function Arquivos([string]$origem, [string]$alvo) {
  # arquivo por arquivo: nao mexe no resto da pasta (ex.: Tools, que tem os programas)
  if (-not (Test-Path -LiteralPath $origem)) { return }
  Get-ChildItem -LiteralPath $origem -Recurse -File | ForEach-Object {
    $d = Join-Path $alvo $_.FullName.Substring($origem.Length + 1)
    Write-Output "  $d"
    Guardar $d
    if (-not $Simular) { New-Item -ItemType Directory -Path (Split-Path -Parent $d) -Force | Out-Null; Copy-Item -LiteralPath $_.FullName -Destination $d }
  }
}
function Texto([string]$origem, [string]$alvo) {
  # copia trocando %USERPROFILE% pelo caminho do usuario deste PC
  Write-Output "  $alvo"
  if ($Simular) { return }
  New-Item -ItemType Directory -Path (Split-Path -Parent $alvo) -Force | Out-Null
  [IO.File]::WriteAllText($alvo, [IO.File]::ReadAllText($origem, $utf8).Replace('%USERPROFILE%', $Casa), $utf8)
}

Write-Output "Pacote: $P"
Write-Output "Pasta do usuario: $Casa"
if ($Simular) { Write-Output '(SIMULACAO: nada sera mudado)' }
Write-Output 'Instrucoes do Claude:'
Guardar (Join-Path $Casa '.claude\CLAUDE.md')
Texto (Join-Path $P 'claude\CLAUDE.md') (Join-Path $Casa '.claude\CLAUDE.md')
Write-Output "Memoria do Claude: $memoria"
Guardar $memoria
Get-ChildItem -LiteralPath (Join-Path $P 'claude\memoria') -File | ForEach-Object { Texto $_.FullName (Join-Path $memoria $_.Name) }
Write-Output 'Skills (banco no Desktop\ClaudeSkills + atalho .claude\skills):'
$banco = Join-Path $Casa 'Desktop\ClaudeSkills'
Get-ChildItem -LiteralPath (Join-Path $P 'skills') -Directory | ForEach-Object { Pasta $_.FullName (Join-Path $banco $_.Name) }
$atalho = Join-Path $Casa '.claude\skills'
$i = Get-Item -LiteralPath $atalho -Force -ErrorAction SilentlyContinue
if ($i -and ($i.Attributes -band [IO.FileAttributes]::ReparsePoint) -and (@($i.Target) -contains $banco)) { Write-Output "  atalho ja certo: $atalho" }
else {
  Write-Output "  atalho: $atalho -> $banco"
  Guardar $atalho
  if (-not $Simular) { New-Item -ItemType Directory -Path $banco -Force | Out-Null; New-Item -ItemType Junction -Path $atalho -Target $banco | Out-Null }
}
Write-Output 'Testes de regressao:'
Pasta (Join-Path $P 'testes-regressao') (Join-Path $Casa '.claude\testes-regressao')
Write-Output 'Cerebro (cofre Editor do Obsidian):'
Pasta (Join-Path $P 'cerebro') (Join-Path $Casa 'Desktop\Editor')
Write-Output 'Scripts das versoes:'
Arquivos (Join-Path $P 'versoes') (Join-Path $Casa ('Desktop\' + $VERSOES_PASTA))
Write-Output 'Scripts das ferramentas (Tools):'
Arquivos (Join-Path $P 'ferramentas') (Join-Path $Casa 'Tools')
Write-Output 'Premiere (molde de presets e preset de musicas):'
Pasta (Join-Path $P 'premiere\PRESETS DE EFEITOS') (Join-Path $Casa 'Desktop\Arquivos\PRESETS DE EFEITOS')
Arquivos (Join-Path $P ('premiere\' + $PRESET_MUSICA)) (Join-Path $Casa ('Desktop\Arquivos\' + $PRESET_MUSICA))
Write-Output 'Projetos finalizados:'
Arquivos (Join-Path $P 'projetos-finalizados') (Join-Path $Casa 'Desktop\PROJETOS FINALIZADOS')
Write-Output ''
Write-Output 'Pronto. Agora: abra o Claude na pasta do usuario e mande o texto de PRIMEIRA VEZ.md.'
Write-Output 'Ele confere os programas, liga o MCP do Premiere, importa os presets (premiere\prfpset) e roda os testes.'
exit 0
