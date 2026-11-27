# A272332 independent check: a(n) = #{(w,x,y,z): w>0, x,y,z>=0, n = w^2+x^2+y^2+z^2, 36x^2y+12y^2z+z^2x a square}
import sys
from math import isqrt
M=int(sys.argv[1])
cnt=[0]*(M+1)
r=isqrt(M)
for x in range(r+1):
    for y in range(isqrt(M-x*x)+1):
        for z in range(isqrt(M-x*x-y*y)+1):
            E=36*x*x*y+12*y*y*z+z*z*x
            q=isqrt(E)
            if q*q==E: cnt[x*x+y*y+z*z]+=1
a=[0]*(M+1)
for s in range(M+1):
    if cnt[s]:
        w=1
        while s+w*w<=M: a[s+w*w]+=cnt[s]; w+=1
print("a(1..40):",*a[1:41])
print("zeros:",[n for n in range(1,M+1) if a[n]==0][:20])
print("ones:",[n for n in range(1,M+1) if a[n]==1])
