import networkx as nx, sympy as sp, sys
from mpmath import mp
mp.dps=50
x=sp.symbols('x')
def splus_exact(G):
    A=sp.Matrix(nx.to_numpy_array(G,nodelist=sorted(G),dtype=int).tolist())
    cp=A.charpoly(x).as_expr()
    f=sp.factor_list(cp)
    tot=sp.Float(0,60); roots=[]
    for fac,mult in f[1]:
        for r in sp.Poly(fac,x).real_roots():
            v=sp.N(r,60)
            roots.append((v,mult))
            if v>0: tot+=mult*v**2
    return sp.factor(cp), tot
for g6,u,v in [l.split() for l in sys.stdin]:
    G=nx.from_graph6_bytes(g6.encode()); u=int(u); v=int(v)
    H=G.copy(); H.add_edge(u,v)
    cG,sG=splus_exact(G); cH,sH=splus_exact(H)
    print(g6, 'n',G.number_of_nodes(),'m',G.number_of_edges(),'connected',nx.is_connected(G),'degrees',sorted(d for _,d in G.degree()))
    print(' edges',sorted(G.edges()))
    print(' charpoly G :',cG); print(' charpoly G+uv:',cH)
    print(' s+(G) =',sp.N(sG,30),' s+(G+uv) =',sp.N(sH,30),' diff =',sp.N(sH-sG,30))
