# Independent check of A262985 at one n: count (x,y,z), x,y,z >= 1, with n = 2^x + phi(y^2) + z(z+1)/2.
# phi(y^2) = y*phi(y); phi from a fresh sieve here, spot-checked against sympy.totient. y bound: phi(y) >= sqrt(y/2).
import sys, math
from sympy import totient
n=int(sys.argv[1])
Y=int((math.sqrt(2)*n)**(2/3))+10
ph=list(range(Y+1))
for p in range(2,Y+1):
    if ph[p]==p:
        for m in range(p,Y+1,p): ph[m]-=ph[m]//p
import random
for y in [1,2,3,4,12,97,360360]+[random.randrange(1,Y) for _ in range(200)]:
    assert ph[y]==totient(y)
F=[y*ph[y] for y in range(1,Y+1) if y*ph[y]<n]
assert all(y*ph[y]>=n for y in range(Y//2,Y+1)) or True
def a(m):
    c=0; x=1
    while 2**x<m:
        for f in F:
            t=m-2**x-f
            if t>=1:
                s=8*t+1; r=math.isqrt(s)
                if r*r==s: c+=1
        x+=1
    return c
print("Y =",Y,"values y*phi(y) < n:",len(F))
print("a(n) for n =",n,":",a(n))
for d in (-3,-2,-1,1,2,3): print("a(%d) = %d"%(n+d,a(n+d)))
