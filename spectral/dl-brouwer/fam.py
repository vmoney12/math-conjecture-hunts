import numpy as np, networkx as nx
from math import comb
def check(G):
    n=G.number_of_nodes(); D=np.array(nx.floyd_warshall_numpy(G)); W=D.sum()/2
    L=np.diag(D.sum(1))-D; ev=np.sort(np.linalg.eigvalsh(L))[::-1]; U=np.cumsum(ev)
    mg=[U[r-1]-W-comb(r+2,3) for r in range(1,n+1)]; r=int(np.argmax(mg))+1
    return max(mg), r, W
for n in [4,5,6,8,10,15,20,30,50,80,120]:
    m,r,W=check(nx.path_graph(n)); print("path",n,"max margin %.3f at r=%d"%(m,r),"W=%d"%W)
for n in [6,10,20,40]:
    m,r,W=check(nx.cycle_graph(n)); print("cycle",n,"max margin %.3f at r=%d"%(m,r))
