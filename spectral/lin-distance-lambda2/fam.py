# lambda2(D(G)) for blow-up G of H with class sizes n_i equals lambda2((D_H+2I)diag(n)) - 2.
import numpy as np, networkx as nx, itertools
def skpq(p,q):
    G=nx.Graph()
    for i in range(p):
        for j in range(q):
            G.add_edge(('s',i,j),('u',i)); G.add_edge(('s',i,j),('v',j))
    return G
def lam2(H,sizes):
    nodes=list(H.nodes()); idx={v:k for k,v in enumerate(nodes)}
    D=nx.floyd_warshall_numpy(H,nodelist=nodes); M=np.array(D)+2*np.eye(len(nodes))
    nv=np.array([sizes(v) for v in nodes],float)
    w=np.sort(np.linalg.eigvals(M*nv[None,:]).real)
    return w[-2]-2, nv.sum()
best=[]
for p in range(2,6):
  for q in range(p,6):
    H=skpq(p,q)
    for x in range(1,9):
      for y in range(1,9):
        for s in (1,2):
          l,n=lam2(H,lambda v: x if v[0]=='u' else (y if v[0]=='v' else s))
          if l>n/2-2+1e-9: best.append((n,p,q,x,y,s,l))
best.sort()
for b in best[:12]: print("n=%d p=%d q=%d x=%d y=%d s=%d lam2=%.6f n/2-2=%.1f"%(b[0],*b[1:6],b[6],b[0]/2-2))
