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
