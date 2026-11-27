# max over z with sum z = 0 of z^T (D+2I) z / ||z||_1^2 ; lemma says <= 1/2
import sys, numpy as np, networkx as nx
rng=np.random.default_rng(2)
def f(M,z): return z@M@z/np.abs(z).sum()**2
def opt(M,h,starts=40,iters=600):
    best=-1e9;bz=None
    for st in range(starts):
        z=rng.standard_normal(h)
        if st%3==0: z=rng.standard_normal(h)*(rng.random(h)<0.6)
        z-=z.mean(); 
        if np.abs(z).sum()<1e-9: continue
        z/=np.abs(z).sum(); val=f(M,z); eta=0.2
        for it in range(iters):
            g=2*M@z-2*val*np.sign(z); g-=g.mean()
            nz=z+eta*g; nz-=nz.mean(); s=np.abs(nz).sum()
            if s<1e-12: eta*=0.5; continue
            nz/=s; nv=f(M,nz)
            if nv>=val-1e-15: z,val=nz,nv; eta=min(eta*1.3,10)
            else: eta*=0.5
            if eta<1e-10: break
        if val>best: best=val;bz=z.copy()
    return best,bz
for line in sys.stdin:
    g6=line.strip()
    if not g6: continue
    G=nx.from_graph6_bytes(g6.encode()); h=G.number_of_nodes()
    M=np.array(nx.floyd_warshall_numpy(G))+2*np.eye(h)
    c,z=opt(M,h)
    print(g6,h,nx.diameter(G),"%.9f"%c," ".join("%.4f"%x for x in z))
