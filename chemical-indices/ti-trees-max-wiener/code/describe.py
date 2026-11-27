# Describe a tree from a 1-based parent array: its longest path (spine) and what hangs off it; verify TI and W with networkx.
import sys, networkx as nx
def from_par(a):
    G=nx.Graph(); G.add_nodes_from(range(1,len(a)+1))
    for i,p in enumerate(a,1):
        if p: G.add_edge(i,p)
    return G
def describe(G):
    u=max(nx.single_source_shortest_path_length(G,next(iter(G))).items(),key=lambda x:x[1])[0]
    d=nx.single_source_shortest_path_length(G,u); v=max(d,key=d.get)
    P=nx.shortest_path(G,u,v); S=set(P); out=[]
    for i,x in enumerate(P,1):
        for y in G[x]:
            if y not in S:
                H=G.copy(); H.remove_edge(x,y); comp=nx.node_connected_component(H,y)
                isp = all(G.degree(z)<=2 for z in comp)
                out.append((i, len(comp), "path" if isp else "tree"))
    return len(P), out
def W(G): return sum(sum(d.values()) for _,d in nx.all_pairs_shortest_path_length(G))//2
def TI(G):
    t=[sum(nx.single_source_shortest_path_length(G,x).values()) for x in G]; return len(set(t))==len(t)
for line in sys.stdin:
    a=list(map(int,line.split()));
    if not a: continue
    G=from_par(a); L,out=describe(G)
    print("n=%d W=%d TI=%s spine P_%d, hanging (position on spine, size, kind):"%(len(a),W(G),TI(G),L),out)
