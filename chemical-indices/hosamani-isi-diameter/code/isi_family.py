# Exact (fractions) comparison: claimed maximisers (Hosamani, arXiv 2603.10603) vs simple alternatives, for ISI = xy/(x+y).
from fractions import Fraction as Fr
import networkx as nx
f=lambda x,y:Fr(x*y,x+y)
def isi(G): return sum(f(G.degree(u),G.degree(v)) for u,v in G.edges())
def tree_star(n,d,at):   # path u0..ud, pendants split per dict at={index:count}
    G=nx.path_graph(d+1); c=d+1
    for i,k in at.items():
        for _ in range(k): G.add_edge(i,c); c+=1
    assert G.number_of_nodes()==n and nx.is_tree(G) and nx.diameter(G)==d
    return G
def tri(n,a,b,cc):
    G=nx.cycle_graph(3); c=3
    for v,k in zip(range(3),(a,b,cc)):
        for _ in range(k): G.add_edge(v,c); c+=1
    assert G.number_of_nodes()==n and G.number_of_edges()==n
    return G
worst_t=None
for d in range(3,30):
    for n in range(d+3,d+120):
        r=n-d-1; T=tree_star(n,d,{1:r}); A=tree_star(n,d,{1:(r+1)//2,2:r//2})
        gap=isi(A)-isi(T); assert gap>0,(n,d)
        if worst_t is None or gap<worst_t[0]: worst_t=(gap,n,d)
print('trees: split-leaves tree beats T* for all 3<=d<30, d+3<=n<d+120; smallest gap',worst_t[0],float(worst_t[0]),'at n,d',worst_t[1:])
worst_u=None
for n in range(6,400):
    a=(n-3+2)//3; b=(n-3+1)//3; c=(n-3)//3
    C=tri(n,n-4,1,0); B=tri(n,a,b,c)
    if c==0: continue
    assert nx.diameter(B)==3 and nx.diameter(C)==3
    gap=isi(B)-isi(C); assert gap>0,n
    if worst_u is None or gap<worst_u[0]: worst_u=(gap,n)
print('unicyclic d=3: balanced C_n(a,b,c) beats C*_n for all 6<=n<400; smallest gap',worst_u[0],float(worst_u[0]),'at n',worst_u[1])
print('n=6,d=3 tree:',isi(tree_star(6,3,{1:1,2:1})),'vs T*',isi(tree_star(6,3,{1:2})))
print('n=6 unicyclic:',isi(tri(6,1,1,1)),'vs C*',isi(tri(6,2,1,0)))
nx.write_graph6(tree_star(6,3,{1:1,2:1}),'isi_tree_n6_d3.g6',header=False); nx.write_graph6(tri(6,1,1,1),'isi_unicyclic_n6_d3.g6',header=False)
