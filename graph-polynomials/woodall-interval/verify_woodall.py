"""Exact check for Woodall's conjecture (flow polynomials of bridgeless planar cubic graphs have no zeros in (t,3),
t = 2.677814... the largest real root of q^3-9q^2+30q-35). Reads flowwood candidate lines (with 'poly').
Prints every graph with a flow root in the open interval (t, 3), and the max root below 3 seen."""
import sys
import sympy as sp
import networkx as nx

q = sp.symbols('q')
CUB = sp.Poly(q**3 - 9*q**2 + 30*q - 35, q)
t = max(CUB.real_roots(), key=lambda r: sp.N(r, 30))
lo = sp.Rational(8, 3)
viol = 0
checked = 0
best = None
for line in sys.stdin:
    if 'poly' not in line or line.startswith(('SUMMARY', 'MAXROOT', 'BAD')):
        continue
    g6 = line.split()[0]
    c = [int(x) for x in line.split('poly')[1].split()]
    P = sp.Poly(list(reversed(c)), q)
    checked += 1
    _, facs = sp.factor_list(P.as_expr())
    for f, e in facs:
        fp = sp.Poly(f, q)
        if fp.degree() <= 1:
            continue
        isT = (fp == CUB) or (fp == -CUB)
        for r in fp.real_roots():
            if not (sp.Gt(r, lo) == True and sp.Lt(r, 3) == True):
                continue
            rn = sp.N(r, 20)
            if isT:
                rel = 'equal_t'
            else:
                rel = 'above_t' if sp.Gt(r, t) == True else 'below_t'
            if best is None or rn > best[0]:
                best = (rn, g6, rel, e)
            if rel == 'above_t':
                viol += 1
                G = nx.from_graph6_bytes(g6.encode())
                print('VIOLATION', g6, 'root', rn, 'mult', e, 'factor', fp.as_expr(), 'planar', nx.check_planarity(G)[0],
                      'bridgeless', not nx.has_bridges(G), flush=True)
print('checked', checked, 'violations', viol, 'largest root in (8/3,3):', best)
