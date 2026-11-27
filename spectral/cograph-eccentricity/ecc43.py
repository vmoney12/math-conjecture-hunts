# Test Ashokan-Chithra Cor 4.3 (arXiv 2509.16657): C(a1..a2k), k>=2, a2k>=2: no eccentricity eigenvalue in (-1-sqrt2,-2) U (-2,0).
import sys, itertools, numpy as np
from scipy.sparse.csgraph import shortest_path
R=-1-np.sqrt(2); tol=1e-7
def ecc(A):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    E=np.where(D==np.minimum.outer(e,e),D,0.0); np.fill_diagonal(E,0); return E
def cgraph(alpha,first_clique):
    a0=alpha[0]; A=(1-np.eye(a0)) if first_clique else np.zeros((a0,a0))
    for a in alpha[1:]:
        n0=A.shape[0]; B=np.zeros((n0+a,n0+a)); B[:n0,:n0]=A; B[n0:,n0:]=1-np.eye(a)
        A=1-B-np.eye(n0+a)
    return A
def comps(n):
    for cuts in itertools.product([0,1],repeat=n-1):
        a=[];c=1
        for b in cuts:
            if b: a.append(c); c=1
            else: c+=1
        a.append(c); yield tuple(a)
for conv in (False,True):
    for n in range(5,int(sys.argv[1])+1):
        tot=bad=0; ex=None
        for al in comps(n):
            if len(al)%2 or len(al)<4 or al[-1]<2: continue
            tot+=1; w=np.linalg.eigvalsh(ecc(cgraph(al,conv)))
            b=w[((w>R+tol)&(w<-2-tol))|((w>-2+tol)&(w<-tol))]
            if len(b):
                bad+=1
                if ex is None: ex=(al,np.round(w,4).tolist())
        print("C(a1)=%s n=%d tested=%d violations=%d first=%s"%("K_a1" if conv else "empty",n,tot,bad,ex),flush=True)
for al in [(1,1,1,2),(1,1,1,1,1,2),(1,3,1,2),(1,2,2,2)]:
    print(al,np.round(np.linalg.eigvalsh(ecc(cgraph(al,False))),4))
