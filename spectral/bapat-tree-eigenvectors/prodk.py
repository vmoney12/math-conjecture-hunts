import sys, numpy as np, networkx as nx
sys.argv=['bp.py','3','7','0']
exec(open('bp.py').read().split('nmax=int(sys.argv[1])')[0])
rng=np.random.default_rng(int(sys.argv_seed) if False else 21)
tot=bad=deg=0
def prodA(T,n,lo,hi):
    w={tuple(sorted(e)):rng.uniform(lo,hi) for e in T.edges()}; A=np.ones((n,n))
    par={0:None}; order=[0]
    for u in order:
        for v in T[u]:
            if v not in par: par[v]=u; order.append(v)
    for i in range(n):
        val={i:1.0}; st=[i]
        while st:
            u=st.pop()
            for v in T[u]:
                if v not in val: val[v]=val[u]*w[tuple(sorted((u,v)))]; st.append(v)
        for j in range(n): A[i,j]=val[j]
    return A
for n in list(range(4,12))+[14,16,20,25]:
    trees = list(nx.nonisomorphic_trees(n)) if n<=11 else [nx.random_labeled_tree(n,seed=int(rng.integers(1e9))) for _ in range(400)]
    for T in trees:
        T=nx.convert_node_labels_to_integers(T); adj=[list(T[v]) for v in range(n)]
        for (lo,hi) in ((0.01,1),(0.5,1),(0.9,1),(0.001,0.1)):
            A=prodA(T,n,lo,hi); w,V=np.linalg.eigh(lap(A)); tot+=1
            if w[1]<1e-12 or w[2]-w[1]<1e-9*max(1,w[-1]): deg+=1; continue
            ok,why=fiedler_type(V[:,1],adj,n,z=1e-12,tol=1e-12)
            if not ok:
                bad+=1
                if bad<=3: print('n',n,why,list(T.edges()),flush=True)
    print('n',n,'cumulative tested',tot,'flagged',bad,'skipped',deg,flush=True)
