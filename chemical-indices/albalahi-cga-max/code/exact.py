# Exact check: cGA(K_{floor(n/2)} minus a triangle, joined with an empty graph on ceil(n/2) vertices)
#   vs cGA(conjectured graph K^-_{floor(n/2)} joined with an empty graph on ceil(n/2) vertices).
# Both graphs are built in networkx, cGA is summed edge by edge as exact sympy radicals,
# and the sign of the difference is certified with 60-digit evaluation (error far below the gap).
import sys, networkx as nx, sympy as sp
def cga_exact(G):
    d=dict(G.degree()); s=0
    for u,v in G.edges():
        x,y=max(d[u],d[v]),min(d[u],d[v]); s+=sp.sqrt(sp.Integer(x*x-y*y))/x
    return sp.nsimplify(s) if False else s
def join_empty(H,b):
    G=H.copy(); a=H.number_of_nodes()
    for j in range(a,a+b):
        G.add_node(j)
        for i in range(a): G.add_edge(i,j)
    return G
def conj(n):
    a=n//2; H=nx.complete_graph(a); H.remove_edge(0,1); return join_empty(H,n-a)
def tri(n):
    a=n//2; H=nx.complete_graph(a); H.remove_edges_from([(0,1),(0,2),(1,2)]); return join_empty(H,n-a)
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n in range(lo,hi+1):
    G0,G1=conj(n),tri(n)
    assert nx.is_connected(G0) and nx.is_connected(G1) and G0.number_of_nodes()==n==G1.number_of_nodes()
    c0,c1=cga_exact(G0),cga_exact(G1); D=sp.simplify(c1-c0)
    val=sp.N(D,60)
    if n<=13 or n%100==0 or val<=0: print(n,"conj",sp.N(c0,20),"triangle",sp.N(c1,20),"diff",sp.N(D,20),"exact diff",D if n<=13 else "")
    assert val>1e-6, n
print("all n in [%d,%d]: triangle graph beats the conjectured graph"%(lo,hi))
