import networkx as nx, numpy as np, subprocess, sys
def A(g):
    s=nx.to_graph6_bytes(nx.convert_node_labels_to_integers(g),header=False).decode().strip()
    out=subprocess.run(['./acyclic','all'],input=s+'\n',capture_output=True,text=True).stdout
    return [int(t) for t in out.split(' | ')[1].split()]
def minreal(a):
    r=np.roots(a[::-1]); re=[z.real for z in r if abs(z.imag)<1e-6*max(1,abs(z))]; return min(re)
def D(H):
    g=nx.Graph(); g.add_nodes_from(('x',v) for v in H.nodes())
    for (a,b) in H.edges():
        u,w=('p',a,b,0),('p',a,b,1); g.add_edge(u,w)
        for x in (a,b):
            g.add_edge(u,('x',x)); g.add_edge(w,('x',x))
    return g
tests=[('C%d'%m,nx.cycle_graph(m)) for m in range(3,8)]+[('P%d'%m,nx.path_graph(m)) for m in (3,4,5,6)]+[('K4',nx.complete_graph(4)),('K1,3',nx.star_graph(3)),('K2,3',nx.complete_bipartite_graph(2,3))]
for name,H in tests:
    g=D(H); n=g.number_of_nodes()
    if n>21: continue
    a=A(g); B=n*n/2+5*n/2-17
    print(name,'n=',n,'A=',a,'minreal %.2f'%minreal(a),'J_n > -%.1f'%B)
