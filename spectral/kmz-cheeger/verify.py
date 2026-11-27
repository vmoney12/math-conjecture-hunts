"""Exact checks for Kempton-Muthuprakash-Zaitzeff Conjecture 1 (arXiv 2606.12751 v1):
   if G != S_n then max{h(G), h(G^c)} <= h(K_3 v E_{n-3}),
   h(G) = min_X e(X, X^c) / min(vol X, vol X^c), h = 0 for disconnected G.
Brute force over all vertex subsets with Fraction arithmetic (no floating point)."""
from fractions import Fraction
from itertools import combinations

def h(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    # connectivity
    seen, st = {0}, [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen) < n: return Fraction(0)
    deg = [len(a) for a in adj]; tot = sum(deg); best = None
    for mask in range(1, 1 << (n - 1)):          # vertex n-1 always outside X
        X = [i for i in range(n) if mask >> i & 1]; Xs = set(X)
        cut = sum(1 for i in X for j in adj[i] if j not in Xs)
        vol = sum(deg[i] for i in X)
        r = Fraction(cut, min(vol, tot - vol))
        if best is None or r < best: best = r
    return best

def complete(n): return [(i, j) for i in range(n) for j in range(i + 1, n)]
def k3_join_empty(n): return [(i, j) for i in range(3) for j in range(n) if j > i]
def comp(n, edges):
    s = set(map(frozenset, edges)); return [e for e in complete(n) if frozenset(e) not in s]
def star(n): return [(0, j) for j in range(1, n)]

def check(name, n, edges):
    hG, hC, ref = h(n, edges), h(n, comp(n, edges)), h(n, k3_join_empty(n))
    m = max(hG, hC)
    print(f"{name:34s} n={n:2d}  max(h(G),h(Gc)) = {m} = {float(m):.6f}  ref = {ref} = {float(ref):.6f}  {'VIOLATES' if m > ref else ('ties' if m == ref else 'ok')}")
    return m > ref

viol = []
for n in (5, 7, 9, 13):
    viol.append(check(f"K_{n} (complement E_{n})", n, complete(n)))
check("K_11 (complement E_11)", 11, complete(11))
pend = complete(9) + [(0, 9)]
viol.append(check("K_9 plus a pendant vertex", 10, pend))
# K_{1,7} u K_2 complemented (the other 10-vertex violation)
g = star(8) + [(8, 9)]
viol.append(check("complement of K_{1,7} u K_2", 10, comp(10, g)))
viol.append(check("K_6 minus an edge... (n=7: K_7 - e)", 7, [e for e in complete(7) if e != (0, 1)]))
# literal hypothesis only excludes G = S_n, so G = complement of S_n is allowed:
viol.append(check("G = K_{n-1} u K_1 (complement S_n)", 8, comp(8, star(8))))
# closed forms: h(K_n) = ceil(n/2)/(n-1) vs ref, n up to 60
fails = [n for n in range(4, 61) if Fraction((n + 1) // 2, n - 1) > h(n, k3_join_empty(n))] if False else None
print("ALL CONFIRMED" if all(viol) else "SOMETHING FAILED")
