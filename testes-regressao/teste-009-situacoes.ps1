# Teste 009 - biblioteca de situacoes do cerebro (2026-12-09)
# Regra do usuario: criar, mudar ou descartar uma situacao (Editor\4 Situacoes) exige teste de regressao, igual bug.
# Por que importa: evitar "resolve 2, aparecem 4". Uma situacao nova nao pode roubar um caso ja aprovado nas revisoes
# dele, nem citar som que nao existe, nem ficar ativa sem caso, nem sumir do indice.
# Confere (com Editor\_ferramentas\situacoes.py conferir):
#   1. a biblioteca real do Obsidian passa;
#   2. as fixtures quebradas de fixtures\009 FALHAM (prova que o teste pega cada erro) e a fixture "boa" passa.
# Retorna 0 se passou, 1 se falhou. So le: nao mexe nas fichas, no projeto nem nas gravacoes.
param([string]$Editor = (Join-Path $env:USERPROFILE 'Desktop\Editor'))
$script = Join-Path $Editor '_ferramentas\situacoes.py'
$real = Join-Path $Editor '4 Situações'
$arq = Join-Path $env:USERPROFILE 'Desktop\Arquivos'
$fx = Join-Path $PSScriptRoot 'fixtures\009'
$falhas = @()
$env:PYTHONIOENCODING = 'utf-8'
# 2026-12-09: sem isso, chamado de um console nao-UTF-8 (ex.: pelo Bash) o "índice" chegava estragado e a fixture
# fora_do_indice "falhava pelo motivo errado" de vez em quando. Ler a saida do python sempre em UTF-8.
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
function Run-Conferir($pasta) { $o = & python -I $script conferir $pasta $arq 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
if (-not (Test-Path $script)) { Write-Output "FALHA: situacoes.py nao existe em $script"; exit 1 }
$r = Run-Conferir $real
if ($r.code -ne 0) { $falhas += "biblioteca real com problema:`n$($r.out)" } else { Write-Output ($r.out -split "`n")[0] }
$r = Run-Conferir (Join-Path $fx 'boa'); if ($r.code -ne 0) { $falhas += "fixture 'boa' deveria passar:`n$($r.out)" }
$esperado = @{ 'conflito' = 'conflito'; 'ativa_sem_caso' = 'nenhum caso'; 'som_inexistente' = 'nao existe|não existe'; 'fora_do_indice' = 'indice|índice' }
foreach ($k in $esperado.Keys) {
  $r = Run-Conferir (Join-Path $fx $k)
  if ($r.code -eq 0) { $falhas += "fixture '$k' deveria falhar e passou (o teste nao pega esse erro)" }
  elseif ($r.out -notmatch $esperado[$k]) { $falhas += "fixture '$k' falhou pelo motivo errado:`n$($r.out)" }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: situacoes conferidas (real + 5 fixtures)'; exit 0