# Proper cacti realizing every even p >= 36 (and the small values): checks the closed forms by brute force and builds a witness for every even p <= 3000.
import networkx as nx, sys
sys.path.insert(0, '/home/user/ci/mostar')
from verify import mostar
def cyc_with(k, attach):
    G = nx.cycle_graph(k); nxt = k
    for v, j in attach:
        prev = v
        for t in range(j-1): G.add_edge(prev, nxt); prev = nxt; nxt += 1
        G.add_edge(prev, v)
    return G
bad = 0; cnt = 0
for k in range(3, 41):
    G = cyc_with(k, [(0, 3)]); f = 4*k-2 if k % 2 == 0 else 4*k-4; cnt += 1
    if mostar(G) != f: bad += 1; print("BAD T", k)
for k in range(4, 41, 2):
    for d in range(0, k//2+1):
        cnt += 2
        if mostar(cyc_with(k, [(0,3),(d,3)])) != 8*k+4-8*d: bad += 1; print("BAD A", k, d)
        if mostar(cyc_with(k, [(0,3),(d,4)])) != 11*k+8-8*d: bad += 1; print("BAD B", k, d)
print("closed forms checked on", cnt, "graphs, failures", bad)
def witness(p):
    r = p % 8
    if r == 0 and p >= 8: return ("T", (p//4+1,))
    if r == 6 and p >= 14: return ("T", ((p+2)//4,))
    if r == 4 and p >= 20:
        j = (p-4)//8; k = j if j % 2 == 0 else j+1; k = max(k, 4); return ("A", (k, k-j))
    if r == 2:
        for k in range(6, p, 8):
            if 7*k+8 <= p <= 11*k+8: return ("B", (k, (11*k+8-p)//8))
    return None
miss = []
for p in range(2, 3001, 2):
    w = witness(p)
    if w is None: miss.append(p); continue
    if p <= 600:
        t, a = w
        G = cyc_with(a[0], [(0,3)]) if t == "T" else cyc_with(a[0], [(0,3),(a[1],3)]) if t == "A" else cyc_with(a[0], [(0,3),(a[1],4)])
        assert mostar(G) == p, (p, w)
print("even p in [2,3000] not covered by the three families:", miss)
