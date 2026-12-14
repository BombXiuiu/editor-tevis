# Teste 022 - O conserto de MP3 nao pode entrar em pastas de versoes salvas (2026-12-11)
# Bug: Tools\cache-premiere\consertar_mp3_vbr.py so pulava "Cerebro - versoes". Quando nasceu
# "Desktop\Criador - versoes", ele passou a varrer essa copia historica: o teste-014 falhou (achou o
# exemplo ruim de proposito la dentro) e a tarefa agendada "Tevis - Audio Premiere" ia ALTERAR arquivos
# de uma versao salva. Versao salva e arquivo historico: nunca se mexe.
# Confere: varrer() na pasta de exemplo (fixtures\022\raiz) acha so Musicas\musica.mp3 e pula toda
# pasta que termina em " - versoes" (Criador, Cerebro e qualquer outra que vier).
# Sai 0 se passou, 1 se falhou. So le.
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$raiz = Join-Path $aqui 'fixtures\022\raiz'
$ferr = Join-Path $env:USERPROFILE 'Tools\cache-premiere'
$env:PYTHONIOENCODING = 'utf-8'
$py = @"
import sys, os
sys.path.insert(0, sys.argv[1])
import consertar_mp3_vbr as m
for p in m.varrer([sys.argv[2]]):
    print('ACHOU|' + os.path.relpath(p, sys.argv[2]).replace(os.sep, '/'))
"@
$res = $py | & python -I - $ferr $raiz 2>&1 | Out-String
$achou = @($res -split "`r?`n" | Where-Object { $_ -like 'ACHOU|*' } | ForEach-Object { $_.Substring(6) })
$falhas = @()
if (-not ($achou -contains 'Musicas/musica.mp3')) { $falhas += "nao achou Musicas/musica.mp3 (saida: $($res.Trim()))" }
$errados = @($achou | Where-Object { $_ -match ' - vers' })
if ($errados.Count) { $falhas += "entrou em pasta de versoes: $($errados -join ', ')" }
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output 'OK: varredura de MP3 pula todas as pastas " - versoes"'; exit 0
