# Exact check of Conjecture 10.10 failures: C(r,1,...,1) with 2r+6 parts (n=3r+5), and the antiregular H_8 (r=1).
import itertools, numpy as np, networkx as nx, sympy as sp
from dilw import dilworth
from scipy.sparse.csgraph import shortest_path
exec(open('cg.py').read().split("def comps")[0].split("NMAX=int(sys.argv[1])")[1])
x=sp.symbols('x')
def induced_free(G):
    # threshold iff no induced 2K2, C4, P4
    for S in itertools.combinations(G.nodes(),4):
        H=G.subgraph(S)
        if any(nx.is_isomorphic(H,F) for F in (nx.Graph([(0,1),(2,3)]),nx.cycle_graph(4),nx.path_graph(4))): return False
    return True
for r in range(1,9):
    alpha=(r,)+(1,)*(2*r+5); n=sum(alpha); m=len(alpha)
    A,blocks=cgraph(alpha); G=nx.from_numpy_array(A)
    D=shortest_path(A,unweighted=True,directed=False).astype(int); Tr=D.sum(1)
    DQ=np.diag(Tr)+D
    local=sorted(set(int(Tr[bl[0]]-(1 if A[bl[0],bl[1]] else 2)) for bl in blocks if len(bl)>=2))
    target=4*r+4
    M=sp.Matrix(DQ.tolist())
    mult = n - (M - target*sp.eye(n)).rank()
    thr = induced_free(G) if n<=17 else 'skip'
    antireg = sorted(dict(G.degree()).values())
    print("r=%d alpha=(%d,1^%d) m=%d n=%d connected=%s threshold=%s Dilworth=%d  D^Q eigenvalue %d has exact multiplicity %d  local block eigenvalues=%s  -> violates 10.10: %s"%(
        r,r,2*r+5,m,n,nx.is_connected(G),thr,dilworth(A),target,mult,local,(mult>dilworth(A) and target not in local)))
    if r==1:
        print("   H_8 degrees",antireg,"charpoly factors:",sp.factor_list(M.charpoly(x).as_expr()))
