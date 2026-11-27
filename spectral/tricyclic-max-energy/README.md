# Tricyclic graphs with maximal energy (Aouchiche–Caporossi–Hansen conjecture): held by annealing for n = 20 and 22–40

Checked Nov 26 2026, about 23:20–23:57 UTC. Not posted anywhere. Heuristic search only; no proof and no exhaustive check.

## The conjecture

Energy $E(G) = \sum_i |\lambda_i|$ (adjacency eigenvalues). $P_n^{6,6,6}$ ($n \ge 20$): three hexagons and a path $P_{n-18}$; two hexagons are each joined by one edge to one end of the path, the third hexagon by one edge to the other end.

**Conjecture** (Aouchiche, Caporossi, Hansen, from AutoGraphiX; as quoted by Li–Shi–Wei–Li and Li–Mao–Wei). For every connected tricyclic graph $G$ on $n$ vertices with $n = 20$ or $n \ge 22$, $E(G) \le E(P_n^{6,6,6})$, with equality iff $G \cong P_n^{6,6,6}$.

Status as read:
- X. Li, Y. Shi, M. Wei, J. Li, arXiv 1312.0204 (MATCH 72 (2014) 183–214): true for connected bipartite tricyclic graphs with three vertex-disjoint cycles, except 9 families (abstract only).
- X. Li, Y. Mao, M. Wei, "More on a conjecture about tricyclic graphs with maximal energy" (received March 2014; read through a fetch tool): cuts the exceptions to 7 smaller subclasses and says "The problem of finding the tricyclic graphs maximizing the energy remains open."
- Neither treats non-bipartite graphs or graphs whose cycles share vertices.

## Result

Simulated annealing over all connected graphs with $n$ vertices and $n + 2$ edges (so all connected tricyclic graphs, bipartite or not, any cycle arrangement) never beat $P_n^{6,6,6}$:

| $n$ | best energy found | $E(P_n^{6,6,6})$ |
|---|---|---|
| 20 | 27.2903786152 | 27.2903786152 |
| 22 | 29.8250389566 | 29.8250389566 |
| 25 | 33.5072996700 | 33.5072996700 |
| 30 | 39.9868178303 | 39.9868178303 |
| 40 | 52.7083842871 | 52.7083842871 |

All of $n = 20, 22, 23, \dots, 30, 32, 34, 36, 40$ are in `ann_out.txt`; the best graph found matches $P_n^{6,6,6}$ to $10^{-13}$ every time. Five restarts per $n$: restart 0 starts at $P_n^{6,6,6}$, restarts 1–4 start from a random spanning tree plus 3 random edges, and **every one of the 56 random restarts converged to $P_n^{6,6,6}$** (`ann_detail.txt`).

**$n = 21$ (excluded in the conjecture).** The search finds a graph above $P_{21}^{6,6,6}$: two hexagons joined by one edge each to one end of a path on 6 vertices, and a triangle joined by one edge to the other end, i.e. the same shape with the third hexagon replaced by a triangle. $E = 28.3773634404$ against $E(P_{21}^{6,6,6}) = 28.3767684683$ (graph6 `T?G?__?oD?G??gOW?_?????CC??O_??H???[`). This matches why $n = 21$ is excluded.

## Method

`ann.cpp`: arguments $n$, cyclomatic number $c = 3$, steps (400,000), restarts (5), seed. A move deletes a random edge and adds a random non-edge, kept only if the graph stays connected, so every state is a connected tricyclic graph. Metropolis acceptance with temperature $0.5(1 - t/\text{steps}) + 10^{-4}$. Energies from Eigen's symmetric eigensolver.

## Caveat

Annealing can miss a maximizer. The evidence is that random starts reach $P_n^{6,6,6}$ every time, not an exhaustive search; the conjecture's remaining bipartite subclasses (parameter families such as cycles of length at least 8 with lengths $\equiv 0 \pmod 4$) were not targeted separately.
