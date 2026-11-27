import networkx as nx, sys
def k4chain(k, bridge=True):
    G=nx.Graph()
    for i in range(k):
        b=4*i; G.add_edges_from([(b+x,b+y) for x in range(4) for y in range(x+1,4)])
        if i: G.add_edge(4*(i-1)+3, b)
    return G
def k4chain_shared(k):  # K4's sharing a vertex in a path
    G=nx.Graph(); v=0
    for i in range(k):
        vs=[v, v+1, v+2, v+3]; G.add_edges_from([(vs[x],vs[y]) for x in range(4) for y in range(x+1,4)]); v+=3
    return G
def diamond_ring(k):
    G=nx.Graph()
    for i in range(k):
        b=4*i; a,c1,c2,d=b,b+1,b+2,b+3
        G.add_edges_from([(a,c1),(a,c2),(c1,c2),(c1,d),(c2,d)]); G.add_edge(d,(b+4)%(4*k))
    return G
def triangle_strip(L): # triangulated ladder
    G=nx.Graph()
    for i in range(L-1):
        G.add_edges_from([(2*i,2*i+2),(2*i+1,2*i+3),(2*i,2*i+1),(2*i+1,2*i+2)])
    G.add_edge(2*L-2,2*L-1); return G
fams={}
for k in range(1,6): fams[f'K4chain_bridges_{k}']=k4chain(k)
for k in range(1,6): fams[f'K4chain_sharedvertex_{k}']=k4chain_shared(k)
for k in range(2,7): fams[f'diamond_ring_{k}']=diamond_ring(k)
for L in range(3,11): fams[f'triangle_strip_{L}']=triangle_strip(L)
for n in range(4,12): fams[f'wheel_{n}']=nx.wheel_graph(n)
for n in range(3,10): fams[f'prism_{n}']=nx.circular_ladder_graph(n)
for n in range(3,10): fams[f'ladder_{n}']=nx.ladder_graph(n)
for a,b in [(3,3),(3,4),(4,4),(3,5),(4,5)]: fams[f'grid_{a}x{b}']=nx.grid_2d_graph(a,b)
for n in range(5,12): fams[f'C{n}^2']=nx.circulant_graph(n,[1,2])
for k in range(1,6): fams[f'K4_chain_by_paths_len2_{k}']=None
with open(sys.argv[1],'w') as f, open(sys.argv[2],'w') as g:
    for name,G in fams.items():
        if G is None: continue
        G=nx.convert_node_labels_to_integers(G)
        f.write(nx.to_graph6_bytes(G,header=False).decode().strip()+'\n'); g.write(name+'\n')
