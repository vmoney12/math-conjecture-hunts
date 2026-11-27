# F(p,q): cliques K_p (vertices z + A') and K_q (z + B') sharing z; x adjacent to a in A', b in B'. n = p+q.
import itertools, networkx as nx
from desc import eta
def F(p,q):
    G=nx.Graph(); A=['z']+[('A',i) for i in range(p-1)]; B=['z']+[('B',i) for i in range(q-1)]
    G.add_edges_from(itertools.combinations(A,2)); G.add_edges_from(itertools.combinations(B,2))
    G.add_edge('x',('A',0)); G.add_edge('x',('B',0)); return G
def exceptional(G):
    n=G.number_of_nodes(); m=G.number_of_edges()
    if m==n*(n-1)//2: return True
    for v in G:
        t=G.degree(v)
        if t in (2,n-2) and m==(n-1)*(n-2)//2+t:
            H=G.copy(); H.remove_node(v)
            if H.number_of_edges()==(n-1)*(n-2)//2: return True
    return False
if __name__=="__main__":
    bad=[]
    for n in range(6,41):
        for q in range(2,n//2+1):
            p=n-q; G=F(p,q); e=eta(G)
            if e!=2*n or not nx.is_biconnected(G) or exceptional(G): bad.append((p,q,e))
    print("F(p,q) checked for n=6..40: failures", bad)
