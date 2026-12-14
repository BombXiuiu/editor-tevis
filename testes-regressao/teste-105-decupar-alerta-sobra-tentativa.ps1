# Teste 105 - decupagem avisa sobra da 1a tentativa depois de um corte manual (editor 2, 12-12 Tevis, 2026-12-12)
# Problema: o corte manual de um recomeco terminava no tempo do Whisper (que erra ~0,2-0,5 s) e sobrava um pedaco
# da 1a tentativa: "as duas mandarao" (1:55, o editor 2 tirou), "ali..." de "O que que houve ali" (9:25) e
# "...maior" de "Acabei de pegar" (12:38). Correcao: bordas_pela_voz.py escreve "ALERTA SOBRA DA 1a TENTATIVA?"
# quando logo depois do corte manual ainda tem voz, uma pausa e um recomeco; o Claude estende o corte ate o recomeco.
# Fixture fixtures\105\sobra-tentativa.wav = voz (A4) do bruto, 1568 s a 1572 s, corte manual 0,4-2,13 s:
# sobra "ali..." de 2,16 s a 2,51 s e o recomeco em 2,63 s. O teste exige o alerta com recomeco entre 2,55 e 2,70 s.
# Sai 0 se passou, 1 se falhou. So le a skill.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
. (Join-Path $PSScriptRoot 'comum\bordas.ps1')
$r = Invoke-Bordas -SkillDir $SkillDir -Wav (Join-Path $PSScriptRoot 'fixtures\105\sobra-tentativa.wav') -Dur 4.0 -CortesManuais '0.4sec,2.13sec'
$falhas = @()
$inv = [Globalization.CultureInfo]::InvariantCulture
if ($r.Erro) { $falhas += $r.Erro }
else {
    $m = $r.Alertas | ForEach-Object { [regex]::Match($_, 'SOBRA DA 1a TENTATIVA\?.*estender o corte ate ([\d.]+)') } | Where-Object { $_.Success } | Select-Object -First 1
    if (-not $m) { $falhas += 'nao avisou a sobra "ali..." depois do corte manual em 2,13 s' }
    else {
        $ate = [double]::Parse($m.Groups[1].Value, $inv)
        if ($ate -lt 2.55 -or $ate -gt 2.70) { $falhas += ("avisou, mas mandou estender ate {0:N2} s (certo: 2,55 a 2,70 s)" -f $ate) }
    }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
