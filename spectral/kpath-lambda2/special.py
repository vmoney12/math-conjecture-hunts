import sys, networkx as nx
n,k=int(sys.argv[1]),int(sys.argv[2])
def fan(n,k):  # K_{k-1} join P_{n-k+1}
    G=nx.complete_graph(k-1); P=nx.path_graph(range(k-1,n)); G.add_edges_from(P.edges())
    for i in range(k-1):
        for j in range(k-1,n): G.add_edge(i,j)
    return G
def ppow(n,k):
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((i,j) for i in range(n) for j in range(i+1,min(n,i+k+1))); return G
def weak(n,k):  # K_{k-1} join P_{n-k} (clique 0..k-2, path k-1..n-2), plus v=n-1 adjacent to (clique minus vertex 0) + p1,p2
    G=nx.complete_graph(k-1); path=list(range(k-1,n-1)); G.add_edges_from(zip(path,path[1:]))
    for i in range(k-1):
        for j in path: G.add_edge(i,j)
    v=n-1; G.add_node(v)
    for i in range(1,k-1): G.add_edge(v,i)
    G.add_edge(v,path[0]); G.add_edge(v,path[1]); return G
for name,G in [("fan",fan(n,k)),("ppow",ppow(n,k)),("weak",weak(n,k))]:
    print(name, nx.to_graph6_bytes(G,header=False).decode().strip())
