"""Exact check that the 28-vertex tree T_9 (a centre with 9 children, each child with 2 leaves)
is not stable, and that the family T_n is non-stable exactly for n >= 9 (checked n <= 40).
Pure Python, exact rationals. Run: python3 -I verify.py"""
from fractions import Fraction as F
from math import comb

def tree_edges(n):
    edges=[]; v=1
    for _ in range(n):
        c=v; edges.append((0,c)); v+=1
        for _ in range(2): edges.append((c,v)); v+=1
    return v, edges

def ipoly_tree(N, edges):
    adj={i:[] for i in range(N)}
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    def mul(a,b):
        r=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]+=x*y
        return r
    def add(a,b):
        m=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(m)]
    order=[0]; par={0:-1}
    for u in order:
        for w in adj[u]:
            if w!=par[u]: par[w]=u; order.append(w)
    ex={}; inc={}
    for u in reversed(order):
        e=[1]; i=[0,1]
        for w in adj[u]:
            if w==par[u]: continue
            e=mul(e,add(ex[w],inc[w])); i=mul(i,ex[w])
        ex[u]=e; inc[u]=i
    return add(ex[0],inc[0])

def closed_form(n):
    # i(T_n) = (1+3x+x^2)^n + x(1+x)^{2n}
    p=[1]
    for _ in range(n):
        q=[0]*(len(p)+2)
        for k,c in enumerate(p): q[k]+=c; q[k+1]+=3*c; q[k+2]+=c
        p=q
    r=[0]*(2*n+2)
    for k in range(2*n+1): r[k+1]=comb(2*n,k)
    m=max(len(p),len(r)); return [(p[k] if k<len(p) else 0)+(r[k] if k<len(r) else 0) for k in range(m)]

def routh_count(c):
    """Roots with Re>0 of sum c[k] x^k, via the Routh array over Q. None if a zero pivot appears."""
    p=[F(x) for x in c[::-1]]; d=len(p)-1
    rows=[p[0::2],p[1::2]]
    while len(rows)<d+1:
        r0,r1=rows[-2],rows[-1]
        if not r1 or r1[0]==0: return None
        r1p=r1+[F(0)]*(len(r0)-len(r1)+1); r0p=r0+[F(0)]
        rows.append([(r1p[0]*r0p[i+1]-r0p[0]*r1p[i+1])/r1p[0] for i in range(len(r0)-1)])
    col=[r[0] for r in rows]
    if any(x==0 for x in col): return None
    return sum(1 for a,b in zip(col,col[1:]) if (a>0)!=(b>0))

def det(M):
    M=[row[:] for row in M]; n=len(M); s=F(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; s=-s
        s*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return s

def hurwitz_all_positive(c):
    a=[F(x) for x in c[::-1]]; d=len(a)-1   # a[0] x^d + ... + a[d]
    H=[[ (a[2*j-i+1] if 0<=2*j-i+1<=d else F(0)) for j in range(d)] for i in range(d)]
    return all(det([row[:k] for row in H[:k]])>0 for k in range(1,d+1))

N,E=tree_edges(9)
assert N==28 and len(E)==27
# connected with N-1 edges => tree
seen={0}; st=[0]; adj={i:[] for i in range(N)}
for a,b in E: adj[a].append(b); adj[b].append(a)
while st:
    u=st.pop()
    for w in adj[u]:
        if w not in seen: seen.add(w); st.append(w)
assert len(seen)==N
p=ipoly_tree(N,E)
assert p==closed_form(9)
print("i(T_9,x) =", p)
r=routh_count(p); print("roots with Re>0 (Routh):", r); assert r==2
h=hurwitz_all_positive(p); print("all Hurwitz minors positive:", h); assert h is False
# sanity controls: T_8 (25 vertices) stable, star K_{1,27} stable
assert routh_count(closed_form(8))==0 and hurwitz_all_positive(closed_form(8))
star=[1]+[0]*0
from math import comb as C
star=[C(27,k) for k in range(28)]; star[1]+=1   # i(K_{1,27}) = (1+x)^27 + x
assert routh_count(star)==0
print("controls: T_8 stable, K_{1,27} stable")
fam=[(n,routh_count(closed_form(n))) for n in range(1,41)]
print("T_n Routh counts n=1..40:", fam)
assert all((c==0) == (n<=8) for n,c in fam)

# Second non-stable tree on 28 vertices, found by the full scan (graph6 [hH?GH??G@G??@?@G???@??H?????G??H??????G??@O??????@????_???S????).
# Centre 1 with 8 children: 7 children carry two leaves each; child 0 carries a leaf (27) and the path 0-23-24, where 24 carries two leaves.
E2=[(0, 1), (1, 2), (2, 3), (2, 4), (1, 5), (5, 6), (5, 7), (1, 8), (8, 9), (8, 10), (1, 11), (11, 12), (11, 13), (1, 14), (14, 15), (14, 16), (1, 17), (17, 18), (17, 19), (1, 20), (20, 21), (20, 22), (0, 23), (23, 24), (24, 25), (24, 26), (0, 27)]
assert len(E2)==27 and len({v for e in E2 for v in e})==28
p2=ipoly_tree(28,E2)
print("i(T'_28,x) =", p2)
assert p2==[1,28,351,2630,13214,47230,124215,245304,368381,424282,377322,260768,140982,60039,20266,5432,1142,180,19,1]
r2=routh_count(p2); print("roots with Re>0 (Routh):", r2); assert r2==2
assert hurwitz_all_positive(p2) is False
print("ALL CHECKS PASSED")
