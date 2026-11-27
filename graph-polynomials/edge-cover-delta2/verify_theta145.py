"""Independent check of the 2-connected counterexample theta(1,4,5): a 9-cycle 0-1-...-8-0 plus the
chord {0,4} (so 0 and 4 are joined by paths of lengths 1, 4 and 5). Pure Python, exact integers."""
from itertools import combinations
from math import comb
V = list(range(9))
E = [(i,(i+1)%9) for i in range(9)] + [(0,4)]
deg = [sum(v in e for e in E) for v in V]
assert min(deg) == 2 and sorted(deg) == [2]*7 + [3,3]
# 2-connected: removing any one vertex leaves a connected graph
def connected(vs, es):
    vs=set(vs); seen={min(vs)}; stack=[min(vs)]
    while stack:
        a=stack.pop()
        for (p,q) in es:
            for s,t in ((p,q),(q,p)):
                if s==a and t in vs and t not in seen: seen.add(t); stack.append(t)
    return seen==vs
assert all(connected([w for w in V if w!=v],[e for e in E if v not in e]) for v in V)
coef=[0]*(len(E)+1)
for k in range(len(E)+1):
    for S in combinations(E,k):
        if set(v for e in S for v in e)==set(V): coef[k]+=1
coefB=[0]*(len(E)+1)
for r in range(len(V)+1):
    for U in combinations(V,r):
        m=sum(1 for (a,b) in E if a not in U and b not in U)
        for k in range(m+1): coefB[k]+=(-1)**r*comb(m,k)
print("enumeration:          ",coef)
print("inclusion-exclusion:  ",coefB)
assert coef==coefB==[0,0,0,0,0,12,52,67,38,10,1]
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
prod=[0,0,0,0,0,1]                       # x^5
for f in ([2,1],[2,1],[3,1],[1,3,1]):    # (x+2)^2 (x+3) (x^2+3x+1), low->high
    prod=mul(prod,f)
assert prod==coef
print("E = x^5 (x+2)^2 (x+3) (x^2+3x+1); x^2+3x+1 has discriminant 5 > 0, so all 10 roots are real")
