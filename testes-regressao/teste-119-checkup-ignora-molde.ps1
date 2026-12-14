# Teste 119 - check-up do cerebro nao acusa texto de molde como "frase igual" (editor 2, 2026-12-13)
# Bug: o check-up dava 2 avisos de "frase igual" nas notas de 2 Montagem\Momentos. Eram as linhas de instrucao da nota
# "Categoria nova (molde)", copiadas em cada nota nova feita a partir dela: texto de modelo, nao regra repetida.
# Correcao: frase que existe num molde (pasta _modelos ou nota com "(molde)" no nome) nao conta como repeticao.
# Confere, num cerebro falso na pasta temporaria:
#   1. a linha do molde copiada em 2 notas NAO vira aviso;
#   2. uma regra de verdade escrita em 2 notas continua virando aviso;
#   3. no cerebro de verdade, os 2 avisos falsos de 13/12 (linhas do molde "molde de cada linha..." e "momento novo,
#      linha nova...") sumiram.
# Retorna 0 se passou, 1 se falhou. So le o cerebro; tudo o que cria fica numa pasta temporaria.
$falhas = @()
$fer = Join-Path $env:USERPROFILE 'Desktop\Editor\_ferramentas\checkup_cerebro.py'
$env:PYTHONIOENCODING = 'utf-8'
$tmp = Join-Path $env:TEMP ("teste119-" + [guid]::NewGuid().ToString('N'))
try {
  New-Item -ItemType Directory -Force (Join-Path $tmp 'M') | Out-Null
  $props = "---`ntipo: regra`netapa: montagem`n---`n"
  $linhaMolde = 'molde de cada linha: gatilho | o que acontece no video | efeito | o que aparece na tela e o som que toca junto'
  $regra = 'regra de verdade que esta escrita em dois lugares e deveria morar so num deles para nao divergir depois'
  $notas = @{
    'Protocolo.md'                  = $props + "[[A]] [[B]] [[C]] [[Categoria nova (molde)]]"
    'M\Categoria nova (molde).md'   = $props + $linhaMolde
    'M\A.md'                        = $props + $linhaMolde + "`n" + $regra
    'M\B.md'                        = $props + $linhaMolde
    'M\C.md'                        = $props + $regra
  }
  foreach ($k in $notas.Keys) { [IO.File]::WriteAllText((Join-Path $tmp $k), $notas[$k], (New-Object Text.UTF8Encoding($false))) }
  $out = & python -I $fer $tmp 2>&1 | Out-String
  if ($out -match 'frase igual[^\n]*molde de cada linha') { $falhas += 'linha do molde copiada nas notas virou aviso de "frase igual"' }
  if ($out -notmatch 'frase igual em M/A\.md e M/C\.md') { $falhas += 'regra de verdade escrita em 2 notas deixou de ser acusada' }
  $real = & python -I $fer 2>&1 | Out-String
  $molde = @($real -split "`r?`n" | Where-Object { $_ -match '^AVISO frase igual' -and ($_ -match 'molde de cada linha' -or $_ -match 'momento novo linha nova') })
  if ($molde.Count) { $falhas += "no cerebro de verdade ainda ha aviso falso do molde: $($molde[0])" }
} finally { if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp } }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: texto de molde nao vira "frase igual"; regra repetida de verdade continua acusada'; exit 0
