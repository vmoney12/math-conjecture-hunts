# A296523 independent: direct count, practical by subset sums of divisors
import sys
from math import isqrt
M=int(sys.argv[1])
def practical(n):
    reach=1
    for d in range(1,n+1):
        if n%d==0: reach|=reach<<d
    return reach&((1<<n)-1)==(1<<n)-1
pc={}
def P(q):
    if q not in pc: pc[q]=practical(q)
    return pc[q]
a=[0]*(M+1)
for x in range(1,isqrt(M)+1):
    for y in range(0,isqrt(M-x*x)+1):
        v=64*x*x+65*y*y; q=isqrt(v)
        if q*q!=v or not P(q): continue
        s=x*x+y*y
        for w in range(0,isqrt(M-s)+1):
            for z in range(0,w+1):
                if s+z*z+w*w>M: break
                a[s+z*z+w*w]+=1
print("a(1..40):",*a[1:41]); print("zeros:",[n for n in range(1,M+1) if a[n]==0][:20]); print("ones:",[n for n in range(1,M+1) if a[n]==1])
