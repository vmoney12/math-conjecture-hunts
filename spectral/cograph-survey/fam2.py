# Explicit infinite family attaining Lou-Lin's bound m(lambda) <= Dilworth number: K_t v (s K1 + K_{2,...,2}) with s(t-2)=2.
import numpy as np, networkx as nx, sympy as sp
from dilw import dilworth
def build(t,s,k):
    G=nx.complete_multipartite_graph(*([2]*k)); G=nx.relabel_nodes(G,{v:('c',v) for v in G})
    for i in range(s): G.add_node(('s',i))
    old=list(G.nodes())
    for j in range(t):
        for v in old: G.add_edge(('t',j),v)
        for i in range(j): G.add_edge(('t',j),('t',i))
    return G
for (t,s) in [(3,2),(4,1),(2,1),(5,1),(3,1)]:
    for k in [2,3,4,5,6,8]:
        G=build(t,s,k); n=G.number_of_nodes(); A=nx.to_numpy_array(G)
        assert nx.is_connected(G) and max(nx.eccentricity(G).values())<=2
        D=2*(np.ones((n,n))-np.eye(n))-A
        mult0 = n - sp.Matrix(D.astype(int).tolist()).rank()
        d=dilworth(A)
        print("t=%d s=%d k=%d n=%2d Dilworth=%d  mult of eigenvalue 0 = %d  attains bound: %s"%(t,s,k,n,d,mult0,mult0==d))
