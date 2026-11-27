# A071536 (Morris 2002): "the composition in any category can be extended to a total, associative operation".
# SAT: for a finite category (arrows 0..m-1, partial composition comp[(g,f)] = g o f when cod f = dom g),
# find a total associative x*y on arrows with x*y = x o y whenever defined.
from pysat.solvers import Cadical153
from itertools import product
def extend(m, comp, count=False, limit=10**9):
    V = lambda a, b, c: 1 + (a*m + b)*m + c          # a*b = c
    base = m**3
    T = lambda a, b, c, w: base + 1 + ((a*m + b)*m + c)*m + w        # (a*b)*c = w
    cl = []
    for a, b in product(range(m), repeat=2):
        cl.append([V(a, b, c) for c in range(m)])
        for c in range(m):
            for d in range(c+1, m): cl.append([-V(a, b, c), -V(a, b, d)])
        if (a, b) in comp: cl.append([V(a, b, comp[(a, b)])])
    for a, b, c in product(range(m), repeat=3):
        for w in range(m):
            for w2 in range(w+1, m): cl.append([-T(a, b, c, w), -T(a, b, c, w2)])   # at most one value of (ab)c
        for u in range(m):
            for w in range(m):
                cl.append([-V(a, b, u), -V(u, c, w), T(a, b, c, w)])   # (ab)c = w
                cl.append([-V(b, c, u), -V(a, u, w), T(a, b, c, w)])   # a(bc) = w, so it equals (ab)c
    s = Cadical153(bootstrap_with=cl)
    if not count:
        ok = s.solve()
        tab = None
        if ok:
            mod = set(x for x in s.get_model() if x > 0)
            tab = [[next(c for c in range(m) if V(a, b, c) in mod) for b in range(m)] for a in range(m)]
        s.delete(); return ok, tab
    n = 0
    while n < limit and s.solve():
        mod = s.get_model(); n += 1
        s.add_clause([-x for x in mod[:base] if x > 0])
    s.delete(); return n
def indiscrete(k):   # complete directed graph on k objects: one arrow i->j for each pair
    ar = [(i, j) for i in range(k) for j in range(k)]
    idx = {a: t for t, a in enumerate(ar)}
    comp = {}
    for g in ar:
        for f in ar:
            if f[1] == g[0]: comp[(idx[g], idx[f])] = idx[(f[0], g[1])]
    return len(ar), comp
if __name__ == '__main__':
    for k in range(1, 4):
        m, comp = indiscrete(k)
        print('complete graph on', k, 'nodes: extensions =', extend(m, comp, count=True))
