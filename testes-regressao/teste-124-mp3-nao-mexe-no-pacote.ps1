# Teste 124 - o consertador de MP3 nao mexe no pacote do GitHub (editor 2, 2026-12-13)
# Bug: a tarefa agendada "Tevis - Audio Premiere" roda consertar_mp3_vbr.py --consertar na Area de Trabalho inteira.
# Ela pulava versoes e backups, mas nao o pacote (Desktop\Pacote GitHub), que tem uma copia dos testes com o MP3 ruim
# de proposito do teste-014 (fixtures\014\vbr-so-vbri.mp3). Ela "consertaria" esse MP3 e o teste-014 quebraria no PC
# que instalar o pacote. Conserto: pasta com o arquivo .pacote-editor e pulada.
# Confere: (1) com o marcador, o MP3 ruim nao e listado; (2) sem o marcador, e (o detector funciona);
# (3) o pacote de verdade nao tem nada para consertar e o MP3 ruim de la continua igual ao do teste-014.
# Retorna 0 se passou, 1 se falhou. So le: escreve apenas numa pasta temporaria propria, apagada no fim.
param([string]$Pacote = (Join-Path $env:USERPROFILE 'Desktop\Pacote GitHub'))
$falhas = @()
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$ruim = Join-Path $aqui 'fixtures\014\vbr-so-vbri.mp3'
$script = Join-Path $env:USERPROFILE 'Tools\cache-premiere\consertar_mp3_vbr.py'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path -LiteralPath $script)) { Write-Output "FALHA: falta $script"; exit 1 }
if (-not (Test-Path -LiteralPath $ruim)) { Write-Output "FALHA: falta o exemplo $ruim"; exit 1 }
function Listar([string]$pasta) { & python -I $script --listar $pasta 2>&1 | Out-Null; return $LASTEXITCODE }

$base = Join-Path ([IO.Path]::GetTempPath()) ('teste124-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
try {
  foreach ($caso in @('com', 'sem')) {
    $d = Join-Path $base ($caso + '\testes-regressao\fixtures\014')
    New-Item -ItemType Directory -Path $d -Force | Out-Null
    Copy-Item -LiteralPath $ruim -Destination $d
  }
  [IO.File]::WriteAllText((Join-Path $base 'com\.pacote-editor'), 'pacote')
  $c = Listar (Join-Path $base 'com')
  if ($c -ne 0) { $falhas += "o consertador listou o MP3 de dentro de um pacote (saida $c): a tarefa agendada mexeria nele" }
  $s = Listar (Join-Path $base 'sem')
  if ($s -ne 2) { $falhas += "sem o marcador o detector nao achou o MP3 ruim (saida $s): o teste nao prova nada" }
} finally {
  if (Test-Path -LiteralPath $base) { Remove-Item -LiteralPath $base -Recurse -Force -ErrorAction SilentlyContinue }
}

if (Test-Path -LiteralPath (Join-Path $Pacote '.pacote-editor')) {
  $p = Listar $Pacote
  if ($p -ne 0) { $falhas += "o consertador ve MP3 para consertar no pacote (saida $p)" }
  $copia = Join-Path $Pacote 'testes-regressao\fixtures\014\vbr-so-vbri.mp3'
  if ((Test-Path -LiteralPath $copia) -and (Get-FileHash -LiteralPath $copia).Hash -ne (Get-FileHash -LiteralPath $ruim).Hash) {
    $falhas += 'o MP3 ruim de proposito do pacote foi mudado (rode o exportar.ps1 de novo)' }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: o consertador de MP3 pula o pacote do GitHub'; exit 0
