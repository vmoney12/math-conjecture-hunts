# Independent check for A302982: count (x,y,z,w) >= 0 with n = x^2 + 5y^2 + 2^z + 3*2^w.
# Loops over z, w, then y, and tests whether the remainder is a perfect square.
import sys
from math import isqrt
def count(n):
    c=0; a=1
    while a<=n:
        b=3
        while a+b<=n:
            m=n-a-b; y=0
            while 5*y*y<=m:
                r=m-5*y*y; x=isqrt(r)
                if x*x==r: c+=1
                y+=1
            b*=2
        a*=2
    return c
print("first30:",[count(n) for n in range(1,31)])
for n in map(int,sys.argv[1:]):
    print(n,[count(k) for k in (n-1,n,n+1)])
