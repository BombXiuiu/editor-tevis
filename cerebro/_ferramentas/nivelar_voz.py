import csv,sys,wave,numpy as np
rows=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['track']=='2']
w=wave.open(sys.argv[2]);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
T=float(sys.argv[3]);out=[];gs=[]
for i,r in enumerate(rows):
    s=x[int(float(r['inp'])*sr):int((float(r['inp'])+float(r['end'])-float(r['start']))*sr)]
    n=int(0.2*sr);k=len(s)//n
    wd=20*np.log10(np.maximum(np.sqrt(np.mean(s[:k*n].reshape(k,n)**2,axis=1)),1e-9)) if k else np.array([])
    sp=wd[wd>-45]
    if len(sp)>=2:
        g=T-float(sp.mean())
    else: g=None
    p=20*np.log10(max(float(np.percentile(np.abs(s),99.95)) if len(s) else 1e-9,1e-9))
    out.append([i,r['start'],g,p,len(sp)])
# trechos sem fala suficiente: ganho do vizinho
for o in out:
    if o[2] is None:
        nb=[q[2] for q in out[max(0,o[0]-3):o[0]+4] if q[2] is not None]
        o[2]=float(np.median(nb)) if nb else 0.0
lim=0
for o in out:
    g=max(-12,min(9,o[2]))
    if o[3]+g>-1: g=-1-o[3];lim+=1
    o[2]=round(g,1)
gs=np.array([o[2] for o in out])
print('ganhos: min',gs.min(),'p10',np.percentile(gs,10),'mediana',np.median(gs),'p90',np.percentile(gs,90),'max',gs.max(),'| limitados pelo pico:',lim,'| sobem:',int((gs>0).sum()),'descem:',int((gs<0).sum()))
with open(sys.argv[4],'w') as f:
    for o in out: f.write('%d,%s,%.1f\n'%(o[0],o[1],o[2]))
