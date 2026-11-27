# Lin Problem 3: S_k(D(G)) >= 2n-2k for connected bipartite G; list all equality cases (k>=2).
import sys, numpy as np, networkx as nx
from scipy.sparse.csgraph import shortest_path
cnt=0; viol=0; eq={}
for line in sys.stdin:
    g6=line.strip(); G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes(); cnt+=1
    D=shortest_path(nx.to_numpy_array(G),unweighted=True,directed=False)
    w=np.sort(np.linalg.eigvalsh(D))[::-1]; cb=np.cumsum(w)
    complete = G.number_of_edges()==len(nx.bipartite.sets(G)[0])*len(nx.bipartite.sets(G)[1])
    for k in range(2,n+1):
        val=cb[k-1]-(2*n-2*k)
        if val< -1e-8: viol+=1
        if abs(val)<1e-8 and not complete: eq.setdefault(k,[]).append(g6)
print("n=%d graphs=%d violations=%d"%(n,cnt,viol))
for k in sorted(eq): print("  k=%d non-complete-bipartite equality cases: %d e.g. %s"%(k,len(eq[k])," ".join(eq[k][:6])))
