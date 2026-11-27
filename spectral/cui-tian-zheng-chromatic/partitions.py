# All partitions of n into r parts, n<=40: matrix spectral radius of D_alpha(K_{n_1..n_r}) vs secular equation; balanced partition is the unique minimizer
import numpy as np
from scipy.optimize import brentq
def parts(n,r,mx=None):
    if mx is None: mx=n
    if r==1:
        if 1<=n<=mx: yield (n,)
        return
    for a in range(min(n-r+1,mx),0,-1):
        for p in parts(n-a,r-1,a): yield (a,)+p
def mat_rho(p,a):
    n=sum(p); lab=np.repeat(np.arange(len(p)),p)
    D=np.where(lab[:,None]==lab[None,:],2.0,1.0); np.fill_diagonal(D,0)
    return np.linalg.eigvalsh(a*np.diag(D.sum(1))+(1-a)*D)[-1]
def sec_rho(p,a):
    n=sum(p); c=1/(1-a); m=max(p)
    f=lambda mu: sum(x/(mu-x) for x in p)-c
    mu=brentq(f,m+1e-12,m+10*n+10); return a*n-2+mu
alphas=[0,0.2,0.5,0.66,0.7,0.8,0.9,0.95,0.99,0.999]
maxerr=0; cases=0; bad=0
for n in range(4,41):
    for r in range(3,n):
        P=list(parts(n,r))
        for a in alphas:
            vals=[]
            for p in P:
                s=sec_rho(p,a)
                if n<=24:
                    m=mat_rho(p,a); maxerr=max(maxerr,abs(m-s)/m)
                vals.append((s,p))
            vals.sort(); cases+=1
            bal=tuple(sorted([n//r+1]*(n%r)+[n//r]*(r-n%r),reverse=True))
            if vals[0][1]!=bal or (len(vals)>1 and vals[1][0]-vals[0][0]<1e-12): bad+=1; print("BAD",n,r,a,vals[:2])
print("cases",cases,"bad",bad,"max rel err matrix vs secular (n<=24)",maxerr)
