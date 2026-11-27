"""Infinite family answering Barton-Brown-Pike Question 2.17 in the negative for every n >= 9.
D_m: start from the cycle C_m on x_0..x_{m-1}; for each cycle edge x_i x_{i+1} add two adjacent vertices u_i, u_i',
each joined to x_i and x_{i+1} (the x's are pairwise non-adjacent). D_m has n = 3m vertices.
Claim: A(D_m, x) = tr(T^m) - 2^m x^{2m}, with T = [[(1+x)^2, 1+2x], [x(1+2x), x(1+2x)]].
Checks (exact integers; standard library only):
  1. the closed form equals a brute-force count of induced forests for m = 3..7;
  2. A(D_m, -B) < 0 for B = B(3m+2) = ((3m+2)^2 + 5(3m+2) - 34)/2 and every 4 <= m <= 400.
     Since A(D_m, x) -> +infinity as x -> -infinity (degree 2m, leading coefficient 1), A(D_m) has a real root < -B(3m+2).
     By Barton-Brown-Pike Theorem 2.19 every root of A(J_n) has modulus <= B(n) := n^2/2 + 5n/2 - 17 (n >= 6), and B is
     increasing, so for n = 3m, 3m+1, 3m+2 the graph D_m plus 0, 1 or 2 isolated vertices (A multiplies by (1+x)) has a real
     root below every real root of A(J_n) and a root of larger modulus.  n = 9, 10, 11 are covered by G_9, G_10 and
     G_10 plus an isolated vertex in verify.py.  m > 400 is covered by the inequality argument in README.md.
Run: python3 -I family.py"""
from fractions import Fraction as F
import itertools

def brute(m):
    n=3*m; idx={}
    for i in range(m): idx[('x',i)]=len(idx)
    for i in range(m): idx[('u',i)]=len(idx); idx[('v',i)]=len(idx)
    E=[]
    for i in range(m):
        j=(i+1)%m; u,v=idx[('u',i)],idx[('v',i)]
        E+=[(u,v),(u,idx[('x',i)]),(u,idx[('x',j)]),(v,idx[('x',i)]),(v,idx[('x',j)])]
    adj=[0]*n
    for a,b in E: adj[a]|=1<<b; adj[b]|=1<<a
    c=[0]*(n+1)
    for S in range(1<<n):
        k=bin(S).count('1'); e=0; T=S
        while T:
            w=(T&-T).bit_length()-1; T&=T-1; e+=bin(adj[w]&S).count('1')
        e//=2
        if e>k-1 and k>0: continue
        seen=0; comp=0; T=S
        while T:
            w=(T&-T).bit_length()-1
            comp+=1; st=[w]; seen|=1<<w
            while st:
                y=st.pop(); nb=adj[y]&S&~seen
                while nb:
                    z=(nb&-nb).bit_length()-1; nb&=nb-1; seen|=1<<z; st.append(z)
            T&=~seen
        if e==k-comp: c[k]+=1
    while c[-1]==0: c.pop()
    return c

def pmul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def padd(p,q,s=1):
    r=[0]*max(len(p),len(q))
    for i,a in enumerate(p): r[i]+=a
    for i,a in enumerate(q): r[i]+=s*a
    return r
def closed(m):
    # power sums of eigenvalues: s_k = tau s_{k-1} - delta s_{k-2}
    tau=[1,3,3]; delta=[0,0,0,1,2]
    s0,s1=[2],tau
    for _ in range(m-1): s0,s1=s1,padd(pmul(tau,s1),pmul(delta,s0),-1)
    r=s1 if m>=1 else s0
    top=[0]*(2*m)+[2**m]
    r=padd(r,top,-1)
    while r[-1]==0: r.pop()
    return r
def A_at(m,x):
    tau=1+3*x+3*x*x; delta=x**3*(1+2*x)
    s0,s1=2,tau
    for _ in range(m-1): s0,s1=s1,tau*s1-delta*s0
    return s1-2**m*x**(2*m)

for m in range(3,8):
    b=brute(m); c=closed(m)
    assert b==c,(m,b,c)
    print(f"m={m} (n={3*m}): closed form matches brute force: {c}")
def B(n): return F(n*n+5*n-34,2)
for m in range(4,401):
    t=B(3*m+2); assert t.denominator==1
    v=A_at(m,-int(t))
    assert v<0,(m,v)
print("A(D_m, -B(3m+2)) < 0 for every m = 4..400 (exact integers)")
# J_n side: Lemma 2.18 by brute force for n = 9..12, then Schur-Cohn on the Lemma 2.18 quartic for every n = 9..1202
import importlib.util, sys, os
spec=importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)),"verify_lib.py"))
v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
for n in range(9,13):
    assert v.acyclic_poly(n,v.J(n))==[1,n,(n*n-n)//2,(n*n+5*n-34)//2,1]
print("Lemma 2.18 formula for A(J_n) confirmed by brute force for n = 9..12")
for n in range(9,1203):
    Bn=(n*n+5*n-34)//2
    q=[1,n,(n*n-n)//2,Bn,1]
    assert not v.has_root_at_least(q,Bn),n
print("every root of A(J_n) has modulus < B(n) for every n = 9..1202 (exact Schur-Cohn)")
# n = 11: G_10 plus a pendant vertex (A multiplies by 1+x)
G11=v.G10+[(0,10)]
a11=v.acyclic_poly(11,G11); a10=v.acyclic_poly(10,v.G10)
assert a11==padd(a10,[0]+a10)
assert v.ev(a11,-87)*v.ev(a11,-86)<0 and 86>B(11)
print(f"n=11: G_10 plus a pendant vertex has A = (1+x)A(G_10) = {a11}, real root in [-87,-86], B(11) = {B(11)}")
print("ALL CHECKS PASSED")
