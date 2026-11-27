# Direct check of A272336 conjecture (ii) and Sun's Conj. 4.10(iv) for (a,b)=(1,60):
# count all (x,y,z,w) in N^4 with x^2+y^2+z^2+w^2=n, and those with x^4+60*y^3*z a perfect square.
from math import isqrt
def sq(m): r=isqrt(m); return r*r==m
def check(n,a,b):
    reps=good=0; ex=None
    for x in range(isqrt(n)+1):
        for y in range(isqrt(n-x*x)+1):
            for z in range(isqrt(n-x*x-y*y)+1):
                r=n-x*x-y*y-z*z
                if sq(r):
                    reps+=1
                    if sq(a*x**4+b*y**3*z):
                        good+=1
                        if ex is None: ex=(x,y,z,isqrt(r))
    return reps,good,ex
for n in (39062,39063,39064,156251,156252,156253):
    print(n, "reps, good, first good:", check(n,1,60))
# all n <= 50000 that fail for (1,60), any x,y,z,w >= 0
fails=[]
for n in range(1,50001):
    ok=False
    for x in range(isqrt(n)+1):
        if ok: break
        for y in range(isqrt(n-x*x)+1):
            if ok: break
            for z in range(isqrt(n-x*x-y*y)+1):
                r=n-x*x-y*y-z*z
                if sq(r) and sq(x**4+60*y**3*z): ok=True; break
    if not ok: fails.append(n)
print("n<=50000 failing (1,60):", fails)
