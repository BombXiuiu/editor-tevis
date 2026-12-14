# Teste 013 - comandos da decupagem usam a faixa da voz (2026-12-10)
# Bug: a skill longo-1-decupar dizia que a voz fica na A4 (0:a:3 / stream=3), mas os comandos de exemplo usavam a
# faixa 1 (0:a:0 / stream=0). Quem copiasse o comando transcrevia e cortava pela faixa errada (muda nas gravacoes).
# Confere: toda faixa citada nos comandos (-map 0:a:N e stream=N) e a mesma faixa da voz declarada em "Neste PC".
# Uso: teste-013-decupar-faixa-da-voz.ps1 [-Skill <caminho do SKILL.md>]. Sai 0 se passou, 1 se falhou. So le.
param([string]$Skill = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar\SKILL.md'))
$falhas = @()
if (-not (Test-Path -LiteralPath $Skill)) { Write-Output "FALHA: SKILL.md nao existe: $Skill"; exit 1 }
$texto = Get-Content -LiteralPath $Skill -Raw -Encoding UTF8
$decl = [regex]::Match($texto, 'Neste PC:\*\*[^\r\n]*?-map 0:a:(\d+)`, `stream=(\d+)`')
if (-not $decl.Success) { $falhas += 'nao achei a faixa da voz declarada em "Neste PC" (-map 0:a:N, stream=N)' }
else {
    $voz = $decl.Groups[1].Value
    if ($decl.Groups[2].Value -ne $voz) { $falhas += "Neste PC: -map 0:a:$voz e stream=$($decl.Groups[2].Value) nao batem" }
    foreach ($m in [regex]::Matches($texto, '-map 0:a:(\d+)')) {
        if ($m.Groups[1].Value -ne $voz) { $falhas += "comando com -map 0:a:$($m.Groups[1].Value), mas a voz e 0:a:$voz" }
    }
    foreach ($m in [regex]::Matches($texto, 'stream=(\d+)')) {
        if ($m.Groups[1].Value -ne $voz) { $falhas += "comando com stream=$($m.Groups[1].Value), mas a voz e stream=$voz" }
    }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output "OK: todos os comandos usam a faixa da voz (0:a:$voz)"; exit 0
