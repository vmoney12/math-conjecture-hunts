import networkx as nx
from math import sqrt
from lp import formula
def hso(G):
    return sum(sqrt(G.degree(u)**2+G.degree(v)**2)/min(G.degree(u),G.degree(v)) for u,v in G.edges())
def spine_tree(t, long_paths):
    # spine of t degree-4 vertices; each spine vertex gets enough degree-3 children to reach degree 4;
    # each degree-3 child gets 2 pendant paths; 'long_paths' of all pendant paths have length 2, rest length 1
    G=nx.path_graph(t); nxt=t; threes=[]
    for v in range(t):
        need=4-G.degree(v)
        for _ in range(need):
            G.add_edge(v,nxt); threes.append(nxt); nxt+=1
    paths=0
    for w in threes:
        for _ in range(2):
            if paths<long_paths:
                G.add_edge(w,nxt); G.add_edge(nxt,nxt+1); nxt+=2
            else:
                G.add_edge(w,nxt); nxt+=1
            paths+=1
    return G
best=[]
for t in range(1,15):
    G0=spine_tree(t,0); np0=2*len([v for v in G0 if G0.degree(v)==3])
    for L in range(0,np0+1):
        G=spine_tree(t,L); n=G.number_of_nodes(); k=sum(1 for v in G if G.degree(v)==1)
        if n<2*k-2: continue
        h=hso(G); F=formula(n,k)
        if h<F-1e-9: best.append((t,L,n,k,h,F))
print(len(best),"spine trees beat the Delta<=3 formula"); 
for b in best[:20]: print(b)
