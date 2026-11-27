import sys, math, networkx as nx
from collections import defaultdict
idx={
 'Sombor':lambda x,y: math.sqrt(x*x+y*y),
 'reducedSO':lambda x,y: math.sqrt((x-1)**2+(y-1)**2),
 'EulerSO':lambda x,y: math.sqrt(x*x+y*y+x*y),
 'ellipticSO':lambda x,y:(x+y)*math.sqrt(x*x+y*y),
 'hyperbolicSO':lambda x,y: math.sqrt(x*x+y*y)/min(x,y),
 'diminishedSO':lambda x,y: math.sqrt(x*x+y*y)/(x+y),
}
for a in (0.5,0.6,0.7,0.8,0.9,0.95,0.99):
    idx[f'genSO{a}']=(lambda a: lambda x,y:(x*x+y*y)**a)(a)
girth_rows=list(idx)
delta_rows=['Sombor','reducedSO','EulerSO']+[k for k in idx if k.startswith('genSO')]
def girth_of(G):
    H=G.copy()
    while True:
        L=[v for v in H if H.degree(v)<=1]
        if not L: break
        H.remove_nodes_from(L)
    return H.number_of_nodes()
byg=defaultdict(set); byd=defaultdict(set); n=None
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes()
    D=dict(G.degree()); pairs=tuple(sorted(tuple(sorted((D[u],D[v]))) for u,v in G.edges()))
    byg[girth_of(G)].add((pairs,line.strip())) if False else byg[girth_of(G)].add(pairs)
    byd[max(D.values())].add(pairs)
def BID(f,pairs): return sum(f(x,y) for x,y in pairs)
def claim_g(f,n,g):
    if g<=n-2: return 3*f(3,2)+(n-4)*f(2,2)+f(2,1)
    if g==n-1: return 2*f(3,2)+(n-3)*f(2,2)+f(3,1)
    return n*f(2,2)
def claim_d(f,n,D):
    if D<=(n+1)//2: return D*f(D,2)+(D-2)*f(2,1)+(n+2-2*D)*f(2,2)
    return (n+1-D)*f(D,2)+(2*D-n-1)*f(D,1)+(n-D-1)*f(2,1)+f(2,2)
out=[]
for g in sorted(byg):
    for r in girth_rows:
        f=idx[r]; vals=sorted((BID(f,p),p) for p in byg[g]); mn=vals[0][0]; c=claim_g(f,n,g)
        nmin=sum(1 for v,_ in vals if abs(v-mn)<1e-9)
        st='ok' if abs(mn-c)<1e-9 else ('BEATEN' if mn<c else 'claim not attained')
        if st!='ok': out.append(f"n={n} girth={g} {r}: min={mn:.6f} claimed={c:.6f} {st} argmin_pairs={vals[0][1]}")
for D in sorted(byd):
    if D<3 or D>n-2: continue
    for r in delta_rows:
        f=idx[r]; vals=sorted((BID(f,p),p) for p in byd[D]); mn=vals[0][0]; c=claim_d(f,n,D)
        st='ok' if abs(mn-c)<1e-9 else ('BEATEN' if mn<c else 'claim not attained')
        if st!='ok': out.append(f"n={n} Delta={D} {r}: min={mn:.6f} claimed={c:.6f} {st} argmin_pairs={vals[0][1]}")
print(f"n={n} girths={len(byg)} deltas={len(byd)} issues={len(out)}")
for o in out: print(" ",o)
