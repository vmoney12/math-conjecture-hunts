# First-order coefficient c(T) with 1 - R2(T) ~ c/n, for metric trees given by a skeleton (nodes, segments); path c = 6.
import numpy as np, sys
from scipy.optimize import minimize
from collections import deque
def build(skel_edges, lens, total=1200):
    lens=np.abs(lens)+1e-9; lens=lens/lens.sum()*total
    L=[max(1,int(round(l))) for l in lens]
    adj={}; nid=[0]
    nodes={}
    def node(a):
        if a not in nodes: nodes[a]=nid[0]; adj[nid[0]]=[]; nid[0]+=1
        return nodes[a]
    for (a,b),l in zip(skel_edges,L):
        u=node(a); prev=u
        for i in range(l-1):
            v=nid[0]; adj[v]=[]; nid[0]+=1; adj[prev].append(v); adj[v].append(prev); prev=v
        w=node(b); adj[prev].append(w); adj[w].append(prev)
    return adj, nid[0]
def D(adj,n,s):
    dist=[-1]*n; dist[s]=0; q=deque([s]); t=0
    while q:
        x=q.popleft(); t+=dist[x]
        for y in adj[x]:
            if dist[y]<0: dist[y]=dist[x]+1; q.append(y)
    return t
def Wtree(adj,n):
    # sum over edges of s(n-s)
    par=[-1]*n; order=[0]; seen=[False]*n; seen[0]=True
    for x in order:
        for y in adj[x]:
            if not seen[y]: seen[y]=True; par[y]=x; order.append(y)
    sz=[1]*n; W=0
    for x in reversed(order[1:]): sz[par[x]]+=sz[x]; W+=sz[x]*(n-sz[x])
    return W
def coef(skel, lens):
    adj,n=build(skel,lens); Nn=0
    for v in adj:
        d=len(adj[v])
        if d==1: Nn+=D(adj,n,v)
        elif d>2: Nn-=(d*(d-1)//2-1)*D(adj,n,v)
    return n*Nn/Wtree(adj,n)
tops={
 'spider3':[('c','a'),('c','b'),('c','d')],
 'H33 (two degree-3)':[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2')],
 '43 (deg-4 A, deg-3 B)':[('A','a1'),('A','a2'),('A','a3'),('A','B'),('B','b1'),('B','b2')],
 '343 caterpillar':[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('B','C'),('C','c1'),('C','c2')],
 '4 with two deg-3 (star of H)':[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('A','C'),('C','c1'),('C','c2')],
 '44':[('A','a1'),('A','a2'),('A','a3'),('A','B'),('B','b1'),('B','b2'),('B','b3')],
 '333 caterpillar':[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','C'),('C','c1'),('C','c2')],
 '3-star of 3 (Y of Ys)':[('A','B'),('A','C'),('A','E'),('B','b1'),('B','b2'),('C','c1'),('C','c2'),('E','e1'),('E','e2')],
}
rng=np.random.default_rng(0)
for name,sk in tops.items():
    best=None
    for t in range(8):
        r=minimize(lambda z:-coef(sk,z), rng.random(len(sk))+0.2, method='Nelder-Mead',options={'maxiter':400,'xatol':1e-3,'fatol':1e-5})
        if best is None or r.fun<best.fun: best=r
    z=np.abs(best.x); print('%-30s c = %.4f  lengths %s'%(name,-best.fun,np.round(z/z.sum(),3)),flush=True)
