# Ajudante dos testes 102-105 (fica em comum\ para o rodar-testes.ps1 nao rodar como teste).
# Roda o corte seco (limiar do SKILL.md) + bordas_pela_voz.py num wav de fixture.
# Devolve @{ Cortes = lista de [ini,fim] cortados; Alertas = linhas de alerta do stderr; Erro = texto }.
function Invoke-Bordas {
    param([string]$SkillDir, [string]$Wav, [double]$Dur, [string]$CortesManuais = '')
    $r = @{ Cortes = @(); Alertas = @(); Erro = '' }
    $skill = Join-Path $SkillDir 'SKILL.md'
    $script = Join-Path $SkillDir 'bordas_pela_voz.py'
    $editor = Join-Path $env:USERPROFILE 'Tools\auto-editor\auto-editor.exe'
    $py = Join-Path $env:USERPROFILE 'Tools\whisper-gpu\Scripts\python.exe'
    $inv = [Globalization.CultureInfo]::InvariantCulture
    if (-not (Test-Path $script)) { $r.Erro = 'bordas_pela_voz.py nao existe'; return $r }
    $texto = [IO.File]::ReadAllText($skill, [Text.Encoding]::UTF8)
    $lim = [regex]::Match($texto, 'auto-editor\.exe"[^\r\n]*threshold=(-?[\d.]+)dB[^\r\n]*--margin\s+(\S+)')
    if (-not $lim.Success) { $r.Erro = 'nao achei o corte seco no SKILL.md'; return $r }
    $tmp = Join-Path $env:TEMP ("bordas-" + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Force $tmp | Out-Null
    try {
        $xml = Join-Path $tmp 'seco.xml'
        $extra = @(); $manual = @()
        if ($CortesManuais) {
            $cf = Join-Path $tmp 'cuts.txt'; [IO.File]::WriteAllText($cf, $CortesManuais)
            $extra = @('--cut-out') + $CortesManuais.Split(' '); $manual = @('--cortes', $cf)
        }
        & $editor $Wav --edit "audio:threshold=$($lim.Groups[1].Value)dB,stream=0" --margin $lim.Groups[2].Value --smooth 0.2s,0.2s @extra --export premiere --output $xml --progress none 2>&1 | Out-Null
        if (-not (Test-Path $xml)) { $r.Erro = 'auto-editor nao gerou o XML'; return $r }
        $errf = Join-Path $tmp 'err.txt'
        $env:PYTHONIOENCODING = 'utf-8'
        $p = Start-Process -FilePath $py -ArgumentList (@('-I', "`"$script`"", "`"$xml`"", "`"$Wav`"", $Dur.ToString($inv)) + ($manual | ForEach-Object { "`"$_`"" })) `
            -NoNewWindow -Wait -PassThru -RedirectStandardOutput (Join-Path $tmp 'out.txt') -RedirectStandardError $errf
        $saida = [IO.File]::ReadAllText((Join-Path $tmp 'out.txt'))
        $r.Alertas = @(Get-Content $errf | Where-Object { $_ -match '^ALERTA' })
        $r.Cortes = @("$saida".Trim() -split '\s+' | Where-Object { $_ } | ForEach-Object {
            $q = $_ -replace 'sec', '' -split ','
            ,@([double]::Parse($q[0], $inv), [double]::Parse($q[1], $inv)) })
    } finally { Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue }
    return $r
}
# trecho mantido que cobre o instante t: [ini, fim]
function Get-TrechoEm { param($Cortes, [double]$T, [double]$Dur)
    $ini = 0.0; $fim = $Dur
    foreach ($c in $Cortes) { if ($c[1] -le $T) { $ini = [math]::Max($ini, $c[1]) }; if ($c[0] -ge $T) { $fim = [math]::Min($fim, $c[0]) } }
    return @($ini, $fim)
}

