import sys, itertools, numpy as np, networkx as nx, sympy as sp
for line in sys.stdin:
    par=list(map(int,line.split())); n=len(par)
    G=nx.Graph(); G.add_nodes_from(range(1,n+1))
    for i,p in enumerate(par,1):
        if p: G.add_edge(i,p)
    L=sp.Matrix(nx.laplacian_matrix(G,nodelist=range(1,n+1)).toarray().tolist())
    x=sp.symbols('x'); cp=sp.factor(L.charpoly(x).as_expr())
    ev=np.linalg.eigvalsh(np.array(L.tolist(),dtype=float))
    # exact count below 1: real roots of charpoly < 1
    roots=[]
    for fac,mult in sp.factor_list(L.charpoly(x).as_expr())[1]:
        for r in sp.Poly(fac,x).real_roots(): roots += [r]*mult
    m=sum(1 for r in roots if r<1)
    gam=None
    for k in range(1,n+1):
        for S in itertools.combinations(range(1,n+1),k):
            Sset=set(S)
            if all(v in Sset or any(u in Sset for u in G[v]) for v in G): gam=k; break
        if gam: break
    print(line.strip(),'| edges',sorted(G.edges()),'| m[0,1) =',m,'gamma =',gam,'| charpoly',cp)
