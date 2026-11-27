# Which single change to S (add or drop one element e) reproduces Sun's a(n)=1 lists for n <= 5000?
import numpy as np
from sympy import isprime, divisors
L=5000
def practical(n):
    r=1
    for d in divisors(n): r|=r<<d
    return all((r>>k)&1 for k in range(1,n))
S0=set(m for m in range(0,72) if m==0 or practical(2*m))
T=[0]+[(p-1)//2 for p in range(3,400,2) if isprime(p)]
sun1=[0,26,74,123,251,2714,3707,4047]
sun2=[1,2,3,8,11,26,42,56,74,123,139,161,203,314,363,1003]
def ind(vals,coef):
    a=np.zeros(L+1,dtype=np.int64)
    for v in vals:
        w=coef*v*v
        if w<=L: a[w]+=1
    return a
def conv(a,b): return np.convolve(a,b)[:L+1]
def lists(S):
    Sl=sorted(S); t4=ind([t*t for t in T if t**4<=L],1)  # t^4 = (t^2)^2
    x=ind(Sl,1); y=ind(Sl,2); z=ind(Sl,3); s2=ind(T,2); u=ind([e for e in Sl if e>0],1)
    a1=conv(conv(conv(t4,x),y),z); a2=conv(conv(conv(t4,s2),u),z)
    return [n for n in range(0,L+1) if a1[n]==1],[n for n in range(1,L+1) if a2[n]==1]
l1,l2=lists(S0); print("as defined:",l1,l2)
for e in range(0,72):
    S=set(S0); S.symmetric_difference_update({e}); m1,m2=lists(S)
    if m1==sun1 or m2==sun2: print("toggle",e,"in S" if e in S0 else "not in S","->",m1==sun1,m2==sun2)
