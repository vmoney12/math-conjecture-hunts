import numpy as np, sys
from scipy.optimize import differential_evolution
# modules X_0 (KC, size N), X_1..X_k (MP, size N^b_i, part size N^tau_i) at distances N^lam_i from X_0 along a path of length N^mu
def lines(b,tau,lam,mu):
    k=len(b); pos=[(2,0)]; neg=[]
    for i in range(k):
        pos.append((2*b[i],2*tau[i])); pos.append((b[i],1))
        neg.append((1+b[i],lam[i])); neg.append((b[i]+mu,mu))
        for j in range(i+1,k): neg.append((b[i]+b[j],max(lam[i],lam[j])))
    mx=max(list(b)+[mu])
    pos.append((1,mx)); pos.append((mu,1+mx))
    neg.append((1+mu,mu)); neg.append((2*mu,mu))
    return pos,neg
def gap(L,s):
    pos,neg=L; return max(p+q*s for p,q in pos)-max(p+q*s for p,q in neg)
def make(k):
    def obj(v):
        b=v[0:k]; tau=v[k:2*k]; lam=v[2*k:3*k]; mu=v[3*k]; s=np.sort(v[3*k+1:])
        if np.any(tau>b) or np.any(lam>mu): return 1
        L=lines(b,tau,lam,mu)
        g=[(1 if i%2==0 else -1)*gap(L,x) for i,x in enumerate(s)]
        return -min(g)
    return obj
k=int(sys.argv[1]); npts=2*k+2
bounds=[(0.2,1)]*k+[(0,1)]*k+[(0,1)]*k+[(0,1)]+[(0.001,0.999)]*npts
best=None
for seed in range(4):
    r=differential_evolution(make(k),bounds,seed=seed,maxiter=4000,popsize=40,tol=1e-12,polish=True)
    if best is None or r.fun<best.fun: best=r
v=best.x
print('k',k,'delta',-best.fun); print('b',np.round(v[0:k],4),'tau',np.round(v[k:2*k],4),'lam',np.round(v[2*k:3*k],4),'mu',round(v[3*k],4),'pts',np.round(np.sort(v[3*k+1:]),3))
