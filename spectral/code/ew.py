# Weighted blow-up relaxation.  For H and weights w (sum 1), M = W^1/2 A W^1/2.
# EW  (Elphick-Wocjan): s+(M) <= (1-1/omega)^2
# BN  (Bollobas-Nikiforov): l1^2+l2^2 <= (1-1/omega) w'Aw
# ELW (Elphick-Linz-Wocjan): sum_{i<=min(n+,omega)} l_i^2 <= (1-1/omega) w'Aw
import sys, numpy as np, networkx as nx
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def omega(G): return max(len(c) for c in nx.find_cliques(G))
def scores(A,w,om):
    s=np.sqrt(w); M=A*s[:,None]*s[None,:]; ev=np.sort(np.linalg.eigvalsh(M))[::-1]
    pos=ev[ev>1e-12]; q=w@A@w
    ew=(pos**2).sum()-(1-1/om)**2
    bn=ev[0]**2+max(ev[1],0)**2-(1-1/om)*q
    l=min(len(pos),om); elw=(ev[:l]**2).sum()-(1-1/om)*q
    return ew,bn,elw
def sm(z):
    z=np.clip(z,-50,50); e=np.exp(z-z.max()); return e/e.sum()
best={'ew':(-9,None),'bn':(-9,None),'elw':(-9,None)}
nmax=int(sys.argv[1])
for g6 in sys.stdin:
    G=nx.from_graph6_bytes(g6.strip().encode()); n=G.number_of_nodes(); om=omega(G)
    if om<3: continue
    A=nx.to_numpy_array(G)
    for k,idx in (('ew',0),('bn',1),('elw',2)):
        f=lambda z: -scores(A,sm(z),om)[idx]
        for r in range(4):
            z0=rng.normal(size=n)*(0.1 if r==0 else 1.0)
            res=minimize(f,z0,method='Nelder-Mead',options={'maxiter':400*n,'xatol':1e-9,'fatol':1e-12})
            v=-res.fun
            if v>best[k][0]:
                w=sm(res.x); best[k]=(v,g6.strip(),np.round(w,4).tolist(),om)
for k in best: print(k,best[k])
