import csv,sys,subprocess,numpy as np,unicodedata
nz=lambda s:unicodedata.normalize('NFC',s)
alvo={nz(l.split('|')[0]):float(l.split('|')[1]) for l in open(sys.argv[2],encoding='utf-8') if '|' in l}
def load(p,ss,dur):
    r=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%ss,'-t','%.3f'%dur,'-i',p,'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
out=[]
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')):
    if int(r['track'])<3: continue
    nm=nz(r['name'])
    if 'Transi' in nm or 'Risadas' in nm: out.append((r['track'],r['start'],None,nm,'mantido'));continue
    x=load(r['path'],float(r['inp']),float(r['end'])-float(r['start']))
    n=int(0.4*48000);k=len(x)//n
    w=float(np.max(np.sqrt(np.mean(x[:k*n].reshape(k,n)**2,axis=1)))) if k else float(np.sqrt(np.mean(x**2)))
    loud=20*np.log10(max(w,1e-9));pk=20*np.log10(max(float(np.abs(x).max()),1e-9))
    t=alvo.get(nm,-17.9);L=t-loud
    if pk+L>-1: L=-1-pk
    L=max(-20,min(12,L))
    out.append((r['track'],r['start'],round(L,1),nm,'ref' if nm in alvo else 'padrao',float(r['db'] or 0)))
with open(sys.argv[3],'w',encoding='utf-8') as f:
    for o in out:
        if o[2] is not None: f.write('%s,%s,%.1f\n'%(o[0],o[1],o[2]))
for o in out: print(o[0],o[1],o[3][:30].ljust(30),o[4],'' if o[2] is None else '%.1f -> %.1f'%(o[5],o[2]))
