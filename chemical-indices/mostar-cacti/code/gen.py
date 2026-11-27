# All proper cacti (connected, every block a cycle) with n <= N vertices, up to isomorphism (nauty labelg canonical forms).
# Every proper cactus with >= 2 cycles arises from a smaller one by gluing a cycle C_j at one vertex (remove an end block).
import networkx as nx, subprocess, sys
N = int(sys.argv[1])
def canon(gs):
    inp = "".join(nx.to_graph6_bytes(g, header=False).decode() for g in gs)
    out = subprocess.run(["nauty-labelg", "-q"], input=inp, capture_output=True, text=True).stdout.split()
    return out
levels = {n: set() for n in range(3, N+1)}
for k in range(3, N+1): levels[k] |= set(canon([nx.cycle_graph(k)]))
for n in range(3, N+1):
    cur = sorted(levels[n]); new = []
    for g6 in cur:
        G = nx.from_graph6_bytes(g6.encode())
        for v in G.nodes():
            for j in range(3, N - n + 2):
                H = G.copy(); prev = v
                for t in range(j-1):
                    H.add_edge(prev, ("x", t)); prev = ("x", t)
                H.add_edge(prev, v); H = nx.convert_node_labels_to_integers(H)
                new.append(H)
    if new:
        for c in canon(new):
            m = len(nx.from_graph6_bytes(c.encode()))
            levels[m].add(c)
with open(f"cacti_le{N}.g6", "w") as f:
    for n in range(3, N+1):
        for g6 in sorted(levels[n]): f.write(g6 + "\n")
print({n: len(levels[n]) for n in levels})
