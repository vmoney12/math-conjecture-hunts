# Compare the core-with-arms family against every dumbbell (cliques K_s, K_t joined by a path with c>=0 internal vertices, or sharing a vertex).
import itertools, sys
from core import build, W, apex
import networkx as nx
def dumbW(s,t,c):
    G=nx.Graph()
    A=list(range(s)); G.add_edges_from(itertools.combinations(A,2))
    if c>=0:
        B=list(range(s,s+t)); P=list(range(s+t,s+t+c)); chain=[A[0]]+P+[B[0]]
        G.add_edges_from(zip(chain,chain[1:]))
    else:
        B=[A[0]]+list(range(s,s+t-1))
    G.add_edges_from(itertools.combinations(B,2)); G.add_nodes_from(A); return int(nx.wiener_index(G)), G.number_of_nodes()
def bestdumb(n,l):
    b=None
    for s in range(1,n+1):
        for t in range(1,s+1):
            if max(s-2,0)+max(t-2,0)!=l: continue
            for c in (n-s-t, n-s-t+1):
                if c< -1: continue
                if c==n-s-t+1 and c!=-1: continue
                w,nn=dumbW(s,t,c)
                if nn!=n: continue
                if b is None or w>b[0]: b=(w,s,t,c)
    return b
QS=[1,3,4,5,6,7,8]
n0,n1=int(sys.argv[1]),int(sys.argv[2])
for n in range(n0,n1+1):
    best={}
    ms=(3,4) if n<=13 else (3,)
    for m in ms:
        opts=[(L,q) for q in QS for L in range(0,n)]
        for arms in itertools.combinations_with_replacement(opts,m):
            size=m+sum(L+(q-1 if q>=2 else 0) for L,q in arms)
            if size!=n: continue
            l=apex(m,arms)
            if l<3: continue
            nv,adj=build(m,arms); w=W(nv,adj)
            if l not in best or w>best[l][0]: best[l]=(w,m,arms)
    for l in sorted(best):
        d=bestdumb(n,l)
        flag = 'NO DUMBBELL' if d is None else ('BEATS' if best[l][0]>d[0] else ('ties' if best[l][0]==d[0] else 'below'))
        print(n,l,'core',best[l],'dumbbell',d,flag,flush=True)
