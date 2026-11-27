import networkx as nx, numpy as np, sys
def kite(n,q):  # K_q with a path of n-q vertices attached at one clique vertex
    G=nx.complete_graph(q); prev=0
    for v in range(q,n): G.add_edge(prev,v); prev=v
    return G
def pr(G):
    w,V=np.linalg.eigh(nx.to_numpy_array(G)); x=np.abs(V[:,-1]); return x.max()/x.min()
for n in range(3,int(sys.argv[1])+1):
    b=max((pr(kite(n,q)),q) for q in range(2,n+1))
    print(n,"best kite q=%d ratio %.12f g6 %s"%(b[1],b[0],nx.to_graph6_bytes(kite(n,b[1]),header=False).decode().strip()))
