import networkx as nx, sys
from avd import avd, star_forest
for n in range(4,8):
    strict=[]; weak=[]; total=0; conn=0
    for G in nx.graph_atlas_g():
        if G.number_of_nodes()!=n or G.number_of_edges()==0 or star_forest(G): continue
        total+=1; a=avd(G); best=None
        for u,v in G.edges():
            if G.degree(u)==1 or G.degree(v)==1: continue
            H=G.copy(); H.remove_edge(u,v); b=avd(H)
            if best is None or b>best: best=b
        if best is None or best<=a:
            g6=nx.to_graph6_bytes(G,header=False).decode().strip()
            strict.append((g6,nx.is_connected(G)))
            if best is None or best<a: weak.append(g6)
    print('n',n,'graphs',total,'fail strict',len(strict),'of which connected',sum(c for _,c in strict),'fail even with <=',len(weak),[g for g,c in strict if c][:5])
