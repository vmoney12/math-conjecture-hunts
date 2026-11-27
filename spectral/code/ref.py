import sys, numpy as np
def ref(n,c):
    # complement of balanced forest of c paths on n vertices; distance matrix via BFS
    import networkx as nx
    sizes=[n//c+(1 if i< n%c else 0) for i in range(c)]
    H=nx.Graph(); H.add_nodes_from(range(n)); v=0
    for sz in sizes:
        for i in range(sz-1): H.add_edge(v+i,v+i+1)
        v+=sz
    G=nx.complement(H)
    if not nx.is_connected(G): return None
    D=np.array(nx.floyd_warshall_numpy(G))
    return max(np.linalg.eigvalsh(D))
n,s=int(sys.argv[1]),int(sys.argv[2]); print("%.12f"%ref(n,s+1))
