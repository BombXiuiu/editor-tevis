# Teste 114 - montagem em 2 subetapas (editor 2, 12-12 Tevis, 2026-12-13)
# Pedido dele: "primeiro a parte dos zooms e depois a parte do resto, que e os efeitos sonoros e efeitos de video",
# cada parte com parada para ele conferir no Premiere. Confere:
#   1. densidade.py --etapa zooms (fim da 2.1): a TIME LINE (zooms 5) do 12-12 (so zooms, sem preset e sem som) passa;
#      a TIME LINE so com a base falha; etapa que nao existe da codigo 2 (antes conferia tudo sem avisar);
#   2. cerebro e skill falam das 2 subetapas com parada: Protocolo (linhas 2.1 e 2.2), Montagem (2.1 -> parar ->
#      2.2 -> parar), Regras principais da montagem (regra 7), desenho do cerebro (grupos 2.1 e 2.2 dentro da
#      Montagem, cada um com seu cartao de parada, 2.1 acima da 2.2). A skill longo-2-montar so gera aviso.
# A parte 1 precisa do projeto 12-12 Tevis; sem ele so avisa. Retorna 0 se passou, 1 se falhou. So le.
param([string]$Projeto = (Join-Path $env:USERPROFILE 'Desktop\EDITAR\12-12 Tevis\12-12 Tevis.prproj'))
$E = Join-Path $env:USERPROFILE 'Desktop\Editor'
$script = Join-Path $E '_ferramentas\densidade.py'
$ref = Join-Path $PSScriptRoot 'fixtures\110\regua.json'
$env:PYTHONIOENCODING = 'utf-8'
$falhas = @()
if (-not (Test-Path $script)) { Write-Output "FALHA: densidade.py nao existe"; exit 1 }

# 1. regua por subetapa
if (Test-Path -LiteralPath $Projeto) {
  function Run-D($s, $etapa) { $o = & python -I $script $Projeto $s --ini 71 --comparar $ref --etapa $etapa 2>&1; return @{ code = $LASTEXITCODE; out = ($o -join "`n") } }
  $r = Run-D 'TIME LINE (zooms 5)' 'zooms'; if ($r.code -ne 0) { $falhas += "so zooms deveria passar na 2.1:`n$($r.out)" }
  $r = Run-D 'TIME LINE' 'zooms'; if ($r.code -ne 1) { $falhas += "base sem zoom deveria falhar na 2.1 (deu $($r.code))" }
  $r = Run-D 'TIME LINE (zooms 5)' 'zoom'; if ($r.code -ne 2) { $falhas += "etapa que nao existe deveria dar 2 (deu $($r.code))" }
} else { Write-Output "aviso: projeto 12-12 Tevis nao encontrado, parte 1 pulada" }

# 2. cerebro e skill
function Tem($arq, $padrao, $msg) {
  if (-not (Test-Path -LiteralPath $arq)) { $script:falhas += "nao existe: $arq"; return }
  $t = [IO.File]::ReadAllText($arq, [Text.Encoding]::UTF8)
  if ($t -notmatch $padrao) { $script:falhas += "$msg ($([IO.Path]::GetFileName($arq)))" }
}
Tem (Join-Path $E 'Protocolo.md') '(?m)^\| 2\.1 \|[^\n]*Zooms' 'Protocolo sem a linha 2.1 Zooms'
Tem (Join-Path $E 'Protocolo.md') '(?m)^\| 2\.2 \|[^\n]*Efeitos' 'Protocolo sem a linha 2.2 Efeitos'
Tem (Join-Path $E '2 Montagem\Montagem.md') '(?s)\*\*2\.1 Zooms\*\*.*?Parar\..*?\*\*2\.2 Efeitos\*\*.*?Parar\.' 'Montagem sem 2.1 -> parar -> 2.2 -> parar'
Tem (Join-Path $E '2 Montagem\Regras principais da montagem.md') '7\. \*\*Montagem em 2 subetapas\*\*' 'sem a regra 7 (2 subetapas)'
# skill: so avisa (vale o cerebro; a skill so muda com o ok dele)
$sk = Join-Path $env:USERPROFILE 'Desktop\ClaudeSkills\longo-2-montar\SKILL.md'
if ((Test-Path -LiteralPath $sk) -and ([IO.File]::ReadAllText($sk, [Text.Encoding]::UTF8) -notmatch '(?s)2\.1 zooms.*?parar.*?2\.2 efeitos.*?parar')) {
  Write-Output 'aviso: a skill longo-2-montar ainda nao fala das 2 subetapas (vale o cerebro)'
}

# desenho do cerebro: cada parada dentro do seu grupo, os dois grupos dentro da Montagem, 2.1 acima da 2.2
$cv = Get-ChildItem -LiteralPath $E -Filter '*edi*o longo.canvas' | Select-Object -First 1
if (-not $cv) { $falhas += 'desenho do cerebro (canvas) nao encontrado' } else {
  $c = [IO.File]::ReadAllText($cv.FullName, [Text.Encoding]::UTF8) | ConvertFrom-Json
  $n = @{}; foreach ($x in $c.nodes) { $n[$x.id] = $x }
  function Dentro($a, $g) {
    $A = $n[$a]; $G = $n[$g]
    return ($A -and $G -and $A.x -ge $G.x -and $A.y -ge $G.y -and ($A.x + $A.width) -le ($G.x + $G.width) -and ($A.y + $A.height) -le ($G.y + $G.height))
  }
  if (-not (Dentro 's1_z_parar' 'g1_zooms')) { $falhas += 'desenho: parada da 2.1 fora do grupo 2.1' }
  if (-not (Dentro 's1_e_parar' 'g1_efeitos')) { $falhas += 'desenho: parada da 2.2 fora do grupo 2.2' }
  if (-not (Dentro 'g1_zooms' 'g1') -or -not (Dentro 'g1_efeitos' 'g1')) { $falhas += 'desenho: subetapas fora do grupo da Montagem' }
  if ($n['g1_zooms'] -and $n['g1_efeitos'] -and $n['g1_zooms'].y -ge $n['g1_efeitos'].y) { $falhas += 'desenho: a 2.2 aparece antes da 2.1' }
}

if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: montagem em 2 subetapas (zooms, depois efeitos), cada uma com parada e regua propria'; exit 0
