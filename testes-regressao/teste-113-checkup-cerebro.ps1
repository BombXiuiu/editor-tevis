# Teste 113 - check-up do cerebro, propriedades e Canvas gerados (editor 2, 2026-12-13)
# Pedido dele: melhorar o Obsidian (propriedades, Bases, Canvas, check-up que "autolapida" o cerebro).
# Confere (Editor\_ferramentas):
#   1. checkup_cerebro.py: cerebro de verdade sem ERRO (codigo 0); fixture "bom" = 0; fixture "ruim" = 1 e acusa
#      link quebrado, nota sem propriedade, Canvas apontando para arquivo que sumiu e nota solta;
#   2. propriedades.py: nota sem propriedade = 1; --aplicar poe tipo/etapa e sobe o "estado:" da situacao para o
#      topo, e o situacoes.py continua lendo o estado (copia na Temp);
#   3. canvas_cerebro.py: mapa de situacoes do cerebro de verdade e Canvas de projeto da fixture saem com JSON valido;
#      as cores por minuto seguem a regua (gancho sem cor, minuto cheio verde, minuto fraco amarelo).
# Retorna 0 se passou, 1 se falhou. So le (tudo que escreve vai para a Temp).
$fer = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas'
$cer = Join-Path $env:USERPROFILE 'Desktop\Editor'
$fx = Join-Path $PSScriptRoot 'fixtures\113'
$tmp = Join-Path $env:TEMP 'teste113'
$env:PYTHONIOENCODING = 'utf-8'
foreach ($s in 'checkup_cerebro.py','propriedades.py','canvas_cerebro.py') {
  if (-not (Test-Path (Join-Path $fer $s))) { Write-Output "FALHA: $s nao existe"; exit 1 }
}
$falhas = @()
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue; New-Item -ItemType Directory $tmp | Out-Null

# 1. check-up
$out = & python -I (Join-Path $fer 'checkup_cerebro.py') $cer | Out-String
if ($LASTEXITCODE -ne 0) { $falhas += "cerebro de verdade tem ERRO no check-up:`n$out" }
& python -I (Join-Path $fer 'checkup_cerebro.py') (Join-Path $fx 'bom') | Out-Null
if ($LASTEXITCODE -ne 0) { $falhas += 'fixture bom deveria passar no check-up' }
$out = & python -I (Join-Path $fer 'checkup_cerebro.py') (Join-Path $fx 'ruim') | Out-String
if ($LASTEXITCODE -ne 1) { $falhas += 'fixture ruim deveria dar 1' }
foreach ($p in 'link quebrado em Protocolo.md: \[\[Nota que sumiu\]\]', 'sem propriedade tipo/etapa: A\.md',
               'aponta para arquivo que n.o existe: Sumiu\.md', 'nota solta[^\n]*Solta\.md') {
  if ($out -notmatch $p) { $falhas += "check-up nao acusou: $p" }
}

# 2. propriedades
Copy-Item (Join-Path $fx 'sem_props') (Join-Path $tmp 'sp') -Recurse
& python -I (Join-Path $fer 'propriedades.py') (Join-Path $tmp 'sp') | Out-Null
if ($LASTEXITCODE -ne 1) { $falhas += 'propriedades.py deveria dar 1 com nota sem propriedade' }
& python -I (Join-Path $fer 'propriedades.py') (Join-Path $tmp 'sp') --aplicar | Out-Null
& python -I (Join-Path $fer 'propriedades.py') (Join-Path $tmp 'sp') | Out-Null
if ($LASTEXITCODE -ne 0) { $falhas += 'depois do --aplicar nao deveria faltar propriedade' }
$sit = Get-Content (Join-Path $tmp 'sp\4 Situações\Ele tropeça.md') -Raw -Encoding utf8
if ($sit -notmatch '^---\ntipo: situação\netapa: geral\nestado: ativa\n---\nVolta: \[\[Protocolo\]\]\n\n## Contexto') {
  $falhas += "situacao nao ficou com estado no topo e o resto igual:`n$sit"
}
$py = "import sys; sys.path.insert(0, r'$fer'); import situacoes as S; print(S.ler(sys.argv[1])['estado'])"
$est = & python -I -c $py (Join-Path $tmp 'sp\4 Situações\Ele tropeça.md')
if ("$est".Trim() -ne 'ativa') { $falhas += "situacoes.py nao leu o estado no topo (leu '$est')" }

# 3. Canvas
& python -I (Join-Path $fer 'canvas_cerebro.py') situacoes --saida (Join-Path $tmp 'sit.canvas') | Out-Null
if ($LASTEXITCODE -ne 0) { $falhas += 'canvas de situacoes nao gerou' }
& python -I (Join-Path $fer 'canvas_cerebro.py') projeto (Join-Path $fx 'ficha.md') --regua (Join-Path $fx 'regua.json') --saida (Join-Path $tmp 'p.canvas') | Out-Null
if ($LASTEXITCODE -ne 0) { $falhas += 'canvas de projeto nao gerou' }
& python -I (Join-Path $fer 'canvas_cerebro.py') projeto (Join-Path $fx 'nao existe.md') | Out-Null
if ($LASTEXITCODE -ne 2) { $falhas += 'ficha que nao existe deveria dar 2' }
$chk = @'
import json, sys
s = json.load(open(sys.argv[1], encoding="utf-8")); p = json.load(open(sys.argv[2], encoding="utf-8"))
n_sit = len([x for x in s["nodes"] if x["text"].startswith("## [[")])
cores = [x.get("color", "-") for x in p["nodes"][1:]]
print(n_sit, " ".join(cores))
'@
[IO.File]::WriteAllText((Join-Path $tmp 'chk.py'), $chk)  # PowerShell 5.1 tira as aspas de -c: vai por arquivo
$r = & python -I (Join-Path $tmp 'chk.py') (Join-Path $tmp 'sit.canvas') (Join-Path $tmp 'p.canvas')
$nSit = @(Get-ChildItem (Join-Path $cer '4 Situações') -Filter *.md | Where-Object Name -ne 'Situações.md').Count
if ("$r".Trim() -ne "$nSit - 4 3 3") { $falhas += "canvas: esperado '$nSit - 4 3 3' (situacoes; cores por minuto), veio '$r'" }

Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: check-up, propriedades e Canvas do cerebro'; exit 0
