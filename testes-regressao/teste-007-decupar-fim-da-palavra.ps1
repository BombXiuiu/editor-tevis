# Teste 007 - decupagem nao come o fim da palavra (2026-12-08, refeito no mesmo dia)
# Problema: no 1o video oficial ("roube um ovo bosses sumiram") o corte de silencio sem folga
# (--margin 0s,0s) cortava o fim das falas: "secretas" virava "secret-", em 1 de cada 4 trechos.
# 1a correcao (folga fixa 0,05 s / 0,2 s) foi reprovada pelo usuario: sobrava silencio (35 s em 13 min).
# Correcao aprovada: corte seco + 2o passe "bordas pela voz" (bordas_pela_voz.py da skill longo-1-decupar):
# o fim de cada trecho vai ate a voz cair abaixo de -45 dB (no maximo 0,3 s) e o comeco volta ate a voz sumir.
# Confere: o SKILL.md manda usar o bordas_pela_voz.py; roda o corte seco com o limiar do SKILL.md e o script
# sobre fixtures\007\secretas.wav; exige que o trecho com a fala termine depois que a voz cai abaixo de
# -45 dB (2,92 s) e sem sobrar silencio (ate 3,25 s). Ver fixtures\007\LEIA-ME.txt.
# Retorna 0 se passou, 1 se falhou. So le a skill; arquivos de teste vao para uma pasta temporaria.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
$skill = Join-Path $SkillDir 'SKILL.md'
$script = Join-Path $SkillDir 'bordas_pela_voz.py'
$fixture = Join-Path $PSScriptRoot 'fixtures\007\secretas.wav'
$editor = Join-Path $env:USERPROFILE 'Tools\auto-editor\auto-editor.exe'
$py = Join-Path $env:USERPROFILE 'Tools\whisper-gpu\Scripts\python.exe'
$vozCai = 2.92; $maxFim = 3.25
$inv = [Globalization.CultureInfo]::InvariantCulture
$falhas = @()
$tmp = Join-Path $env:TEMP ("teste007-" + [guid]::NewGuid().ToString('N'))
try {
    $texto = [IO.File]::ReadAllText($skill, [Text.Encoding]::UTF8)
    if ($texto -notmatch 'bordas_pela_voz\.py') { $falhas += 'SKILL.md nao manda usar o bordas_pela_voz.py (2o passe): o corte seco come o fim das palavras' }
    if (-not (Test-Path $script)) { $falhas += 'bordas_pela_voz.py nao existe na pasta da skill' }
    $lim = [regex]::Match($texto, 'auto-editor\.exe"[^\r\n]*threshold=(-?[\d.]+)dB[^\r\n]*--margin\s+(\S+)')
    if (-not $lim.Success) { $falhas += 'nao achei o comando do corte seco (threshold e --margin) no SKILL.md' }
    if (-not $falhas.Count) {
        New-Item -ItemType Directory -Force $tmp | Out-Null
        $xml = Join-Path $tmp 'seco.xml'
        & $editor $fixture --edit "audio:threshold=$($lim.Groups[1].Value)dB,stream=0" --margin $lim.Groups[2].Value --smooth 0.2s,0.2s --export premiere --output $xml --progress none 2>&1 | Out-Null
        if (-not (Test-Path $xml)) { $falhas += 'auto-editor nao gerou o XML do corte seco' }
        else {
            $saida = & $py -I $script $xml $fixture 4.0 2>$null
            $cortes = @("$saida".Trim() -split '\s+' | Where-Object { $_ } | ForEach-Object {
                $p = $_ -replace 'sec', '' -split ','
                ,@([double]::Parse($p[0], $inv), [double]::Parse($p[1], $inv)) })
            if (-not $cortes.Count) { $falhas += 'bordas_pela_voz.py nao devolveu a lista de cortes' }
            else {
                # trecho mantido que cobre 2,0 s = entre o fim de um corte e o comeco do proximo
                $ini = 0.0; $fim = 4.0
                foreach ($c in $cortes) { if ($c[1] -le 2.0) { $ini = [math]::Max($ini, $c[1]) }; if ($c[0] -ge 2.0) { $fim = [math]::Min($fim, $c[0]) } }
                if ($fim -lt $vozCai) { $falhas += ("trecho acaba em {0:N2} s, antes da voz cair ({1} s): come o fim da palavra" -f $fim, $vozCai) }
                if ($fim -gt $maxFim) { $falhas += ("trecho acaba em {0:N2} s, silencio demais depois da fala (max {1} s)" -f $fim, $maxFim) }
                if ($ini -gt 0.64) { $falhas += ("trecho comeca em {0:N2} s, depois do comeco da voz (0,61 s)" -f $ini) }
            }
        }
    }
} finally {
    Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "  - $_" }; exit 1 }
exit 0
