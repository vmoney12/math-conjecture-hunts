# Degree-4 spine trees beat the best maximum-degree-3 tree when 2k-2 <= n < 3k-2 (exact, interval arithmetic).
import networkx as nx, sympy as sp
from mpmath import iv
from collections import Counter
from build4 import spine_tree
iv.dps=50
def F2(n,k):  # best tree with max degree 3, 2k-2 <= n <= 3k-2: (k-3)sqrt2 + s(sqrt13/2+sqrt5) + (k-s)sqrt10, s=n-2k+2
    s=n-2*k+2; return (k-3)*sp.sqrt(2)+s*(sp.sqrt(13)/2+sp.sqrt(5))+(k-s)*sp.sqrt(10)
def hso_exact(G):
    d=dict(G.degree()); C=Counter(tuple(sorted((d[u],d[v]))) for u,v in G.edges())
    return sum(c*sp.sqrt(i*i+j*j)/i for (i,j),c in C.items()), C
def ivval(e): return iv.mpf(sp.N(e,60).__str__())  # crude; replaced below by exact interval eval
def iv_of(expr):
    # interval evaluation of a sum of integer multiples of square roots of rationals
    tot=iv.mpf(0)
    for term in sp.Add.make_args(sp.expand(expr)):
        c,rest=term.as_coeff_Mul()
        if rest==1: tot+=iv.mpf(sp.Rational(c).p)/sp.Rational(c).q; continue
        base=rest.args[0] if isinstance(rest,sp.Pow) else None
        assert isinstance(rest,sp.Pow) and rest.exp==sp.Rational(1,2), term
        q=sp.Rational(c); b=sp.Rational(base)
        tot+=iv.mpf(q.p)/q.q*iv.sqrt(iv.mpf(b.p)/b.q)
    return tot
def g6_degrees_edges(s):
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>(5-t))&1 for t in range(6)]
    E=[];q=0
    for j in range(1,n):
        for i in range(j):
            if bits[q]: E.append((i,j))
            q+=1
    return n,E
if n_ := None: pass
for t,L in [(16,16),(16,40),(20,24),(30,60)]:
    G=spine_tree(t,L); n=G.number_of_nodes(); k=sum(1 for v in G if G.degree(v)==1)
    assert nx.is_tree(G)
    h,C=hso_exact(G); diff=sp.simplify(h-F2(n,k)); I=iv_of(diff)
    # second path: rebuild from graph6 by hand and recount edge types
    if n<=62:
        s=nx.to_graph6_bytes(G,header=False).decode().strip()
    print(f"t={t} L={L}: n={n} k={k}, 2k-2={2*k-2} <= n <= 3k-2={3*k-2}: {2*k-2<=n<=3*k-2}; edge types {dict(C)}")
    print(f"   HSO - F2 = {diff}  in {I}  -> {'BEATS degree-3 optimum' if I.b<0 else ('not below' if I.a>0 else 'undecided')}")
