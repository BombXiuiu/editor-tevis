# Teste 030 - transcrever.py funciona sem placa NVIDIA (2026-12-11)
# Problema: o transcrever.py da skill longo-1-decupar carregava o Whisper sempre com device="cuda".
# No PC do editor 2 (placa AMD RX 5700 XT, sem CUDA) a decupagem parava com erro na transcricao.
# Correcao: --device auto (padrao) usa a NVIDIA se existir; senao o processador (int8).
# Confere: esconde a placa NVIDIA (CUDA_VISIBLE_DEVICES=-1), roda o transcrever.py com o modelo "small"
# sobre uma copia de fixtures\007\secretas.wav numa pasta temporaria e exige que saia um .srt com texto.
# Retorna 0 se passou, 1 se falhou. So le a skill; a copia e o .srt ficam numa pasta temporaria.
param([string]$SkillDir = (Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-1-decupar'))
$script = Join-Path $SkillDir 'transcrever.py'
$fixture = Join-Path $PSScriptRoot 'fixtures\007\secretas.wav'
$py = Join-Path $env:USERPROFILE 'Tools\whisper-gpu\Scripts\python.exe'
$falhas = @()
$tmp = Join-Path $env:TEMP ("teste030-" + [guid]::NewGuid().ToString('N'))
$antes = @{ CUDA_VISIBLE_DEVICES = $env:CUDA_VISIBLE_DEVICES; HF_HUB_OFFLINE = $env:HF_HUB_OFFLINE }
try {
    foreach ($f in $script, $fixture, $py) { if (-not (Test-Path $f)) { $falhas += "nao existe: $f" } }
    if (-not $falhas.Count) {
        New-Item -ItemType Directory -Force $tmp | Out-Null
        $wav = Join-Path $tmp 'secretas.wav'
        Copy-Item $fixture $wav
        $env:CUDA_VISIBLE_DEVICES = '-1'   # simula um PC sem NVIDIA
        $env:HF_HUB_OFFLINE = '1'          # usa so o modelo que ja esta no PC
        $saida = & $py -I $script $wav --modelo small 2>&1 | Out-String
        $srt = Join-Path $tmp 'secretas.srt'
        if ($LASTEXITCODE -ne 0) { $falhas += "transcrever.py deu erro sem NVIDIA: $(($saida.Trim() -split "`n")[-1])" }
        elseif (-not (Test-Path $srt)) { $falhas += 'transcrever.py nao gerou o .srt' }
        elseif (-not ((Get-Content $srt -Raw -Encoding UTF8) -match '[a-zA-Z]{3}')) { $falhas += 'o .srt saiu sem texto' }
    }
} finally {
    $env:CUDA_VISIBLE_DEVICES = $antes.CUDA_VISIBLE_DEVICES; $env:HF_HUB_OFFLINE = $antes.HF_HUB_OFFLINE
    if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: transcrever.py roda sem NVIDIA (processador)'
exit 0
