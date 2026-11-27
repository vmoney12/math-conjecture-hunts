import networkx as nx, itertools
from fractions import Fraction
def W(G): return sum(sum(d.values()) for _,d in nx.all_pairs_shortest_path_length(G))//2
def Nsub(G):
    V=list(G); c=0
    for r in range(1,len(V)+1):
        for S in itertools.combinations(V,r):
            if nx.is_connected(G.subgraph(S)): c+=1
    return c
def Nu(G,u):  # subtrees containing u, by rooted DP
    def f(v,p):
        r=1
        for w in G[v]:
            if w!=p: r*=1+f(w,v)
        return r
    return f(u,None)
def Tr(G,u): return sum(nx.single_source_shortest_path_length(G,u).values())
pairs=[('IpH?GD??G','IpEA?C@O?'),('IpH?I?@O?','IpaA?C@O?'),('Ip_I?CA?_','IpICA?@?G'),('IpH?GH??G','IpIA?C@O?'),('IpOGQ?@?O','Ip`?GCCO?'),('IpH?I@?O?','IpOGOOGO?')]
for a,b in pairs:
    T=nx.from_graph6_bytes(a.encode()); U=nx.from_graph6_bytes(b.encode())
    good=[(u,v) for u in T for v in U if T.degree(u)==U.degree(v) and Tr(T,u)<=Tr(U,v) and Nu(T,u)<=Nu(U,v)]
    print(a,b,"W",W(T),W(U),"N",Nsub(T),Nsub(U),"edges T",sorted(T.edges()),"edges T'",sorted(U.edges()))
    print("   attachment pairs (u,u') with equal degree, Tr(u)<=Tr(u'), N_u<=N_u':",good[:6], len(good))

print("---- all attachment pairs for pair 1, with degrees")
T=nx.from_graph6_bytes(pairs[0][0].encode()); U=nx.from_graph6_bytes(pairs[0][1].encode())
for u in T:
    for v in U:
        if T.degree(u)==U.degree(v) and Tr(T,u)<=Tr(U,v) and Nu(T,u)<=Nu(U,v):
            print(u,v,"deg",T.degree(u),"Tr",Tr(T,u),Tr(U,v),"N_u",Nu(T,u),Nu(U,v))
