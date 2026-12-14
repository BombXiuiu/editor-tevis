# Teste 103 - decupagem nao comeca o trecho no ruido/respiro antes da fala (editor 2, 12-12 Tevis, 2026-12-12)
# Problema: o comeco voltava enquanto o volume estivesse acima de -45 dB. Onde o chao de ruido e -40 dB (respiro,
# preparando para falar) o trecho comecava ate 0,3 s antes da voz. Editor 2 corrigiu 4:54 (5 quadros) e 7:01
# (4 quadros, "Mas eu fiz o que voce pediu"). Correcao: o comeco so volta enquanto o volume esta acima de -38 dB.
# Fixture fixtures\103\comeco-ruido.wav = voz (A4) do bruto, 1268,5 s a 1272,5 s: ruido de -42 a -45 dB ate
# 2,05 s e a voz sobe (-30 dB) em 2,067 s. O teste exige comeco entre 2,03 s e 2,08 s.
# Sai 0 se passou, 1 se falhou. So le a skill.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
. (Join-Path $PSScriptRoot 'comum\bordas.ps1')
$r = Invoke-Bordas -SkillDir $SkillDir -Wav (Join-Path $PSScriptRoot 'fixtures\103\comeco-ruido.wav') -Dur 4.0
$falhas = @()
if ($r.Erro) { $falhas += $r.Erro }
elseif (-not $r.Cortes.Count) { $falhas += 'bordas_pela_voz.py nao devolveu cortes' }
else {
    $t = Get-TrechoEm $r.Cortes 2.5 4.0
    if ($t[0] -lt 2.03) { $falhas += ("trecho comeca em {0:N3} s: entra o ruido/respiro antes da voz (min 2,03 s)" -f $t[0]) }
    if ($t[0] -gt 2.08) { $falhas += ("trecho comeca em {0:N3} s: come o comeco da fala (max 2,08 s)" -f $t[0]) }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
