# Largest gap among cograph eccentricity eigenvalues inside (-1-sqrt2,-2), both definitions, n<=12.
import numpy as np, coglib
from scipy.sparse.csgraph import shortest_path
R=-1-np.sqrt(2); tol=1e-7
def E(A,mode):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    f=np.minimum.outer(e,e) if mode=='min' else np.maximum.outer(e,e)
    M=np.where(D==f,D,0.0); np.fill_diagonal(M,0); return M
coglib.build(12)
for mode in ['min','max']:
    vals=[]
    for n in range(3,13):
        for g in coglib.conn[n]:
            w=np.linalg.eigvalsh(E(coglib.adj(g),mode)); vals+=list(w[(w>R+tol)&(w<-2-tol)])
    v=np.sort(np.unique(np.round(vals,9))); pts=np.concatenate([[R],v,[-2]]); gaps=np.diff(pts); i=gaps.argmax()
    print(f"{mode}: {len(v)} distinct eigenvalues in (-1-sqrt2,-2) over connected cographs n<=12; smallest {v.min():.6f}, largest {v.max():.6f}; largest gap {gaps[i]:.6f} between {pts[i]:.6f} and {pts[i+1]:.6f}")
