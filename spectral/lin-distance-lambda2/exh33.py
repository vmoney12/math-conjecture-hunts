import numpy as np, networkx as nx, itertools
def skpq(p,q):
    G=nx.Graph()
    for i in range(p):
        for j in range(q):
            G.add_edge(('s',i,j),('u',i)); G.add_edge(('s',i,j),('v',j))
    return G
H=skpq(3,3); nodes=list(H.nodes()); h=len(nodes)
M=np.array(nx.floyd_warshall_numpy(H,nodelist=nodes))+2*np.eye(h)
br=[k for k,v in enumerate(nodes) if v[0] in 'uv']; co=[k for k,v in enumerate(nodes) if v[0]=='s']
def comps(total,parts):
    for c in itertools.combinations(range(1,total),parts-1):
        yield [b-a for a,b in zip((0,)+c,c+(total,))]
for N in range(28,37):
    best=-1e9;bv=None
    for comp in comps(N-9,6):
        nv=np.ones(h); 
        for k,x in zip(br,comp): nv[k]=x
        w=np.sort(np.linalg.eigvals(M*nv[None,:]).real); m=w[-2]-N/2
        if m>best: best=m;bv=comp
    print(N,"best margin %.5f"%best,bv)
