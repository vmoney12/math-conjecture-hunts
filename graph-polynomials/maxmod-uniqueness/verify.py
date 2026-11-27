"""Brown-Cameron Conjecture 4.3 (arXiv 1812.09775): "The graphs G_0, G_1, and G_2 are the only graphs to achieve maxmod(n)."
Pure Python check, standard library only:
  1. builds G_0 (k=1, 6 vertices), G_1 (k=2, 7 vertices) and two other graphs H6, H7 from edge lists;
  2. counts independent sets to get each independence polynomial and checks the paper's formulas;
  3. shows H6 is not isomorphic to G_0 and H7 is not isomorphic to G_1 (degree sequences differ);
  4. enumerates every labeled graph on 6 and on 7 vertices and every independence polynomial that occurs, and
     certifies with exact rational arithmetic (Schur-Cohn test on p(Rz)) that the polynomial of G_0 (n=6),
     resp. G_1 (n=7), is the only one with a root of modulus >= R, for a rational R between the top two values.
Run: python3 -I verify.py   (about a minute; --quick skips n=7)"""
from fractions import Fraction as F
from itertools import combinations
import cmath, math, sys

def indpoly(n, edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    N=1<<n; ind=bytearray(N); ind[0]=1; c=[0]*(n+1); c[0]=1
    for S in range(1,N):
        low=S&-S; v=low.bit_length()-1; R=S^low
        if ind[R] and not (adj[v]&R):
            ind[S]=1; c[bin(S).count('1')]+=1
    while c and c[-1]==0: c.pop()
    return c

def pmul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def padd(p,q):
    r=[0]*max(len(p),len(q))
    for i,a in enumerate(p): r[i]+=a
    for i,a in enumerate(q): r[i]+=a
    return r
def ppow(p,k):
    r=[1]
    for _ in range(k): r=pmul(r,p)
    return r
def G0poly(k): return padd(pmul(ppow([1,3],k),[1,2]), pmul([0,1],ppow([1,1],k+1)))
def G1poly(k): return padd(ppow([1,3],k), pmul([0,1],ppow([1,1],k)))
def G2poly(k): return padd(pmul(ppow([1,3],k),ppow([1,2],2)), pmul([0,1],ppow([1,1],k+2)))

def degseq(n,edges):
    d=[0]*n
    for a,b in edges: d[a]+=1; d[b]+=1
    return sorted(d)

# G_1 with k triangles: centre 0; triangle i on vertices (3i+1,3i+2,3i+3); centre joined to the first two of each.
def G1(k):
    E=[]
    for i in range(k):
        a,b,t=3*i+1,3*i+2,3*i+3
        E+=[(a,b),(a,t),(b,t),(0,a),(0,b)]
    return 3*k+1,E
def G0(k):
    n,E=G1(k); return n+2, E+[(0,n),(n,n+1)]   # K_2 = {n, n+1}, one end joined to the centre
H6=(6,[(0,3),(0,4),(1,3),(1,5),(2,4),(2,5),(3,5)])          # 5-cycle 0-3-5-2-4 plus vertex 1 joined to 3 and 5
H7=(7,[(0,2),(0,4),(0,5),(1,3),(1,5),(1,6),(2,4),(2,6),(3,5),(3,6)])  # triangle 024, diamond 1356 (5,6 non-adjacent), edges 05, 26

def roots(p):
    # Durand-Kerner on monic version; only used to report values; certification is done separately
    d=len(p)-1; a=[x/p[-1] for x in p]
    z=[ (0.4+0.9j)**i for i in range(d)]
    for _ in range(2000):
        nz=[]
        for i in range(d):
            num=sum(a[j]*z[i]**j for j in range(d+1)); den=1
            for j in range(d):
                if j!=i: den*= (z[i]-z[j])
            nz.append(z[i]-num/den)
        z=nz
    return z
def maxmod(p): return max(abs(r) for r in roots(p)) if len(p)>1 else 0.0

def count_in_disk_exceeds(p, R):
    """Certified: returns True iff p has a root with |z| > R, via the Schur-Cohn test on q(z)=p(Rz) (exact rationals).
    Uses the Schur transform; assumes no root exactly on |z|=R (checked: raises if degenerate)."""
    q=[F(c)*F(R)**i for i,c in enumerate(p)]
    # all roots of q strictly inside unit disk iff Schur-Cohn: repeatedly q*(z)=z^d q(1/z); |q(0)|<|q_d| and reduce
    while len(q)>1:
        d=len(q)-1
        a0,ad=q[0],q[-1]
        if abs(a0)==abs(ad): raise ValueError("degenerate")
        if abs(a0)>abs(ad): return True
        # reduced polynomial: (ad*q(z) - a0*q*(z))/z  where q*(z)=z^d q(1/z) has coeffs reversed
        rev=q[::-1]
        r=[ad*q[i]-a0*rev[i] for i in range(d+1)]
        q=r[1:]
        while len(q)>1 and q[-1]==0: raise ValueError("degenerate")
    return False

def check(n, target, name):
    pairs=list(combinations(range(n),2)); m=len(pairs)
    polys={}
    for e in range(1<<m):
        E=[pairs[i] for i in range(m) if e>>i&1]
        key=tuple(indpoly(n,E)); polys[key]=polys.get(key,0)+1
    t=tuple(target)
    assert t in polys
    vals=sorted(((maxmod(list(k)),k,c) for k,c in polys.items()), reverse=True)
    best,second=vals[0],vals[1]
    assert best[1]==t, (best,t)
    # certify the gap with a rational radius R strictly between the top value and the runner-up
    R=F((best[0]+second[0])/2).limit_denominator(1000)
    assert count_in_disk_exceeds(list(t),R), "target should have a root beyond R"
    for k,c in polys.items():
        if k!=t: assert not count_in_disk_exceeds(list(k),R), ("other poly beyond R",k)
    print(f"n={n}: {len(polys)} distinct independence polynomials over all {1<<m} labeled graphs;")
    print(f"  largest root modulus {best[0]:.6f} occurs only for {name} = {list(t)} ({best[2]} labeled graphs); next {second[0]:.6f}")
    print(f"  certified: only this polynomial has a root of modulus > {R}")

n0,E0=G0(1); n1,E1=G1(2)
p0=indpoly(n0,E0); p6=indpoly(*H6); p1=indpoly(n1,E1); p7=indpoly(*H7)
assert p0==G0poly(1)==[1,6,8,1], p0
assert p6==p0
assert p1==G1poly(2)==[1,7,11,1], p1
assert p7==p1
print("I(G_0,x) = I(H6,x) =", p0, "  degree sequences", degseq(n0,E0), degseq(*H6))
print("I(G_1,x) = I(H7,x) =", p1, "  degree sequences", degseq(n1,E1), degseq(*H7))
assert degseq(n0,E0)!=degseq(*H6) and degseq(n1,E1)!=degseq(*H7)
check(6,p0,"I(G_0)")
if '--quick' not in sys.argv: check(7,p1,"I(G_1)")
print("ALL CHECKS PASSED")
