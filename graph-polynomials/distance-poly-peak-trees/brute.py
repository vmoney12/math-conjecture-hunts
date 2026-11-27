import sys, networkx as nx, sympy as sp
x=sp.symbols('x'); bad=0; cnt=0
for line in sys.stdin:
    s,*ds=line.split(); ds=list(map(int,ds))
    G=nx.from_sparse6_bytes(s.encode()); n=G.number_of_nodes()
    dist=dict(nx.all_pairs_shortest_path_length(G))
    D=sp.Matrix(n,n,lambda i,j: dist[i][j])
    p=sp.Poly((D-x*sp.eye(n)).det(method='berkowitz'),x)
    dk=[sp.Rational((-1)**(n-1)*p.coeff_monomial(x**k),2**(n-k-2)) for k in range(n-1)]
    cnt+=1
    if dk!=ds: bad+=1; print("MISMATCH",s,dk,ds)
print("checked",cnt,"mismatches",bad)
