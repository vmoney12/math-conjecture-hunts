import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import differential_evolution
from approx import H, score, soft
AL=np.concatenate([np.linspace(1e-5,0.002,40),np.linspace(0.002,0.998,400),np.linspace(0.998,1-1e-6,40)])
def params(x):
    K=int(10**x[0]); t=max(1,int(10**x[1])); r=max(2,int(10**x[2])); pb=int(10**x[3]); M=pb+max(1,int(10**x[4]))
    return M,[(('KC',max(6,K)),0),(('MP',r,t),pb)]
def g_of(x):
    M,mods=params(x); h,T=H(AL,M,mods); return h/T
def sc(g):
    # need 5 roots: h(0)<0 and h(1)>0 known; pattern +,-,+,- inside
    if not np.all(np.isfinite(g)): return -1
    return soft(g)
def f(x): return -sc(g_of(x))
E=float(sys.argv[1]); seed=int(sys.argv[2])
b=[(0.6*E,E),(0,0.6*E),(0,E),(0,0.8*E),(0,0.9*E)]
x0=np.array([E,0.3078*E,(0.9445-0.3078)*E,0.455*E,0.7791*E])
x0=np.minimum(np.maximum(x0,[lo for lo,hi in b]),[hi for lo,hi in b])
r=differential_evolution(f,b,seed=seed,maxiter=300,popsize=25,tol=1e-12,polish=True,x0=x0)
M,mods=params(r.x); g=g_of(r.x); sg=np.sign(g); ch=np.nonzero(sg[1:]!=sg[:-1])[0]
print('E',E,'score %.3e'%-r.fun,'x',np.round(r.x,3),M,mods,'roots~',np.round(AL[ch],5),flush=True)
