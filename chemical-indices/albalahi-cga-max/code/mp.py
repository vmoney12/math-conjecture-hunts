# Max cGA over complete multipartite graphs K_{n1,...,nk} (partition of n); vertex in part i has degree n-n_i.
import sys
from math import sqrt
from conj import cga, conj
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield (k,)+p
def val(n,P):
    from collections import Counter
    C=Counter(P); ks=sorted(C); s=0.0
    for i,a in enumerate(ks):
        for b in ks[i:]:
            x,y=n-a,n-b  # degrees
            if a==b: cnt=C[a]*(C[a]-1)//2*a*a
            else: cnt=C[a]*C[b]*a*b
            X,Y=max(x,y),min(x,y)
            if X>0: s+=cnt*sqrt(X*X-Y*Y)/X
    return s
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    best=max(((val(n,P),P) for P in parts(n) if len(P)>=2))
    c=cga(conj(n))
    print(n,"conj",round(c,8),"best multipartite",round(best[0],8),best[1], "BEATS by %.6f"%(best[0]-c) if best[0]>c+1e-9 else "")
