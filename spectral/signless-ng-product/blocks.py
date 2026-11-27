import numpy as np, itertools, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
def q(B,p):
    d=B@p
    M=np.diag(d)+B*p[None,:]
    # symmetrize: similar to D^{1/2}... use eig of nonsym
    return max(np.max(np.real(np.linalg.eigvals(M))), d.max())
def val(B,p):
    return q(B,p)*q(1-B,p)
TARGET=5/18*(4+np.sqrt(14))
r=int(sys.argv[1])
best=0;bestcfg=None
idx=[(i,j) for i in range(r) for j in range(i,r)]
for bits in range(2**len(idx)):
    B=np.zeros((r,r))
    for t,(i,j) in enumerate(idx):
        if bits>>t&1: B[i,j]=B[j,i]=1
    for rep in range(6):
        x0=rng.normal(size=r)
        f=lambda x: -val(B,np.exp(x)/np.exp(x).sum())
        res=minimize(f,x0,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':4000})
        v=-res.fun
        if v>best+1e-9:
            best=v;bestcfg=(B.copy(),np.exp(res.x)/np.exp(res.x).sum())
print('r',r,'best',best,'target',TARGET,'diff',best-TARGET)
print(bestcfg[0]);print(bestcfg[1])
