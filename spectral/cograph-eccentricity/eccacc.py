# Family E_p = K_{4p-1} v complement(K_2 U CP(p)), CP(p)=cocktail party on 2p vertices. n=6p+1.
# Claim: eccentricity matrix has an eigenvalue in (-2 - 1/p^2, -2).
import numpy as np, networkx as nx, sympy as sp
from scipy.sparse.csgraph import shortest_path
def ecc(A):
    D=shortest_path(A,unweighted=True,directed=False); e=D.max(1)
    E=np.where(D==np.minimum.outer(e,e),D,0.0); np.fill_diagonal(E,0); return E
def cp(p): return nx.complement(nx.disjoint_union_all([nx.complete_graph(2)]*p))
def build(p,t=None):
    t=4*p-1 if t is None else t
    Xb=nx.disjoint_union(nx.complete_graph(2),cp(p)); X=nx.complement(Xb)
    n=t+Xb.number_of_nodes(); A=np.zeros((n,n)); A[:t,:]=1; A[:,:t]=1
    A[t:,t:]=nx.to_numpy_array(X); np.fill_diagonal(A,0); return A
def is_cograph(G):
    import itertools
    P4=nx.path_graph(4)
    for S in itertools.combinations(G.nodes(),4):
        if nx.is_isomorphic(G.subgraph(S),P4): return False
    return True
L=sp.symbols('L')
for p in range(2,41):
    t=4*p-1; A=build(p); n=len(A)
    w=np.linalg.eigvalsh(ecc(A)); b=w[w<-2-1e-12]; lam=b.max()
    # exact secular root: f(L)=L-t+1-t*(2/(L-2)+2p/(L-(4p-4)))
    f=(L-t+1)*(L-2)*(L-(4*p-4)) - t*(2*(L-(4*p-4)) + 2*p*(L-2))
    f=sp.expand(f)
    lo=sp.Rational(-2)-sp.Rational(1,p*p); hi=sp.Rational(-2)
    s_lo=sp.sign(f.subs(L,lo)); s_hi=sp.sign(f.subs(L,hi))
    roots=[r for r in sp.Poly(f,L).nroots() if abs(sp.im(r))<1e-12]
    rr=min(roots,key=lambda r: abs(sp.re(r)-lam))
    extra=""
    if p<=4: extra=" cograph=%s"%is_cograph(nx.from_numpy_array(A))
    print("p=%2d n=%3d eig closest below -2 = %.12f  (2+lam)*p^2=%.5f  cubic root=%.12f  sign f(-2-1/p^2)=%s sign f(-2)=%s%s"%(p,n,lam,(-2-lam)*p*p,float(sp.re(rr)),s_lo,s_hi,extra),flush=True)
print("cubic:",sp.factor(sp.expand((L-(4*sp.Symbol('p')-1)+1)*(L-2)*(L-(4*sp.Symbol('p')-4)) - (4*sp.Symbol('p')-1)*(2*(L-(4*sp.Symbol('p')-4)) + 2*sp.Symbol('p')*(L-2)))))
