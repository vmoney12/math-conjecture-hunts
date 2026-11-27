# G = I_a join (K_{d1,d2} u pK_2 u sK_1), S_tot = s + 2p.  f = C(a,2)+C(d1,2)+C(d2,2), m = a(d1+d2+S_tot)+d1 d2+p
from mpmath import mp, mpf, sqrt, matrix, eig
import numpy as np, sys
mp.dps=40
def lam(a,d1,d2,p,s):
    Q=np.array([[0,d1,d2,2*p,s],[a,0,d2,0,0],[a,d1,0,0,0],[a,0,0,1,0],[a,0,0,0,0]],dtype=float)
    l=max(np.linalg.eigvals(Q).real)
    # refine with mpmath Newton on det(xI-Q)
    Qm=matrix(Q.tolist())
    E,_=eig(Qm); return max([e.real for e in E])
def stats(a,d1,d2,p,s):
    m=a*(d1+d2+2*p+s)+d1*d2+p
    f=a*(a-1)//2+d1*(d1-1)//2+d2*(d2-1)//2
    L=lam(a,d1,d2,p,s)
    return m,f,L
def best_p(a,d1,d2,Stot):
    lo,hi=0,Stot//2   # find max p with lambda^2>m
    if not (lambda m,f,L: L*L>m)(*stats(a,d1,d2,0,Stot)): return None
    while lo<hi:
        mid=(lo+hi+1)//2
        m,f,L=stats(a,d1,d2,mid,Stot-2*mid)
        if L*L>m: lo=mid
        else: hi=mid-1
    return lo
for a in [400,1000,4000,10000]:
    d=a//4
    for drop in [1,2]:
        Stot=4*a+2*d-drop
        p=best_p(a,d,d,Stot)
        m,f,L=stats(a,d,d,p,Stot-2*p)
        m0,f0,L0=stats(a,d,d,0,Stot)
        print(a,d,'drop',drop,'p',p,'p/a=%.4f'%(p/a),'coef %.6f'%((f-m/9)/sqrt(m)),'(no K2: %.6f)'%((f0-m0/9)/sqrt(m0)),'slack %.4f'%(L*L-m),flush=True)
print('-23/81 =',-23/81)
