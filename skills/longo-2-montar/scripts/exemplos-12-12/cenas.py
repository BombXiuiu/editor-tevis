import sys,bisect
C=[];E=[];cur=None;props={}
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('CLIP|'):
        f=l.rstrip().split('|');cur=f;props[id(f)]=[]
        if f[1]=='A2': C.append(float(f[2]))
        if (f[1][0]=='V' and int(f[1][1:])>=5) or (f[1][0]=='A' and int(f[1][1:])>=3): E.append(f)
    elif cur: props[id(cur)].append(l.strip())
C=sorted(set(C))
def tc(x): return '%d:%02d:%02d'%(x//60,int(x%60),round((x%1)*60))
for f in sorted(E,key=lambda f:float(f[2])):
    st,en=float(f[2]),float(f[3]);i=bisect.bisect_right(C,st+0.05);nx=C[i] if i<len(C) else 9999
    kind=''
    P=props[id(f)]
    if any('Scale Width=K' in p for p in P): kind='ESTICADA'
    if any('Scale Height=K:0.000=100 1.130=162.5' in p for p in P): kind='IMPACTO'
    if any('Camera Shake' in p for p in P): kind+=' SHAKE'
    over=en-nx
    flag='PASSA %.2fs'%over if over>0.05 else ''
    print('%-3s %s-%s %-34s prox corte %s %s %s'%(f[1],tc(st),tc(en),f[5][:34],tc(nx),flag,kind))
