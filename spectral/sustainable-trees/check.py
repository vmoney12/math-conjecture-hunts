import sys, networkx as nx, numpy as np
def lam(G): return max(np.linalg.eigvalsh(nx.to_numpy_array(G)))
def sus(T):
    L=lam(T)
    for (u,v) in list(T.edges()):
        H=T.copy(); H.remove_edge(u,v); A=nx.node_connected_component(H,u); B=set(T)-A
        ok=False
        for a in A:
            for b in B:
                if {a,b}=={u,v}: continue
                H.add_edge(a,b)
                if lam(H)>=L-1e-9: ok=True
                H.remove_edge(a,b)
                if ok: break
            if ok: break
        if not ok: return False
    return True
for n in range(4,11):
    trees=list(nx.nonisomorphic_trees(n)); s=sum(sus(T) for T in trees)
    print(n,len(trees),s)
