import numpy as np, networkx as nx, sys
def build(p,q,m):
    G=nx.Graph()
    for i in range(p):
        for j in range(q):
            s=('s',i,j)
            for t in range(m):
                G.add_edge(s,('u',i,t)); G.add_edge(s,('v',j,t))
    return G
for (p,q,m) in [(3,3,4),(3,3,5),(3,3,6),(4,4,5),(3,3,10)]:
    G=build(p,q,m); n=G.number_of_nodes()
    D=np.array(nx.floyd_warshall_numpy(G))
    w=np.linalg.eigvalsh(D)
    print(p,q,m,"n=",n,"diam",nx.diameter(G),"lam1=%.6f lam2=%.6f n/2-2=%.1f"%(w[-1],w[-2],n/2-2), "connected",nx.is_connected(G))
