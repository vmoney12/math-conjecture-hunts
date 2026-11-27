import networkx as nx, numpy as np, sys
def pine(n,q):
    G=nx.complete_graph(q)
    for v in range(q,n): G.add_edge(0,v)
    return G
for n in range(4,int(sys.argv[1])+1):
    best=max(((max(np.linalg.eigvalsh(nx.to_numpy_array(pine(n,q))))-2*pine(n,q).number_of_edges()/n),q) for q in range(2,n+1))
    print(n,"best pineapple q=%d value %.12f"%(best[1],best[0]))
