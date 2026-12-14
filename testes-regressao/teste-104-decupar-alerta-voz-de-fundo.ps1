# Teste 104 - decupagem avisa voz de fundo (editor 2, 12-12 Tevis, 2026-12-12)
# Problema: vozes de fundo baixas ("Ta aqui. Ta aqui." no 7:34; outra no 12:51) passavam no corte de silencio e
# ficavam no video; o editor 2 tirou na mao. Correcao: bordas_pela_voz.py escreve "ALERTA VOZ DE FUNDO?" no stderr
# para trecho com pico 15 dB ou mais abaixo da voz normal; o Claude confere e corta (voz baixa de personagem,
# como o nerd, fica: pico so ~10 dB abaixo).
# Fixture fixtures\104\voz-de-fundo.wav = voz (A4) do bruto, 1320 s a 1337 s: fala normal + voz de fundo de
# 14,7 s a 16,4 s. O teste exige um alerta de voz de fundo para um trecho que comeca entre 14,4 s e 15,0 s.
# Sai 0 se passou, 1 se falhou. So le a skill.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
. (Join-Path $PSScriptRoot 'comum\bordas.ps1')
$r = Invoke-Bordas -SkillDir $SkillDir -Wav (Join-Path $PSScriptRoot 'fixtures\104\voz-de-fundo.wav') -Dur 17.0
$falhas = @()
$inv = [Globalization.CultureInfo]::InvariantCulture
if ($r.Erro) { $falhas += $r.Erro }
else {
    $ok = $false; $falsos = 0
    foreach ($a in $r.Alertas) {
        $m = [regex]::Match($a, 'VOZ DE FUNDO\? trecho ([\d.]+)-')
        if ($m.Success) { $i = [double]::Parse($m.Groups[1].Value, $inv); if ($i -ge 14.4 -and $i -le 15.0) { $ok = $true } else { $falsos++ } }
    }
    if (-not $ok) { $falhas += 'nao avisou a voz de fundo de 14,7 s a 16,4 s' }
    if ($falsos) { $falhas += "avisou voz de fundo em $falsos trecho(s) de fala normal" }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
