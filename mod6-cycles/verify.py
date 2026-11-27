# independent check with networkx: cycle lengths of the extremal blocks and of glued constructions
import networkx as nx, sys, random, subprocess
def lens(G):
    return sorted({len(c) for c in nx.simple_cycles(G)})
def bad(G, res):
    return [l for l in lens(G) if l % 6 in res]
# 1. the 11-vertex block: W5 with each spoke subdivided
W = nx.Graph()
for i in range(5):
    W.add_edge(f"r{i}", f"r{(i+1)%5}")      # rim
    W.add_edge("hub", f"s{i}"); W.add_edge(f"s{i}", f"r{i}")   # subdivided spoke
print("W5 subdivided:", W.number_of_nodes(), "vertices", W.number_of_edges(), "edges, cycle lengths", lens(W), "bad", bad(W, {3, 4}))
g6 = nx.to_graph6_bytes(W, header=False).decode().strip()
H = nx.from_graph6_bytes(b"J?AADBOQP{?")
print("same as J?AADBOQP{? :", nx.is_isomorphic(W, H))
# 2. glue k copies along a path of cut vertices: n = 10k+1, e = 15k
for k in (2, 3, 5):
    G = nx.Graph(); prev = None
    for j in range(k):
        m = {v: (j, v) for v in W}
        if prev is not None: m["hub"] = prev          # share the hub with the previous copy's rim vertex
        G.add_edges_from((m[a], m[b]) for a, b in W.edges())
        prev = m["r0"]
    n, e = G.number_of_nodes(), G.number_of_edges()
    print(f"k={k}: n={n} e={e} 1.5(n-1)={1.5*(n-1)} paper={3*((n-2)//2)} bad={bad(G,{3,4})}")
# 3. random cross-check of the C checker against networkx
rng = random.Random(1); mism = 0
for t in range(300):
    n = rng.randint(5, 10); G = nx.gnm_random_graph(n, rng.randint(n, 2*n), seed=rng.randint(0, 10**9))
    s = nx.to_graph6_bytes(G, header=False)
    for res in ("3 4", "0 4"):
        out = subprocess.run(["./cl"] + res.split(), input=s, capture_output=True).stdout.strip()
        mine = not bad(G, {int(x) for x in res.split()})
        if bool(out) != mine: mism += 1
print("checker vs networkx mismatches on 600 random tests:", mism)
