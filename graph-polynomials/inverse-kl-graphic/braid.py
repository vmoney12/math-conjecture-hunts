# KL (P), Z, inverse KL (Q), inverse Z (Y) of braid matroids M(K_n), summing over set partitions by type.
import sys
from math import factorial, comb
from functools import lru_cache
def padd(a,b,s=1):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,x in enumerate(b): r[i]+=s*x
    return r
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def trim(c):
    c=list(c)
    while len(c)>1 and c[-1]==0: c.pop()
    return c
def partitions(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in partitions(n-k,k): yield (k,)+p
def count(lam):
    n=sum(lam); c=factorial(n)
    for b in lam: c//=factorial(b)
    from collections import Counter
    for v in Counter(lam).values(): c//=factorial(v)
    return c
@lru_cache(None)
def chi(b):  # characteristic poly of M(K_b): (t-1)...(t-b+1)
    r=[1]
    for i in range(1,b): r=pmul(r,[-i,1])
    return tuple(r)
P={1:(1,)}; Q={1:(1,)}; Z={1:(1,)}; Y={1:(1,)}
def mu(m): return (-1)**(m-1)*factorial(m-1)
N=int(sys.argv[1])
for n in range(2,N+1):
    d=n-1; R=[0]*(n+1); Qs=[0]*(n+1); Zs=[0]*(n+1); Ys=[0]*(n+1)
    for lam in partitions(n):
        k=len(lam); c=count(lam)
        if k==n:  # discrete partition = empty flat
            Zs=padd(Zs,[c*x for x in P[n]] if n in P else [0])  # placeholder, handled below
            Ys[n-1]+=(-1)**(n-1)*mu(n)
            continue
        ch=[1]; pp=[1]; qq=[1]
        for b in lam: ch=pmul(ch,chi(b)); pp=pmul(pp,P[b]) if b<n else pp; qq=pmul(qq,Q[b]) if b<n else qq
        if k==1:
            R=padd(R,list(chi(n)))       # F=E: chi_M * P(point)
            Zs[n-1]+=c                    # t^{rk E} P(point)
            continue
        R=padd(R,[c*x for x in pmul(ch,P[k])])
        sh=[0]*(n-k)+list(P[k]); Zs=padd(Zs,[c*x for x in sh])
        Qs=padd(Qs,[c*(-1)**(n-k)*x for x in pmul(pp,Q[k])])
        sy=[0]*(k-1)+[c*(-1)**(k-1)*mu(k)*x for x in qq]; Ys=padd(Ys,sy)
    Pn=[0]*((d+1)//2+1)
    for i in range(len(Pn)):
        if 2*i<d: Pn[i]=-R[i]
    Pn=trim(Pn); P[n]=tuple(Pn)
    # check EPW: t^d P(1/t) - P(t) == R
    L=[0]*(d+1)
    for i,x in enumerate(Pn): L[d-i]+=x; L[i]-=x
    assert trim(L)==trim(R[:d+1]+[0]) or trim(L)==trim(R), (n,L,R)
    # Z: the discrete partition gives t^0 P_M
    Zn=padd(Zs,Pn); Z[n]=tuple(trim(Zn))
    # Q: pi={V}: (-1)^{n-1} P_M
    Qs=padd(Qs,[(-1)**(n-1)*x for x in Pn]); Qn=trim([-x for x in Qs]); Q[n]=tuple(Qn)
    Yn=trim(padd(Ys,Qn)); Y[n]=tuple(Yn)
    assert len(Qn)-1 < d/2 or Qn==[1] or d==0, (n,Qn)
    assert Yn==Yn[::-1] and len(Yn)==n, (n,Yn)
    assert list(Z[n])==list(Z[n])[::-1]
    print(n,'P',list(P[n]),'Q',Qn,'Y',Yn,'Z',list(Z[n]),flush=True)
