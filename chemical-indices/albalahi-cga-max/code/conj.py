import networkx as nx, sys
from math import sqrt
def cga(G):
    d=dict(G.degree()); return sum(sqrt(abs(d[u]**2-d[v]**2))/max(d[u],d[v]) for u,v in G.edges())
def conj(n):
    a=n//2; G=nx.complete_graph(a); G.remove_edge(0,1)
    for j in range(a,n):
        for i in range(a): G.add_edge(i,j)
    return G
if __name__=="__main__":
    for n in range(5,31): print(n, round(cga(conj(n)),10))
