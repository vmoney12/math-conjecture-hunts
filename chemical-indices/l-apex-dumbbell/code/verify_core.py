# Second code path: brute-force apex number (min |A| with G-A a tree, G-A connected) and networkx Wiener index,
# for the three-clique core graphs and for dumbbells. Exact integers.
import itertools, networkx as nx, sys
from core import build, apex as apexformula
def bf_apex(G):
    n=G.number_of_nodes(); V=list(G.nodes())
    for k in range(0,n-1):
        for A in itertools.combinations(V,k):
            H=G.copy(); H.remove_nodes_from(A)
            if H.number_of_nodes()>0 and nx.is_tree(H): return k
    return None
def core_graph(a,b,c):  # triangle xyz, cliques K_{a+1},K_{b+1},K_{c+1} through x,y,z
    nv,adj=build(3,[(0,a+1),(0,b+1),(0,c+1)])
    G=nx.Graph(); G.add_nodes_from(range(nv))
    for u in adj:
        for v in adj[u]: G.add_edge(u,v)
    return G
def core_formula(a,b,c):
    from math import comb
    return comb(a+1,2)+comb(b+1,2)+comb(c+1,2)+3+4*(a+b+c)+3*(a*b+b*c+c*a)
def dumb_graph(s,t,cint):
    G=nx.Graph(); A=list(range(s)); B=list(range(s,s+t)); P=list(range(s+t,s+t+cint))
    G.add_edges_from(itertools.combinations(A,2)); G.add_edges_from(itertools.combinations(B,2))
    ch=[A[0]]+P+[B[0]]; G.add_edges_from(zip(ch,ch[1:])); return G
ok=True
for (a,b,c) in [(2,2,2),(2,2,3),(2,3,3),(3,3,3),(3,3,4),(2,2,5),(3,4,4)]:
    G=core_graph(a,b,c); n=G.number_of_nodes()
    w=int(nx.wiener_index(G)); ap=bf_apex(G)
    print('core',(a,b,c),'n',n,'W nx',w,'formula',core_formula(a,b,c),'apex brute',ap,'formula',apexformula(3,[(0,a+1),(0,b+1),(0,c+1)]),'n-4',n-4)
    ok &= (w==core_formula(a,b,c)) and ap==n-4
for (s,t,ci) in [(5,4,0),(5,5,0),(6,5,0),(4,4,2),(6,6,1)]:
    G=dumb_graph(s,t,ci); print('dumbbell',(s,t,ci),'n',G.number_of_nodes(),'W',int(nx.wiener_index(G)),'apex brute',bf_apex(G),'s+t-4',s+t-4)
print('ALL OK' if ok else 'MISMATCH')
