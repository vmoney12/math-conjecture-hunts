# Try refinements of the matching construction at a=4000, d=1000:
# classes A1 (a1), A2 (a-a1), D1 (d1), D2 (d2), P (2p, matched), S (s isolated), W (one vertex adjacent to A1 only)
import numpy as np
def lam_m(a1,a2,d1,d2,p,s,w):
    # quotient rows: A1,A2,D1,D2,P,S,W ; columns counts
    Q=np.array([[0,0,d1,d2,2*p,s,w],
                [0,0,d1,d2,2*p,s,0],
                [a1,a2,0,d2,0,0,0],
                [a1,a2,d1,0,0,0,0],
                [a1,a2,0,0,1,0,0],
                [a1,a2,0,0,0,0,0],
                [a1,0,0,0,0,0,0]],dtype=float)
    L=max(np.linalg.eigvals(Q).real)
    a=a1+a2
    m=a*(d1+d2+2*p+s)+d1*d2+p+w*a1
    f=a*(a-1)//2+d1*(d1-1)//2+d2*(d2-1)//2
    return L,m,f
def coef(*x):
    L,m,f=lam_m(*x); return (f-m/9)/np.sqrt(m), L*L-m
a,d=4000,1000; St=4*a+2*d-1
# baseline: max p
def maxp(d1,d2,St,a1=0,w=0):
    lo,hi=0,St//2
    if coef(a1,a-a1,d1,d2,0,St,w)[1]<=0: return None
    while lo<hi:
        mid=(lo+hi+1)//2
        if coef(a1,a-a1,d1,d2,mid,St-2*mid,w)[1]>0: lo=mid
        else: hi=mid-1
    return lo
p=maxp(d,d,St); print('baseline p',p,coef(0,a,d,d,p,St-2*p,0))
# refinement 1: fewer K2 plus a partial vertex W adjacent to a1 vertices of A
best=None
for p2 in range(p, max(p-40,0), -2):
    lo,hi=0,a
    while lo<hi:
        mid=(lo+hi+1)//2
        c,sl=coef(mid,a-mid,d,d,p2,St-2*p2,1)
        if sl>0: lo=mid
        else: hi=mid-1
    c,sl=coef(lo,a-lo,d,d,p2,St-2*p2,1)
    if best is None or c<best[0]: best=(c,p2,lo,sl)
print('with partial vertex: best',best)
# refinement 2: asymmetric D with matching
for (d1,d2,St2) in [(d,d+1,4*a+2*d),(d-1,d+1,St),(d,d+1,St+1-1)]:
    q=maxp(d1,d2,St2)
    if q is None: print(d1,d2,St2,'infeasible'); continue
    print('d1,d2,Stot',d1,d2,St2,'p',q,coef(0,a,d1,d2,q,St2-2*q,0))
# refinement 3: different d near a/4 with drop 1
for dd in [d-2,d-1,d+1,d+2]:
    St3=4*a+2*dd-1; q=maxp(dd,dd,St3); print('d',dd,'p',q,coef(0,a,dd,dd,q,St3-2*q,0))
