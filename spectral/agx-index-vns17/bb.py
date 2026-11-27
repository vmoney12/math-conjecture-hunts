import networkx as nx, numpy as np, re, sys
def lam(G): return max(np.linalg.eigvalsh(nx.to_numpy_array(G)))
def bug(p,q1,q2):
    # K_p minus edge uv, path with q1 vertices hanging from u (u included), q2 from v
    G=nx.complete_graph(p); G.remove_edge(0,1); k=p
    prev=0
    for _ in range(q1-1): G.add_edge(prev,k); prev=k; k+=1
    prev=1
    for _ in range(q2-1): G.add_edge(prev,k); prev=k; k+=1
    return G
def bag(p,q):
    # K_p with edge uv replaced by a path with q vertices from u to v
    G=nx.complete_graph(p); G.remove_edge(0,1); k=p; prev=0
    for _ in range(q-2): G.add_edge(prev,k); prev=k; k+=1
    G.add_edge(prev,1); return G
def info(G):
    return f"n={G.number_of_nodes()} D={nx.diameter(G)} r={nx.radius(G)} lam={lam(G):.9f} lamD={lam(G)*nx.diameter(G):.9f} lamr={lam(G)*nx.radius(G):.9f}"
for n in range(5,11):
    B=bug(n//2+2,-(-n//4),(n+1)//4); Bg=bag(n//2+2,-(-n//2))
    print("n",n,"bug",info(B)); print("     bag",info(Bg))
