import itertools, networkx as nx
from fractions import Fraction
def avd(G):
    V=list(G.nodes()); a=b=0
    for r in range(1,len(V)+1):
        for S in itertools.combinations(V,r):
            s=set(S)
            if all(v in s or any(w in s for w in G[v]) for v in V): a+=r; b+=1
    return Fraction(a,b)
def avdf(F): return sum(avd(F.subgraph(c)) for c in nx.connected_components(F))
for ln in open('dbg7.txt'):
    t=ln.split()
    if len(t)!=4: continue
    G=nx.from_sparse6_bytes(t[0].encode()); m=avd(G)
    dv=min(avdf(G.subgraph([w for w in G if w!=v])) - m for v in G)
    de=max(avdf(nx.restricted_view(G,[],[e])) - m for e in G.edges())
    print(t[0], float(m), t[1], float(dv), t[2], float(de), t[3])
