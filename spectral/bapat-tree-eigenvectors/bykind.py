import sys, numpy as np, networkx as nx
sys.argv=['bp.py','3','7','0']
exec(open('bp.py').read().split('nmax=int(sys.argv[1])')[0])
rng=np.random.default_rng(7)
res={}
for n in range(4,10):
    for T in nx.nonisomorphic_trees(n):
        T=nx.convert_node_labels_to_integers(T); d=dict(nx.all_pairs_shortest_path_length(T)); adj=[list(T[v]) for v in range(n)]
        for kind in range(6):
            for r in range(4):
                A=gen(T,n,d,kind); A=(A+A.T)/2; assert cond1(A,d,list(T.edges()),1e-9)
                w,V=np.linalg.eigh(lap(A))
                key=kind; t=res.setdefault(key,[0,0,0])
                t[0]+=1
                if w[1]<1e-9 or w[2]-w[1]<1e-8*max(1,w[-1]): t[2]+=1; continue
                ok,why=fiedler_type(V[:,1],adj,n)
                if not ok: t[1]+=1
names=['g(distance) decreasing','product of edge weights','subtree blocks','exp(-weighted distance)','mixture','adjacency+few blocks']
for k in sorted(res): print(names[k],'tested %d violations %d degenerate %d'%tuple(res[k]))
