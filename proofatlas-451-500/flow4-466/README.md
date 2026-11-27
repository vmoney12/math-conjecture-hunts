# Rank 466: Tutte's 4-flow conjecture for Petersen-minor-free graphs, bounded check

**Statement.** Every bridgeless graph with no Petersen minor has a nowhere-zero 4-flow.

**What was checked.** Every connected, simple, bridgeless graph $G$ with $\delta(G)\ge 3$ and $|V(G)|\le 11$. Vertices of degree 2 can be suppressed, and a minimal counterexample is 2-connected, so this covers every simple graph on $\le 11$ vertices up to suppressing degree-2 vertices.

| $n$ | graphs ($\delta\ge3$, connected) | with a bridge | Hamiltonian | no nowhere-zero 4-flow |
|---|---|---|---|---|
| 4–9 | 1; 3; 19; 150; 2,589; 84,242 | 0; 0; 0; 0; 1; 7 | — | 0 |
| 10 | 5,203,110 | 84 | 5,184,629 | 1 (the Petersen graph) |
| 11 | 577,076,528 | 1,170 | 576,172,134 | 0 |

The $n=11$ total matches a separate `geng -u` count.

**Method.**
- Graphs come from nauty `geng -c -d3`, split into 4 parts with `res/mod` for $n=11$.
- A nowhere-zero 4-flow exists iff a nowhere-zero $\mathbb Z_2\times\mathbb Z_2$-flow exists (Tutte). The program `flow4.c` first looks for a Hamiltonian cycle, since every Hamiltonian graph has a nowhere-zero 4-flow. If none is found it runs exact backtracking over edge labels in $\{1,2,3\}\cong\mathbb Z_2^2\setminus\{0\}$, with XOR conservation at every vertex.
- `pmin.py` confirms that the one graph with no 4-flow, `ICOf@pSb?`, contains the Petersen graph.
- As a sanity check, the program flags the Petersen graph, and among the 21 cubic graphs on 10 vertices it flags only that one.

**Outcome.** The conjecture holds on all these graphs. This is not a new result: the smallest graphs without a 4-flow are well studied, and any counterexample would need many more vertices. An $n=12$ run would cover about $10^{11}$ graphs, which does not fit in tonight's budget.
