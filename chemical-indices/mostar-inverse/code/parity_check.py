# Checks Mo(G) = sum_{uv in E} |Tr(u)-Tr(v)| and Mo(G) = sum_{v: deg v odd} Tr(v) (mod 2) on every connected graph with n <= 8,
# and Mo(G) = m*n (mod 2) on every connected bipartite graph with n <= 10.
import networkx as nx, subprocess
from verify import mostar
def tr(G):
    D = dict(nx.all_pairs_shortest_path_length(G)); return {u: sum(D[u].values()) for u in G}
bad = cnt = 0
for n in range(2, 9):
    for g6 in subprocess.run(["nauty-geng", "-cq", str(n)], capture_output=True, text=True).stdout.split():
        G = nx.from_graph6_bytes(g6.encode()); T = tr(G); mo = mostar(G); cnt += 1
        if mo != sum(abs(T[u]-T[v]) for u, v in G.edges()): bad += 1
        if mo % 2 != sum(T[v] for v in G if G.degree(v) % 2) % 2: bad += 1
print("connected graphs n<=8:", cnt, "failures", bad)
bad = cnt = 0
for n in range(2, 11):
    for g6 in subprocess.run(["nauty-geng", "-cbq", str(n)], capture_output=True, text=True).stdout.split():
        G = nx.from_graph6_bytes(g6.encode()); cnt += 1
        if mostar(G) % 2 != (G.number_of_edges()*n) % 2: bad += 1
print("connected bipartite graphs n<=10:", cnt, "failures", bad)
