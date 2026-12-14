# Teste 014 - MP3 VBR sem cabecalho Xing deixa a onda cortada/listrada no Premiere (2026-12-11)
# Bug: a Musica Triste (e mais 145 MP3 da biblioteca) eram VBR so com cabecalho VBRI (Fraunhofer), sem Xing.
# O Premiere conformava so o 1o bloco do audio (65536 amostras): a onda parava no meio e o resto do clipe
# ficava listrado, mesmo o som tocando. Conserto: Tools\cache-premiere\consertar_mp3_vbr.py (remux com Xing,
# sem recodificar) + tarefa agendada "Tevis - Audio Premiere" que roda isso sozinha.
# Confere:
#  1) o detector acha o defeito no exemplo ruim (fixtures\014\vbr-so-vbri.mp3) e aceita o consertado;
#  2) o audio do consertado e o mesmo do original (so sem o atraso de 529 amostras do decoder);
#  3) nenhuma pasta de musica/SFX tem MP3 com o defeito;
#  4) a tarefa agendada de manutencao existe.
# Uso: teste-014-mp3-vbr-onda-cortada.ps1 [-Pastas "pasta1;pasta2"]. Sai 0 se passou, 1 se falhou. So le.
param([string]$Pastas = '')
$falhas = @()
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$fx = Join-Path $aqui 'fixtures\014'
$ferr = Join-Path $env:USERPROFILE 'Tools\cache-premiere'
$script = Join-Path $ferr 'consertar_mp3_vbr.py'
$env:PYTHONIOENCODING = 'utf-8'
if (-not (Test-Path -LiteralPath $script)) { Write-Output "FALHA: falta $script"; exit 1 }

$py = @"
import sys
sys.path.insert(0, sys.argv[1])
import consertar_mp3_vbr as m
ruim, bom = sys.argv[2], sys.argv[3]
print('ruim=' + m.diagnostico(ruim))
print('bom=' + m.diagnostico(bom))
print('mesmo=' + str(m.mesmo_audio(m.pcm(ruim), m.pcm(bom), 2)))
"@
$res = $py | & python -I - $ferr (Join-Path $fx 'vbr-so-vbri.mp3') (Join-Path $fx 'vbr-com-xing.mp3') 2>&1 | Out-String
if ($res -notmatch 'ruim=ruim') { $falhas += "detector nao achou o defeito no exemplo ruim ($($res.Trim()))" }
if ($res -notmatch 'bom=ok') { $falhas += "detector reclamou do exemplo consertado ($($res.Trim()))" }
if ($res -notmatch 'mesmo=True') { $falhas += "audio do consertado nao bate com o original ($($res.Trim()))" }

$args2 = @('-I', $script, '--listar')
if ($Pastas) { $args2 += $Pastas.Split(';') }
$lista = & python @args2 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) {
    $ruins = ($lista -split "`r?`n" | Where-Object { $_ -like 'RUIM*' })
    $falhas += "MP3 com o defeito na biblioteca: $($ruins.Count) (rode manutencao-audio.ps1). Ex.: $($ruins | Select-Object -First 3)"
}

if (-not (Get-ScheduledTask -TaskName 'Tevis - Audio Premiere' -ErrorAction SilentlyContinue)) {
    $falhas += 'tarefa agendada "Tevis - Audio Premiere" nao existe (sem ela o defeito volta com musicas novas)'
}

if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: detector certo, audio identico, biblioteca sem MP3 VBR sem Xing, tarefa agendada ativa'; exit 0
