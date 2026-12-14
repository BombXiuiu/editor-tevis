import sys
cut=[tuple(float(x.replace('sec','')) for x in c.split(',')) for c in open(sys.argv[1],encoding='utf-8-sig').read().split()]
D=2230.783333
keep=[];p=0
for a,b in sorted(cut):
    if a>p: keep.append((p,a))
    p=max(p,b)
if p<D: keep.append((p,D))
def tl(t):
    acc=0
    for a,b in keep:
        if t<a: return acc
        if t<=b: return acc+(t-a)
        acc+=b-a
    return acc
f=lambda x:"%d:%02d"%(int(x)//60,int(x)%60)
for t in map(float,sys.argv[2:]): print(f(t),"->",f(tl(t)))
print("total",f(tl(D)))

