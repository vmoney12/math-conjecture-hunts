import networkx as nx, numpy as np
def fan(q, off):
    G=nx.Graph(); G.add_node(off)
    for i in range(1,q): G.add_edge(off,off+i)
    for i in range(1,q-1): G.add_edge(off+i,off+i+1)
    return G
def conj(n):
    q=n//2; G=nx.union(fan(q,0),fan(q,q)); G.add_edge(1,q+1); return G
def l2(G): return np.linalg.eigvalsh(nx.to_numpy_array(G))[-2]
for line in open('ann/aop3_out.txt'):
    p=line.split(); n=int(p[0][2:]); b=float(p[1][5:]); g=nx.from_graph6_bytes(p[2].encode())
    C=conj(n); c=l2(C)
    print(n, "best=%.12f conj=%.12f diff=%.2e"%(b,c,b-c), "iso" if nx.is_isomorphic(g,C) else "NOT iso", "outerplanar:", nx.check_planarity(nx.union(g,nx.Graph([(n,i) for i in range(n)])) if False else None)
