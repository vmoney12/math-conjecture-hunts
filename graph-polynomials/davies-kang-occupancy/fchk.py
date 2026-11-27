import networkx as nx, itertools, random, math
random.seed(1)
for t in range(300):
    n=random.randint(3,9); G=nx.gnp_random_graph(n,random.random())
    ic=[0]*(n+1)
    for S in range(1<<n):
        ok=all(not((S>>u)&1 and (S>>v)&1) for u,v in G.edges())
        if ok: ic[bin(S).count('1')]+=1
    for l in [1e-3,0.01,0.1,0.3,1,3,10,100]:
        Z=sum(c*l**k for k,c in enumerate(ic)); E=sum(k*c*l**k for k,c in enumerate(ic))/Z
        R=sum(l/(1+(G.degree(u)+1)*l) for u in G)
        if E<R-1e-12: print("VIOL",n,G.edges(),l,E,R)
print("float check done")
