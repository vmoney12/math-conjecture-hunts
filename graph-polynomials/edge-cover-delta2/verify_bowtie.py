"""Independent checks that the bowtie (two triangles sharing one vertex) refutes
Csikvari-Oboudi Conjecture 5.2. Pure Python, exact integers, no shared code with edgecover.c."""
from itertools import combinations
V = range(5)                      # 0 = shared vertex; triangles {0,1,2} and {0,3,4}
E = [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)]
deg = [sum(v in e for e in E) for v in V]
assert min(deg) == 2 and deg == [4,2,2,2,2]
# connected and not a cycle (a cycle has every degree 2)
assert any(d != 2 for d in deg)
# Method A: enumerate every edge subset and count the ones touching all 5 vertices
coef = [0]*(len(E)+1)
for k in range(len(E)+1):
    for S in combinations(E, k):
        if set(v for e in S for v in e) == set(V):
            coef[k] += 1
print("method A (enumeration):", coef)
# Method B: inclusion-exclusion E(G,x) = sum_{U subset V} (-1)^|U| (1+x)^{e(G-U)}
from math import comb
coefB = [0]*(len(E)+1)
for r in range(6):
    for U in combinations(V, r):
        m = sum(1 for (a,b) in E if a not in U and b not in U)
        for k in range(m+1):
            coefB[k] += (-1)**r * comb(m, k)
print("method B (inclusion-exclusion):", coefB)
assert coef == coefB == [0,0,0,6,11,6,1]
# Exact factorisation: x^3 (x+1)(x+2)(x+3) = x^6 + 6x^5 + 11x^4 + 6x^3
prod = [1]
for r in (1,2,3):                 # multiply by (x + r), coefficients low->high
    prod = [ (prod[i-1] if i>0 else 0) + r*(prod[i] if i < len(prod) else 0) for i in range(len(prod)+1)]
prod = [0,0,0] + prod
assert prod == coef
print("E(bowtie,x) = 6x^3 + 11x^4 + 6x^5 + x^6 = x^3 (x+1)(x+2)(x+3); roots 0,0,0,-1,-2,-3 all real")
