import networkx as nx, sys, itertools
from fractions import Fraction
def min_maximal_matching(G):
    E=list(G.edges()); best=[None]
    # brute force over all edge subsets by size
    for k in range(0,len(E)+1):
        for S in itertools.combinations(E,k):
            used=set()
            ok=True
            for u,v in S:
                if u in used or v in used: ok=False;break
                used.add(u);used.add(v)
            if not ok: continue
            if all(u in used or v in used for u,v in E): return k,S
    return None
for g in sys.argv[1:]:
    G=nx.from_graph6_bytes(g.encode())
    H=sum(Fraction(2,G.degree(u)+G.degree(v)) for u,v in G.edges())
    k,S=min_maximal_matching(G)
    # also: independent domination number of line graph
    Lg=nx.line_graph(G)
    # brute: min independent dominating set in L(G)
    LV=list(Lg.nodes()); idom=None
    for r in range(1,len(LV)+1):
        for S2 in itertools.combinations(LV,r):
            s=set(S2)
            if any(Lg.has_edge(a,b) for a,b in itertools.combinations(S2,2)): continue
            if all(x in s or any(y in s for y in Lg[x]) for x in LV): idom=r;break
        if idom: break
    print(g, "n",G.number_of_nodes(),"m",G.number_of_edges(),"degrees",sorted(d for _,d in G.degree()),"H =",H,"=",float(H),"mu* =",k,"i(L(G)) =",idom,"witness",S, "VIOLATION" if H<k else "ok")
