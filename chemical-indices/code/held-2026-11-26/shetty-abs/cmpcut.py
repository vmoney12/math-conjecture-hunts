import sys, networkx as nx
from math import sqrt
def ABS(G): return sum(sqrt((G.degree(u)+G.degree(v)-2)/(G.degree(u)+G.degree(v))) for u,v in G.edges())
def K(n,p):
    q=n-p; G=nx.complete_graph(q); nxt=q
    if n>=2*p:
        for i in range(p): G.add_edge(i,nxt); nxt+=1
    else:
        for i in range(q-1): G.add_edge(i,nxt); nxt+=1
        prev=q-1
        for j in range(2*p-n+1): G.add_edge(prev,nxt); prev=nxt; nxt+=1
    assert G.number_of_nodes()==n and nx.is_connected(G) and len(list(nx.articulation_points(G)))==p, (n,p)
    return G
bad=0
for f in sys.argv[1:]:
  for line in open(f):
    t=line.split(); n=int(t[0][2:]); p=int(t[1][2:]); mx=float(t[4]); c=t[5]; g=t[6]
    if p>n-2: continue
    cl=ABS(K(n,p)); st="equal" if abs(mx-cl)<1e-8 else ("BEATEN" if mx>cl else "not attained")
    iso = nx.is_isomorphic(nx.from_graph6_bytes(g.encode()),K(n,p))
    if st!="equal" or c!="x1" or not iso: bad+=1; print(n,p,mx,c,cl,st,g,iso)
print("rows checked; non-matching",bad)
