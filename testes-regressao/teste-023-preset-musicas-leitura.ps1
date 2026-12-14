# Teste 023 - O leitor do Preset de musicas le certo o projeto do Premiere (2026-12-11)
# Por que importa: na trilhagem o Claude escolhe a musica PRIMEIRO pelo Preset de musicas (cerebro, nota
# "Preset de musicas") e usa o TAMANHO que ele cortou la. Se o leitor errar o in/out, a secao ou o check mark,
# entra o trecho que ele nao gosta (ex.: a flauta do Naruto) ou a musica do momento errado.
# Script: Desktop\ClaudeSkills\longo-3-trilhar\scripts\preset_musicas.py
# Confere na copia do preset de 11/12 (fixtures\023\preset-musicas-2026-12-11.prproj):
#  1) 7 marcadores e 70 musicas;
#  2) Megalovania: in 0, out 16,03 s, secao COMECO DE VIDEO, check mark COMECO DE VIDEO;
#  3) Spider Dance comeca no arquivo em 1,70 s (o corte dele, nao o comeco da musica);
#  4) Tomfoolery em 3 pedacos seguidos (in 0 -> 3,82 -> 9,29), na secao PADRAO CALMO;
#  5) Musica Triste na secao TRISTE; Fallen Down na secao FIM DE VIDEO;
#  6) o script so le: o arquivo de exemplo nao muda.
# Sai 0 se passou, 1 se falhou. So le.
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$fx = Join-Path $aqui 'fixtures\023\preset-musicas-2026-12-11.prproj'
$script = Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-3-trilhar\scripts\preset_musicas.py'
$falhas = @()
if (-not (Test-Path -LiteralPath $script)) { Write-Output "FALHA: falta $script"; exit 1 }
$hash0 = (Get-FileHash -LiteralPath $fx).Hash
$tmp = Join-Path $env:TEMP ('teste023-' + [guid]::NewGuid().ToString() + '.json')
$env:PYTHONIOENCODING = 'utf-8'
& python -I $script $fx --json $tmp | Out-Null
if (-not (Test-Path -LiteralPath $tmp)) { Write-Output 'FALHA: o script nao gerou o JSON'; exit 1 }
$r = Get-Content -LiteralPath $tmp -Raw -Encoding UTF8 | ConvertFrom-Json
Remove-Item -LiteralPath $tmp -ErrorAction SilentlyContinue

function Achar($parte) { @($r.musicas | Where-Object { $_.arquivo -like "*$parte*" }) }
function Perto($a, $b) { [math]::Abs([double]$a - [double]$b) -lt 0.02 }

if (@($r.marcadores).Count -ne 7) { $falhas += "marcadores: esperado 7, veio $(@($r.marcadores).Count)" }
if (@($r.musicas).Count -ne 70) { $falhas += "musicas: esperado 70, veio $(@($r.musicas).Count)" }

$m = @(Achar 'MEGALOVANIA - 320')
if ($m.Count -ne 1) { $falhas += "Megalovania: esperado 1 clipe, veio $($m.Count)" }
else {
    if (-not (Perto $m[0].in 0) -or -not (Perto $m[0].out 16.033)) { $falhas += "Megalovania in/out errado: $($m[0].in) / $($m[0].out)" }
    if ($m[0].secao -notlike 'COME*O DE V*DEO') { $falhas += "Megalovania secao errada: $($m[0].secao)" }
    if (-not ($m[0].check_marks | Where-Object { $_ -like 'COME*O DE V*DEO*' })) { $falhas += 'Megalovania sem o check mark do comeco' }
}
$s = @(Achar 'Spider Dance')
if ($s.Count -lt 1 -or -not (Perto $s[0].in 1.7)) { $falhas += "Spider Dance deveria comecar em 1,70 s do arquivo (veio $($s | ForEach-Object { $_.in }))" }
$t = @(Achar 'Tomfoolery' | Sort-Object { [double]$_.inicio })
if ($t.Count -ne 3) { $falhas += "Tomfoolery: esperado 3 pedacos, veio $($t.Count)" }
elseif (-not (Perto $t[0].in 0) -or -not (Perto $t[1].in 3.817) -or -not (Perto $t[2].in 9.283)) { $falhas += "Tomfoolery in errados: $($t | ForEach-Object { $_.in })" }
elseif ($t[0].secao -notlike 'PADR*O CALMO') { $falhas += "Tomfoolery secao errada: $($t[0].secao)" }
$tr = @(Achar 'sica Triste')
if ($tr.Count -lt 1 -or $tr[0].secao -ne 'TRISTE') { $falhas += "Musica Triste fora da secao TRISTE ($($tr | ForEach-Object { $_.secao }))" }
$fd = @(Achar 'Fallen Down')
if ($fd.Count -lt 1 -or $fd[0].secao -notlike 'FIM DE V*DEO') { $falhas += "Fallen Down fora da secao FIM DE VIDEO ($($fd | ForEach-Object { $_.secao }))" }

if ((Get-FileHash -LiteralPath $fx).Hash -ne $hash0) { $falhas += 'o script ALTEROU o arquivo do preset (deveria so ler)' }

if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: preset lido certo (secoes, check marks, in/out do corte dele) e sem alterar o arquivo'; exit 0
