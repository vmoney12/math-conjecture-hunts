import sys, networkx as nx, sympy as sp
x = sp.symbols('x')
def splus(m):
    G = nx.star_graph(m-1)  # centre 0, leaves 1..m-1
    G.add_edge(1, 2)
    return G
def info(G):
    A = sp.Matrix(nx.to_numpy_array(G, dtype=int).tolist())
    p = sp.factor(A.charpoly(x).as_expr())
    rho = max(sp.Poly(sp.sqf_part(A.charpoly(x).as_expr()), x).real_roots())
    book = max(len(set(G[u]) & set(G[v])) for u, v in G.edges())
    return p, sp.re(rho), book, nx.is_bipartite(G)
for m, g6s in [(6, ['DQ{']), (7, ['ECRw']), (8, ['F?`Fw']), (9, ['EUxo', 'FCOfw', 'G?AAF{', 'H???CB~'])]:
    ps, rs, bs, _ = info(splus(m))
    print(f"m={m}  S+_(m,1): rho={sp.N(rs,15)} charpoly={ps}")
    for g in g6s:
        G = nx.from_graph6_bytes(g.encode())
        p, r, b, bip = info(G)
        assert G.number_of_edges() == m
        print(f"   {g}: n={G.number_of_nodes()} m={G.number_of_edges()} book={b} bipartite={bip} rho={sp.N(r,15)} cmp={'>' if r > rs else ('=' if sp.simplify(r - rs) == 0 or (r - rs).evalf(60) == 0 else '<')} diff={sp.N(r-rs,8)}")
        print(f"      charpoly={p}")
