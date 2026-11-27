# Second code path (networkx, distance counts n_u, n_v) for the bipartite Mostar results.
import networkx as nx, sys, subprocess, itertools
def mostar(G):
    D = dict(nx.all_pairs_shortest_path_length(G)); s = 0
    for u, v in G.edges():
        nu = sum(1 for w in G if D[u][w] < D[v][w]); nv = sum(1 for w in G if D[v][w] < D[u][w]); s += abs(nu - nv)
    return s
def family(n, l, h):
    # C4 a-b-d-c-a; path a-v1-...-vl; leaf x at v_h (v_0 = a); k = n-4-l-1 leaves at a
    G = nx.Graph(); G.add_edges_from([("a","b"),("b","d"),("d","c"),("c","a")])
    prev = "a"
    for i in range(1, l+1): G.add_edge(prev, f"v{i}"); prev = f"v{i}"
    G.add_edge("a" if h == 0 else f"v{h}", "x")
    for j in range(n-4-l-1): G.add_edge("a", f"p{j}")
    return G
mode = sys.argv[1] if __name__ == "__main__" else ""
if mode == "family":
    bad = 0; cnt = 0
    for n in range(7, 42, 2):
        L = (n-3)//2; vals = set()
        for l in range(0, L+1):
            for h in range(0, l+1):
                G = family(n, l, h); assert G.number_of_nodes() == n and nx.is_bipartite(G) and nx.is_connected(G)
                mo = mostar(G); cnt += 1
                if mo != n*n - 2*n - 8 - l*(l-1) - 2*h: bad += 1; print("BAD", n, l, h, mo)
                vals.add(mo)
        A = (3*n*n - 4*n - 35)//4; B = n*n - 2*n - 8
        ok = vals == set(range(A, B+1, 2))
        print(f"n={n}: {len(vals)} odd values, interval [{A},{B}] complete: {ok}")
    print("family graphs checked", cnt, "formula mismatches", bad)
elif mode == "small":
    # every connected bipartite graph that could have odd Mostar index <= 13: n odd, m odd, n-1 <= m <= 13
    found = {}; tot = 0; lb_ok = True
    for n in (1, 3, 5, 7, 9, 11, 13):
        for m in range(max(n-1, 0), 14):
            if m % 2 == 0 and n > 1: continue
            out = subprocess.run(["nauty-geng", "-cbq", str(n), f"{m}:{m}"], capture_output=True, text=True).stdout.split()
            for g6 in out:
                G = nx.from_graph6_bytes(g6.encode()); tot += 1
                mo = mostar(G)
                if mo < G.number_of_edges(): lb_ok = False
                if mo % 2 == 1 and mo <= 13: found.setdefault(mo, []).append(g6)
    print("graphs checked", tot, "Mo >= m in all:", lb_ok)
    print("odd values <= 13 attained:", {k: len(v) for k, v in sorted(found.items())}, {k: v[:2] for k, v in sorted(found.items())})
