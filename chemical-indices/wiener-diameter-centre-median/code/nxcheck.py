# Second code path for pr.c: networkx, all trees n <= N. For each diameter d: max W, number of maximisers,
# and whether centre and median (barycenter = vertices of minimum total distance) share a vertex in every maximiser.
import sys, networkx as nx
N = int(sys.argv[1])
for n in range(6, N+1):
    best = {}
    for T in nx.nonisomorphic_trees(n):
        d = nx.diameter(T); W = nx.wiener_index(T)
        if d not in best or W > best[d][0]: best[d] = [W, [T]]
        elif W == best[d][0]: best[d][1].append(T)
    for d in sorted(best):
        W, Ts = best[d]
        ok = all(set(nx.center(T)) & set(nx.barycenter(T)) for T in Ts)
        print(f"n={n} d={d} maxW={int(W)} maximisers={len(Ts)} centre_meets_median_in_all={ok}")
