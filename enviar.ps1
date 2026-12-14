# Envia o pacote do editor para o GitHub (editor 2, 13/12/2026).
# Faz, nesta ordem: monta o pacote de novo (exportar.ps1), roda todos os testes, grava no Git e envia o galho (branch)
# deste editor. Versao nova do cerebro (cerebro\Versoes.md) ganha a marca "editor-X.Y"; o lancamento no site
# ("Editor X.Y") o Claude cria depois, pelo navegador.
# Rode num terminal que aparece na tela (o login do GitHub abre o navegador na 1a vez):
#   powershell -NoProfile -ExecutionPolicy Bypass -File enviar.ps1
# Nunca envia se o pacote tiver algo proibido ou se um teste falhar. Sai 0 se enviou (ou nao havia nada novo).
param([switch]$SemTestes)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$git = Join-Path $env:USERPROFILE 'Tools\git\cmd\git.exe'
if (-not (Test-Path -LiteralPath $git)) { $git = 'git' }
if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot '.git'))) { Write-Output 'PAREI: esta pasta ainda nao esta ligada ao GitHub (falta o git init e o remote).'; exit 1 }
$nome = & $git config user.name
if (-not $nome) { Write-Output 'PAREI: falta o nome do autor (git config user.name). Nunca use o e-mail pessoal.'; exit 1 }

Write-Output '1/4 Montando o pacote...'
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'exportar.ps1')
if ($LASTEXITCODE -ne 0) { Write-Output 'PAREI: o pacote tem problema (veja acima). Nada foi enviado.'; exit 1 }

if (-not $SemTestes) {
  Write-Output '2/4 Rodando os testes...'
  $rt = Join-Path $env:USERPROFILE '.claude\testes-regressao\rodar-testes.ps1'
  & powershell -NoProfile -ExecutionPolicy Bypass -File $rt | Select-Object -Last 1
  if ($LASTEXITCODE -ne 0) { Write-Output 'PAREI: algum teste falhou. Nada foi enviado.'; exit 1 }
} else { Write-Output '2/4 (testes pulados)' }

$versao = ''
$m = [regex]::Match(([IO.File]::ReadAllLines((Join-Path $PSScriptRoot 'VERSAO.md'))[0]), 'versao v(\d+(?:\.\d+)*)$')
if ($m.Success) { $versao = $m.Groups[1].Value }
Write-Output "3/4 Gravando (versao $versao)..."
& $git add -A
& $git diff --cached --quiet
if ($LASTEXITCODE -eq 0) { Write-Output 'Nada mudou desde o ultimo envio.' }
else { & $git commit -q -m ("Pacote do editor - versao $versao (" + (Get-Date -Format 'dd/MM/yyyy HH:mm') + ')'); if ($LASTEXITCODE -ne 0) { exit 1 } }
$marca = "editor-$versao"
$novaMarca = $false
if ($versao -and -not (& $git tag --list $marca)) { & $git tag -a $marca -m "Editor $versao"; $novaMarca = $true }

Write-Output '4/4 Enviando para o GitHub...'
$galho = & $git rev-parse --abbrev-ref HEAD
$envio = @('push', '-u', 'origin', $galho)
if ($novaMarca) { $envio += "refs/tags/$marca" }
& $git @envio
if ($LASTEXITCODE -ne 0) { Write-Output 'O ENVIO FALHOU (veja acima).'; exit 1 }
Write-Output "ENVIADO: galho $galho$(if ($novaMarca) { ", marca nova $marca (falta criar o lancamento 'Editor $versao' no site)" })"
exit 0
