import networkx as nx
from fam_pq import F
for n,fn in ((10,'low_n10.txt'),(11,'eq_n11.txt')):
    gs=[nx.from_graph6_bytes(l.split()[1].encode()) for l in open(fn) if int(l.split()[0])==2*n]
    fams=[(n-q,q) for q in range(2,n//2+1)]
    matched={}
    for i,G in enumerate(gs):
        for (p,q) in fams:
            if nx.is_isomorphic(G,F(p,q)): matched[i]=(p,q)
    print(f"n={n}: {len(gs)} graphs with eta=2n; F-family members found: {sorted(matched.values())}; others: {len(gs)-len(matched)}")
    for i,G in enumerate(gs):
        if i not in matched:
            print("   other:", nx.to_graph6_bytes(G,header=False).decode().strip(), "m",G.number_of_edges(), "degs",sorted(d for _,d in G.degree()))
