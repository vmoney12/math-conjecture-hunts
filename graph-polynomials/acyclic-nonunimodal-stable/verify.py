"""Barton-Brown-Pike, Acyclic polynomials of graphs (arXiv 2011.01735), Question 3.4: if A(G,x) is not unimodal,
must G have an acyclic root in the right half-plane?  Answer: no.
G_m = K_m join (K_2 + 4K_1): a clique on m vertices, every clique vertex joined to all 6 vertices of H = one edge plus 4 isolated vertices.
For 18 <= m <= 28, A(G_m,x) is not unimodal (a_2 > a_3 < a_4) and every root has negative real part.
Checks (standard library only, exact integers and rationals):
  1. join formula A(K_m join H) = A(H) + m x I(H) + C(m,2) x^2 against brute force, for several H and small m;
  2. A(G_18) by brute force over all 2^24 subsets is slow in pure Python, so it is done in C separately (brute24.txt);
     here the formula gives A(G_m) for m = 18..28;
  3. non-unimodality, and all roots in the open left half-plane by two independent exact tests:
     the Routh array (first column all positive) and the Hurwitz determinants (all leading minors positive).
Run: python3 -I verify.py"""
from fractions import Fraction as F
from math import comb
import itertools, random

def polys(n, edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    A=[0]*(n+1); I=[0]*(n+1)
    for S in range(1<<n):
        k=bin(S).count('1'); e=0; T=S
        while T:
            w=(T&-T).bit_length()-1; T&=T-1; e+=bin(adj[w]&S).count('1')
        e//=2
        if e==0: I[k]+=1
        if k>0 and e>k-1: continue
        seen=0; comp=0; T=S
        while T:
            w=(T&-T).bit_length()-1; comp+=1; st=[w]; seen|=1<<w
            while st:
                y=st.pop(); nb=adj[y]&S&~seen
                while nb:
                    z=(nb&-nb).bit_length()-1; nb&=nb-1; seen|=1<<z; st.append(z)
            T&=~seen
        if e==k-comp: A[k]+=1
    for p in (A,I):
        while p and p[-1]==0: p.pop()
    return A,I

def add(p,q):
    r=[0]*max(len(p),len(q))
    for i,a in enumerate(p): r[i]+=a
    for i,a in enumerate(q): r[i]+=a
    while r[-1]==0: r.pop()
    return r

def join_formula(m,AH,IH):
    return add(add(AH,[0]+[m*c for c in IH]),[0,0,comb(m,2)])

def join(m,h,Hedges):
    E=[(m+a,m+b) for a,b in Hedges]+[(i,j) for i in range(m) for j in range(i+1,m)]+[(i,m+j) for i in range(m) for j in range(h)]
    return m+h,E

# 1. join formula, brute force
random.seed(1)
tests=[(6,[(0,1)])]
for _ in range(6):
    h=random.randint(3,6); tests.append((h,[e for e in itertools.combinations(range(h),2) if random.random()<0.4]))
for h,He in tests:
    AH,IH=polys(h,He)
    for m in range(1,13-h):
        n,E=join(m,h,He)
        A,_=polys(n,E)
        assert A==join_formula(m,AH,IH),(h,He,m)
print("join formula A(K_m join H) = A(H) + m x I(H) + C(m,2) x^2 matches brute force for",len(tests),"graphs H and all m with m+|H| <= 12")

AH,IH=polys(6,[(0,1)])
assert AH==[1,6,15,20,15,6,1] and IH==[1,6,14,16,9,2]

def routh_ok(c):  # c[0..d] ascending, c[d] > 0. True iff every first-column entry of the Routh array is positive (=> all roots Re<0)
    p=[F(x) for x in c[::-1]]  # descending
    d=len(p)-1
    rows=[p[0::2],p[1::2]]
    while len(rows)<d+1:
        r0,r1=rows[-2],rows[-1]
        if not r1 or r1[0]<=0: return False
        r1p=r1+[F(0)]*(len(r0)-len(r1)+1)
        r0p=r0+[F(0)]
        rows.append([(r1p[0]*r0p[i+1]-r0p[0]*r1p[i+1])/r1p[0] for i in range(len(r0)-1)])
    return all(r and r[0]>0 for r in rows)

def det(M):
    M=[[F(x) for x in row] for row in M]; n=len(M); d=F(1)
    for i in range(n):
        piv=next((r for r in range(i,n) if M[r][i]!=0),None)
        if piv is None: return F(0)
        if piv!=i: M[i],M[piv]=M[piv],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for k in range(i,n): M[r][k]-=f*M[i][k]
    return d

def hurwitz_ok(c):  # all leading principal minors of the Hurwitz matrix positive
    a=c[::-1]; n=len(a)-1  # a[0] = leading coefficient
    def coef(k): return a[k] if 0<=k<=n else 0
    H=[[coef(2*(j+1)-(i+1)) for j in range(n)] for i in range(n)]
    return all(det([row[:k] for row in H[:k]])>0 for k in range(1,n+1))

for m in range(18,29):
    c=join_formula(m,AH,IH)
    assert c[2]>c[3]<c[4], (m,c)
    assert routh_ok(c) and hurwitz_ok(c), m
    print(f"m={m} (order {m+6}): A = {c}; a_2={c[2]} > a_3={c[3]} < a_4={c[4]}; all roots in Re<0 (Routh and Hurwitz)")
# sanity: the tests reject a polynomial with a right half-plane root
bad=join_formula(29,AH,IH)
assert not hurwitz_ok(bad) and not routh_ok(bad)
print("m=29: tests correctly detect a right half-plane root (control)")
print("ALL CHECKS PASSED")
