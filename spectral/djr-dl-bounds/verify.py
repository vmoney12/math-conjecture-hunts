# Independent check of the Diaz-Julio-Rojo Conjecture 1 counterexamples (arXiv 1804.06335).
# B3 (Xue-Lin-Das-Shu, Thm 6 there): max Tr + sqrt(||D||_F^2 - sum Tr^2 / n)
# B9 (Thm 11 there): 2W/(n-1) + sqrt((n-2)/(n-1) * (||L||_F^2 - (2W)^2/(n-1))), L = Tr - D
import sympy as sp, networkx as nx, itertools, subprocess
def bounds(G, want_lam=True):
    n=G.number_of_nodes(); d=dict(nx.all_pairs_shortest_path_length(G)); V=list(G)
    Dm=sp.Matrix(n,n,lambda i,j: d[V[i]][V[j]]); Tr=[sum(Dm.row(i)) for i in range(n)]
    W2=sum(Tr); sd2=sum(x**2 for x in Dm); st2=sum(t**2 for t in Tr)
    B9=sp.Rational(W2,n-1)+sp.sqrt(sp.Rational(n-2,n-1)*(st2+sd2-sp.Rational(W2**2,n-1)))
    B3=max(Tr)+sp.sqrt(sd2-sp.Rational(st2,n))
    lam=None
    if want_lam:
        L=sp.diag(*Tr)-Dm; lam=max(sp.Matrix(L).eigenvals().keys(), key=lambda e: float(sp.re(sp.N(e,30))))
    return sp.nsimplify(B9), sp.nsimplify(B3), (sp.simplify(lam) if lam is not None else None), len(set(Tr))==1
print("Stars K_{1,n-1}: B9 = 3n-4, B3 = 2n-3 + sqrt((n-1)(5n-8)/n), largest D^L eigenvalue 2n-1")
for n in range(4,13):
    B9,B3,lam,tr=bounds(nx.star_graph(n-1))
    diff=sp.simplify(B9-B3)
    assert B9==3*n-4 and sp.simplify(B3-(2*n-3+sp.sqrt(sp.Rational((n-1)*(5*n-8),n))))==0 and lam==2*n-1
    print(n, "B9 =",B9, " B3 =",B3, "=", sp.N(B3,12), " B9-B3 =", sp.N(diff,12), " sign:", sp.sign(diff), " lambda1 =", lam)
# symbolic: B9 - B3 = (n-1) - sqrt((n-1)(5n-8)/n) > 0  <=>  n(n-1) > 5n-8  <=>  (n-2)(n-4) > 0
m=sp.symbols('n',positive=True); print("check identity:", sp.expand(m*(m-1)-(5*m-8)), "=", sp.factor(m*(m-1)-(5*m-8)))
# exhaustive recount for n <= 7 with exact arithmetic (independent of djr.cpp)
for n in range(3,8):
    out=subprocess.run(['nauty-geng','-cq',str(n)],capture_output=True).stdout.split()
    viol=0; eq=0; tot=0; ntr=0
    for g in out:
        G=nx.from_graph6_bytes(g); B9,B3,lam,tr=bounds(G,False); tot+=1
        if tr: ntr+=1; continue
        s=sp.sign(sp.nsimplify(B9-B3)) if abs(float(B9-B3))<1e-9 else (1 if float(B9-B3)>0 else -1)
        if s>0: viol+=1
        elif s==0: eq+=1
    print(f"n={n}: connected {tot}, transmission regular {ntr}, B9 > B3 strictly: {viol}, B9 = B3: {eq}")
