import sys, numpy as np, networkx as nx
sys.argv=['bp.py','3','7','0']
exec(open('bp.py').read().split('nmax=int(sys.argv[1])')[0])
rng=np.random.default_rng(3); tot=bad=0; byk={}
for n in range(3,13):
    T=nx.path_graph(n); d=dict(nx.all_pairs_shortest_path_length(T)); adj=[list(T[v]) for v in range(n)]
    for r in range(600):
        kind=r%6; A=gen(T,n,d,kind); A=(A+A.T)/2; w,V=np.linalg.eigh(lap(A))
        if w[1]<1e-9 or w[2]-w[1]<1e-8*max(1,w[-1]): continue
        tot+=1; ok,why=fiedler_type(V[:,1],adj,n)
        if not ok: bad+=1; byk[kind]=byk.get(kind,0)+1
print('paths n=3..12: tested',tot,'flagged',bad,byk)
