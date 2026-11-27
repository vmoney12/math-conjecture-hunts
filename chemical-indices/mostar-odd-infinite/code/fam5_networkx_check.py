# networkx check of the index-5 family from the definition (n_u, n_v by BFS distances), L = 9, 15, ..., 99.
import sys; sys.path.insert(0,'.')
import networkx as nx
from build import build, mostar_def
def seq5(L):
    base=["K2","1","1"]; s=[base[h%3] for h in range(L)]; m=(L-1)//2
    s[0]="K3"; s[m-1]="2K1"; s[m]="K2"; return s
bad=0
for L in range(9,100,6):
    G=build(seq5(L)); mo=mostar_def(G); n=G.number_of_nodes(); md=max(d for _,d in G.degree())
    ok = mo==5 and md==4 and n==4*L//3+2 and nx.is_connected(G); bad+= not ok
    print("L=%d n=%d m=%d Mo=%d maxdeg=%d %s %s"%(L,n,G.number_of_edges(),mo,md,"OK" if ok else "FAIL", nx.to_graph6_bytes(G,header=False).decode().strip()))
print("failures",bad)
