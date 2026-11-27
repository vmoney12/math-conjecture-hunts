# Case B of the Zhang-Li induction: G = H + u with N_G[u] in N_G[v], H = F(p,q) on n-1 vertices.
# Enumerate every such G up to twins (A'' and B'' are classes of twins) and report those with eta(G)=2n.
import itertools, sys, networkx as nx
from desc import eta
from fam_pq import F, exceptional
def classes(p,q):
    Ap=[('A',i) for i in range(1,p-1)]; Bp=[('B',i) for i in range(1,q-1)]
    return Ap,Bp
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for N in range(lo,hi+1):     # N = order of H = n-1
    n=N+1; hits=set(); tried=0
    for q in range(2,N//2+1):
        p=N-q; H=F(p,q); Ap,Bp=classes(p,q)
        singles=['z',('A',0),('B',0),'x']
        for v in singles+Ap[:1]+Bp[:1]:
            Nv=set(H[v])|{v}
            sA=[w for w in singles if w in Nv]; aA=[w for w in Ap if w in Nv]; aB=[w for w in Bp if w in Nv]
            for r in range(0,len(sA)+1):
              for S1 in itertools.combinations(sA,r):
                for cA in range(0,len(aA)+1):
                  for cB in range(0,len(aB)+1):
                    S=set(S1)|set(aA[:cA])|set(aB[:cB])|{v}
                    if len(S)<2: continue
                    G=H.copy(); G.add_edges_from(('u',w) for w in S); tried+=1
                    if not nx.is_biconnected(G) or exceptional(G): continue
                    e=eta(G)
                    if e<2*n: print("BELOW 2n!", n,p,q,v,sorted(map(str,S)),e)
                    if e==2*n:
                        key=nx.weisfeiler_lehman_graph_hash(G)
                        fam=[(n-qq,qq) for qq in range(2,n//2+1) if nx.is_isomorphic(G,F(n-qq,qq))]
                        hits.add((key,tuple(fam)))
    print(f"n={n}: extensions tried {tried}; distinct graphs with eta=2n: {len(hits)}; family labels {sorted(h[1] for h in hits)}", flush=True)
