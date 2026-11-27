import numpy as np, sys
from collections import defaultdict
byh=defaultdict(list)
for line in open('../data/indep_distinct_le10.txt'):
    t=list(map(int,line.split())); byh[t[0]].append(t[1:])
print({h:len(v) for h,v in sorted(byh.items())})
NMAX=int(sys.argv[1])
best={}
for h1 in range(1,11):
    for h2 in range(h1,11):
        n=h1+h2
        if n>NMAX: continue
        L1=byh[h1]; L2=byh[h2]
        for i,p in enumerate(L1):
            for q in (L2[i:] if h1==h2 else L2):
                d=max(len(p),len(q)); c=[0]*d
                for k,v in enumerate(p): c[k]+=v
                for k,v in enumerate(q): c[k]+=v
                c[0]-=1
                mr=np.roots(c[::-1]).real.max()
                if n not in best or mr>best[n][0]: best[n]=(mr,p,q)
for n in sorted(best): print(n,"%.6f"%best[n][0],best[n][1],best[n][2])
