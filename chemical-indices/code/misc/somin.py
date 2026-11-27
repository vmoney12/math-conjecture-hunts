import networkx as nx, math, sys
from collections import defaultdict
def bound(n,k): return 2*math.sqrt(2)*n+5*math.sqrt(2)*(k//2-2)+2*math.sqrt(13)*(-(-k//2)+1)
best=defaultdict(lambda:(1e18,[]))
for N in range(3,15):
    for line in open('cac%d.g6'%N):
        G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes(); k=G.number_of_edges()-n+1
        if k<2 or n<3*k: continue
        d=dict(G.degree()); so=sum(math.sqrt(d[u]**2+d[v]**2) for u,v in G.edges())
        b,L=best[(n,k)]
        if so<b-1e-9: best[(n,k)]=(so,[line.strip()])
        elif abs(so-b)<1e-9: L.append(line.strip())
for (n,k),(so,L) in sorted(best.items()):
    B=bound(n,k); 
    # C* check for minimizers
    info=[]
    for g in L:
        G=nx.from_graph6_bytes(g.encode()); d=dict(G.degree()); cut=set(nx.articulation_points(G))
        deg3={v for v in G if d[v]==3}
        info.append((min(d.values()),max(d.values()),len(cut),cut==deg3))
    print(n,k,'minSO %.6f bound %.6f diff %+.2e'%(so,B,so-B),'#min',len(L),'(delta,Delta,#cut,cut==deg3):',sorted(set(info)), '<-- window' if n<=4*k-3 else '')
