# Skeleton filter: keep only skeletons whose glued cubic graph could be a smallest counterexample.
# A smallest counterexample has no 2-edge-cut and no 3-edge-cut that leaves more than one vertex on
# each side (both reduce, since the Petersen graph's automorphisms act transitively on edges and on
# ordered stars). Every edge cut of the skeleton is an edge cut of the glued graph, and any side
# holding a block contains cycles, so a skeleton passes iff it has no cut of size <= 2 and every
# 3-edge-cut isolates one degree-3 vertex.
import itertools
def ok(n, E, deg):
    m = len(E)
    def comps(skip):
        p = list(range(n))
        def f(x):
            while p[x] != x:
                p[x] = p[p[x]]; x = p[x]
            return x
        for i, (a, b) in enumerate(E):
            if i in skip: continue
            ra, rb = f(a), f(b)
            if ra != rb: p[ra] = rb
        roots = {}
        for v in range(n): roots.setdefault(f(v), []).append(v)
        return list(roots.values())
    for k in (1, 2, 3):
        for S in itertools.combinations(range(m), k):
            c = comps(set(S))
            if len(c) == 1: continue
            if k < 3: return False
            # a 3-cut is fine only if it splits off a single degree-3 vertex
            if len(c) == 2 and min(len(c[0]), len(c[1])) == 1:
                v = c[0][0] if len(c[0]) == 1 else c[1][0]
                if deg[v] == 3: continue
            return False
    return True
