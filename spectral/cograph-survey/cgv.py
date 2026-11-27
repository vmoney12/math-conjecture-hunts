import itertools
import sys, numpy as np, networkx as nx
from dilw import dilworth
from scipy.sparse.csgraph import shortest_path
exec(open('cg.py').read().split("ex109=None")[0].split("NMAX=int(sys.argv[1])")[1])
for n in range(4,15):
    for alpha in comps(n):
        if len(alpha)<2: continue
        A,blocks=cgraph(alpha); D=shortest_path(A,unweighted=True,directed=False)
        Tr=D.sum(1); DQ=np.diag(Tr)+D; w=np.sort(np.linalg.eigvalsh(DQ))
        loc={}
        for bl in blocks:
            if len(bl)>=2:
                u,v=bl[0],bl[1]; key=round(Tr[u]-(1 if A[u,v] else 2),6); loc[key]=loc.get(key,0)+len(bl)-1
        groups={}
        for x in w: key=round(x,6); groups[key]=groups.get(key,0)+1
        d=dilworth(A)
        bad=[(k,c) for k,c in groups.items() if k not in loc and c>d]
        if bad:
            G=nx.from_numpy_array(A)
            print("alpha=%s m=%d n=%d Dilworth=%d bad(value,mult)=%s local=%s degrees=%s diam=%d"%(alpha,len(alpha),n,d,bad,loc,sorted(int(x) for x in A.sum(1)),nx.diameter(G)))
