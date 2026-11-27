"""Independent check of two counterexamples to conjectures in M. R. Oboudi,
'On the largest real root of independence polynomials of graphs, an ordering on graphs,
and starlike trees' (arXiv 1303.3222).

Order: G >= H  iff  I(H,x) >= I(G,x) for every x in [xi(G), 0],
where I is the independence polynomial and xi(G) its largest real root.
Pure Python, exact rational arithmetic, no libraries."""
from fractions import Fraction as F
from itertools import combinations

def indpoly_brute(n, edges):
    nb = [0]*n
    for a, b in edges: nb[a] |= 1 << b; nb[b] |= 1 << a
    c = [0]*(n+1)
    for S in range(1 << n):
        ok = all(not (nb[v] & S) for v in range(n) if S >> v & 1)
        if ok: c[bin(S).count('1')] += 1
    while c[-1] == 0: c.pop()
    return c

def is_tree(n, edges):
    if len(edges) != n-1: return False
    par = list(range(n))
    def f(v):
        while par[v] != v: par[v] = par[par[v]]; v = par[v]
        return v
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return True

def ev(c, t):
    s = F(0)
    for a in reversed(c): s = s*t + a
    return s

# --- exact real-root counting with a Sturm sequence over the rationals ---
def trim(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def deriv(p): return [i*p[i] for i in range(1, len(p))]
def prem(a, b):  # remainder of a / b over Q
    a = [F(v) for v in a]; b = [F(v) for v in b]
    while len(a) >= len(b) and any(a):
        q = a[-1]/b[-1]; d = len(a)-len(b)
        for i in range(len(b)): a[i+d] -= q*b[i]
        a = trim(a)
    return a
def sturm(p):
    seq = [list(map(F, p)), list(map(F, deriv(p)))]
    while True:
        r = prem(seq[-2], seq[-1])
        if not r: break
        seq.append([-v for v in r])
    return seq
def changes(seq, t):
    vals = [ev(s, t) for s in seq]; vals = [v for v in vals if v != 0]
    return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))
def roots_in(p, a, b):  # number of distinct real roots in (a, b], p squarefree assumed
    s = sturm(p); return changes(s, a) - changes(s, b)
def no_root_in_closed(p, t):   # p has no real root in [t, 0]
    return ev(p, t) != 0 and roots_in(p, t, F(0)) == 0 and ev(p, 0) != 0

def gcd_deg(p):  # degree of gcd(p, p') to confirm squarefree
    a, b = list(map(F, p)), list(map(F, deriv(p)))
    while b:
        a, b = b, prem(a, b)
    return len(a)-1

print('=== Counterexample to Conjecture 1 (any two trees of the same order are comparable) ===')
# T1 = T(5,2,2,2): centre 0 with three leaves 1,2,3 and a path 0-4-5-6-7
E1 = [(0,1),(0,2),(0,3),(0,4),(4,5),(5,6),(6,7)]
# T2: two adjacent degree-3 vertices 0,1; 0 has a leaf 2 and a path 0-3-4; 1 has a leaf 5 and a path 1-6-7
E2 = [(0,1),(0,2),(0,3),(3,4),(1,5),(1,6),(6,7)]
for name, E in [('T1', E1), ('T2', E2)]:
    assert is_tree(8, E)
I1 = indpoly_brute(8, E1); I2 = indpoly_brute(8, E2)
print('I(T1) =', I1); print('I(T2) =', I2)
assert I1 == [1, 8, 21, 23, 13, 3] and I2 == [1, 8, 21, 22, 8]
# closed forms: I(T2) = (1+4x)(1+2x)(1+x)^2, I(T1) - I(T2) = x^3 (1 + 5x + 3x^2)
assert all(ev(I2, F(t, 7)) == (1+4*F(t, 7))*(1+2*F(t, 7))*(1+F(t, 7))**2 for t in range(-20, 21))
D = [a-b for a, b in zip(I1, I2+[0])]
assert D == [0, 0, 0, 1, 5, 3]
assert gcd_deg(I1) == 0
# xi(T2) = -1/4 exactly (largest root): I(T2)(-1/4) = 0 and no root in (-1/4, 0]
assert ev(I2, F(-1, 4)) == 0 and roots_in([1, 6, 9, 4], F(-1, 4), F(0)) == 0   # cofactor (1+2x)(1+x)^2
# xi(T1) < -1/4: I(T1) has no root in [-1/4, 0]
assert no_root_in_closed(I1, F(-1, 4))
t = F(-1, 4)
print('T1 >= T2 needs I(T2) >= I(T1) on [xi(T1),0], which contains -1/4; but I(T1)-I(T2) at -1/4 =', ev(D, t))
assert ev(D, t) > 0
t2 = F(-1, 10)
print('T2 >= T1 needs I(T1) >= I(T2) on [-1/4,0]; but I(T1)-I(T2) at -1/10 =', ev(D, t2))
assert ev(D, t2) < 0
print('=> T1 and T2 are incomparable. Conjecture 1 fails at order 8.\n')

print('=== Counterexample to Conjecture 3 (starlike trees ordered reverse-lexicographically) ===')
def starlike(ns):   # T(n_1..n_k): centre 0, legs that are paths with n_i - 1 vertices
    E = []; v = 1
    for ni in ns:
        prev = 0
        for _ in range(ni-1):
            E.append((prev, v)); prev = v; v += 1
    return v, E
nA, EA = starlike((6, 3, 3)); nB, EB = starlike((5, 5, 2))
assert nA == nB == 10 and is_tree(nA, EA) and is_tree(nB, EB)
degA = max(sum(v in e for e in EA) for v in range(nA)); degB = max(sum(v in e for e in EB) for v in range(nB))
assert degA == degB == 3
A = indpoly_brute(nA, EA); B = indpoly_brute(nB, EB)
print('I(T(6,3,3)) =', A); print('I(T(5,5,2)) =', B)
DAB = [a-b for a, b in zip(A+[0]*(len(B)-len(A)), B)]
print('I(T(6,3,3)) - I(T(5,5,2)) coefficients =', DAB, ' = -x^4 (1 + 3x)')
assert DAB == [0, 0, 0, 0, -1, -3]
# Lexicographically (6,3,3) > (5,5,2), so Conjecture 3 asserts T(5,5,2) > T(6,3,3), which needs
# I(T(6,3,3)) >= I(T(5,5,2)) on [xi(T(5,5,2)), 0].  All coefficients of I are positive, so xi < 0,
# and on (-1/3, 0) the difference -x^4(1+3x) is negative.  Explicit point:
assert no_root_in_closed(B, F(-1, 10))
print('at x = -1/10 (inside [xi(T(5,5,2)),0]) the difference is', ev(DAB, F(-1, 10)), '< 0')
assert ev(DAB, F(-1, 10)) < 0
# The opposite relation does hold: T(6,3,3) >= T(5,5,2), since I(T(5,5,2)) - I(T(6,3,3)) = x^4(1+3x) >= 0 on [-1/3,0]
# and xi(T(6,3,3)) > -1/3 (I(T(6,3,3)) has a root in (-1/3, 0), so its largest root is there).
assert gcd_deg(A) == 0 and ev(A, F(-1, 3)) != 0 and roots_in(A, F(-1, 3), F(0)) >= 1
print('and T(6,3,3) >= T(5,5,2) holds instead, since xi(T(6,3,3)) > -1/3 and x^4(1+3x) >= 0 on [-1/3,0].')
print('=> the order is the reverse of what Conjecture 3 predicts. Conjecture 3 fails at order 10.')
print('\nALL CHECKS PASSED')
