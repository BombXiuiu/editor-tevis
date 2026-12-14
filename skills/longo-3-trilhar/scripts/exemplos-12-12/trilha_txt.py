# EXEMPLO do video 12-12 Tevis ("12-12" = nome do projeto, criado em 12/12/2026). Arquivos de entrada: na pasta de
# trabalho do video, dada pela variavel PASTA_TRABALHO (sem ela, a pasta atual). Tempos e nomes sao do 12-12:
# ver o LEIA-ME desta pasta antes de usar num video novo.
import csv
import os
S = os.environ.get("PASTA_TRABALHO") or os.getcwd()  # no 12-12 era o scratchpad da sessao
rows = list(csv.DictReader(open(S + r'\plano_trilha.csv', encoding='utf-8')))
with open(S + r'\trilha.txt', 'w', encoding='utf-8') as f:
    for r in rows:
        f.write('|'.join([r['ini'], r['fim'], r['inp'], r['level'], r['arquivo']]) + '\n')
print(len(rows))