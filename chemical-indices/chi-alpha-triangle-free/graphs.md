# Graphs

Vertices 0..k on one side, k+1..2k+1 on the other; vertex i is not joined to k+1+i.

- $G_5$ = $K_{6,6}$ minus a perfect matching, n = 12, 30 edges, 5-regular, bipartite. graph6 `K??B|z[zFg^?`. Edges: [(0, 7), (0, 8), (0, 9), (0, 10), (0, 11), (1, 6), (1, 8), (1, 9), (1, 10), (1, 11), (2, 6), (2, 7), (2, 9), (2, 10), (2, 11), (3, 6), (3, 7), (3, 8), (3, 10), (3, 11), (4, 6), (4, 7), (4, 8), (4, 9), (4, 11), (5, 6), (5, 7), (5, 8), (5, 9), (5, 10)]
- $G_6$ = $K_{7,7}$ minus a perfect matching, n = 14, 42 edges, 6-regular, bipartite. graph6 `M???B}}vf[]o}_~??`. Edges: [(0, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (1, 7), (1, 9), (1, 10), (1, 11), (1, 12), (1, 13), (2, 7), (2, 8), (2, 10), (2, 11), (2, 12), (2, 13), (3, 7), (3, 8), (3, 9), (3, 11), (3, 12), (3, 13), (4, 7), (4, 8), (4, 9), (4, 10), (4, 12), (4, 13), (5, 7), (5, 8), (5, 9), (5, 10), (5, 11), (5, 13), (6, 7), (6, 8), (6, 9), (6, 10), (6, 11), (6, 12)]

The exhaustive search found the minimizer at (n,k)=(12,5) as `K??FvjkvDwN_` and at (14,6) as `M???Fzy|f[Zon_^_?`; networkx confirms each is isomorphic to the graph above.
