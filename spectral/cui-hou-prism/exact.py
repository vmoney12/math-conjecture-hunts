import sympy as sp, networkx as nx, itertools
G=nx.from_graph6_bytes(b'EErw'); n=6
print("hub 5 adjacent to", sorted(G[5]), "; edges among 0,1,3,4:", [e for e in G.edges() if 5 not in e])
x=sp.symbols('x')
def S_of(orient):
    S=sp.zeros(n,n)
    for (u,v),s in orient.items(): S[u,v]=s; S[v,u]=-s
    return S
edges=list(G.edges())
seen={}
for signs in itertools.product([1,-1],repeat=len(edges)):
    if signs[0]!=1: continue
    S=S_of(dict(zip(edges,signs)))
    p=sp.factor((S.T*S).charpoly(x).as_expr())
    seen.setdefault(str(p),signs)
for p,s in seen.items(): print(p, s)
