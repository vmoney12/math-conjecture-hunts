# Build a connected simple graph with a given joint degree matrix, then verify GA = ABC exactly.
import sys, random, itertools, json
import networkx as nx
def build(m, n, seed=1):
    rng=random.Random(seed)
    verts={}; vid=0
    for d in sorted(n):
        verts[d]=list(range(vid,vid+n[d])); vid+=n[d]
    deg={v:d for d in verts for v in verts[d]}
    # stub partner labels, spread evenly
    need={d:{} for d in n}
    for (x,y),k in m.items():
        need[x][y]=need[x].get(y,0)+k
        need[y][x]=need[y].get(x,0)+k  # for x==y this counts 2k stubs, right
    stubs={}  # (vertex) -> list of partner degrees
    for d in n:
        labels=[]
        for y,k in sorted(need[d].items()): labels+= [y]*k
        assert len(labels)==d*n[d], (d,len(labels),d*n[d])
        vs=verts[d]
        for i,lab in enumerate(labels):  # round robin
            stubs.setdefault(vs[i%len(vs)],[]).append(lab)
    for attempt in range(200):
        G=nx.Graph(); G.add_nodes_from(range(vid)); ok=True
        for (x,y),k in m.items():
            A=[v for v in verts[x] for lab in stubs[v] if lab==y]
            if x==y:
                rng.shuffle(A); pairs=list(zip(A[0::2],A[1::2]))
            else:
                B=[v for v in verts[y] for lab in stubs[v] if lab==x]
                rng.shuffle(A); rng.shuffle(B); pairs=list(zip(A,B))
            for a,b in pairs:
                if a==b or G.has_edge(a,b): ok=False; break
                G.add_edge(a,b)
            if not ok: break
        if ok: break
    else:
        raise SystemExit('no simple matching found')
    # connect components with JDM-preserving swaps
    it=0
    while not nx.is_connected(G) and it<100000:
        it+=1
        comps=list(nx.connected_components(G))
        comps.sort(key=len)
        C1=comps[0]; rest=set(G)-C1
        br=set(frozenset(e) for e in nx.bridges(G))
        E1=[e for e in G.subgraph(C1).edges()]
        E2=[e for e in G.subgraph(rest).edges()]
        rng.shuffle(E1); rng.shuffle(E2); done=False
        for (a,b) in E1:
            for (a,b) in ((a,b),(b,a)):
                for (c,d) in E2[:4000]:
                    for (c,d) in ((c,d),(d,c)):
                        if deg[b]!=deg[d]: continue
                        if frozenset((a,b)) in br and frozenset((c,d)) in br: continue
                        if G.has_edge(a,d) or G.has_edge(c,b): continue
                        G.remove_edge(a,b); G.remove_edge(c,d); G.add_edge(a,d); G.add_edge(c,b); done=True; break
                    if done: break
                if done: break
            if done: break
        if not done: raise SystemExit('stuck')
    return G
if __name__=='__main__':
    m=eval(sys.argv[1]); n=eval(sys.argv[2])
    G=build(m,n)
    print('n',G.number_of_nodes(),'m',G.number_of_edges(),'connected',nx.is_connected(G))
    nx.write_graph6(G, sys.argv[3], header=False)
