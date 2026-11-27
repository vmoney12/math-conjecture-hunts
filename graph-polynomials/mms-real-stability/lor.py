# Lorentzian test of X_G in k variables for a unit interval graph given by area sequence.
# coef(beta) = # proper colourings with colour-class sizes beta. Lorentzian (nonneg coeffs) needs:
# for every alpha with |alpha| = n-2, Hessian H_ij = (alpha+e_i+e_j)! c(alpha+e_i+e_j) has <= 1 positive eigenvalue.
import sys, itertools, numpy as np
from math import factorial
from functools import lru_cache
def graph(area):
    n=len(area); adj=[0]*n
    for i,a in enumerate(area):
        for j in range(i-a,i): adj[i]|=1<<j; adj[j]|=1<<i
    return n,adj
def stable_sets(n,adj):
    return [S for S in range(1<<n) if all(not (S>>v&1 and adj[v]&S) for v in range(n))]
def run(area,k):
    n,adj=graph(area); ST=stable_sets(n,adj); full=(1<<n)-1
    bysize={}
    for S in ST: bysize.setdefault(bin(S).count('1'),[]).append(S)
    @lru_cache(None)
    def cnt(U,beta):  # ordered disjoint stable sets of sizes beta covering U
        if not beta: return 1 if U==0 else 0
        b=beta[0]; tot=0
        for S in bysize.get(b,[]):
            if S&~U==0: tot+=cnt(U&~S,beta[1:])
        return tot
    def coef(beta): return cnt(full,tuple(beta))
    worst=None; bad=0; tested=0
    for alpha in itertools.combinations_with_replacement(range(k),n-2):
        al=[0]*k
        for i in alpha: al[i]+=1
        H=np.zeros((k,k))
        for i in range(k):
            for j in range(k):
                g=al[:]; g[i]+=1; g[j]+=1
                H[i,j]=np.prod([factorial(x) for x in g])*coef(g)
        if not H.any(): continue
        tested+=1
        ev=np.linalg.eigvalsh(H); npos=sum(ev>1e-9*max(1,abs(ev).max()))
        if npos>1:
            bad+=1
            if worst is None: worst=(al,ev)
    return tested,bad,worst
area=list(map(int,sys.argv[1])); k=int(sys.argv[2])
print(area,'k',k,run(area,k))
