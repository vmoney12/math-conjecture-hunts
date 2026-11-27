from math import comb
from fractions import Fraction
import itertools, networkx as nx
def indep_poly(H):
    n=H.number_of_nodes(); nodes=list(H); ik=[0]*(n+1)
    for r in range(n+1):
        for S in itertools.combinations(nodes,r):
            if all(not H.has_edge(a,b) for a,b in itertools.combinations(S,2)): ik[r]+=1
    return ik
def check(ihH,h,n):
    t=n-h; ik=[sum(ihH[j]*comb(t,k-j) for j in range(0,min(k,h)+1) if k-j>=0) for k in range(n+1)]
    d=[comb(n,k)-ik[k] for k in range(n+1)]
    best=None
    for k in range(1,n):
        if d[k-1]==0 or d[k+1]==comb(n,k+1): continue
        r=Fraction(d[k]**2*comb(n,k-1)*comb(n,k+1), d[k-1]*d[k+1]*comb(n,k)**2)
        if best is None or r<best[0]: best=(r,k)
    return best
fams={'K2':nx.complete_graph(2),'K3':nx.complete_graph(3),'P3':nx.path_graph(3),'K4':nx.complete_graph(4),'C4':nx.cycle_graph(4),'K13':nx.star_graph(3),'2K2':nx.disjoint_union(nx.complete_graph(2),nx.complete_graph(2)),'K5':nx.complete_graph(5)}
for name,H in fams.items():
    ih=indep_poly(H); h=H.number_of_nodes()
    out=[]
    for n in [8,11,20,50,100,200,400]:
        b=check(ih,h,n); out.append(f"{n}:{float(b[0]):.6f}@k{b[1]}")
    print(name,' '.join(out))
print("---")
for q in [5,6,7,8]:
    H=nx.complete_graph(q); ih=indep_poly(H)
    out=[]
    for n in [20,50,100,200,400,800]:
        b=check(ih,q,n); out.append(f"{n}:{float(b[0]-1):.3e}@k{b[1]}")
    print(f"K{q}",' '.join(out))
