import numpy as np, networkx as nx, sys
g6=sys.argv[1]; G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes()
edges=list(G.edges()); print("edges",edges,"m",len(edges),"degrees",dict(G.degree()))
T=nx.bfs_tree(G,0); tree=set(frozenset(e) for e in T.edges())
nt=[e for e in edges if frozenset(e) not in tree]; k=len(nt)
def Smat(b):
    S=np.zeros((n,n))
    for (u,v) in edges:
        s=1
        if frozenset((u,v)) not in tree: s=1 if (b>>nt.index((u,v)))&1 else -1
        S[u,v]=s; S[v,u]=-s
    return S
def ES(S): return np.abs(np.linalg.eigvals(S)).sum()
res=[]
for b in range(1<<k):
    S=Smat(b); mu=np.sort(np.abs(np.linalg.eigvals(S)))
    E=mu.sum()
    # build (P2 x G^S)^o explicitly: [[S,I],[-I,-S]]
    P=np.block([[S,np.eye(n)],[-np.eye(n),-S]])
    res.append((round(E,9),round(ES(P),9),b,tuple(np.round(mu,6))))
res.sort(reverse=True)
for r in res: print(r)
