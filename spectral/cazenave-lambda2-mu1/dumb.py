import numpy as np, networkx as nx
def sl(G):
    A=nx.to_numpy_array(G); L=np.diag(A.sum(1))-A
    a=np.sort(np.linalg.eigvalsh(A)); l=np.sort(np.linalg.eigvalsh(L))
    return l[-1]-2-a[-2], a[-2], l[-1]
def dumbbell(H, att, Lp):
    # two copies of H, attachment vertex att, joined by a path with Lp edges
    G=nx.disjoint_union(H,H); k=H.number_of_nodes(); prev=att
    for i in range(Lp-1):
        v=('p',i); G.add_edge(prev,v); prev=v
    G.add_edge(prev, k+att); return G
for name,H,att in [("K3",nx.complete_graph(3),0),("K4",nx.complete_graph(4),0),("C5",nx.cycle_graph(5),0),("K4-e(deg2 vertex)",nx.complete_graph(4),0)]:
    if name.startswith("K4-e"): H=H.copy(); H.remove_edge(1,2)  # vertex 0 keeps degree 3; use deg-2 vertex instead
    if name.startswith("K4-e"): att=1
    for Lp in [1,2,3,4,5,6,8,10,15,20,40,80]:
        s,a2,m1=sl(dumbbell(H,att,Lp)); print(f"{name:20s} L={Lp:3d} slack={s:+.5f} lam2={a2:.5f} mu1={m1:.5f}")
