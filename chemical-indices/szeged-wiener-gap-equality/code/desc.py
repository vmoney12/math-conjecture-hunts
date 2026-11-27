import sys, networkx as nx
from itertools import combinations
def eta(G):
    D=dict(nx.all_pairs_shortest_path_length(G)); W=sum(D[u][v] for u,v in combinations(G,2))
    Sz=0
    for u,v in G.edges():
        nu=sum(1 for w in G if D[u][w]<D[v][w]); nv=sum(1 for w in G if D[v][w]<D[u][w]); Sz+=nu*nv
    return Sz-W
if __name__=="__main__":
 for line in open(sys.argv[1]):
     e,g=line.split(); G=nx.from_graph6_bytes(g.encode()); n=G.number_of_nodes()
     C=nx.complement(G)
     print(g, "eta",e, "recomputed",eta(G),"n",n,"m",G.number_of_edges(),"degs",sorted(d for _,d in G.degree()))
     print("   complement edges:",sorted(C.edges()), " complement degs", sorted(d for _,d in C.degree() if d>0))
