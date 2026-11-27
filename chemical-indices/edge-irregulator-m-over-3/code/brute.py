# Second code path for ie.c: I_e by enumerating deletion sets of size 0,1,2,... (itertools), networkx graph6 parsing.
import sys, itertools, networkx as nx
def ie(G):
    E=list(G.edges()); n=G.number_of_nodes()
    for k in range(len(E)+1):
        for S in itertools.combinations(range(len(E)),k):
            Sset=set(S); deg=dict(G.degree())
            for i in S: u,v=E[i]; deg[u]-=1; deg[v]-=1
            if all(deg[E[i][0]]!=deg[E[i][1]] for i in range(len(E)) if i not in Sset): return k
for line in sys.stdin:
    g=line.split()[-1]; G=nx.from_graph6_bytes(g.encode())
    print(G.number_of_nodes(), G.number_of_edges(), ie(G), g)
