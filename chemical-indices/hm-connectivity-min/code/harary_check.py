# Second path: build Harary graphs H_{k,n}, check vertex and edge connectivity exactly k, degree sequence, and HM against the formula.
import networkx as nx
def harary(k,n):
    G=nx.circulant_graph(n,list(range(1,k//2+1)))
    if k%2==1:
        if n%2==0:
            G.add_edges_from((i,i+n//2) for i in range(n//2))
        else:
            G.add_edges_from((i,(i+(n+1)//2)%n) for i in range((n+1)//2))
    return G
def claim(n,k):
    if k==1: return 16*n-30
    if (n*k)%2==0: return 2*n*k**3
    return 4*k*k*((n*k+1)//2-k-1)+(k+1)*(2*k+1)**2
bad=0; cnt=0
for n in range(4,41):
    for k in range(2,n):
        G=harary(k,n); d=dict(G.degree())
        hm=sum((d[u]+d[v])**2 for u,v in G.edges())
        ok = nx.node_connectivity(G)==k and nx.edge_connectivity(G)==k and hm==claim(n,k)
        cnt+=1; bad+= not ok
        if not ok: print("FAIL",n,k,hm,claim(n,k),nx.node_connectivity(G),nx.edge_connectivity(G))
print("Harary graphs 4<=n<=40, 2<=k<=n-1:",cnt,"cases,",bad,"failures")
