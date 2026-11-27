import networkx as nx, itertools, sys
def g6(s): return nx.from_graph6_bytes(s.encode())
bad=0
for line in open(sys.argv[1]):
    parts=line.split(); s=parts[1]; d=dict(p.split('=') for p in parts[2:])
    G=g6(s); V=list(G); n=len(V)
    def ind(S): return G.subgraph(S)
    def best(pred): 
        for k in range(n,0,-1):
            for S in itertools.combinations(V,k):
                if pred(ind(S)): return k
        return 0
    f=best(nx.is_forest); t=best(nx.is_tree); b=best(nx.is_bipartite)
    def ispath(H): return nx.is_tree(H) and max(dict(H.degree()).values(),default=0)<=2
    pth=best(lambda H: len(H)>0 and ispath(H))
    alpha=best(lambda H: H.number_of_edges()==0)
    kap=nx.node_connectivity(G)
    # path cover number brute: min k partition into paths. use: ham path exists for subsets
    def hampath(S):
        H=ind(S)
        if len(S)==1: return True
        for perm in itertools.permutations(S):
            if all(H.has_edge(perm[i],perm[i+1]) for i in range(len(S)-1)): return True
        return False
    from functools import lru_cache
    @lru_cache(None)
    def cov(S):
        if not S: return 0
        S=tuple(S); first=S[0]; rest=S[1:]; bestv=99
        for r in range(len(rest)+1):
            for T in itertools.combinations(rest,r):
                TT=(first,)+T
                if hampath(TT): bestv=min(bestv,1+cov(tuple(x for x in S if x not in TT)))
        return bestv
    p=cov(tuple(V))
    got=dict(f=f,tree=t,b=b,path=pth,alpha=alpha,kappa=kap,p=p)
    for k,v in got.items():
        if int(d[k])!=v: bad+=1; print('MISMATCH',s,k,d[k],v)
print('checked, mismatches',bad)
