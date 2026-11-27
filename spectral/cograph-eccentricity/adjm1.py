import numpy as np, coglib
coglib.build(13)
for n in range(2,14):
    best=-1e9; bo=None
    for g in coglib.conn[n]:
        w=np.linalg.eigvalsh(coglib.adj(g)); b=w[w<-1-1e-8]
        if len(b) and b.max()>best: best=b.max(); bo=g
    print("n=%d closest adjacency eigenvalue below -1: %.9f at %s"%(n,best,coglib.name(bo) if bo else '-'),flush=True)
