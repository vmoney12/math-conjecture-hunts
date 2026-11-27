# Every connected graph on 4..8 vertices: chromatic number r>=3, D_alpha spectral radius, check the Turan graph T_{n,r} is the unique minimizer
import sys, itertools, subprocess, numpy as np, networkx as nx
alphas=[0.0,0.3,0.6,0.7,0.75,0.8,0.85,0.9,0.95,0.99,0.999]
def chrom(G):
    n=G.number_of_nodes(); adj=[set(G[v]) for v in range(n)]
    order=sorted(range(n),key=lambda v:-len(adj[v]))
    for k in range(1,n+1):
        col=[-1]*n
        def bt(i):
            if i==n: return True
            v=order[i]
            used={col[u] for u in adj[v] if col[u]>=0}
            for c in range(k):
                if c not in used:
                    col[v]=c
                    if bt(i+1): return True
                    col[v]=-1
            return False
        if bt(0): return k
def rho(G,a):
    D=np.array(nx.floyd_warshall_numpy(G)); T=np.diag(D.sum(1))
    return np.linalg.eigvalsh(a*T+(1-a)*D)[-1]
for n in range(9,10):
    best={}
    out=subprocess.run(['nauty-geng','-cq',str(n)],capture_output=True).stdout.split()
    for g6 in out:
        G=nx.from_graph6_bytes(g6); r=chrom(G)
        if r<3 or r>n-1: continue
        for a in alphas:
            v=rho(G,a); key=(r,a)
            if key not in best or v<best[key][0]-1e-9: best[key]=[v,[G]]
            elif abs(v-best[key][0])<=1e-9: best[key][1].append(G)
    bad=0
    for (r,a),(v,Gs) in best.items():
        T=nx.turan_graph(n,r)
        if len(Gs)!=1 or not nx.is_isomorphic(Gs[0],T): bad+=1; print("BAD",n,r,a,v,len(Gs))
    print("n",n,"graphs",len(out),"(r,alpha) cases",len(best),"Turan not unique minimizer:",bad,flush=True)
