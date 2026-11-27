import networkx as nx, numpy as np
def bethe(d,K):
    G=nx.Graph(); G.add_node(0); lev=[0]; nxt=1
    for k in range(K):
        new=[]
        for v in lev:
            for _ in range(d if k==0 else d-1): G.add_edge(v,nxt); new.append(nxt); nxt+=1
        lev=new
    return G
for d,K in [(3,2),(3,3),(4,2),(5,2),(3,4),(4,3),(6,2)]:
    G=bethe(d,K); L=nx.laplacian_matrix(G).toarray().astype(float); ev=np.sort(np.linalg.eigvalsh(L))
    print(d,K,G.number_of_nodes(),repr(ev[1]))
