import sys, networkx as nx, math
def eus(G): return sum(math.sqrt(G.degree(u)**2+G.degree(v)**2+G.degree(u)*G.degree(v)) for u,v in G.edges())
def U(n,g):  # C_g with n-g pendant vertices at one cycle vertex
    G=nx.cycle_graph(g)
    for i in range(g,n): G.add_edge(0,i)
    return G
for f in sys.argv[1:]:
    for line in open(f):
        t=line.split()
        n=int(t[0][2:]); gs=t[1].split('=')[1]
        if gs.startswith('acyclic'): continue
        g=int(gs); g6=t[-1]
        G=nx.from_graph6_bytes(g6.encode())
        assert nx.girth(G)==g and nx.is_connected(G)
        val=eus(G); deg=sorted((d for _,d in G.degree()),reverse=True)
        iso=nx.is_isomorphic(G,U(n,g))
        print(f"n={n} g={g} EUS={val:.6f} m={G.number_of_edges()} cyclomatic={G.number_of_edges()-n+1} degrees={deg[:6]}... isU(n,g)={iso}")
