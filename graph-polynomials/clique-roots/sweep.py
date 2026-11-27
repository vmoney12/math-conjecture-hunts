# Sweep the univariate claims over all graphs: Paper 1 Thm 2.4 (real root in [-1,0)),
# Paper 2 Prop 3.5 (alpha <= -1/zeta), Paper 1 Thm 4.3 (zeta_G >= zeta_H for H a quotient of G by independent sets).
import sys, networkx as nx, numpy as np, sympy as sp
from networkx.algorithms.approximation import maximum_independent_set
X=sp.symbols('x')
def cpoly(G):
    c=[1]
    for K in nx.enumerate_all_cliques(G):
        k=len(K)
        while len(c)<=k: c.append(0)
        c[k]+=1
    return c
def zeta(c):
    r=np.roots(c[::-1]); re=[z.real for z in r if abs(z.imag)<1e-9 and z.real<0]
    return max(re) if re else None
def exact_zeta(c):
    P=sp.Poly(sum(ci*X**i for i,ci in enumerate(c)),X); rr=[r for r in sp.real_roots(P) if r<0]
    return max(rr) if rr else None
def partitions(s):
    if not s: yield []; return
    f=s[0]
    for p in partitions(s[1:]):
        for i in range(len(p)):
            yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
bad24=bad35=bad43=0; ng=0
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); ng+=1
    c=cpoly(G); z=zeta(c)
    if z is None or z< -1-1e-12:
        if exact_zeta(c) is None or exact_zeta(c)< -1: bad24+=1; print("2.4 fail",line.strip(),c)
    a=len(max(nx.find_cliques(nx.complement(G)),key=len)) if G.number_of_nodes()>0 else 0
    if z is not None and a> -1/z+1e-9:
        ez=exact_zeta(c)
        if a> -1/ez: bad35+=1; print("3.5 fail",line.strip(),c,a)
    if len(sys.argv)>1:
        V=list(G.nodes()); E=set(map(frozenset,G.edges()))
        for p in partitions(V):
            if len(p)==len(V): continue
            if any(frozenset((u,v)) in E for b in p for u in b for v in b if u<v): continue
            idx={v:i for i,b in enumerate(p) for v in b}
            H=nx.Graph(); H.add_nodes_from(range(len(p))); H.add_edges_from((idx[u],idx[v]) for u,v in G.edges())
            zh=zeta(cpoly(H))
            if zh is not None and z is not None and z<zh-1e-9:
                if exact_zeta(c)<exact_zeta(cpoly(H)): bad43+=1; print("4.3 fail",line.strip(),p,c,cpoly(H)); break
print("graphs",ng,"fails 2.4",bad24,"3.5",bad35,"4.3",bad43)
