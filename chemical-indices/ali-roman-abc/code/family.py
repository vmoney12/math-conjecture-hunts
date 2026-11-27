# Explicit families breaking Theorem 3.2 (lower bound) of arXiv 2411.11850, exact arithmetic.
# For each n, build the tree, check it is a tree, give an explicit Roman dominating function (RDF),
# check the RDF is valid (so Gamma_R <= its weight), and compare ABC with the claimed lower bound
# using the RDF weight (the bound only grows as Gamma_R decreases, since 1/sqrt2 - 3/4 < 0).
import networkx as nx, sympy as sp
s2=sp.sqrt(2)
def bound(n,g): return (n-1)/s2+sp.ceiling(sp.Rational(2*n,3))*(sp.Rational(3,4)-1/s2)+g*(1/s2-sp.Rational(3,4))
def abc(G): return sp.nsimplify(sum(sp.sqrt(sp.Rational(G.degree(u)+G.degree(v)-2,G.degree(u)*G.degree(v))) for u,v in G.edges()))
def spider(legs):
    G=nx.Graph(); G.add_node(0); c=1; ends=[]
    for L in legs:
        path=[0]
        for i in range(L): G.add_edge(path[-1],c); path.append(c); c+=1
        ends.append(path)
    return G,ends
def valid_rdf(G,f):
    return all(f[v]!=0 or any(f[u]==2 for u in G[v]) for v in G)
rows=[]
for n in range(11,402):
    if n%2==1:
        k=(n-1)//2; G,legs=spider([2]*k); f={v:0 for v in G}; f[0]=2
        for p in legs: f[p[2]]=1
        name=f"S(2^{k})"
    else:
        if n<14: continue
        k=(n-4)//2; G,legs=spider([3]+[2]*k); f={v:0 for v in G}; f[0]=2
        f[legs[0][2]]=2
        for p in legs[1:]: f[p[2]]=1
        name=f"S(3,2^{k})"
    assert nx.is_tree(G) and G.number_of_nodes()==n and valid_rdf(G,f)
    w=sum(f.values()); a=abc(G); b=bound(n,w)
    assert sp.simplify(a-(n-1)/s2)==0
    d=sp.N(a-b,25); rows.append((n,name,w,sp.ceiling(sp.Rational(2*n,3)),d))
    assert d<0
with open('../results/family_exact.txt','w') as fo:
    fo.write("n  tree  RDF_weight(>=Gamma_R)  ceil(2n/3)  ABC - claimed_lower_bound (ABC = (n-1)/sqrt2 exactly)\n")
    for r in rows: fo.write(f"{r[0]} {r[1]} {r[2]} {r[3]} {r[4]}\n")
    fo.write(f"all {len(rows)} cases negative (odd n 11..401, even n 14..400)\n")
print(rows[:4], rows[-1], len(rows))
