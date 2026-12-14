import sys,collections
def tc(x):
    x=float(x);m=int(x//60);s=x-60*m;return '%d:%02d:%02d'%(m,int(s),round((s-int(s))*60))
def load(p):
    d=collections.OrderedDict();cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('CLIP|'):
            f=l.split('|');cur=(f[1],f[2],f[5]);d[cur]={'h':f,'p':collections.OrderedDict()}
        elif cur:
            k,_,v=l.strip().partition('=');d[cur]['p'][k]=v
    return d
A=load(sys.argv[1]);B=load(sys.argv[2])
lvl=lambda k:k.endswith('/Level') or k.endswith('/Nível')
ev=[]
for k in B:
    if k not in A: ev.append((float(k[1]),'NOVO   %s %s-%s %s in=%s dis=%s'%(k[0],tc(k[1]),tc(B[k]['h'][3]),k[2],B[k]['h'][4],B[k]['h'][6][-1])))
for k in A:
    if k not in B: ev.append((float(k[1]),'SAIU   %s %s-%s %s'%(k[0],tc(k[1]),tc(A[k]['h'][3]),k[2])))
for k in A:
    if k in B:
        a,b=A[k],B[k];ch=[]
        if a['h'][3]!=b['h'][3]: ch.append('fim %s->%s'%(tc(a['h'][3]),tc(b['h'][3])))
        if a['h'][6]!=b['h'][6]: ch.append(b['h'][6])
        for p in set(a['p'])|set(b['p']):
            va,vb=a['p'].get(p),b['p'].get(p)
            if va!=vb:
                if lvl(p) and not (vb or '').startswith('K:'): continue
                ch.append('%s: %s -> %s'%(p,(va or '-')[:90],(vb or '-')[:160]))
        if ch: ev.append((float(k[1]),'MUDOU  %s %s-%s %s\n      '%(k[0],tc(k[1]),tc(b['h'][3]),k[2])+'\n      '.join(ch)))
for t,e in sorted(ev): print(e)
