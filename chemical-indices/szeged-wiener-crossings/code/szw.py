import numpy as np, networkx as nx
from scipy.sparse.csgraph import shortest_path
from scipy.sparse import csr_matrix
from collections import Counter
import mpmath as mp
def coeffs(G):
    """exact integer coefficients c_b of h(a)=Sz^a-W^a = sum_b c_b b^a (unordered pairs)"""
    nodes=list(G); idx={v:i for i,v in enumerate(nodes)}; n=len(nodes)
    A=nx.to_scipy_sparse_array(G,nodelist=nodes,format='csr')
    D=shortest_path(csr_matrix(A),unweighted=True,directed=False).astype(np.int64)
    iu=np.triu_indices(n,1); dc=Counter(D[iu].tolist())
    ec=Counter()
    for u,v in G.edges():
        a,b=D[idx[u]],D[idx[v]]
        ec[int((a<b).sum())*int((b<a).sum())]+=1
    c=Counter(ec); 
    for k,v in dc.items(): c[k]-=v
    return {k:v for k,v in sorted(c.items()) if v!=0}
def h(c,a):
    return mp.fsum(mp.mpf(v)*mp.power(b,a) for b,v in c.items())
def signchanges(c):
    s=[v>0 for b,v in sorted(c.items())]; return sum(1 for i in range(1,len(s)) if s[i]!=s[i-1])
def roots(c,lo=1e-6,hi=1.0,N=4000):
    """sign changes of h on a grid in (lo,hi]; returns list of approx roots"""
    mp.mp.dps=50
    xs=[mp.mpf(lo)+(mp.mpf(hi)-lo)*i/N for i in range(N+1)]
    vs=[h(c,x) for x in xs]; r=[]
    for i in range(N):
        if vs[i]==0: r.append(xs[i])
        elif vs[i]*vs[i+1]<0:
            r.append(mp.findroot(lambda t:h(c,t),(xs[i],xs[i+1]),solver='bisect'))
    return r,vs
def Gkl(k,l):
    G=nx.complete_graph(k)
    for i in range(k): G.remove_edge(i,(i+1)%k)
    p=[('u',j) for j in range(1,l+2)]
    for x in range(k): G.add_edge(x,p[0])
    for j in range(l): G.add_edge(p[j],p[j+1])
    return G
if __name__=='__main__':
    import sys,time
    t=time.time(); G=Gkl(520,82); c=coeffs(G); print('n',G.number_of_nodes(),'m',G.number_of_edges(),'time',time.time()-t)
    print('signchanges',signchanges(c)); r,_=roots(c,N=2000); print('roots',[mp.nstr(x,8) for x in r])
