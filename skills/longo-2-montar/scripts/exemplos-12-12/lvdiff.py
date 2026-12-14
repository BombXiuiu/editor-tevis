import csv
mine={}
for r in csv.DictReader(open(r'%s\ref_roube\novo2_audio.csv'%__import__('sys').argv[1],encoding='utf-8-sig')):
    if int(r['track'])>=3: mine[(r['track'],round(float(r['start']),2))]=(float(r['db']),r['end'],r['name'])
for l in open(r'%s\lv_user.csv'%__import__('sys').argv[1],encoding='utf-8'):
    t,st,en,d,n=l.strip().split(',',4);k=(t,round(float(st),2))
    if k not in mine: print('NOVO  A%s %s-%s %s dB %s'%(t,st,en,d,n))
    elif abs(mine[k][0]-float(d))>0.05: print('NIVEL A%s %s %s: %.1f -> %s'%(t,st,n,mine[k][0],d))
    elif abs(float(mine[k][1])-float(en))>0.01: print('FIM   A%s %s %s: %s -> %s'%(t,st,n,mine[k][1],en))
