import numpy as np, networkx as nx, sys, glob, re
def rho_ecc(G):
    n=G.number_of_nodes(); nodes=list(G.nodes()); idx={v:i for i,v in enumerate(nodes)}
    d=dict(nx.all_pairs_shortest_path_length(G)); e={v:max(d[v].values()) for v in nodes}
    M=np.zeros((n,n))
    for u in nodes:
        for v in nodes:
            if u!=v and d[u][v]==min(e[u],e[v]): M[idx[u],idx[v]]=d[u][v]
    return np.linalg.eigvalsh(M)[-1]
def D(n,d,a,b):
    G=nx.path_graph(d+1); k=d+1
    for _ in range(a): G.add_edge(1,k); k+=1
    for _ in range(b): G.add_edge(d-1,k); k+=1
    assert G.number_of_nodes()==n; return G
for f in sorted(glob.glob('out*.txt'), key=lambda s:int(re.findall(r'\d+',s)[0])):
    for line in open(f):
        m=re.match(r'n=(\d+) d=(\d+) count=(\d+) rho=([\d.]+) (\S+)',line)
        if not m: continue
        n,dd,cnt,r,g6=int(m[1]),int(m[2]),int(m[3]),float(m[4]),m[5]
        if dd%2==1 and 3<=dd<=n-2:
            a=(n-dd-1)//2; b=n-dd-1-a
            rc=rho_ecc(D(n,dd,a,b))
            H=nx.from_graph6_bytes(g6.encode())
            print(f"n={n} d={dd} best={r:.9f} He={rc:.9f} diff={r-rc:+.2e}", "OK" if abs(r-rc)<1e-7 else "MISMATCH")
