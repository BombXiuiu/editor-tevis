# Teste 026 - o filtro de pontos conhecidos do ovo publicado ignora SO o que esta na lista (2026-12-11)
# Por que importa: o ovo esta no ar; os testes 011 e 024 ignoram os pontos dele listados em
# conhecidos\ovo-publicado.txt. Se o filtro errar para mais, esconde erro novo; para menos, o teste falha sempre.
# Bug achado ao criar: com 1 item so de um teste na lista, o PowerShell desmontava o item (array de 2 textos) e o
# filtro nao reconhecia nada. Correcao: cada item virou objeto.
# Confere (lista de exemplo fixtures\026\lista.txt):
#   1. teste 011 com 1 item na lista: a linha listada e ignorada, a outra conta;
#   2. teste 024 com 2 itens: as 2 listadas sao ignoradas, a nova conta;
#   3. a mesma sequencia+trecho de outra sequencia nao e ignorada.
# Sai 0 se passou, 1 se falhou. So le.
. (Join-Path $PSScriptRoot 'conhecidos\Filtrar-Conhecidos.ps1')
$lista = Join-Path $PSScriptRoot 'fixtures\026\lista.txt'
$falhas = @()
$s011 = "SOM TOCANDO SO SILENCIO (2):`n  TIME LINE (trilha): A4 em 242.78 s, x`n  TIME LINE (trilha): A4 em 242.80 s, x"
$f = Filtrar-Conhecidos '011' $s011 $lista
if ($f.ignorados -ne 1 -or $f.novos.Count -ne 1 -or $f.novos[0] -notmatch '242\.80') { $falhas += "011: esperado 1 ignorado e 1 novo (242.80); veio $($f.ignorados) ignorado(s), novos: $($f.novos -join ' / ')" }
$s024 = "COPIA (3):`n  TIME LINE (trilha): n na V3 em 2:25.98-2:29.15 x`n  TIME LINE (trilha): n na V3 em 10:52.15-10:58.00 x`n  TIME LINE (trilha): n na V3 em 11:30.00-11:31.00 x`n  TIME LINE (teste presets): n na V3 em 2:25.98-2:29.15 x"
$f = Filtrar-Conhecidos '024' $s024 $lista
if ($f.ignorados -ne 2 -or $f.novos.Count -ne 2) { $falhas += "024: esperado 2 ignorados e 2 novos; veio $($f.ignorados) ignorado(s), novos: $($f.novos -join ' / ')" }
elseif (-not ($f.novos | Where-Object { $_ -match 'teste presets' })) { $falhas += '024: ignorou o trecho certo na sequencia errada' }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: o filtro do ovo publicado ignora so os pontos listados'; exit 0
