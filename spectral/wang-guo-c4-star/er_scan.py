# Wang-Guo (arXiv 2208.13139) Conj 4.1: rho(G) >= (1+sqrt(4(n-s)+1))/2 => K_{1,n-s} in G or C4 in G (n >= f(s)).
# Test: loopless Erdos-Renyi polarity graph ER_q (C4-free, max degree q+1, n = q^2+q+1).
import numpy as np, itertools, sys
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
def points(p):
    P=[]
    for v in itertools.product(range(p),repeat=3):
        if v==(0,0,0): continue
        f=next(x for x in v if x)          # normalise: first nonzero coordinate = 1
        if f==1: P.append(v)
    return P
def er(p):
    P=np.array(points(p)); n=len(P); G=(P@P.T)%p==0; np.fill_diagonal(G,False); return G
def c4free(G):
    A=G.astype(np.int64); C=A@A; np.fill_diagonal(C,0); return C.max()<=1
for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53]:
    G=er(p); n=len(G); A=G.astype(float)
    rho=eigsh(csr_matrix(A),k=1,which='LA')[0][0] if n>300 else np.linalg.eigvalsh(A)[-1]
    smax=[s for s in range(1,40) if rho >= (1+np.sqrt(4*(n-s)+1))/2]
    ok=c4free(G) if n<2000 else 'skip'
    print(f"q={p:2d} n={n:5d} maxdeg={G.sum(1).max()} C4free={ok} rho={rho:.9f} (q+1-rho)*q={(p+1-rho)*p:.5f}  bound holds-violated for s in {smax[:1]}..{smax[-1:] if smax else ''}",flush=True)
