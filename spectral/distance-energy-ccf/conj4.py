import networkx as nx, sys
def is_kite(G):
    # clique C, vertex v adjacent to >=1 vertices of C, pendant path from v (possibly empty)
    n=G.number_of_nodes(); V=set(G)
    for v in G:
        nbrs=set(G[v])
        for w in [None]+list(nbrs):
            tail=[]
            if w is not None:
                prev,cur=v,w; ok=True
                while True:
                    tail.append(cur)
                    others=[u for u in G[cur] if u!=prev]
                    if len(others)==0: break
                    if len(others)>1: ok=False; break
                    prev,cur=cur,others[0]
                    if cur in tail or cur==v: ok=False; break
                if not ok: continue
            C=V-{v}-set(tail)
            if not C: continue
            if any(not G.has_edge(a,b) for a in C for b in C if a<b): continue
            if not (nbrs & C): continue
            if nbrs - C - ({w} if w is not None else set()): continue
            if any(set(G[t]) & C for t in tail): continue
            return True
    return False
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('m='): continue
        p=line.split(); m=int(p[0][2:]); gs=p[3:]
        n=nx.from_graph6_bytes(gs[0].encode()).number_of_nodes()
        if 2*m>(n-2)*(n-3): continue
        res=[is_kite(nx.from_graph6_bytes(g.encode())) for g in gs]
        if not all(res): print('NOT KITE',fn,'n',n,'m',m,[g for g,r in zip(gs,res) if not r], 'kite maximizers',sum(res),'of',len(res))
print('checked')
