import numpy as np
from scipy.optimize import differential_evolution
def lines(x):
    b,tau,lam,mu=x
    mx=max(b,mu)
    pos=[(2,0),(2*b,2*tau),(b,1),(1,mx),(mu,1+mx)]
    neg=[(1+b,lam),(1+mu,mu),(b+mu,mu),(2*mu,mu)]
    return pos,neg
def gap(x,s):
    pos,neg=lines(x)
    P=max(p+q*s for p,q in pos); N=max(p+q*s for p,q in neg); return P-N
def obj(v):
    b,tau,lam,mu,s0,s1,s2,s3=v
    if not (tau<=b and lam<=mu and s0<s1<s2<s3<1): return 1
    x=(b,tau,lam,mu)
    g=[gap(x,s0),-gap(x,s1),gap(x,s2),-gap(x,s3)]
    return -min(g)
bounds=[(0.3,1),(0,1),(0,1),(0,1),(0.01,1),(0.01,1),(0.01,1),(0.01,1)]
best=None
for seed in range(6):
    r=differential_evolution(obj,bounds,seed=seed,maxiter=3000,tol=1e-10,polish=True)
    if best is None or r.fun<best.fun: best=r
print('delta',-best.fun); print('b tau lam mu s0..s3',np.round(best.x,4))
