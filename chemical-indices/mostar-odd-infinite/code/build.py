import networkx as nx
def build(seq):
    G=nx.Graph(); lv=[]; c=0
    for x in seq:
        k={"1":1,"K2":2,"2K1":2,"K3":3,"3K1":3}[x]; vs=list(range(c,c+k)); c+=k; lv.append(vs); G.add_nodes_from(vs)
        if x in("K2","K3"):
            for i in range(k):
                for j in range(i+1,k): G.add_edge(vs[i],vs[j])
    L=len(seq)
    for h in range(L):
        for a in lv[h]:
            for b in lv[(h+1)%L]: G.add_edge(a,b)
    return G
def mostar_def(G):
    d=dict(nx.all_pairs_shortest_path_length(G)); tot=0
    for u,v in G.edges():
        nu=sum(1 for w in G if d[u][w]<d[v][w]); nv=sum(1 for w in G if d[v][w]<d[u][w]); tot+=abs(nu-nv)
    return tot
