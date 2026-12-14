# Usado pelos testes que conferem o projeto real do ovo (011, 024). Recebe a saida do checador e devolve so as
# linhas de problema que NAO estao em conhecidos\ovo-publicado.txt. So le.
function Filtrar-Conhecidos([string]$teste, [string]$saida, [string]$lista = '') {
  if (-not $lista) { $lista = Join-Path $PSScriptRoot 'ovo-publicado.txt' }
  $conh = @()  # objetos (nao arrays): 1 item so nao pode ser desmontado pelo PowerShell
  if (Test-Path -LiteralPath $lista) {
    $conh = @(Get-Content -LiteralPath $lista -Encoding UTF8 | Where-Object { $_ -and -not $_.StartsWith('#') } |
      ForEach-Object { $p = $_.Split('|') | ForEach-Object { $_.Trim() }; if ($p[0] -eq $teste) { [pscustomobject]@{ seq = $p[1]; trecho = $p[2] } } })
  }
  $problemas = @($saida -split "`n" | Where-Object { $_ -match '^\s{2}\S' } | ForEach-Object { $_.Trim() })
  $novos = @(); $ignorados = 0
  foreach ($l in $problemas) {
    $ok = $false
    foreach ($c in $conh) { if ($l.Contains($c.seq + ':') -and $l.Contains($c.trecho)) { $ok = $true; break } }
    if ($ok) { $ignorados++ } else { $novos += $l }
  }
  return @{ novos = $novos; ignorados = $ignorados }
}
