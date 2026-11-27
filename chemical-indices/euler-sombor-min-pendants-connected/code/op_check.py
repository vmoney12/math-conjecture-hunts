# Applies the lemma's operation repeatedly to random connected non-tree graphs with p >= 2
# pendant vertices and checks: connected, same pendant set, EU strictly drops, ends at a tree.
import math, random, networkx as nx
def eu(G): return sum(math.sqrt(G.degree(u)**2+G.degree(v)**2+G.degree(u)*G.degree(v)) for u,v in G.edges())
def pend(G): return {v for v in G if G.degree(v)==1}
def step(G):
    C=nx.find_cycle(G)                     # list of edges of some cycle
    cyc=[u for u,_ in C]
    b=next(v for v in cyc if G.degree(v)>=3)
    i=cyc.index(b); w=cyc[(i+1)%len(cyc)]
    H=G.copy()
    if G.degree(w)>=3:
        H.remove_edge(b,w); return H
    paths=[]
    for l in pend(G):
        prev,cur=None,l; path=[l]
        while True:
            nxt=[x for x in G[cur] if x!=prev]
            if G.degree(cur)>=3 and cur!=l: break
            prev,cur=cur,nxt[0]; path.append(cur)
        paths.append(path)                 # path[-1] = root x_k, path[-2] = x_{k-1}
    ok=[P for P in paths if P[-1]!=b] or [P for P in paths if G.degree(b)>=4]
    P=ok[0]
    H.remove_edge(b,w); H.remove_edge(P[-2],P[-1]); assert not H.has_edge(P[-2],w); H.add_edge(P[-2],w)
    return H
random.seed(7); tested=0; steps=0
while tested<2000:
    n=random.randint(5,22)
    G=nx.random_labeled_tree(n) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n)
    for _ in range(random.randint(1,n)):
        u,v=random.sample(range(n),2); G.add_edge(u,v)
    P0=pend(G)
    if len(P0)<2 or nx.is_tree(G): continue
    tested+=1
    while not nx.is_tree(G):
        H=step(G); steps+=1
        assert nx.is_connected(H) and pend(H)==P0 and eu(H)<eu(G)-1e-12
        assert H.number_of_edges()==G.number_of_edges()-1
        G=H
print("lemma operation: %d random graphs, %d steps; every step kept the graph connected, kept the pendant set, cut one edge and lowered EU; all ended at trees"%(tested,steps))
