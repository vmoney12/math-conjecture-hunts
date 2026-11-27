# Ranks 482 and 488: Reed and total colouring on symmetric graphs (second pass, Nov 26)

Ved asked on Nov 26 to keep the hunts going. The first pass had already covered every graph to 11 vertices (Reed, total colouring) and every regular graph of degree at least 6 to 14 vertices (total colouring). The families below are the ones still in reach.

**Statements.**
- Reed (482): $\chi(G)\le\left\lceil\frac{\Delta(G)+1+\omega(G)}{2}\right\rceil$.
- Total colouring (488): $\chi''(G)\le\Delta(G)+2$.

**Families checked.**
- Connected circulants $C_n(S)$, one per multiplier class (`circ.c`; counts for $n\le 13$ checked against `shortg`, with no duplicates).
- Connected Cayley graphs of the non-cyclic abelian groups of order at most 36 with at most 18 inverse-pair orbits (`cay.py`), deduplicated with `shortg`. That is 24,240 graphs from $\mathbb Z_2^3$, $\mathbb Z_2\times\mathbb Z_4$, $\mathbb Z_3^2$, $\mathbb Z_2\times\mathbb Z_6$, $\mathbb Z_4^2$, $\mathbb Z_2\times\mathbb Z_8$, $\mathbb Z_2^2\times\mathbb Z_4$, $\mathbb Z_2^4$, $\mathbb Z_3\times\mathbb Z_6$, $\mathbb Z_2\times\mathbb Z_{10}$, $\mathbb Z_5^2$, $\mathbb Z_2\times\mathbb Z_{12}$, $\mathbb Z_2^2\times\mathbb Z_6$, $\mathbb Z_4\times\mathbb Z_6$, $\mathbb Z_3\times\mathbb Z_9$, $\mathbb Z_3^3$, $\mathbb Z_2\times\mathbb Z_{14}$, $\mathbb Z_4\times\mathbb Z_8$, $\mathbb Z_2\times\mathbb Z_{16}$ and $\mathbb Z_3\times\mathbb Z_{12}$.

| Family | Conjecture | Graphs | Fails |
|---|---|---|---|
| Circulants, $n\le 42$ | Reed | 773,185 | 0 |
| Circulants with $\Delta\ge6$, $n\le 36$ | Total colouring | 109,984 | 0 |
| Abelian Cayley graphs, order $\le 36$ | Reed | 24,240 | 0 |
| Abelian Cayley graphs with $\Delta\ge6$ | Total colouring | 24,117 | 0 |

**Method (`vt.c`, graphs up to 64 vertices).** For Reed, $\omega$ comes from Bron–Kerbosch and the target is $K=\lceil(\Delta+1+\omega)/2\rceil$ colours. For total colouring the target is $\Delta+2$ colours on the total graph. The search is DSATUR backtracking capped at $10^5$ nodes, then Tabucol. Every colouring is checked edge by edge by a separate `verify()`. Sanity checks: with one colour fewer it reports $C_5$ and Petersen as not colourable for Reed, and $K_4$, $K_6$ as Type 2 for total colouring.

**Long shot, dropped.** A counterexample to Reed among triangle-free graphs needs $\Delta\le7$ and $\chi\ge6$ (the Kostochka–Reed question in Open Problem Garden asks whether a triangle-free 6-chromatic graph of maximum degree 6 exists). Goedgebeur (arXiv 1707.07581) showed no triangle-free 6-chromatic graph has at most 31 vertices. A local search (`tf.c`) over triangle-free graphs on 30 to 40 vertices with $\Delta\le6$ or $7$ found every graph colourable within a few dozen tabu steps, so the search had nothing to climb. Dropped after a few minutes.

**Outcome.** No counterexample. Bounded checks, not new results.
