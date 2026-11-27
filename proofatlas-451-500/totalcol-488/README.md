# Rank 488: Total Colouring Conjecture, bounded check

**Statement.** $\chi''(G)\le\Delta(G)+2$.

**What was checked.** Every graph on $n\le 11$ vertices with $\Delta\ge 6$. The case $\Delta\le5$ is a theorem (Kostochka). At $n=10$ that is 10,755,195 of the 12,005,168 graphs. At $n=11$ it is 996,148,354 of the 1,018,997,864 graphs, run as 256 slices of `geng -q 11 r/256` piped into `totalc 6`.

**Method (`totalc.c`).** Build the total graph, with vertices and edges of $G$ as its elements, and look for a proper colouring with $\Delta+2$ colours. The search is DSATUR backtracking with symmetry breaking on new colours and a cap of $2\times10^7$ nodes per graph. On $K_4$ with $\Delta+1$ colours it correctly reports no colouring, since $K_4$ is Type 2.

At $n\le10$ the search gave up on only one graph, $K_{10}$ (graph6 `I~~~~~~~w`, $\Delta=9$). It is settled by an explicit colouring: vertex $i\mapsto 2i \bmod 11$ and edge $ij\mapsto i+j \bmod 11$. This is the standard 11-colouring of $K_{11}$ restricted to $K_{10}$. A Python script checked it: it uses 11 $=\Delta+2$ colours.

At $n=11$ it gave up on only one graph, $K_{10}$ plus an isolated vertex (graph6 `JTm||}~n|~_`, $\Delta=9$). The same colouring settles it, with the isolated vertex given any colour.

As a sanity check, the same program with $\Delta+1$ colours (`OFF=1`) reports no colouring for $K_4$, $K_6$ and $K_8$, which are Type 2.

| $n$ | graphs | checked ($\Delta\ge6$) | no colouring | gave up |
|---|---|---|---|---|
| 10 | 12,005,168 | 10,755,195 | 0 | 1 ($K_{10}$) |
| 11 | 1,018,997,864 | 996,148,354 | 0 | 1 ($K_{10}+K_1$) |

**Outcome.** The conjecture holds on all these graphs. This is not new.

## Extension: regular graphs of degree at least 6 on 12, 13 and 14 vertices

**Why regular graphs.** Every graph of maximum degree $\Delta$ is a subgraph of a $\Delta$-regular graph, and total colourings restrict to subgraphs with the same $\Delta$, so regular graphs are the hardest case for each $\Delta$. $\Delta\le5$ is a theorem, so $\Delta=6$ is the first open degree.

**What was checked.** Every $d$-regular graph (connected or not) with $d\ge6$ on $n=12,13,14$ vertices. Graphs of degree $d$ were made as complements of $(n-1-d)$-regular graphs from `geng -d -D`, except the 6-regular ones on 13 and 14 vertices, made directly. The 7-regular graphs on 14 vertices are the complements of the 6-regular ones. Counts match OEIS A006820–A006822 plus the few disconnected graphs.

| $n$ | $d$ | graphs | no colouring |
|---|---|---|---|
| 12 | 6, 7, 8, 9, 10, 11 | 7,849; 1,547; 94; 9; 1; 1 | 0 |
| 13 | 6, 8, 10, 12 | 367,860; 10,786; 10; 1 | 0 |
| 14 | 6 | 21,609,301 | 0 |
| 14 | 7 | 21,609,301 | 0 |
| 14 | 8 | 3,459,386 | 0 |
| 14 | 9, 10, 11, 12, 13 | 88,193; 540; 13; 1; 1 | 0 |

In all, 47,154,894 regular graphs, each with a $(\Delta+2)$-total colouring.

**Method (`totalc2.c`).** The same DSATUR search, capped at $10^5$ nodes, then tabu search (Tabucol) on the total graph with $\Delta+2$ colours when the cap is hit. Every colouring, from either search, is checked edge by edge by a separate `verify()` before it counts. Tabu search settled 24,521 graphs that DSATUR gave up on (for example $K_{12}$, $K_{14}$, $K_{6,6}$). Nothing was left unsettled. Sanity check: with $\Delta+1$ colours the program reports no colouring for $K_4$ and $K_6$ and gives up on $K_8$, never claiming a colouring that cannot exist. `g6comp.c` complements graph6 lines; `regular14_slice.sh` is the slice driver for the 14-vertex runs.

**Outcome.** No counterexample. A bounded check, not a new result. I did not find this exact family checked in print, but nothing here changes what is known.
