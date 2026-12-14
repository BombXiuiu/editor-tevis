import sys,unicodedata,re
def n(s): s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if unicodedata.category(c)!="Mn"); return re.sub(r"[^a-z0-9 ]"," ",s).split()
W=[]
for l in open(sys.argv[1],encoding="utf-8-sig"):
    p=l.rstrip("\n").split("\t")
    if len(p)>=3:
        for t in n(p[2]): W.append((float(p[0]),float(p[1]),t))
cur=0
for arg in open(sys.argv[2],encoding="utf-8-sig"):
    arg=arg.strip()
    if not arg: continue
    k,ph=arg.split("|",1); q=n(ph); hit=None
    for i in range(cur,len(W)-len(q)+1):
        if all(W[i+j][2]==q[j] for j in range(len(q))): hit=i;break
    if hit is None: print(k,"NF",ph); continue
    cur=hit+1; print(k,f"{W[hit][0]:.2f}-{W[hit+len(q)-1][1]:.2f}")
