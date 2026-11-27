from fractions import Fraction
import itertools, networkx as nx
def brute(G):
    n=G.number_of_nodes(); S=0;C=0
    for r in range(n+1):
        for sub in itertools.combinations(G.nodes(),r):
            if G.subgraph(sub).number_of_edges()==1: S+=r;C+=1
    return Fraction(S,C)
def Rn(n): # star S_{n-1} with one edge subdivided: centre 0, leaves 1..n-3, path 0-(n-2)-(n-1)
    G=nx.star_graph(n-2); G.add_edge(1,n-1) ; return G
for n in range(5,13):
    G=Rn(n); assert nx.is_tree(G) and G.number_of_nodes()==n
    f=Fraction(5*n-13+(n+1)*2**(n-4),2*n-5+2**(n-3))
    print(n,brute(G),f,brute(G)==f)
