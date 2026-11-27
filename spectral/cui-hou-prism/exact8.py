import sympy as sp, networkx as nx, mpmath as mp
G=nx.from_graph6_bytes(b'G?`vF?'); n=8; edges=list(G.edges())
T=nx.bfs_tree(G,0); tree=set(frozenset(e) for e in T.edges()); nt=[e for e in edges if frozenset(e) not in tree]
x=sp.symbols('x')
def roots_mult(e):
    out=[]
    for fac,mlt in sp.Poly(e,x).sqf_list()[1]:
        for t in fac.nroots(n=40,maxsteps=500): out+= [t]*mlt
    return out
def S(b):
    M=sp.zeros(n,n); arcs=[]
    for (u,v) in edges:
        s=1 if frozenset((u,v)) in tree else (1 if (b>>nt.index((u,v)))&1 else -1)
        M[u,v]=s; M[v,u]=-s; arcs.append((u,v) if s==1 else (v,u))
    return M,arcs
for b in (6,0):
    M,arcs=S(b); p=sp.factor((M.T*M).charpoly(x).as_expr())
    r=roots_mult((M.T*M).charpoly(x).as_expr())
    E=sum(sp.sqrt(abs(t)) for t in r); f=2*sum(sp.sqrt(abs(t)+1) for t in r)
    P=sp.Matrix(sp.BlockMatrix([[M,sp.eye(n)],[-sp.eye(n),-M]]))
    q=roots_mult((P.T*P).charpoly(x).as_expr()); EP=sum(sp.sqrt(abs(t)) for t in q)
    print("b",b,"arcs",arcs); print("  charpoly S^T S:",p); print("  E_S(G)=",sp.N(E,25)," formula f=",sp.N(f,25)," direct E_S(P2xG)^o=",sp.N(EP,25))
