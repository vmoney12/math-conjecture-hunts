# A254629 independent: direct sets
import sys
from math import isqrt
M=int(sys.argv[1])
fs=[lambda z:z*(4*z+1),lambda z:3*z*z+z,lambda z:(7*z*z+3*z)//2,lambda z:(9*z*z-z)//2,lambda z:(11*z*z-7*z)//2,lambda z:(15*z*z-7*z)//2,lambda z:(15*z*z-11*z)//2]
pairs=[0]*(M+1)
for x in range(isqrt(M)+1):
    y=0
    while x*x+y*(y+1)<=M: pairs[x*x+y*(y+1)]+=1; y+=1
for t,f in enumerate(fs):
    a=[0]*(M+1); z=0
    while f(z)<=M:
        v=f(z)
        for m in range(0,M-v+1):
            if pairs[m]: a[m+v]+=pairs[m]
        z+=1
    if t==0: print("a(0..39):",*a[:40]); print("a(n)=1:",[n for n in range(M+1) if a[n]==1])
    print(t,"zeros:",[n for n in range(M+1) if a[n]==0][:10])
