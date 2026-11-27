import sys, numpy as np, networkx as nx
def g6mat(s):
    G=nx.from_graph6_bytes(s.strip().encode()); return nx.to_numpy_array(G,nodelist=range(G.number_of_nodes()))
def Gst(n,c):  # K1 v (K_{1,c} u (n-2-c)K1): vertex 0 center, 1 the star centre, 2..c+1 star leaves
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((0,v) for v in range(1,n)); G.add_edges_from((1,v) for v in range(2,c+2)); return G
# 1. per-c maximisers from s2.log equal G(n-2-c,c)?
for line in open(sys.argv[1]):
    p=line.split(); n=int(p[0][2:]); c=int(p[1][2:]); gs=line.split(':')[-1].split()
    tgt=Gst(n,c); hits=[nx.is_isomorphic(nx.from_graph6_bytes(g.encode()),tgt) for g in gs]
    print(n,c,'maximisers',len(gs),'is_G(n-2-c,c):',hits)
