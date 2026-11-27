# Aouchiche–Hansen distance signless Laplacian conjectures 4.2–4.7: hold for every connected graph to 10 vertices

Checked Nov 26 2026, 19:55–20:05 UTC. Not posted anywhere. No counterexample.

## Source

M. Aouchiche, P. Hansen, conjectures on the distance signless Laplacian $D^Q = \mathrm{Diag}(Tr) + D$ (Linear Multilinear Algebra 64 (2016); read from the GERAD preprint G-2014-69 through a fetch tool). $\partial_1 \ge \partial_2$ are its two largest eigenvalues. Conjecture 4.1 (the path maximises $\partial_1$) is already proved (tally row 119). Das (LAA 467, 2015) proved two of the second-eigenvalue conjectures; which two was not confirmed, so all were tested.

What was tested, as read from the preprint:
- among trees, the star minimises $\partial_1$ and $\partial_2$;
- among unicyclic graphs, $S_n^+$ (star plus an edge) minimises and the kite $Ki_{n,3}$ (triangle with a pendant path) maximises $\partial_1$, and the same for $\partial_2$;
- over all connected graphs the path maximises $\partial_2$;
- for each $m$, the kite $PK_{n,m}$ (a clique with a pendant path, $m$ edges) maximises $\partial_1$ (Conj 4.4).

## Results

`dq.cpp` computes $\partial_1, \partial_2$ for every connected graph (nauty geng), and records the extremes per class and the maximiser of $\partial_1$ for each edge count $m$. n = 10 was run in two halves (`dq_10_0.txt`, `dq_10_1.txt`) and merged by `merge.py` into `dq_10.txt`. `check.py` names the extremal graphs (`check_out.txt`), `conj4.py` tests whether each per-$m$ maximiser is a kite.

- Every statement above holds for every $n \le 10$ (unicyclic $\partial_2$ from $n = 6$; at $n = 4, 5$ the cycle ties or wins, which the conjectures exclude by their range).
- Conj 4.4: the kite attains the maximum $\partial_1$ for every $m$ and $n \le 10$. At $m = \binom n2 - 3$ (n = 5..10) a non-kite ties it exactly, so "unique" would fail there; the bound itself holds.
- One blemish: the text layer of the preprint prints Conjecture 4.7's middle term as $\partial_1$. If it was meant as $\partial_2$, its upper bound fails at $n = 5$ ($C_4$ plus a pendant vertex, $\partial_2 = 6.2290 > 6.1015$). Not counted as a counterexample, since the printed form holds.

n = 10 took about 85 CPU seconds; n = 11 (1,006,700,565 graphs) would take about 2.5 CPU hours.
