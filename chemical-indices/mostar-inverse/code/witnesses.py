# For each odd p in [7, 400] not in the C4-path family range, pick a bipartite witness from the exhaustive C output, recheck with networkx.
import networkx as nx, glob
from verify import mostar
fam = set()
for n in range(7, 61, 2):
    A = (3*n*n - 4*n - 35)//4; B = n*n - 2*n - 8; fam |= set(range(A, B+1, 2))
# chaining for n >= 17 is proved by A(n+2) <= B(n)+2; check numerically up to 61 and that 191..max covered
need = [p for p in range(7, 400, 2) if p not in fam and p != 13]
wit = {}
for f in sorted(glob.glob("bip*.out"), key=lambda s: int(s[3:-4])):
    for line in open(f):
        if line.startswith("MO"):
            _, p, g6 = line.split()[:3]; p = int(p)
            if p in need and p not in wit: wit[p] = g6
missing = [p for p in need if p not in wit]
out = open("bipartite_witnesses.txt", "w")
for p in sorted(wit):
    G = nx.from_graph6_bytes(wit[p].encode())
    assert nx.is_bipartite(G) and nx.is_connected(G) and mostar(G) == p
    out.write(f"{p} {wit[p]} n={G.number_of_nodes()} m={G.number_of_edges()}\n")
print("family covers", min(fam), "..", max(fam), "(odd); need witnesses for", need)
print("witnesses found and rechecked:", sorted(wit)); print("missing:", missing)
print("odd p in [191, 3000] not in family:", [p for p in range(191, 3000, 2) if p not in fam])
