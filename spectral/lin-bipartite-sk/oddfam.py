# Odd-order equality cases for k=2: G = K_{a,b} minus a biregular H (each x loses hX neighbours, each y loses hY).
# Search small (a,b,hX,hY) with random H; certify S_2 = 2n-4 exactly with sympy for the smallest found.
import numpy as np, networkx as nx, random, itertools, sympy as sp
from scipy.sparse.csgraph import shortest_path
def S2(G):
    D=shortest_path(nx.to_numpy_array(G),unweighted=True,directed=False); w=np.sort(np.linalg.eigvalsh(D))[::-1]; return w[0]+w[1],D
found={}
random.seed(1)
for n in range(9,26):
    for a in range(2,n-1):
        b=n-a
        if a>b: continue
        for hX in range(1,b):
            if (a*hX)%b: continue
            hY=a*hX//b
            if hY<1 or hY>=a: continue
            for t in range(30):
                # random biregular bipartite H via configuration with retries
                try:
                    H=nx.bipartite.configuration_model([hX]*a,[hY]*b,create_using=nx.Graph(),seed=random.randrange(10**9))
                except Exception: continue
                if any(d!=hX for d in [H.degree(i) for i in range(a)]) or any(H.degree(a+j)!=hY for j in range(b)): continue
                G=nx.complete_bipartite_graph(a,b); G.remove_edges_from(H.edges())
                if not nx.is_connected(G): continue
                s,D=S2(G)
                if abs(s-(2*n-4))<1e-8:
                    found.setdefault(n,(a,b,hX,hY,nx.to_graph6_bytes(G,header=False).decode().strip()))
                    break
            if n in found: break
        if n in found: break
for n in sorted(found): print("n=%d parts %d,%d  each X vertex misses %d, each Y vertex misses %d  g6=%s"%((n,)+found[n]))
# exact certificate for the smallest odd one
odd=[n for n in found if n%2]
if odd:
    n=min(odd); g6=found[n][4]; G=nx.from_graph6_bytes(g6.encode())
    D=sp.Matrix(shortest_path(nx.to_numpy_array(G),unweighted=True,directed=False).astype(int).tolist())
    x=sp.symbols('x'); cp=D.charpoly(x).as_expr()
    print("smallest odd n=%d exact charpoly factors:"%n, sp.factor_list(cp))
    ev=D.eigenvals(); lst=[]
    for k,mlt in sorted(ev.items(),key=lambda t:-float(sp.N(t[0]))): lst+=[k]*mlt
    print("top two:",lst[0],lst[1]," sum=",sp.nsimplify(sp.simplify(lst[0]+lst[1])),"  2n-4=",2*n-4)
