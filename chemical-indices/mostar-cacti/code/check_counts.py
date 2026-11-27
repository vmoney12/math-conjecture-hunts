import networkx as nx, subprocess
for n in range(3, 13):
    cnt = 0
    out = subprocess.run(["nauty-geng", "-cq", "-d2", str(n), f"{n}:{3*(n-1)//2}"], capture_output=True, text=True).stdout.split()
    for g6 in out:
        G = nx.from_graph6_bytes(g6.encode())
        if all(len(c) >= 3 and G.subgraph(c).number_of_edges() == len(c) for c in nx.biconnected_components(G)): cnt += 1
    print(n, cnt, len(out))
