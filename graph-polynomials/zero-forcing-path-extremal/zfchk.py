import networkx as nx, itertools
def zfp(G):
    nodes=list(G); n=len(nodes); z=[0]*(n+1)
    for r in range(n+1):
        for S in itertools.combinations(nodes,r):
            B=set(S); ch=True
            while ch:
                ch=False
                for v in list(B):
                    W=[w for w in G[v] if w not in B]
                    if len(W)==1: B.add(W[0]); ch=True
            if len(B)==n: z[r]+=1
    return z
print("P6",zfp(nx.path_graph(6)),"C6",zfp(nx.cycle_graph(6)),"K13",zfp(nx.star_graph(3)),"2K2+K1? P3uP2",zfp(nx.disjoint_union(nx.path_graph(3),nx.path_graph(2))))
