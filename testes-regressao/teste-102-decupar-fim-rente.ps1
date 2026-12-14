# Teste 102 - decupagem corta rente ao fim da fala (editor 2, 12-12 Tevis, 2026-12-12)
# Problema: o 2o passe (bordas_pela_voz.py) estendia o fim ate -45 dB em passos de 30 ms e deixava 1-3 quadros de
# cauda depois da fala (editor 2 cortou 4 quadros no 3:47, "Mas ela vai ver so"). Meio-termo aprovado: fim a -42 dB,
# passo de 10 ms (o teste-007 "secretas" continua valendo).
# Fixture fixtures\102\borda-fim.wav = voz (A4) do bruto 12-12 Tevis, 587,5 s a 590,5 s. A fala decai:
# -33 dB em 2,40 s, -39/-41/-42 ate 2,45 s e -50 em 2,467 s. O teste exige fim entre 2,40 s e 2,455 s.
# Sai 0 se passou, 1 se falhou. So le a skill.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
. (Join-Path $PSScriptRoot 'comum\bordas.ps1')
$r = Invoke-Bordas -SkillDir $SkillDir -Wav (Join-Path $PSScriptRoot 'fixtures\102\borda-fim.wav') -Dur 3.0
$falhas = @()
if ($r.Erro) { $falhas += $r.Erro }
elseif (-not $r.Cortes.Count) { $falhas += 'bordas_pela_voz.py nao devolveu cortes' }
else {
    $t = Get-TrechoEm $r.Cortes 1.5 3.0
    if ($t[1] -gt 2.455) { $falhas += ("trecho acaba em {0:N3} s: sobra cauda depois da fala (max 2,455 s)" -f $t[1]) }
    if ($t[1] -lt 2.40) { $falhas += ("trecho acaba em {0:N3} s: come o fim da fala (min 2,40 s)" -f $t[1]) }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
