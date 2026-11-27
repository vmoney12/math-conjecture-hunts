# A275298 independent: n = w^3 + x^2 + y^2 + z^2, x - w a square, y <= z, z > w (all >= 0)
import sys
from math import isqrt
M=int(sys.argv[1]); a=[0]*(M+1)
w=0
while w**3<=M:
    t=0
    while True:
        x=w+t*t; s=w**3+x*x
        if s>M: break
        z=w+1
        while s+z*z<=M:
            for y in range(0,min(z,isqrt(M-s-z*z))+1): a[s+y*y+z*z]+=1
            z+=1
        t+=1
    w+=1
print("a(1..40):",*a[1:41]); print("zeros:",[n for n in range(1,M+1) if a[n]==0][:20]); print("ones:",[n for n in range(1,M+1) if a[n]==1])
