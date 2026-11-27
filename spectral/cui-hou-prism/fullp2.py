# max skew energy over ALL orientations of P2 x G (up to switching), G given as graph6
import numpy as np, networkx as nx, sys
g6=sys.argv[1]; G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes()
H=nx.cartesian_product(nx.path_graph(2),G); H=nx.convert_node_labels_to_integers(H,ordering='sorted')
N2=H.number_of_nodes(); edges=list(H.edges())
T=nx.bfs_tree(H,0); tree=set(frozenset(e) for e in T.edges())
nt=[e for e in edges if frozenset(e) not in tree]; k=len(nt)
print("P2xG: vertices",N2,"edges",len(edges),"classes",1<<k)
best=-1; B=1<<k; chunk=1<<14; allE=[]
for s0 in range(0,B,chunk):
    idx=np.arange(s0,min(B,s0+chunk)); K=len(idx)
    S=np.zeros((K,N2,N2))
    for (u,v) in edges:
        if frozenset((u,v)) in tree: S[:,u,v]=1; S[:,v,u]=-1
    for j,(u,v) in enumerate(nt):
        b=((idx>>j)&1)*2-1; S[:,u,v]=b; S[:,v,u]=-b
    M=np.einsum('kji,kjl->kil',S,S); ev=np.clip(np.linalg.eigvalsh(M),0,None)
    allE.append(np.sqrt(ev).sum(1))
E=np.concatenate(allE); vals=np.unique(np.round(E,8))
print("max skew energy over all orientations of P2xG:",E.max(),"attained by",int((E>E.max()-1e-8).sum()),"classes")
print("top 6 distinct values:",vals[-6:])
