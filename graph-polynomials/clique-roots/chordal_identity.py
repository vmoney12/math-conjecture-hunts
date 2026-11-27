# Check C(G,x) = sum_i (1+x)^{|Q_i|} - sum_j (1+x)^{|S_j|} over a clique tree, on random connected chordal graphs,
# and real-rootedness for l-connected K_{l+3}-free chordal graphs (Teimoori Faal, arXiv 2112.09744 Conj 4.3).
import random, networkx as nx, sympy as sp
x=sp.symbols('x')
def cpoly(G):
    c={}
    for K in nx.enumerate_all_cliques(G): c[len(K)]=c.get(len(K),0)+1
    return sp.expand(1+sum(v*x**k for k,v in c.items()))
def tree_poly(G):
    Q=[frozenset(q) for q in nx.find_cliques(G)]
    H=nx.Graph(); H.add_nodes_from(range(len(Q)))
    for i in range(len(Q)):
        for j in range(i+1,len(Q)):
            w=len(Q[i]&Q[j])
            if w: H.add_edge(i,j,weight=w)
    T=nx.maximum_spanning_tree(H)   # a max-weight spanning tree of the clique graph is a clique tree
    return sp.expand(sum((1+x)**len(q) for q in Q)-sum((1+x)**len(Q[i]&Q[j]) for i,j in T.edges()))
random.seed(1); bad=0; tested=0; conj=0
for trial in range(3000):
    n=random.randint(3,14); G=nx.complete_graph(random.randint(1,4))
    while G.number_of_nodes()<n:
        Qs=list(nx.find_cliques(G)); q=random.choice(Qs); k=random.randint(1,len(q))
        S=random.sample(q,k); v=G.number_of_nodes(); G.add_node(v); G.add_edges_from((v,u) for u in S)
    assert nx.is_chordal(G)
    tested+=1
    if sp.expand(cpoly(G)-tree_poly(G))!=0: bad+=1
    l=nx.node_connectivity(G) if not nx.is_isomorphic(G,nx.complete_graph(n)) else n-1
    om=max(map(len,nx.find_cliques(G)))
    if l>=1 and om<=l+2:
        P=sp.Poly(cpoly(G),x); conj+=1
        if len(sp.real_roots(P))<P.degree(): print('Conj 4.3 FAILS', nx.to_graph6_bytes(G)); bad+=1
print('random chordal graphs',tested,'identity failures',bad,'graphs in some Conj 4.3 class',conj)
