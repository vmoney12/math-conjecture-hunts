"""Independent exact checks that total domination polynomials can have the integer root -4,
refuting Alikhani-Jafari Conjecture 3.10. Pure Python, no shared code with totdom.c."""
from itertools import combinations
def Dt_brute(n, edges):
    nb={v:set() for v in range(n)}
    for a,b in edges: nb[a].add(b); nb[b].add(a)
    assert all(nb[v] for v in range(n)), "isolated vertex"
    d=[0]*(n+1)
    for k in range(n+1):
        for S in combinations(range(n),k):
            s=set(S)
            if all(nb[v] & s for v in range(n)): d[k]+=1
    return d
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def from_factors(xpow, factors):
    p=[0]*xpow+[1]
    for f in factors: p=mul(p,f)
    return p
def ev(p,x0): return sum(c*x0**k for k,c in enumerate(p))
# (1) 9-vertex unicyclic graph: 5-cycle c-a-b-b'-a'-c, plus two pendant paths c-1-5 and c-2-6 at c.
#     labels: c=0, cycle 0-3-4-7-8-0 ... use the graph found by the search (graph6 H?`@C`w), relabelled:
E1=[(0,1),(1,2),(2,3),(3,4),(4,0),   # 5-cycle through vertex 0
    (0,5),(5,6),(0,7),(7,8)]         # two pendant paths of length 2 at vertex 0
d1=Dt_brute(9,E1); print("unicyclic G9:", d1)
assert d1==from_factors(5,[[1,1]]*3+[[4,1]]), d1      # x^5 (x+1)^3 (x+4)
assert ev(d1,-4)==0; print("  D_t = x^5 (x+1)^3 (x+4); D_t(-4) =",ev(d1,-4))
# (2) 13-vertex tree: spider S(2,2,4,4) (centre 0, legs of lengths 2,2,4,4).
E2=[]; c=1
for L in (2,2,4,4):
    prev=0
    for i in range(L): E2.append((prev,c)); prev=c; c+=1
d2=Dt_brute(13,E2); print("spider S(2,2,4,4):", d2)
assert d2==from_factors(7,[[1,1]]*5+[[4,1]]), d2      # x^7 (x+1)^5 (x+4)
assert ev(d2,-4)==0; print("  D_t = x^7 (x+1)^5 (x+4); D_t(-4) =",ev(d2,-4))
print("all checks passed")
