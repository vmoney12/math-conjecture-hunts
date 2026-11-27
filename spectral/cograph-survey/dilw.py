import numpy as np, networkx as nx
def dilworth(A):
    n=len(A); N=[set(np.nonzero(A[u])[0]) for u in range(n)]
    le=[[N[u]<= (N[v]|{v}) for v in range(n)] for u in range(n)]
    # classes
    cls=[];rep={}
    for u in range(n):
        for c in cls:
            if le[u][c[0]] and le[c[0]][u]: c.append(u); break
        else: cls.append([u])
    k=len(cls); B=nx.Graph(); B.add_nodes_from([('L',i) for i in range(k)]+[('R',i) for i in range(k)])
    for i in range(k):
        for j in range(k):
            if i!=j and le[cls[i][0]][cls[j][0]]: B.add_edge(('L',i),('R',j))
    M=nx.bipartite.maximum_matching(B,top_nodes=[('L',i) for i in range(k)])
    return k-len(M)//2
