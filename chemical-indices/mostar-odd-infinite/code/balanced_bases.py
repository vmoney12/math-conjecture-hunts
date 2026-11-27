import itertools,sys
nm=["1","K2","2K1","K3","3K1","K4","C4","2K2","4K1","K5","C5","5K1"]; tw=[1,2,2,3,3,4,4,4,4,5,5,5]; ts=[0,1,2,2,4,3,4,5,6,4,6,8]
NT=int(sys.argv[2]); P=int(sys.argv[1])
def T(L,w,s):
    out=[]
    for h in range(L):
        t=s[h]
        for j in range(L):
            d=abs(h-j); d=min(d,L-d); t+=w[j]*d
        out.append(t)
    return out
seen=set()
for b in itertools.product(range(NT),repeat=P):
    # canonical up to rotation/reflection
    rots=[b[i:]+b[:i] for i in range(P)]; rots+= [tuple(reversed(r)) for r in rots]
    c=min(rots)
    if c in seen: continue
    seen.add(c)
    if len(set(c))<len(set(c)) : pass
    # skip if smaller period
    sp=any(P%q==0 and c==c[q:]+c[:q] for q in range(1,P))
    if sp: continue
    ok=True
    for k in (P*(1 if P%2 else 0) or None,):
        pass
    Ls=[L for L in range(P*3,P*12,P) if L%2==1][:3]
    if not Ls: continue
    for L in Ls:
        w=[tw[c[h%P]] for h in range(L)]; s=[ts[c[h%P]] for h in range(L)]
        t=T(L,w,s)
        if len(set(t))!=1: ok=False;break
    if ok: print(P,' '.join(nm[x] for x in c), 'w',[tw[x] for x in c],'s',[ts[x] for x in c])
