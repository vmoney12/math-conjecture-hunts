import networkx as nx, numpy as np, sys
def fan(q, off):
    # K1 v P_{q-1}: hub off, path off+1..off+q-1
    G=nx.Graph(); G.add_node(off)
    for i in range(1,q): G.add_edge(off,off+i)
    for i in range(1,q-1): G.add_edge(off+i,off+i+1)
    return G
def l2(G):
    A=nx.to_numpy_array(G, nodelist=sorted(G.nodes())); return np.linalg.eigvalsh(A)[-2]
def l1(G):
    A=nx.to_numpy_array(G, nodelist=sorted(G.nodes())); return np.linalg.eigvalsh(A)[-1]
for n in range(8,31,2):
    q=n//2
    G=nx.union(fan(q,0),fan(q,q)); G.add_edge(1,q+1)   # path end to path end
    best=None
    # all bridge positions between the two fans
    res=[]
    for a in range(q):
        for b in range(q):
            H=nx.union(fan(q,0),fan(q,q)); H.add_edge(a,q+b); res.append((l2(H),a,b))
    res.sort(reverse=True)
    print(n, "conj(end-end)=%.12f"%l2(G), "lambda1(F_q)=%.12f"%l1(fan(q,0)), "best bridge:", ["%.10f a=%d b=%d"%r for r in res[:3]])
