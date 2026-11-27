from fractions import Fraction
from math import gcd
N=23
# rooted trees A000081: r[n]
r=[0]*(N+1); r[1]=1
for n in range(1,N):
    s=0
    for k in range(1,n+1):
        d=sum(dd*r[dd] for dd in range(1,k+1) if k%dd==0)
        s+=d*r[n-k+1]
    r[n+1]=s//n
def polmul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if i+j>N: break
                c[i+j]+=x*y
    return c
def subs(p,j):  # p(x^j)
    q=[0]*(N+1)
    for i,x in enumerate(p):
        if i*j<=N: q[i*j]+=x
    return q
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
def pw(p,e):
    q=[0]*(N+1); q[0]=1
    for _ in range(e): q=polmul(q,p)
    return q
R=r[:]  # R(x)=sum r[n] x^n
tot=[Fraction(0)]*(N+1)
for k in range(3,N+1):
    cyc=[Fraction(0)]*(N+1)
    for d in range(1,k+1):
        if k%d==0:
            t=pw(subs(R,d),k//d)
            for i in range(N+1): cyc[i]+=Fraction(phi(d)*t[i],k)
    if k%2: refl=polmul(R,pw(subs(R,2),(k-1)//2))
    else:
        a=pw(subs(R,2),k//2); b=polmul(pw(R,2),pw(subs(R,2),k//2-1))
        refl=[(a[i]+b[i])/Fraction(2) for i in range(N+1)]
    for i in range(N+1): tot[i]+=(cyc[i]+refl[i])/2
print([int(tot[n]) for n in range(17,23)])
