# Second code path: networkx builds L(L(T)) explicitly; exact rational comparison with the path.
import networkx as nx, sys
from fractions import Fraction
def tree_343(n, legs):
    # A-B-C path; A has legs a1,a2; B has legs b1,b2; C has legs c1,c2 (legs given as edge counts)
    G=nx.Graph(); G.add_edge('A','B'); G.add_edge('B','C'); k=0
    for root,L in zip(['A','A','B','B','C','C'],legs):
        prev=root
        for i in range(L): G.add_edge(prev,k); prev=k; k+=1
    assert G.number_of_nodes()==n and nx.is_tree(G)
    return G
n=int(sys.argv[1]); legs=list(map(int,sys.argv[2:8]))
G=tree_343(n,legs)
L2=nx.line_graph(nx.line_graph(G))
w2=int(nx.wiener_index(L2)); w=int(nx.wiener_index(G))
Pn=nx.path_graph(n); P2=nx.line_graph(nx.line_graph(Pn))
pw2=int(nx.wiener_index(P2)); pw=int(nx.wiener_index(Pn))
r=Fraction(w2,w); p=Fraction(pw2,pw)
print('n',n,'max degree',max(d for _,d in G.degree()),'W(T)',w,'W(L2 T)',w2,'R2',r,float(r),'| path',p,float(p),'| R2(T)<R2(P_n):',r<p)
