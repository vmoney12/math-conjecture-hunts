# Independent check: count n = (B1^a*B2^b)^2 + c(3c+1)/2 + d(7d+r)/2, a,b>=0, c,d integers.
# Enumerate d over integers, test the pentagonal part via 24m+1 being a perfect square.
import sys
from math import isqrt
def powers(B1,B2,n):
    out=set(); x=1
    while x*x<=n:
        y=x
        while y*y<=n:
            out.add(y*y); y*=B2
        x*=B1
    return sorted(out)
def reps(n,B1,B2,r):
    cnt=0
    for P in powers(B1,B2,n):
        m=n-P
        K=isqrt(2*m//7)+2
        for d in range(-K,K+1):
            g=d*(7*d+r)
            assert g%2==0
            g//=2
            if g>m: continue
            t=24*(m-g)+1
            s=isqrt(t)
            if s*s==t: cnt+=1
    return cnt
B1,B2,r=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for n in map(int,sys.argv[4:]):
    print(n, [reps(k,B1,B2,r) for k in (n-1,n,n+1)])
