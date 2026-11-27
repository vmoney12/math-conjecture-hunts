"""Brown-Cameron, On the stability of independence polynomials, EJC 25(1) (2018) #P1.46, Section 5:
the smallest non-stable graph has more than 10 vertices and at most 25.  A graph is stable when every root of its
independence polynomial i(G,x) has real part <= 0.
Here: G14 = complement of K_6 joined to two disjoint copies of K_4 (14 vertices) is not stable:
i(G14,x) = (1+x)^6 + (1+4x)^2 - 1 has exactly two roots with positive real part.
Also K_9 joined to the complement of K_6 (15 vertices), i = (1+x)^6 + 9x, is not stable, and K_8 joined to the
complement of K_6 (14 vertices), i = (1+x)^6 + 8x, has the roots +-i on the imaginary axis.
Checks (standard library only, exact): i(G) by brute force over all 2^n subsets from edge lists; the number of roots
with positive real part from the Routh array over Q (sign changes in its first column, which has no zero entries);
and, independently, that the Hurwitz determinants are not all positive (they would be if every root had Re < 0).
Run: python3 -I verify.py"""
from fractions import Fraction as F
from math import comb
import itertools

def ipoly(n,edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    c=[0]*(n+1)
    for S in range(1<<n):
        ok=True; T=S
        while T:
            v=(T&-T).bit_length()-1; T&=T-1
            if adj[v]&S: ok=False; break
        if ok: c[bin(S).count('1')]+=1
    while c[-1]==0: c.pop()
    return c

def routh_count(c):
    p=[F(x) for x in c[::-1]]; d=len(p)-1
    rows=[p[0::2],p[1::2]]
    while len(rows)<d+1:
        r0,r1=rows[-2],rows[-1]
        if not r1 or r1[0]==0: return None
        r1p=r1+[F(0)]*(len(r0)-len(r1)+1); r0p=r0+[F(0)]
        rows.append([(r1p[0]*r0p[i+1]-r0p[0]*r1p[i+1])/r1p[0] for i in range(len(r0)-1)])
    col=[r[0] for r in rows]
    if any(x==0 for x in col): return None
    return sum(1 for i in range(len(col)-1) if (col[i]>0)!=(col[i+1]>0))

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

def hurwitz_all_positive(c):
    a=c[::-1]; n=len(a)-1
    def coef(k): return a[k] if 0<=k<=n else 0
    H=[[coef(2*(j+1)-(i+1)) for j in range(n)] for i in range(n)]
    return all(det([row[:k] for row in H[:k]])>0 for k in range(1,n+1))

def join(n1,E1,n2,E2):
    return n1+n2, E1+[(n1+a,n1+b) for a,b in E2]+[(i,n1+j) for i in range(n1) for j in range(n2)]

K4=[(a,b) for a,b in itertools.combinations(range(4),2)]
twoK4=K4+[(a+4,b+4) for a,b in K4]
n,E=join(6,[],8,twoK4)                       # empty graph on 6 vertices joined to 2K_4
c=ipoly(n,E)
expect=[comb(6,k) for k in range(7)]; expect[1]+=8; expect[2]+=16
assert c==expect, (c,expect)
r=routh_count(c)
assert r==2 and not hurwitz_all_positive(c)
print(f"G14 = (6 isolated) join 2K_4: {n} vertices, {len(E)} edges, i(G,x) = {c} = (1+x)^6 + (1+4x)^2 - 1")
print(f"      roots with positive real part (Routh): {r}; Hurwitz determinants not all positive")

Kn=lambda k:[(a,b) for a,b in itertools.combinations(range(k),2)]
n,E=join(9,Kn(9),6,[])
c=ipoly(n,E); assert c==[1,15,15,20,15,6,1]
r=routh_count(c); assert r==2
print(f"K_9 join (6 isolated): {n} vertices, i = {c}; roots with positive real part (Routh): {r}")

n,E=join(8,Kn(8),6,[])
c=ipoly(n,E); assert c==[1,14,15,20,15,6,1]
# x = i is a root: (1+i)^6 = -8i.  (The Routh array meets a zero, as it must with roots on the axis.)
assert routh_count(c) is None
re=sum(ck*((1j)**k).real for k,ck in enumerate(c)); im=sum(ck*((1j)**k).imag for k,ck in enumerate(c))
assert re==0 and im==0
print(f"K_8 join (6 isolated): i = {c}; i(G, i) = 0 exactly, so roots +-i lie on the imaginary axis")
# controls: K_{1,10} and K_7 joined to 7 isolated vertices are stable (all roots Re<0), and both tests say so
for cc in ([comb(10,j)+(1 if j==1 else 0) for j in range(11)], [comb(7,j)+(7 if j==1 else 0) for j in range(8)]):
    assert routh_count(cc)==0 and hurwitz_all_positive(cc)
print("controls: K_{1,10} and K_7 join (7 isolated) pass both tests as stable")
print("ALL CHECKS PASSED")
