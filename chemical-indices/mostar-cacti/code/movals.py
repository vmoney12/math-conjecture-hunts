import networkx as nx, sys
sys.path.insert(0, '/home/user/ci/mostar')
from verify import mostar
N = int(sys.argv[1]); P = 4*(N-3)  # cacti with >= 2 cycles and n > N have Mo >= 4(n-3) > P... (n >= N+1 gives >= 4(N-2))
vals = {}
for line in open(f"cacti_le{N}.g6"):
    G = nx.from_graph6_bytes(line.strip().encode()); mo = mostar(G); n = len(G)
    assert mo % 2 == 0
    if G.number_of_edges() > n: assert mo >= 4*(n-3), (line, mo)
    vals.setdefault(mo, (n, line.strip()))
bound = 4*(N+1-3)
print("complete below", bound, ":", sorted(v for v in vals if v < bound))
print("missing even values below", bound, ":", [p for p in range(0, bound, 2) if p not in vals])
