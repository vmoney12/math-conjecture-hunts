import networkx as nx, sys
for line in open(sys.argv[1]):
    p=line.split(); n=int(p[1]); l=int(p[3]); W=int(p[5])
    for g in p[9:]:
        G=nx.from_graph6_bytes(g.encode())
        blocks=sorted([len(b) for b in nx.biconnected_components(G) if len(b)>2],reverse=True)
        dense=[ (len(b), G.subgraph(b).number_of_edges()) for b in nx.biconnected_components(G) if len(b)>2]
        print(f"n {n} l {l} W {W} {g} blocks(size,edges) {dense} degs {sorted((d for _,d in G.degree()),reverse=True)}")
