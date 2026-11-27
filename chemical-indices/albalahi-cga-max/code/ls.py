# Simulated annealing / local search for max cGA over connected graphs on n vertices (edge flips).
import random, sys, math
import networkx as nx
from conj import cga, conj
def val(adj,n):
    deg=[len(adj[i]) for i in range(n)]
    s=0.0
    for u in range(n):
        for v in adj[u]:
            if v>u:
                x,y=max(deg[u],deg[v]),min(deg[u],deg[v]); s+=math.sqrt(x*x-y*y)/x
    return s
def connected(adj,n):
    seen={0};st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v);st.append(v)
    return len(seen)==n
def run(n,iters,seed,start=None):
    rnd=random.Random(seed)
    if start is None:
        G=nx.gnp_random_graph(n,0.5,seed=seed)
        while not nx.is_connected(G): G=nx.gnp_random_graph(n,0.5,seed=rnd.randrange(10**9))
    else: G=start
    adj=[set(G[i]) for i in range(n)]
    cur=val(adj,n); best=cur; bestadj=[set(a) for a in adj]
    T0=1.0
    for it in range(iters):
        T=T0*(1-it/iters)+1e-4
        u,v=rnd.sample(range(n),2)
        if v in adj[u]:
            adj[u].discard(v);adj[v].discard(u)
            if not connected(adj,n): adj[u].add(v);adj[v].add(u);continue
            added=False
        else:
            adj[u].add(v);adj[v].add(u);added=True
        new=val(adj,n)
        if new>=cur or rnd.random()<math.exp((new-cur)/T):
            cur=new
            if cur>best+1e-12: best=cur;bestadj=[set(a) for a in adj]
        else:
            if added: adj[u].discard(v);adj[v].discard(u)
            else: adj[u].add(v);adj[v].add(u)
    H=nx.Graph();H.add_nodes_from(range(n))
    for u in range(n):
        for v in bestadj[u]: H.add_edge(u,v)
    return best,H
if __name__=="__main__":
    n=int(sys.argv[1]); R=int(sys.argv[2]); iters=int(sys.argv[3])
    c=cga(conj(n)); top=(0,None)
    for r in range(R):
        b,H=run(n,iters,r)
        if b>top[0]: top=(b,H)
    H=top[1]; d=sorted((x for _,x in H.degree()),reverse=True)
    print(n,"conj",round(c,9),"search best",round(top[0],9),"diff",round(top[0]-c,9),"degrees",d,nx.to_graph6_bytes(H,header=False).decode().strip())
