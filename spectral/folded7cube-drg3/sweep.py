# Almost-bipartite DRG, diameter 3: array {k, k-1, k-c2; 1, c2, c3}, a1=a2=0, a3=k-c3>=1.
from fractions import Fraction as F
import numpy as np, sys, itertools
def feas(k,c2,c3):
    b=[k,k-1,k-c2]; c=[1,c2,c3]
    k2n=k*(k-1)
    if k2n%c2: return None
    k2=k2n//c2
    if (k2*(k-c2))%c3: return None
    k3=k2*(k-c2)//c3; a3=k-c3
    n=1+k+k2+k3
    if (n*k)%2 or (k3*a3)%2: return None
    T=np.array([[0,k,0,0],[1,0,k-1,0],[0,c2,0,k-c2],[0,0,c3,a3]],float)
    ev=np.sort(np.linalg.eigvals(T).real)[::-1]
    # multiplicities via Biggs: m = n / sum_i k_i u_i^2 with standard sequence u
    ks=[1,k,k2,k3]; mult=[]
    for th in ev:
        u0=1; u1=th/k; u2=(th*u1-1*u0)/(k-1)  # c1 u0 + a1 u1 + b1 u2 = th u1, a1=0
        u3=(th*u2-c2*u1)/(k-c2)
        s=ks[0]*u0**2+ks[1]*u1**2+ks[2]*u2**2+ks[3]*u3**2
        mult.append(n/s)
    ok=all(abs(m-round(m))<1e-6 and round(m)>0 for m in mult)
    return n,ev,mult,ok
if __name__=="__main__":
    res=[]
    K=int(sys.argv[1])
    for k in range(3,K+1):
        for c2 in range(1,k):
            for c3 in range(c2,k):
                r=feas(k,c2,c3)
                if r is None: continue
                n,ev,mult,ok=r
                ratio=(ev[0]+ev[-1])/n
                if ok: res.append((ratio,k,c2,c3,n,[round(x,4) for x in ev],[round(m) for m in mult]))
    res.sort(reverse=True)
    print('feasible (integral) arrays found:',len(res))
    for r in res[:25]: print('%.6f'%r[0],'{%d,%d,%d;1,%d,%d}'%(r[1],r[1]-1,r[1]-r[2],r[2],r[3]),'n=%d'%r[4],r[5],r[6])
