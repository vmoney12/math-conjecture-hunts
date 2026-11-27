# Boyer et al. Conjecture 2: the path maximizes every zero forcing count

**Source.** Boyer et al., arXiv:1801.08910, Conjecture 2: for any graph $G$ on $n$ vertices, $z(G;i)\le z(P_n;i)$ for $1\le i\le n$, where $z(G;i)$ is the number of $i$-sets of vertices that are zero forcing sets (a blue vertex with exactly one white neighbour forces it). Proved for graphs with a Hamiltonian path, outerplanar, threshold and distance-hereditary graphs, and for large minimum degree.

**Result: HELD** for every graph (connected or not) with $n\le 10$ (12,005,168 graphs at $n=10$), every connected graph with 11 vertices and at most 22 edges (88,311,907), and every connected graph with 12 vertices and at most 16 edges (2,359,380). No violation at any $i$.

Method: `zf.c`, bitmask closure for every vertex subset, using that supersets of forcing sets are forcing (subsets processed by size); `zfchk.py` is an independent Python check of the path, cycle, star and a disconnected example. `counts.txt` gives per-chunk totals. Checked Nov 26, 2026.
