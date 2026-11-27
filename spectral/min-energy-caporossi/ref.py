import numpy as np, networkx as nx, sys
def O(n,m):
    G=nx.star_graph(n-1)  # centre 0, leaves 1..n-1 ; v2=1
    for t in range(2, 2+m-n+1): G.add_edge(1,t)
    return G
def B(n,m):
    G=O(n,m+1); G.remove_edge(0,1); return G
def E(G): return float(np.abs(np.linalg.eigvalsh(nx.to_numpy_array(G))).sum())
for n in range(6,17):
    for m in range(n-1,2*(n-2)+1):
        o=E(O(n,m)); b=E(B(n,m)) if m>=n else float('nan')
        conj='O' if m<=n+(n-7)//2 else 'B'
        print(n,m,"O=%.10f B=%.10f conj=%s"%(o,b,conj))
