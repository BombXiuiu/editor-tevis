import csv,sys,subprocess,numpy as np
SR=16000
def load(p,ss,dur,stream=0):
    r=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%ss,'-t','%.3f'%dur,'-i',p,'-map','0:a:%d'%stream,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
MUS={'mus':True,'sfx':False}.get(sys.argv[3]) if len(sys.argv)>3 else None
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
L=int(max(float(r['end']) for r in rows)*SR)+SR
voz=np.zeros(L,np.float32);sfx=np.zeros(L,np.float32)
w=np.fromfile(sys.argv[2],dtype=np.int16,offset=44).astype(np.float32)/32768  # 48k
for r in rows:
    a=int(float(r['start'])*SR);d=float(r['end'])-float(r['start']);g=10**(float(r['db'])/20)
    if r['track']=='2':
        i0=int(float(r['inp'])*48000);x=w[i0:i0+int(d*48000)][::3]
        voz[a:a+len(x)]+=x*g
    elif int(r['track'])>=3 and (MUS is None or (int(r['track'])>=7)==MUS):
        x=load(r['path'],float(r['inp']),d)
        sfx[a:a+len(x)]+=x[:L-a]*g
db=lambda v:20*np.log10(max(float(v),1e-9))
def win(x):
    n=int(0.4*SR);k=len(x)//n;v=np.sqrt(np.mean(x[:k*n].reshape(k,n)**2,axis=1));return 20*np.log10(np.maximum(v,1e-9))
vw=win(voz);print('VOZ media (janelas com fala):',round(float(vw[vw>-45].mean()),1),'pico',round(db(np.abs(voz).max()),1))
m=voz+sfx;print('MIX pico',round(db(np.abs(m).max()),1),' segundos com pico acima de -1 dB:',int(len(set((np.where(np.abs(m)>0.891)[0]//SR).tolist()))))
sw=win(sfx);print('SFX janela mais alta mediana dos momentos:',round(float(np.median(sw[sw>-40])),1))
sec=sorted(set((np.where(np.abs(m)>1.0)[0]//SR).tolist()))
grp=[];
for s_ in sec:
    if grp and s_-grp[-1][1]<=1: grp[-1][1]=s_
    else: grp.append([s_,s_])
for a,b in grp:
    pk=db(np.abs(m[a*SR:(b+1)*SR]).max());names=[r['name'] for r in rows if int(r['track'])>=3 and float(r['start'])<=b+1 and float(r['end'])>=a]
    print('%d:%02d'%(a//60,a%60),'pico %.1f'%pk,'| so voz %.1f'%db(np.abs(voz[a*SR:(b+1)*SR]).max()),'|',', '.join(names))
