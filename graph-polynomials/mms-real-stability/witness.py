# Smallest integer witness for non-stability of X_{P7} in 3 variables.
# f_{p,q}(t) = X_{P7}(p+t, q+t, t); a non-real root t0 (Im t0 > 0 after conjugating) gives the zero
# z = (p+t0, q+t0, t0) with all three imaginary parts equal to Im t0 > 0.
import itertools, sys
import numpy as np
exec(open('/home/user/gp/src/mms/rrexact.py').read())
n=7
# monomial coefficients of X_{P7}(x1,x2,x3): count proper colourings by colour-class sizes
from collections import Counter
mono=Counter()
for col in itertools.product(range(3),repeat=n):
    if all(col[i]!=col[i+1] for i in range(n-1)):
        mono[tuple(col.count(c) for c in range(3))]+=1
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def polypow(a,e):
    r=[1]
    for _ in range(e): r=polymul(r,a)
    return r
def f(p,q):
    tot=[0]*(n+1)
    for (e1,e2,e3),c in mono.items():
        pr=polymul(polymul(polypow([p,1],e1),polypow([q,1],e2)),polypow([0,1],e3))
        for i,x in enumerate(pr): tot[i]+=c*x
    return tot
best=None
R=int(sys.argv[1])
for m in range(1,R+1):
    for p in range(-m,m+1):
        for q in range(-m,m+1):
            if max(abs(p),abs(q))!=m: continue
            c=f(p,q)
            if not exact_rr(c):
                best=(p,q,c); break
        if best: break
    if best: break
print('monomial expansion (exponent triple: count):',dict(sorted(mono.items())))
if best:
    p,q,c=best
    print('witness p,q =',p,q); print('f(t) ascending coeffs:',c)
    r=np.roots(c[::-1]); print('roots:',r)
