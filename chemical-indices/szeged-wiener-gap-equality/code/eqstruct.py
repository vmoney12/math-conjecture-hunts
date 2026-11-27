import sys, networkx as nx
from itertools import combinations
from desc import eta
for line in open(sys.argv[1]):
    e,g=line.split(); G=nx.from_graph6_bytes(g.encode())
    print("==",g,"eta",e)
    for v in sorted(G, key=lambda x:-G.degree(x)): print("  ",v,"deg",G.degree(v),"nbrs",sorted(G[v]))
    dom=[(u,v) for u in G for v in G if u!=v and set(G[u])|{u} <= set(G[v])|{v}]
    print("  dominated pairs N[u]<=N[v]:",dom)
    print("  maximal cliques:",sorted([sorted(c) for c in nx.find_cliques(G)],key=len,reverse=True)[:6])
