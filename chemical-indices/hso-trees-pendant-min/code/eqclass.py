# For regime 1 (k>=3, n>=3k-2): every minimizer has the claimed structure and every tree with that structure attains the bound.
import networkx as nx, sys
from math import sqrt
s2,s5,s13=sqrt(2),sqrt(5),sqrt(13)
def hso(G,d): return sum(sqrt(d[u]**2+d[v]**2)/min(d[u],d[v]) for u,v in G.edges())
def structure(G,d):
    if max(d.values())!=3: return False
    V3=[v for v in G if d[v]==3]
    if not nx.is_connected(G.subgraph(V3)): return False
    # every leaf at distance >=2 from degree-3 vertices: leaf's neighbour has degree 2
    return all(d[next(iter(G[v]))]==2 for v in G if d[v]==1)
tot=0;bad=0
for n in range(7,int(sys.argv[1])+1):
    for line in open(f"/home/user/ci/gdata/tree{n}.g6"):
        G=nx.from_graph6_bytes(line.strip().encode()); d=dict(G.degree())
        k=sum(1 for v in d if d[v]==1)
        if k<3 or n<3*k-2: continue
        B=s2*(n-1)+k*(s5+s13/2-2*s2); h=hso(G,d)
        if h<B-1e-9: print("BOUND FAILS",n,k,line.strip()); bad+=1
        eq=abs(h-B)<1e-9; st=structure(G,d)
        if eq!=st: print("CLASS MISMATCH",n,k,line.strip(),eq,st); bad+=1
        tot+=1
print("trees checked",tot,"problems",bad)
