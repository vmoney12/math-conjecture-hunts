# Check the blob formula Tr(h) = sum_{h'!=h} w_h' D(h,h') + s_h against an explicit blow-up.
import random, networkx as nx, itertools
random.seed(1)
def blowup(H, w, r):
    G=nx.Graph(); blobs={}
    c=0
    for h in H:
        blobs[h]=list(range(c,c+w[h])); c+=w[h]
        B=nx.random_regular_graph(r[h],w[h],seed=random.randint(0,10**6)) if w[h]>1 else nx.empty_graph(1)
        for a,b in B.edges(): G.add_edge(blobs[h][a],blobs[h][b])
        G.add_nodes_from(blobs[h])
    for a,b in H.edges():
        for x in blobs[a]:
            for y in blobs[b]: G.add_edge(x,y)
    return G, blobs
bad=0
for trial in range(200):
    H=nx.gnp_random_graph(random.randint(2,6),0.5,seed=trial)
    if not nx.is_connected(H): continue
    w={h:random.randint(1,6) for h in H}; r={}
    for h in H:
        opts=[x for x in range(w[h]) if (x*w[h])%2==0]; r[h]=random.choice(opts)
    G,bl=blowup(H,w,r); D=dict(nx.all_pairs_shortest_path_length(H)); dG=dict(nx.all_pairs_shortest_path_length(G))
    for h in H:
        pred=sum(w[h2]*D[h][h2] for h2 in H if h2!=h)+2*(w[h]-1)-r[h]
        for x in bl[h]:
            if sum(dG[x].values())!=pred: bad+=1
print("mismatches",bad)
