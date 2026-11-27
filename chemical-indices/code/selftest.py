import ci, networkx as nx, numpy as np, itertools, random
def brute(G):
    n=G.number_of_nodes(); V=list(G)
    alpha=max(len(c) for c in nx.find_cliques(nx.complement(G)))
    omega=max(len(c) for c in nx.find_cliques(G))
    nu=len(nx.max_weight_matching(G,maxcardinality=True))
    chi=None
    for k in range(1,n+1):
        for col in itertools.product(range(k),repeat=n):
            if all(col[u]!=col[v] for u,v in G.edges()): chi=k;break
        if chi: break
    gamma=None
    for k in range(1,n+1):
        for S in itertools.combinations(V,k):
            if nx.is_dominating_set(G,S): gamma=k;break
        if gamma: break
    try: girth=nx.girth(G)
    except: girth=float('inf')
    return dict(ALPHA=alpha,OMEGA=omega,NU=nu,CHI=chi,GAMMA=gamma,DIAM=nx.diameter(G),RAD=nx.radius(G),W=nx.wiener_index(G),GIRTH=girth,TRI=sum(nx.triangles(G).values())//3)
bad=0;tot=0
for a in ci.stream('nauty-geng -c 7 -q'):
    for r in a[::7]:
        G=nx.from_graph6_bytes(r['g6'].rstrip(b'\0'))
        b=brute(G); tot+=1
        for k,v in b.items():
            if float(r[k])!=float(v): bad+=1; print('MISMATCH',r['g6'],k,r[k],v)
        d=dict(G.degree()); 
        SO=sum(np.hypot(d[u],d[v]) for u,v in G.edges()); ABC=sum(np.sqrt((d[u]+d[v]-2)/(d[u]*d[v])) for u,v in G.edges())
        if abs(SO-r['SO'])>1e-9 or abs(ABC-r['ABC'])>1e-9: bad+=1; print('IDX MISMATCH',r['g6'])
print('checked',tot,'bad',bad)
