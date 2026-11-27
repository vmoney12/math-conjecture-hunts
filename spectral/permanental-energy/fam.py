# structured medium-density families vs K_n
import sys, subprocess, numpy as np, networkx as nx
def ep(G):
    g6=nx.to_graph6_bytes(G,header=False).decode().strip()
    out=subprocess.run(['./perpoly'],input=g6+'\n',capture_output=True,text=True).stdout.split()
    c=[int(x) for x in out[1:]]; return float(np.abs(np.roots(np.array(c,dtype=float))).sum())
for n in range(9,19):
    Kn=ep(nx.complete_graph(n)); best=(-1,None)
    cands=[]
    for s in range(2,n-1): cands.append((f"K{n}-K{s}", nx.complement(nx.disjoint_union(nx.complete_graph(s),nx.empty_graph(n-s)))))
    for p in range(2,n):
        parts=[n//p+(1 if i<n%p else 0) for i in range(p)]; cands.append((f"Kmulti{parts}", nx.complete_multipartite_graph(*parts)))
    for a in range(1,n//2+1): cands.append((f"K{n}-K1,{a}", nx.complement(nx.disjoint_union(nx.star_graph(a),nx.empty_graph(n-a-1)))))
    for name,G in cands:
        v=ep(G)
        if v>best[0]: best=(v,name)
    print(n, f"Kn={Kn:.6f}", "best other", f"{best[0]:.6f}", best[1], "diff", f"{Kn-best[0]:.6f}", flush=True)
