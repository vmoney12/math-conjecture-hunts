import numpy as np, sympy as sp, coglib, networkx as nx
from scipy.sparse.csgraph import shortest_path
R=-1-np.sqrt(2)
def ecc(A):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    E=np.where(D==np.minimum.outer(e,e),D,0.0); np.fill_diagonal(E,0); return E
def cgraph(alpha):
    A=np.zeros((alpha[0],alpha[0]))
    for a in alpha[1:]:
        n0=A.shape[0]; B=np.zeros((n0+a,n0+a)); B[:n0,:n0]=A; B[n0:,n0:]=1-np.eye(a)
        A=1-B-np.eye(n0+a)
    return A
print("C-graphs C(1^(2k-1),2) (Cor 4.3 family): largest eccentricity eigenvalue <= -1-sqrt2")
for k in [2,3,4,5,8,10,20,40,80,120]:
    al=(1,)*(2*k-1)+(2,); w=np.linalg.eigvalsh(ecc(cgraph(al))); b=w[w<=R+1e-9]
    print("  k=%3d n=%3d max=%.9f  gap to -1-sqrt2=%.3e  gap*n^2=%.4f"%(k,sum(al),b.max(),R-b.max(),(R-b.max())*sum(al)**2),flush=True)
x=sp.symbols('x')
coglib.build(8)
for g in coglib.conn[8]:
    A=coglib.adj(g); E=ecc(A); w=np.linalg.eigvalsh(E)
    if any((w>R+1e-7)&(w<-2-1e-7)):
        M=sp.Matrix(E.astype(int).tolist()); cp=sp.factor(M.charpoly(x).as_expr())
        print("8-vertex cograph",coglib.name(g),"degrees",sorted(int(d) for d in A.sum(1)),"ecc charpoly",cp,"eigs",np.round(w,6))
