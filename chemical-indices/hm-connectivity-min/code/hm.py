# Minimum hyper-Zagreb HM = sum_{uv} (d_u+d_v)^2 over connected graphs of order n with vertex (edge) connectivity exactly k.
# Claim: k=1 -> path, 16n-30; k>=2 -> 2nk^3 if nk even (k-regular), else 4k^2((nk+1)/2-k-1)+(k+1)(2k+1)^2.
import sys, subprocess, networkx as nx
def claim(n,k):
    if k==1: return 16*n-30
    if (n*k)%2==0: return 2*n*k**3
    return 4*k*k*((n*k+1)//2-k-1)+(k+1)*(2*k+1)**2
for n in range(3,int(sys.argv[1])+1):
    out=subprocess.run(f"nauty-geng -cq {n}",shell=True,capture_output=True,text=True).stdout.split()
    best={'v':{},'e':{}}; arg={'v':{},'e':{}}
    for g in out:
        G=nx.from_graph6_bytes(g.encode()); d=dict(G.degree())
        hm=sum((d[u]+d[v])**2 for u,v in G.edges())
        for typ,kk in (('v',nx.node_connectivity(G)),('e',nx.edge_connectivity(G))):
            if kk not in best[typ] or hm<best[typ][kk]: best[typ][kk]=hm; arg[typ][kk]=[g]
            elif hm==best[typ][kk]: arg[typ][kk].append(g)
    for typ in 've':
        for kk in sorted(best[typ]):
            c=claim(n,kk)
            # degree sequences of all minimizers
            seqs=set(tuple(sorted(dict(nx.from_graph6_bytes(g.encode()).degree()).values(),reverse=True)) for g in arg[typ][kk])
            print(n,typ,kk,best[typ][kk],c,'OK' if best[typ][kk]==c else 'DIFF',len(arg[typ][kk]),sorted(seqs)[:3],flush=True)
