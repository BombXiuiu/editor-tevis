# EXEMPLO do video 12-12 Tevis. Midias do ovo: variavel PASTA_OVO (padrao: Downloads\Copied_roube um ovo bosses
# sumiram). Uso: sfx_ref.py <csv do audio do ovo> <saida.txt>. Ver o LEIA-ME desta pasta.
import csv,sys,os,subprocess,numpy as np,collections,unicodedata
C=os.environ.get('PASTA_OVO') or os.path.join(os.path.expanduser('~'),'Downloads','Copied_roube um ovo bosses sumiram')
def nz(s): return unicodedata.normalize('NFC',s)
files={nz(f):os.path.join(C,f) for f in os.listdir(C)}
def load(p,ss,dur):
    r=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%ss,'-t','%.3f'%dur,'-i',p,'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def meas(x):
    n=int(0.4*48000)
    if len(x)<n: w=[np.sqrt(np.mean(x**2))] if len(x) else [1e-9]
    else:
        k=len(x)//n;w=np.sqrt(np.mean(x[:k*n].reshape(k,n)**2,axis=1))
    return 20*np.log10(max(float(np.max(w)),1e-9)),20*np.log10(max(float(np.abs(x).max()) if len(x) else 1e-9,1e-9))
def lvl_at(r):
    return float(r['dbmax']) if r['keyed']=='1' and r['dbmax'] else float(r['db'] or 0)
ref=collections.defaultdict(list);allv=[];mus=[]
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')):
    if int(r['track'])<3: continue
    b=nz(os.path.basename(r['path'])) if r['path'] else ''
    p=files.get(b) or files.get(nz(r['name']))
    if not p: print('falta',r['name']);continue
    m=meas(load(p,float(r['inp']),float(r['end'])-float(r['start'])))
    v=m[0]+lvl_at(r)
    if v<-60: continue
    key=nz(r['name']).replace('_001','').replace('_002','')
    if int(r['track'])>=7: mus.append((r['name'][:40],round(v,1)))
    else: ref[key].append(round(v,1));allv.append(v)
print('SFX ref: mediana janela mais alta',round(float(np.median(allv)),1),'p25',round(float(np.percentile(allv,25)),1),'p75',round(float(np.percentile(allv,75)),1))
with open(sys.argv[2],'w',encoding='utf-8') as f:
    for k,v in sorted(ref.items()): f.write('%s|%.1f\n'%(k,float(np.median(v))))
print('musicas (janela mais alta no nivel maximo):');[print(' ',m) for m in mus]
