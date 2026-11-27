from mpmath import iv
iv.dps=50
import networkx as nx
def D(n,nu):
    n=iv.mpf(n); nu=iv.mpf(nu); s2=iv.sqrt(2)
    T=s2*(nu+1)+(n-3-nu)*iv.sqrt((n-3)/(n-2))
    H=s2*nu+iv.sqrt((n+nu-2)/((n-1)*(nu+1)))+(n-2-nu)*iv.sqrt((n-2)/(n-1))
    return T-H
def H_graph(n,nu):
    G=nx.star_graph(n-1)  # centre 0, leaves 1..n-1
    for k in range(2,2+nu): G.add_edge(1,k)
    return G
def T_graph(n,nu):
    G=nx.Graph(); a,b=0,1
    for v in range(2,n): G.add_edge(a,v)
    for v in range(2,2+nu+1): G.add_edge(b,v)
    return G
def abc(G):
    d=dict(G.degree()); return sum(iv.sqrt(iv.mpf(d[u]+d[v]-2)/(d[u]*d[v])) for u,v in G.edges())
# n0(nu): smallest n >= nu+3 with D>0 certified, and check D>0 for all larger n up to 5000 (monotone check)
for nu in range(5,31):
    n0=None
    for n in range(nu+3,20000):
        d=D(n,nu)
        if d.a>0: n0=n; break
    # verify stays positive afterwards up to n0+3000
    ok=all(D(n,nu).a>0 for n in range(n0,n0+3000,7))
    # second code path for n0
    G1,G2=H_graph(n0,nu),T_graph(n0,nu)
    assert nx.is_connected(G1) and nx.is_connected(G2) and G1.number_of_edges()==G2.number_of_edges()==n0+nu-1
    diff=abc(G2)-abc(G1)
    print(nu,'n0=',n0,'stays positive:',ok,'networkx diff',diff.a>0, float(diff.a))
