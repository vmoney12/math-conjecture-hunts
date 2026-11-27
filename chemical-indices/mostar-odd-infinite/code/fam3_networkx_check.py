# networkx check of the index-3 family from the definition (n_u, n_v by BFS distances), t = 3..15 (L = 21..93).
import sys; sys.path.insert(0,'.')
import networkx as nx
from build import build, mostar_def
from fam3 import seq3
bad=0
for t in range(3,16):
    s=seq3(t); L=len(s)
    G=build(s); mo=mostar_def(G); n=G.number_of_nodes(); md=max(d for _,d in G.degree())
    ok = mo==3 and n==10*t+7 and nx.is_connected(G); bad+= not ok
    print("t=%d L=%d n=%d m=%d Mo=%d maxdeg=%d %s %s"%(t,L,n,G.number_of_edges(),mo,md,"OK" if ok else "FAIL", nx.to_graph6_bytes(G,header=False).decode().strip()))
print("failures",bad)
