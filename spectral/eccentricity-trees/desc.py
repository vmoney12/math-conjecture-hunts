import networkx as nx, glob, re
def describe(G):
    # diametral path via double BFS
    u=next(iter(G)); d=nx.single_source_shortest_path_length(G,u); a=max(d,key=d.get)
    d=nx.single_source_shortest_path_length(G,a); b=max(d,key=d.get)
    P=nx.shortest_path(G,a,b); S=set(P); out=[]
    for i,v in enumerate(P):
        H=G.copy(); H.remove_nodes_from([w for w in P if w!=v])
        comp=nx.node_connected_component(H,v); rest=comp-{v}
        if rest:
            # describe hanging forest: count of pendant leaves vs deeper
            depth=max(nx.single_source_shortest_path_length(H.subgraph(comp),v).values())
            out.append(f"v{i}:{len(rest)}(depth{depth})")
    return f"d={len(P)-1} "+" ".join(out)
for f in sorted(glob.glob('out*.txt'), key=lambda s:int(re.findall(r'\d+',s)[0])):
    for line in open(f):
        m=re.match(r'n=(\d+) d=(\d+) count=(\d+) rho=([\d.]+) (\S+) \| second ([\d.]+) (\S+)',line)
        if not m: continue
        n,dd=int(m[1]),int(m[2])
        if dd%2==0 and 4<=dd<=n-2:
            G=nx.from_graph6_bytes(m[5].encode()); 
            print(f"n={n} rho={float(m[4]):.6f} {describe(G)}   gap2={float(m[4])-float(m[6]):.2e}")
