import sys, networkx as nx
from math import sqrt
def ABS(G): return sum(sqrt((G.degree(u)+G.degree(v)-2)/(G.degree(u)+G.degree(v))) for u,v in G.edges())
def claimG(n,k,r):
    m=n-r; t,s=divmod(m,k); sizes=[t+1]*s+[t]*(k-s)
    G=nx.complete_multipartite_graph(*sizes); G=nx.relabel_nodes(G,{v:v+r for v in G})
    for i in range(r):
        for v in list(G.nodes()):
            if v!=i: G.add_edge(i,v)
        G.add_node(i)
    for i in range(r):
        for j in range(r):
            if i<j: G.add_edge(i,j)
    return G
bad=0; rows=0
for f in sys.argv[1:]:
  for line in open(f):
    t=line.split(); n=int(t[0][2:]); k=int(t[1][2:]); r=int(t[2][2:]); mx=float(t[5]); c=t[6]; g=t[7]
    if not (1<=r<=n-k): continue
    G=claimG(n,k,r); assert G.number_of_nodes()==n
    cl=ABS(G); rows+=1
    st="equal" if abs(mx-cl)<1e-8 else ("BEATEN" if mx>cl else "not attained")
    iso=nx.is_isomorphic(G,nx.from_graph6_bytes(g.encode()))
    if st!="equal" or c!="x1" or not iso: bad+=1; print(n,k,r,"max %.8f"%mx,c,"claim %.8f"%cl,st,g,iso)
print("rows",rows,"non-matching",bad)
