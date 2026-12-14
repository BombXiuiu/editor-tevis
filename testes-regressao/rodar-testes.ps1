# Roda todos os testes de regressao (teste-*.ps1 desta pasta) e mostra o resultado.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.claude\testes-regressao\rodar-testes.ps1"
# Teste que passa mas escreve uma linha "aviso: ..." aparece como "PASSOU (aviso)", com as linhas de aviso embaixo.
# Antes (ate 13/12/2026) o resumo mostrava so "PASSOU" e escondia o aviso (ex.: teste que pulou a conferencia por nao
# achar o projeto). Teste: teste-115. -Pasta: outra pasta de testes (o teste-115 usa testes falsos).
param([string]$Pasta = '')
if (-not $Pasta) { $Pasta = Split-Path -Parent $MyInvocation.MyCommand.Path }
$testes = Get-ChildItem -LiteralPath $Pasta -Filter 'teste-*.ps1' | Sort-Object Name
$falhou = 0; $comAviso = 0
foreach ($t in $testes) {
    $saida = & powershell -NoProfile -ExecutionPolicy Bypass -File $t.FullName 2>&1 | Out-String
    if ($LASTEXITCODE -eq 0) {
        $avisos = @($saida -split "`r?`n" | Where-Object { $_ -match '^\s*aviso\b' })
        if ($avisos.Count) {
            $comAviso++; Write-Output "PASSOU (aviso)  $($t.BaseName)"
            $avisos | ForEach-Object { Write-Output ("        " + $_.Trim()) }
        } else { Write-Output "PASSOU  $($t.BaseName)" }
    }
    else { $falhou++; Write-Output "FALHOU  $($t.BaseName)"; Write-Output $saida.TrimEnd() }
}
Write-Output ("{0} teste(s), {1} falha(s), {2} com aviso" -f $testes.Count, $falhou, $comAviso)
if ($falhou) { exit 1 } else { exit 0 }
