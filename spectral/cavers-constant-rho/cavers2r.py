# Cavers et al. (LAA 436 (2012)) Problem 2, as in Wang-Zhou arXiv 1310.7313: if G connected and the skew spectral radius is
# the same for every orientation, must G be an odd-cycle graph (no even cycle)? Test: graphs with an even cycle whose
# skew spectral radius is constant over all orientations (up to switching).
import sys, subprocess, numpy as np, networkx as nx
n=int(sys.argv[1]); maxbits=int(sys.argv[2]) if len(sys.argv)>2 else 20
out=subprocess.run(['nauty-geng','-cq',str(n),sys.argv[3]],capture_output=True,text=True).stdout.split()
def has_even_cycle(G):
    # a graph has an even cycle iff some block is not an odd cycle and not K2
    for B in nx.biconnected_components(G):
        H=G.subgraph(B)
        if H.number_of_nodes()<=2: continue
        if H.number_of_edges()==H.number_of_nodes() and H.number_of_nodes()%2==1: continue
        return True
    return False
cnt=0; hits=[]; closest=None
for g6 in out:
    G=nx.from_graph6_bytes(g6.encode()); edges=list(G.edges())
    if not has_even_cycle(G): continue
    T=nx.bfs_tree(G,0); tree=set(frozenset(e) for e in T.edges())
    nt=[e for e in edges if frozenset(e) not in tree]; k=len(nt)
    if k>maxbits: continue
    cnt+=1; N=1<<k
    S=np.zeros((N,n,n))
    for (u,v) in edges:
        if frozenset((u,v)) in tree: S[:,u,v]=1; S[:,v,u]=-1
    bits=((np.arange(N)[:,None]>>np.arange(k)[None,:])&1)*2-1
    for j,(u,v) in enumerate(nt): S[:,u,v]=bits[:,j]; S[:,v,u]=-bits[:,j]
    ev=np.linalg.eigvalsh(np.einsum('kji,kjl->kil',S,S))
    rho=np.sqrt(np.clip(ev[:,-1],0,None)); spread=rho.max()-rho.min()
    if closest is None or spread<closest[0]: closest=(spread,g6)
    if spread<1e-8: hits.append((g6,rho.max()))
print(f"n={n} graphs_with_even_cycle_tested={cnt} constant_rho={len(hits)} smallest_spread={closest}")
for h in hits[:20]: print(h)
