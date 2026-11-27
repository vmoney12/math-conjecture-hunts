import sys, numpy as np, networkx as nx
sys.argv=['bp.py','3','7','0']
exec(open('bp.py').read().split('nmax=int(sys.argv[1])')[0])
rng=np.random.default_rng(11)
found=0
for n in range(4,10):
    cnt=0
    for T in nx.nonisomorphic_trees(n):
        T=nx.convert_node_labels_to_integers(T); d=dict(nx.all_pairs_shortest_path_length(T)); adj=[list(T[v]) for v in range(n)]
        D=np.array([[d[i][j] for j in range(n)] for i in range(n)])
        for r in range(200):
            g=np.sort(rng.exponential(1,n))[::-1]; g=np.concatenate([[0],g])  # g[1]>=g[2]>=...
            A=g[D]; w,V=np.linalg.eigh(lap(A))
            if w[2]-w[1]<1e-7*w[-1]: continue
            ok,why=fiedler_type(V[:,1],adj,n)
            if not ok:
                cnt+=1
                if found<6: found+=1; print('n',n,why,'tree',list(T.edges()),'g(1..)',np.round(g[1:max(D.max()+1,2)],4).tolist(),'f',np.round(V[:,1]/abs(V[:,1]).max(),4).tolist(),'gap',w[2]-w[1])
                break
    print('n',n,'trees with a violating g found:',cnt,flush=True)
