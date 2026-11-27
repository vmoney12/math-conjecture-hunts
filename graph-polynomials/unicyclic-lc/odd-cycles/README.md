# Odd versus even cycles: non-log-concave unicyclic graphs (Levit–Kadrawi Conjecture 6.1 data)

Levit–Kadrawi (arXiv:2603.17114) conjecture that the minimal unimodal but non-log-concave closures split by the parity of the closed cycle (Conjecture 6.1). Problem 6.5 asks for the smallest examples, organised by odd versus even cycle.

**Exact (exhaustive).** The smallest order is 22, and all six graphs at that order have a 4-cycle (see `../README.md`). Every unicyclic graph on 21 or fewer vertices is log-concave, so no odd-cycle example exists below 22 either.

**Structured family (not exhaustive).** Take a cycle $C_L$. Hang decorations on each cycle vertex:
- up to 6 pendant $P_2$'s
- plus up to two pendant spiders $S_j$ ($j \le 5$ pendant $P_2$'s at a hub)

For $L=7$ and up, the decorations were restricted to at most 4 $P_2$'s and one spider. This family contains all six 22-vertex minimal graphs. The first non-log-concave members by cycle length:

| cycle | first order | count at that order | scanned up to |
|---|---|---|---|
| $C_4$ | 22 (6 graphs, the exhaustive set) | 6 | 31 |
| $C_6$ | 24 | 3 | 28 |
| $C_3$ | 29 | 2 | 31 |
| $C_5$ | 28 | 1 | 31 |
| $C_7$ | 28 | 3 | 28 |

So in this family, odd-cycle closures first fail log-concavity at 28 vertices, compared with 22 for even cycles. This is consistent with Conjecture 6.1's parity split. It is only an upper bound for odd cycles: an exhaustive search of all unicyclic graphs on 23 to 27 vertices (about $4.7\times10^8$ graphs at 23, growing about 2.85 times per vertex) was not run. Cycles of length 9 and 11 were not finished within the time limit.

All examples break only at the penultimate index, and all are unimodal. The 28-vertex 5-cycle example has $I=1+28x+\dots+4322x^{13}+60x^{14}+x^{15}$, where $60^2=3600<4322$. The examples were rechecked with the independent recursion in `../verify.py`. The graph6 strings are in `odd_examples.g6`.
