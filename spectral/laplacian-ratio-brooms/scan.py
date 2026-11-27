import networkx as nx, numpy as np
from scipy.linalg import eigh_tridiagonal
def R(G):
    e=np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)); return e[-1]/e[1]
def broom(n,t):
    L=n-t-1; G=nx.path_graph(L); c=L; G.add_edge(L-1,c)
    for i in range(t): G.add_edge(c,c+1+i)
    return G
fails=[]
for n in list(range(8,61))+[80,100,150,200]:
    t0=(n-3)//2 if n%2 else (n-4)//2
    vals={t:R(broom(n,t)) for t in range(max(1,t0-6),min(n-2,t0+7))}
    tb=max(vals,key=vals.get)
    if tb!=t0: fails.append(n)
    if n>=17: print(n,'conj t',t0,'best t',tb,'t/n %.3f'%(tb/n),'rel gain %.2e'%(vals[tb]/vals[t0]-1))
print('n in 8..60 (+80,100,150,200) where best broom differs from conjectured:',fails)
