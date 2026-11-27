import numpy as np, sys
from sweep import feas
K=int(sys.argv[1]); best=[]
for k in range(3,K+1):
    for c2 in range(max(1,(k-1)//32),k):   # c2 <= (k-1)/32 gives k2 >= 32k, ratio < 1/32
        if (k*(k-1))%c2: continue
        k2=k*(k-1)//c2
        for c3 in range(c2,k):
            if (k2*(k-c2))%c3: continue
            r=feas(k,c2,c3)
            if r is None: continue
            n,ev,mult,ok=r
            if ok: best.append(((ev[0]+ev[-1])/n,k,c2,c3,n))
best.sort(reverse=True)
print('K=%d feasible:'%K,len(best)); [print('%.6f {%d,%d,%d;1,%d,%d} n=%d'%(r[0],r[1],r[1]-1,r[1]-r[2],r[2],r[3],r[4])) for r in best[:8]]
