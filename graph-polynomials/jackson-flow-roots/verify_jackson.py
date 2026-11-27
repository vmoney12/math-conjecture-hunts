"""Exact check of flowpoly candidates for Jackson's Conj. (cyclically 4-edge-connected cubic graph has at most one
flow root in (2, tau^2)). Reads flowpoly output lines with 'poly' coefficients (constant term first).
For each: exact real roots of F in the open interval (2, tau^2) via sympy factorization + CRootOf, with
multiplicities; cyclic edge-connectivity of the graph (networkx). Prints one line per candidate."""
import sys, itertools
import networkx as nx
import sympy as sp

q = sp.symbols('q')
TAU2 = (3 + sp.sqrt(5)) / 2


def roots_in_interval(coeffs):
    P = sp.Poly(list(reversed(coeffs)), q)
    out = []  # (root, multiplicity)
    _, facs = sp.factor_list(P.as_expr())
    for f, e in facs:
        fp = sp.Poly(f, q)
        if fp == sp.Poly(q**2 - 3*q + 1, q):
            continue  # roots are tau^2 and its conjugate, not in the open interval
        for r in fp.real_roots():
            if sp.Gt(r, 2) == True and sp.Lt(r, TAU2) == True:
                out.append((sp.N(r, 15), e))
    return out


def cyclic_edge_connectivity(G):
    """Smallest k such that removing k edges leaves two components each containing a cycle (cubic graphs)."""
    E = list(G.edges())
    for k in range(1, 4):
        for S in itertools.combinations(E, k):
            H = G.copy()
            H.remove_edges_from(S)
            comps = list(nx.connected_components(H))
            if len(comps) < 2:
                continue
            cyc = sum(1 for C in comps if H.subgraph(C).number_of_edges() >= len(C))
            if cyc >= 2:
                return k
    return 4  # at least 4


def main():
    for line in sys.stdin:
        if 'poly' not in line or line.startswith('SUMMARY'):
            continue
        g6 = line.split()[0]
        coeffs = [int(x) for x in line.split('poly')[1].split()]
        G = nx.from_graph6_bytes(g6.encode())
        rs = roots_in_interval(coeffs)
        ce = cyclic_edge_connectivity(G)
        distinct = len(rs)
        withmult = sum(e for _, e in rs)
        tag = 'COUNTEREXAMPLE' if ce >= 4 and distinct >= 2 else ('MULT2_C4EC' if ce >= 4 and withmult >= 2 else 'ok')
        print(g6, 'cyc_edge_conn>=' if ce == 4 else 'cyc_edge_conn=', ce, 'distinct', distinct, 'with_mult', withmult,
              [(str(r), e) for r, e in rs], tag, flush=True)


if __name__ == '__main__':
    main()
