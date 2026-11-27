# independent check: Z1 = sum over P3 (u-v-w) of Hosoya(T - {u,v,w}); Hosoya by networkx-free recursion on edges
import itertools, networkx as nx
from functools import lru_cache
from zpy import spider, zz
def tree_from_par(par):
    G=nx.Graph(); G.add_nodes_from(range(len(par)))
    for i in range(1,len(par)): G.add_edge(i,par[i]-1)
    return G
def hosoya(G):
    E=sorted(tuple(sorted(e)) for e in G.edges())
    @lru_cache(None)
    def m(es):
        if not es: return 1
        (a,b)=es[0]; rest=es[1:]
        return m(rest)+m(tuple(e for e in rest if a not in e and b not in e))
    return m(tuple(E))
def z1(G):
    t=0
    for v in G:
        for u,w in itertools.combinations(list(G[v]),2):
            H=G.copy(); H.remove_nodes_from([u,v,w]); t+=hosoya(H)
    return t
for n in [20,21,22,23]:
    for legs in ([3,3,n-7],[2,2,n-5],[1,1,n-3],[n-1]):
        G=tree_from_par(spider(legs)); assert nx.is_tree(G) and G.number_of_nodes()==n
        print(n,legs,"indep Z1",z1(G),"DP",zz(spider(legs))[1],"Hosoya",hosoya(G))
