"""Simulated annealing / local search over graph classes to minimise a slack function.
slack(A) takes a boolean adjacency matrix (numpy) and returns a float (negative = counterexample)."""
import numpy as np, random, math
from scipy.sparse.csgraph import shortest_path, connected_components
def degs(A): return A.sum(1)
def edges(A):
    i,j=np.nonzero(np.triu(A,1)); return i,j
def connected(A): return connected_components(A,directed=False)[0]==1
def dist(A): return shortest_path(A.astype(np.int8),unweighted=True,directed=False)
def eidx(A,f):
    d=degs(A).astype(float); i,j=edges(A); return f(d[i],d[j]).sum()
def random_tree(n,maxd=None):
    while True:
        A=np.zeros((n,n),bool); ok=True
        for v in range(1,n):
            cand=[u for u in range(v) if maxd is None or A[u].sum()<maxd]
            u=random.choice(cand); A[u,v]=A[v,u]=True
        return A
def tree_move(A,maxd=None):
    n=len(A); B=A.copy(); i,j=edges(B); k=random.randrange(len(i)); u,v=i[k],j[k]
    B[u,v]=B[v,u]=False
    lab=connected_components(B,directed=False)[1]
    S=np.nonzero(lab==lab[u])[0]; T=np.nonzero(lab!=lab[u])[0]
    for _ in range(50):
        x=random.choice(S); y=random.choice(T)
        if maxd is None or (B[x].sum()<maxd and B[y].sum()<maxd): B[x,y]=B[y,x]=True; return B
    return A
def graph_move(A,maxd=None,keep_m=False,min_deg=None):
    n=len(A)
    for _ in range(100):
        B=A.copy()
        if keep_m:
            i,j=edges(B); k=random.randrange(len(i)); B[i[k],j[k]]=B[j[k],i[k]]=False
            ni,nj=np.nonzero(np.triu(~B,1)); ni,nj=ni[ni!=nj],nj[ni!=nj]
            k=random.randrange(len(ni)); B[ni[k],nj[k]]=B[nj[k],ni[k]]=True
        else:
            u,v=random.sample(range(n),2); B[u,v]=B[v,u]=not B[u,v]
        d=degs(B)
        if maxd is not None and d.max()>maxd: continue
        if min_deg is not None and d.min()<min_deg: continue
        if not connected(B): continue
        return B
    return A
def anneal(slack, init, move, iters=20000, T0=0.5, T1=0.001, restarts=1, log_every=0, seed=None):
    best=None; bs=float('inf')
    rng=random.Random(seed)
    for r in range(restarts):
        A=init(); s=slack(A)
        for t in range(iters):
            T=T0*(T1/T0)**(t/iters)
            B=move(A); sb=slack(B)
            if sb<=s or rng.random()<math.exp(-(sb-s)/T): A,s=B,sb
            if s<bs: bs,best=s,A.copy()
            if bs< -1e-9: return bs,best
        if log_every: print('restart',r,'best',bs)
    return bs,best
def to_g6(A):
    import networkx as nx
    return nx.to_graph6_bytes(nx.from_numpy_array(A.astype(int)),header=False).decode().strip()
