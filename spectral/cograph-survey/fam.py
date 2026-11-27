# G_m = K1 v (K1 + m K2): exact distance spectrum and the eigenvalue just below -2.
import sympy as sp, numpy as np, networkx as nx
x,m=sp.symbols('x m')
def G(mm):
    H=nx.Graph(); H.add_node('c'); H.add_node('p'); H.add_edge('c','p')
    for i in range(mm):
        H.add_edge(('a',i),('b',i)); H.add_edge('c',('a',i)); H.add_edge('c',('b',i))
    return H
p=x**3-(4*m-3)*x**2-(10*m+1)*x-(4*m+3)
print("p(-2) =",sp.expand(p.subs(x,-2)), "  p(-2-t) =",sp.expand(p.subs(x,-2-sp.Symbol('t'))))
for mm in [1,2,3,4,5,6,10,20,50,100]:
    H=G(mm); n=H.number_of_nodes()
    D=sp.Matrix(nx.floyd_warshall_numpy(H).astype(int).tolist())
    if mm<=6:
        cp=sp.factor(D.charpoly(x).as_expr())
        target=sp.expand((x+3)**(mm-1)*(x+1)**mm*p.subs(m,mm))
        ok = sp.expand(D.charpoly(x).as_expr()-target)==0
    else:
        ok='(numpy only)'
        cp=''
    pm=sp.Poly(p.subs(m,mm),x)
    roots=sorted(sp.real_roots(pm),key=lambda r:float(r))
    r0=[r for r in roots if float(r)<-2][0]
    w=np.linalg.eigvalsh(np.array(D.tolist(),dtype=float))
    below=w[w<-2-1e-9]
    print("m=%3d n=%3d charpoly=(x+3)^(m-1)(x+1)^m p(x): %s  root below -2: %.9f  numpy closest below -2: %.9f  in (-2-1/(2m),-2): %s"%(mm,n,ok,float(r0),below.max(),-2-1/(2*mm)<float(r0)<-2))
