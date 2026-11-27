import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[2]))
r=int(sys.argv[1])
def q(B,p):
    d=B@p
    S=np.sqrt(p)
    # symmetric similar form: D + diag(sqrt p) B diag(sqrt p)
    M=np.diag(d)+S[:,None]*B*S[None,:]
    return np.linalg.eigvalsh(M)[-1]
iu=np.triu_indices(r)
def unpack(x):
    x=np.clip(x,-30,30)
    p=np.exp(x[:r]);p/=p.sum()
    c=1/(1+np.exp(-x[r:]))
    B=np.zeros((r,r));B[iu]=c;B=B+B.T-np.diag(np.diag(B))
    return B,p
def f(x):
    B,p=unpack(x)
    try: return -q(B,p)*q(1-B,p)
    except Exception: return 0.0
best=0
for rep in range(int(sys.argv[3])):
    x0=rng.normal(size=r+len(iu[0]))*2
    res=minimize(f,x0,method='L-BFGS-B')
    res=minimize(f,res.x,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-12,'fatol':1e-14})
    if -res.fun>best:
        best=-res.fun;B,p=unpack(res.x)
print('r',r,'best',best,'f*',2.150487998211991,'diff',best-2.150487998211991)
np.set_printoptions(precision=4,suppress=True);print(B);print(p)
