import sys, math, networkx as nx
INF=10**9
def roman(G):
    r=next(iter(G)); order=list(nx.dfs_preorder_nodes(G,r)); par={r:None}
    for u in order:
        for w in G[u]:
            if w!=par[u]: par[w]=u
    # states: A=val2, B=val1, C=val0 dominated by a child with 2, D=val0 not dominated (needs parent 2)
    A={};B={};C={};D={}
    for u in reversed(order):
        ch=[w for w in G[u] if w!=par[u]]
        A[u]=2+sum(min(A[w],B[w],C[w],D[w]) for w in ch)
        B[u]=1+sum(min(A[w],B[w],C[w]) for w in ch)
        base=sum(min(A[w],B[w],C[w]) for w in ch)
        D[u]=base
        if ch:
            C[u]=min(base-min(A[w],B[w],C[w])+A[w] for w in ch)
        else: C[u]=INF
    return min(A[r],B[r],C[r])
def abc(G):
    return sum(math.sqrt((G.degree(u)+G.degree(v)-2)/(G.degree(u)*G.degree(v))) for u,v in G.edges())
s2=1/math.sqrt(2)
best={}
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes()
    g=roman(G); a=abc(G)
    lo=(n-1)*s2+math.ceil(2*n/3)*(0.75-s2)+g*(s2-0.75)
    hi=math.sqrt((n-g+1)*(n-g))-(g-2)*(0.5-3/math.sqrt(5))
    k=g
    b=best.setdefault(k,[1e9,None,-1e9,None,0])
    b[4]+=1
    if a<b[0]: b[0]=a;b[1]=line.strip()
    if a>b[2]: b[2]=a;b[3]=line.strip()
for g in sorted(best):
    mn,gm,mx,gx,c=best[g]
    lo=(n-1)*s2+math.ceil(2*n/3)*(0.75-s2)+g*(s2-0.75)
    hi=math.sqrt((n-g+1)*(n-g))-(g-2)*(0.5-3/math.sqrt(5))
    print(f"n={n} GR={g} trees={c} minABC={mn:.5f} bound_min={lo:.5f} {'FAIL' if mn<lo-1e-9 else 'ok'} {gm} | maxABC={mx:.5f} bound_max={hi:.5f} {'FAIL' if mx>hi+1e-9 else 'ok'} {gx}")
