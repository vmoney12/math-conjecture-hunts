# Yang-Wang Conj 2.10 (arXiv 2109.00409): for G in G_n^m (one strong component G* on m vertices,
# directed trees hung at its vertices), rho_alpha(G) <= rho_alpha(G''), G'' = G* plus an out-star of
# all n-m tree vertices at v1, the max-outdegree vertex of G*.
# Search: small strong digraphs G*, hang an out-star of size t=n-m at each vertex w, compare.
import numpy as np, itertools, random
def rho(Aadj, extra, al):
    # Aadj: m x m adjacency of G*, extra: added outdegree per vertex (tree children), al: alpha
    d = Aadj.sum(1) + extra
    M = al*np.diag(d) + (1-al)*Aadj
    return max(abs(np.linalg.eigvals(M)))
def strong(A):
    m=len(A); R=(np.eye(m,dtype=int)+A)>0
    for _ in range(m): R = (R.astype(int)@R.astype(int))>0
    return R.all()
random.seed(1)
best=None
for trial in range(20000):
    m=random.randint(3,7); p=random.uniform(0.2,0.6)
    A=np.array([[1 if i!=j and random.random()<p else 0 for j in range(m)] for i in range(m)])
    if not strong(A): continue
    od=A.sum(1); mx=od.max()
    if (od==mx).sum()!=1: continue   # unique v1, so G'' is well defined
    v1=int(np.argmax(od))
    for t in (1,2,3):
        for al in (0.05,0.2,0.4):
            r1=rho(A, np.eye(m)[v1]*t, al)
            for w in range(m):
                if w==v1: continue
                r=rho(A, np.eye(m)[w]*t, al)
                if r>r1+1e-9 and (best is None or r-r1>best[0]):
                    best=(r-r1,m,t,al,w,v1,A.copy())
print(best[:6] if best else None)
if best: print(best[6])
