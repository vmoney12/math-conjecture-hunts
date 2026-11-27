import numpy as np, networkx as nx, sys
def Sa_graph(G,al,bip_ok=True):
    A=nx.to_numpy_array(G); Q=np.diag(A.sum(1))+A; e=np.linalg.eigvalsh(Q)
    return sum(x**al for x in e if x>1e-9)
def ext(n,k):
    G=nx.complete_graph(k); 
    H=nx.disjoint_union(G,nx.complete_graph(1)); H=nx.disjoint_union(H,nx.complete_graph(n-k-1))
    for i in range(k):
        for j in range(k,n): H.add_edge(i,j)
    return H
al=[0.1,0.3,0.5,0.7,0.9,-0.1,-0.3,-0.5,-0.7,-0.9,-1.0]
for n in range(5,10):
    rows={}
    for line in open(f'out{n}.txt'):
        if not line.startswith('kappa'): continue
        p=line.split(); k=int(p[0].split('=')[1])
        vals=[]; gs=[]
        for tok in p[1:]:
            a,v,g=tok.split(':',2); vals.append(float(v)); gs.append(g)
        rows[k]=(vals,gs)
    for k in range(1,n-1):
        b=[Sa_graph(ext(n,k),a) for a in al]
        for t,a in enumerate(al):
            # cumulative over kappa<=k
            cand=[(rows[kk][0][t],rows[kk][1][t],kk) for kk in rows if kk<=k]
            if a>0:
                v,g,kk=max(cand)
                if v>b[t]+1e-9: print('VIOL(i)',n,k,a,v,b[t],g,kk)
            else:
                v,g,kk=min(cand)
                if v<b[t]-1e-9: print('viol(ii)?',n,k,a,v,b[t],g,kk)
print('done')
