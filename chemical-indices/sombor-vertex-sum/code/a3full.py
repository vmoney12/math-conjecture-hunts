import numpy as np, sys
from a3 import partitions, graphical
M=int(sys.argv[1]); NMAX=int(sys.argv[2])
for m in range(6,M+1):
    star=[m]+[1]*m; best=(-1e18,None,None)
    seqs=[d for d in partitions(2*m,m) if d!=star and graphical(d)]
    for d in seqs:
        k=len(d); n=np.arange(max(k,m+1),NMAX+1,dtype=np.float64); c=n-1
        lhs=sum(np.sqrt((x+1)**2+c*c) for x in d)+(n-k)*np.sqrt(1+c*c)
        rhs=m*np.sqrt(c*c+4)+np.sqrt(c*c+(m+1)**2)+(n-m-1)*np.sqrt(c*c+1)
        g=lhs-rhs; j=int(np.argmax(g))
        if g[j]>best[0]: best=(g[j],int(n[j]),tuple(d))
    print('m',m,'seqs',len(seqs),'max LHS-RHS %.4e at n=%d'%best[:2],best[2][:10],flush=True)
