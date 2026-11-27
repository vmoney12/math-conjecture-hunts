# Independent check: count representations n = (2^a*9^b)^2 + c(4c+1) + d(3d+1)/2, a,b>=0, c,d integers.
import sys
from math import isqrt
def reps(n, B=9, f=lambda c: c*(4*c+1)):
    P=set(); x=1
    while x*x<=n:
        y=x
        while y*y<=n: P.add(y*y); y*=B
        x*=2
    out=[]
    for p in sorted(P):
        m=n-p
        c=0
        # c ranges over integers with f(c) <= m; f(c) >= 4c^2 - |c|, so |c| <= isqrt(m)+1 suffices
        K=isqrt(m)+2
        for c in range(-K,K+1):
            fc=f(c)
            if fc<0 or fc>m: continue
            r=m-fc; t=24*r+1; s=isqrt(t)
            if s*s==t:
                d=(s-1)//6 if (s-1)%6==0 else -((s+1)//6)
                assert d*(3*d+1)//2==r
                out.append((p,c,d))
    return out
for n in map(int, sys.argv[1:]):
    r=reps(n); print(n, len(r), r[:3])
