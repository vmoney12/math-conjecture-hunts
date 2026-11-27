# Chemical graphs with minimum Wiener index are 4-regular: computer proof for every 5 ≤ n ≤ 42 (Wiener survey, Conjecture 2)

Nov 26, 2026 (about 12:55 AM ET). No counterexample. This is a proof of the conjecture for a bounded range of $n$, by a short reduction plus exact computation. Nothing has been posted or submitted anywhere.

**Status: still open in print.** Knor, Škrekovski and Tepeh, "Selected topics on Wiener index", *Ars Math. Contemp.* 24 (2024) #P4.07 (arXiv 2303.11405), state it as Conjecture 2.2. They say computer results support it and that "the problem seems to be far from tractable". The only partial result they cite: a minimiser has at most 3 vertices of degree below 4.

## The conjecture

A *chemical graph* is a connected graph with maximum degree at most 4.

> Every chemical graph G on n ≥ 5 vertices with the minimum value of Wiener index is 4-regular.

(Quoted from the AMC 2024 text, read through a fetch tool; check against the PDF before quoting.)

## Result

**Theorem (computer-assisted).** For every $5\le n\le42$, every chemical graph on $n$ vertices with minimum Wiener index is 4-regular.

$n=43$ and $n=44$ are not settled by this method: the best 4-regular graphs found there have $W$ above the lower bound below.

## Step 1: reduction to five classes

Call a vertex *deficient* if its degree is below 4. In a minimiser, any two deficient vertices are adjacent: otherwise adding the edge between them keeps the maximum degree at most 4 and lowers $W$. So the deficient vertices form a clique $Q$.

- $|Q|\le3$ for $n\ge5$: four pairwise adjacent vertices of degree at most 3 would form a $K_4$ component.
- The degree sum $4n-\sum_{v\in Q}(4-d_v)$ must be even.
- A degree-1 vertex in $Q$ cannot be adjacent to another degree-1 vertex, and a triangle of degree-2 vertices is a component.

That leaves, besides 4-regular graphs, exactly these classes, written by the degrees in $Q$:

| class | edges $m$ |
|---|---|
| [2] | $2n-1$ |
| [33] | $2n-1$ |
| [31], [22], [332] | $2n-2$ |

This matches the "at most 3 deficient vertices" result the survey cites.

## Step 2: a lower bound for each non-regular class

Write $\mathrm{ex}(v)=\sum_u (d(v,u)-2)_+$. Then
$$W=2\tbinom n2-m+\sum_{\{u,v\}}(d(u,v)-2)_+ .$$
BFS from $v$ gives layer sizes $L_1=d_v$, $L_2\le\sum_{u\sim v}(d_u-1)$ and $L_{k+1}\le3L_k$. Filling the layers greedily gives a lower bound on $\mathrm{ex}(v)$ (`code/lb.py`, `ex_bound`).

Three ways to combine these bounds, all valid lower bounds on $\sum(d-2)_+$:

- **A:** sum over a set $S$ of vertices pairwise within distance 2 (the deficient vertices and some of their neighbours). Each pair at distance at least 3 is counted at most once.
- **B:** half the sum of the vertex bounds over all vertices.
- **C:** sum over $S$, plus half the Moore-type bound for the pairs inside $V\setminus S$.

The bound for a class is $2\binom n2-m$ plus the largest of A, B and C (`code/lb2.py`). Checked against the exhaustive class minima for $n\le13$: the bound never exceeds the true minimum (`results/bound_vs_exhaustive.txt`). The values for $5\le n\le48$ are in `results/nonregular_bounds_5_48.txt`.

## Step 3: a 4-regular graph below every bound

- **$5\le n\le15$.** A 4-regular graph of diameter at most 2 exists (exhaustive, `results/quartic_min_W_by_diameter_head.txt`). It has $W=n(n-1)-2n$, while every non-regular chemical graph has $m\le2n-1$ and so $W\ge n(n-1)-2n+1$. Exhaustive class minima for $n\le13$ agree (`results/wd4_*.txt`).
- **$n=16,17$.** Exhaustive minimum over all connected 4-regular graphs: 210 and 247. The non-regular bounds are 217 and 251.
- **$18\le n\le42$.** Simulated annealing over 4-regular graphs (`code/sa4.c`, double edge swaps) finds graphs below the non-regular bound. networkx re-parses each graph, checks it is connected and 4-regular, and recomputes $W$ (`code/nxcheck.py`, `results/nxcheck.txt`, 25 lines marked PROVED).

| n | best 4-regular $W$ found | non-regular lower bound |
|---|---|---|
| 18 | 283 | 286 |
| 19 | 323 (Robertson-type, girth 5, attains the Moore bound) | 330 |
| 30 | 1005 (girth 5, attains the Moore bound) | 1012 |
| 40 | 1947 | 1951 |
| 41 | 2056 | 2062 |
| 42 | 2173 | 2176 |
| 43 | 2296 (not settled) | 2293 |
| 44 | 2419 (not settled) | 2413 |

For $19\le n\le35$ the annealed graphs have girth 5 and diameter 3 and attain the Moore-type lower bound on $W$ for 4-regular graphs. Beyond $n\approx40$ the best 4-regular graphs fall away from that bound, and the gap to the non-regular bound closes.

The witness graphs are in graph6 in `results/sa4_18_32.txt`, `results/sa4_33_48.txt` and `results/long_best.txt`.

## Checks

- The non-regular bounds never exceed the exhaustive class minima for $n\le13$ (`results/bound_vs_exhaustive.txt`).
- Every 4-regular witness is re-verified by networkx, independently of the C code.
- Exhaustive class-[2] and class-[33] runs at $n=15,16$ (`code/att.c`, `code/wd.c`) were still running when this was written. They are cross-checks only; the proof does not use them.

## Limits

- The proof is computer-assisted. It relies on the exhaustive quartic-graph counts (nauty `geng`) for $n\le17$ and on the bound code.
- The method stops at $n=42$. Going further needs either a sharper lower bound for the near-regular classes or better 4-regular graphs at $n\ge43$.

## Is it still open?

Checked Nov 26, 2026:

- The AMC 2024 version of the survey states Conjecture 2.2 as open and calls it "far from tractable". It reports no refutation and no proof for any range beyond small computer checks.
- Xu–Yang–Zhang, MATCH 96 (2026) 975–996, on Wiener index with given dissociation number: does not treat this conjecture.
- Not read: every paper citing the original Knor–Škrekovski–Tepeh chemical-graph paper.
