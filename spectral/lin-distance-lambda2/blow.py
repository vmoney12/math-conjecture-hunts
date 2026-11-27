# sup over weights alpha of lambda2( S (D_H+2I) S ), S=diag(sqrt(alpha)), for connected H.
# lambda2(D(G)) = n*c - 2 for the blow-up G of H with part sizes n*alpha (independent parts).
import sys, numpy as np, networkx as nx
rng=np.random.default_rng(1)
def lam2(M,al):
    s=np.sqrt(al); W=s[:,None]*M*s[None,:]
    w,V=np.linalg.eigh(W); return w[-2],V[:,-2]
def opt(M,h,starts=12,iters=400):
    best=-1e9;besta=None
    for st in range(starts):
        al=rng.dirichlet(np.ones(h)*0.7)
        al=np.maximum(al,1e-9); al/=al.sum()
        eta=0.5
        lam,u=lam2(M,al)
        for it in range(iters):
            g=lam*u**2/al
            g=np.clip(g,-50,50)
            new=al*np.exp(eta*(g-np.dot(al,g)))
            new=np.maximum(new,1e-12); new/=new.sum()
            l2,u2=lam2(M,new)
            if l2>=lam-1e-15: al,lam,u=new,l2,u2; eta=min(eta*1.2,5)
            else: eta*=0.5
            if eta<1e-8: break
        if lam>best: best=lam;besta=al.copy()
    return best,besta
for line in sys.stdin:
    g6=line.strip()
    if not g6: continue
    G=nx.from_graph6_bytes(g6.encode()); h=G.number_of_nodes()
    D=np.array(nx.floyd_warshall_numpy(G)); M=D+2*np.eye(h)
    c,al=opt(M,h)
    print(g6,h,nx.diameter(G),"%.9f"%c," ".join("%.4f"%x for x in al))
