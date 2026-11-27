# T_t: branch vertices b1,b2 at distance 2 (via c); b1 has legs of lengths 3+t and 2, b2 has two leaves.
# T'_t: adjacent branch vertices a1,a2; a1 has legs 3+t and 1, a2 has legs 3 and 1.
import networkx as nx, itertools, sys
def leg(G,root,L,tag):
    prev=root
    for i in range(L):
        v=(tag,i); G.add_edge(prev,v); prev=v
def T(t):
    G=nx.Graph(); G.add_edge('b1','c'); G.add_edge('c','b2')
    leg(G,'b1',3+t,'L'); leg(G,'b1',2,'M'); leg(G,'b2',1,'P'); leg(G,'b2',1,'Q'); return G
def Tp(t):
    G=nx.Graph(); G.add_edge('a1','a2')
    leg(G,'a1',3+t,'L'); leg(G,'a1',1,'M'); leg(G,'a2',3,'P'); leg(G,'a2',1,'Q'); return G
def W(G): return sum(sum(d.values()) for _,d in nx.all_pairs_shortest_path_length(G))//2
def Ndp(G):
    r=next(iter(G)); order=list(nx.dfs_preorder_nodes(G,r)); par={r:None}
    for u,v in nx.dfs_edges(G,r): par[v]=u
    f={v:1 for v in G}; tot=0
    for v in reversed(order):
        tot+=f[v]
        if par[v] is not None: f[par[v]]*=1+f[v]
    return tot
def Nbrute(G):
    V=list(G); c=0
    for r in range(1,len(V)+1):
        for S in itertools.combinations(V,r):
            if nx.is_connected(G.subgraph(S)): c+=1
    return c
bad=0
for t in range(0,201):
    A,B=T(t),Tp(t)
    assert nx.is_tree(A) and nx.is_tree(B) and A.number_of_nodes()==B.number_of_nodes()==10+t
    assert sorted(d for _,d in A.degree())==sorted(d for _,d in B.degree())
    wa,wb,na,nb=W(A),W(B),Ndp(A),Ndp(B)
    if t<=5: assert na==Nbrute(A) and nb==Nbrute(B)
    ok = wa<wb and na<nb and wb-wa==1+t and nb-na==2
    bad+= not ok
    if t<=3 or t%50==0: print("n=%d W %d < %d, N %d < %d %s"%(10+t,wa,wb,na,nb,"OK" if ok else "FAIL"))
print("t=0..200 failures:",bad)
