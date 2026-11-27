import networkx as nx, subprocess, sys, itertools
out=open('fam.g6','w'); seen=set(); cnt=0
def emit(G):
    global cnt
    if G.number_of_nodes()<2 or G.number_of_nodes()>18 or not nx.is_connected(G): return
    G=nx.convert_node_labels_to_integers(G)
    c=nx.weisfeiler_lehman_graph_hash(G)
    key=(c,G.number_of_edges())
    s=nx.to_graph6_bytes(G,header=False).decode().strip()
    out.write(s+'\n'); cnt+=1
bases=[]
for k in range(2,7):
    r=subprocess.run(['nauty-geng','-cq',str(k)],capture_output=True,text=True).stdout.split()
    bases+= [nx.from_graph6_bytes(x.encode()) for x in r]
for B in bases:
    for t in (2,3):
        emit(nx.lexicographic_product(B,nx.complete_graph(t)))
        emit(nx.lexicographic_product(B,nx.empty_graph(t)))
    emit(nx.corona(B,nx.complete_graph(1)) if hasattr(nx,'corona') else nx.Graph())
    # pendant at every vertex
    H=B.copy(); m=max(H.nodes())+1
    for v in list(B.nodes()): H.add_edge(v,m); m+=1
    emit(H)
    # pendant path of length 2 at each vertex
    H=B.copy(); m=max(H.nodes())+1
    for v in list(B.nodes()): H.add_edge(v,m); H.add_edge(m,m+1); m+=2
    emit(H)
    emit(nx.cartesian_product(B,nx.complete_graph(2)))
    emit(nx.strong_product(B,nx.complete_graph(2)))
    emit(nx.tensor_product(B,nx.complete_graph(3)))
    for m in (2,3,4):
        emit(nx.join(B,nx.empty_graph(m)) if hasattr(nx,'join') else nx.Graph())
# cycles and paths blown up
for n in range(3,10):
    for t in (2,3,4):
        for H in (nx.complete_graph(t), nx.empty_graph(t), nx.path_graph(t)):
            emit(nx.lexicographic_product(nx.cycle_graph(n),H))
            emit(nx.lexicographic_product(nx.path_graph(n),H))
print(cnt)
