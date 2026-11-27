# G = I_a join (K_{d1,d2} u sK_1). f = C(a,2)+C(d1,2)+C(d2,2), m = a(d1+d2+s)+d1 d2.
# Find real threshold s* where lambda^2 = m, then best integer s = ceil(s*)-1.
import numpy as np
from mpmath import mp, mpf, sqrt, findroot, polyroots
mp.dps=50
def lam(a,d1,d2,s):
    Q=np.array([[0,d1,d2,s],[a,0,d2,0],[a,d1,0,0],[a,0,0,0]],dtype=float)
    return max(np.linalg.eigvals(Q).real)
def gap(a,d1,d2,s):
    m=a*(d1+d2+s)+d1*d2
    return lam(a,d1,d2,s)**2-m
def thr(a,d1,d2):
    lo,hi=0.0,10.0*(a+d1+d2)
    for _ in range(200):
        mid=(lo+hi)/2
        if gap(a,d1,d2,mid)>0: lo=mid
        else: hi=mid
    return lo
for a in [400,401,402,403,404,1000,1001,1002,1003]:
  for (d1,d2) in [(a//4,a//4),(a//4,a//4+1),(a//4-1,a//4+1),(a//4,a//4+2)]:
    t=thr(a,d1,d2)
    print(a,d1,d2,'s*=%.6f'%t,'4a+d1+d2=%d'%(4*a+d1+d2))
