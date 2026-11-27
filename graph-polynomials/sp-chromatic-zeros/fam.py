# Families h_{k,l}(y) = f(f(y^k)^l): k parallel copies, then l in series. Iterate from the edge y=0.
# Escape (|y|>1 or |f(y)|>1 at some step) means zeros of series-parallel graphs accumulate at q.
import numpy as np, sys
def esc(q,k,l,N=4000):
    y=0j
    for n in range(N):
        x=1+q/(y**k-1)
        if abs(x)>1+1e-12: return n
        x=x**l
        y=1+q/(x-1)
        if abs(y)>1+1e-12: return n
    return -1
# grid of q inside the disk |q-1|<5/27 near 32/27, plus on circle radius r at small angles
R=5/27
res=[]
for rho in [0.184,0.183,0.18,0.175,0.17,0.16,0.15,0.12,0.1]:
    for th in np.linspace(0,np.pi,61):
        q=1+rho*np.exp(1j*th)
        for k in range(1,9):
            for l in range(1,9):
                if k==1 and l==1: continue
                e=esc(q,k,l,1500)
                if e>=0: res.append((rho,round(th/np.pi,4),k,l,e))
print(len(res)); print(res[:40])
