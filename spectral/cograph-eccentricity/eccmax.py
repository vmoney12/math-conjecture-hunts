# Survey (2611.06981) definition: keep d(u,v) iff d(u,v) = max{e(u),e(v)}. Scan cographs and m-even C-graphs.
import sys, numpy as np
from scipy.sparse.csgraph import shortest_path
import coglib
import itertools
def cgraph(alpha):
    A=np.zeros((alpha[0],alpha[0]))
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
NMAX=int(sys.argv[1]); NC=int(sys.argv[2])
R=-1-np.sqrt(2); tol=1e-7
def eccmax(A):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    E=np.where(D==np.maximum.outer(e,e),D,0.0); np.fill_diagonal(E,0); return E
def scan(graphs,tag,n):
    cnt=0; best=None; bestle=None; ex=None; cnt20=0
    for lab,A in graphs:
        w=np.linalg.eigvalsh(eccmax(A))
        a=w[(w>R+tol)&(w<-2-tol)]
        if len(a): cnt+=1; ex=ex or (lab,[round(x,6) for x in a])
        if len(w[(w>-2+tol)&(w<-1-tol)]): cnt20+=1
        b=w[w<-2-tol]
        if len(b) and (best is None or b.max()>best[0]): best=(b.max(),lab)
        c=w[w<=R+tol]
        if len(c) and (bestle is None or c.max()>bestle[0]): bestle=(c.max(),lab)
    print(f"{tag} n={n} graphs={len(graphs)} in(-1-r2,-2)={cnt} in(-2,-1)={cnt20} closest_below_-2={best[0] if best else None:} at {best[1] if best else '-'}; closest_<=-1-r2={bestle[0] if bestle else None} at {bestle[1] if bestle else '-'}"+(f"; example {ex}" if ex else ""),flush=True)
if __name__=='__main__':
    coglib.build(NMAX)
    for n in range(3,NMAX+1):
        scan([(coglib.name(g),coglib.adj(g)) for g in coglib.conn[n]],'COGRAPH(max)',n)
    for n in range(3,NC+1):
        scan([(str(al),cgraph(al)) for al in comps(n) if len(al)%2==0],'CGRAPH(max)',n)
