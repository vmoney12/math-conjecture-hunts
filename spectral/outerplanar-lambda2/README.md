# Second largest eigenvalue of outerplanar graphs (Brooks–Gu–Hyatt–Linz–Lu, arXiv 2309.08548): Remark 1 conjecture held

Worked out Nov 26–27 2026, about 22:30–00:30 UTC. Not posted anywhere. No disproof; this is a "held" item.

## The conjecture

G. Brooks, W. Gu, J. Hyatt, W. Linz, L. Lu, "On the second largest eigenvalue of outerplanar graphs" (arXiv 2309.08548 v3; Discrete Math. 348 (2025) 114416), read through a fetch tool. They prove that for **sufficiently large** even $n = 2q$, the unique connected outerplanar graph maximising $\lambda_2$ (second largest adjacency eigenvalue) is two fans $K_1 \vee P_{q-1}$ joined by a bridge between path endpoints. **Remark 1** conjectures this for every even $n \ge 14$, and notes that $n = 12$ is an exception. (Their Conj 1, $\lambda_k$ for $n = kq+1$, was not tested.)

Conjectured values (`conj.py`, `conj_out.txt`): $n = 12$: 3.153017929457; 14: 3.407780227086; 16: 3.628753750389; 18: 3.827422186094; 20: 4.009980503401; 22: 4.180141896107; 24: 4.340332855604; 26: 4.492248060261; 28: 4.637131870299; 30: 4.775933435969. Over all bridge positions between the two fans, path end to path end is best (ties with hub-adjacent symmetric positions at the same value).

## Results

- **$n = 12$ exception reproduced.** Exactly three connected outerplanar graphs on 12 vertices reach the conjectured value: two beat it, 3.164247938460 (`K??KOtCHKeKE`) and 3.158381507491 (`K?_Gg\`@GZ@ro`), and the third is the two-fan graph itself (`K@GOOIAOTTIi`). All three are two maximal outerplanar hexagons joined by a bridge; the winners use triangulations of the hexagon other than the fan.
- **$n = 14$: the conjecture holds, exhaustively.** Exactly one connected outerplanar graph on 14 vertices has $\lambda_2 \ge 3.4077801$, and it is isomorphic to the two-fan graph (checked with networkx).
- **$n = 16$:** exhaustive run in progress (see below).
- **$n = 10$:** also a unique maximiser, the two-fan graph (2.840536194095), though the remark only claims $n \ge 14$.
- **Local search, $n = 24$ to 40 (even, plus 32, 34, 36, 40):** annealing over outerplanar graphs (host triangulation of the $n$-gon plus a connected spanning subset of its edges; moves are edge toggles and diagonal flips) started from the conjectured graph at low temperature, plus two random restarts per $n$, never beat the conjectured value. The best found equals it to $5 \times 10^{-13}$ and is isomorphic to the two-fan graph in every case (`aop3_out.txt`, checked by `chk3.py`). An earlier random-start run (`aop_out.txt`) matched the conjecture at 16, 18, 20, 22 and fell short (below the conjectured value, a search weakness) from 24 on.

## Exhaustive method

**Enumeration.** Every connected outerplanar graph on $n$ vertices has a non-cut vertex of degree at most 2 (a leaf block is a bridge, or a 2-connected outerplanar block, which has at least two degree-2 vertices, at most one of them the block's cut vertex). So all connected outerplanar graphs on $n$ vertices arise from those on $n-1$ by adding a vertex joined to 1 or 2 old vertices. `lev.sh`/`lev2.sh` do this with nauty: `addptg -j1:2`, then outerplanarity as planarity of $G$ plus an apex (`addptg -c | planarg | delptg`), canonical labels and `sort -u`. Counts (`lev.log`): 46, 172, 777, 3,783, 20,074, 111,604, 646,409, 3,846,640 for $n = 6, \dots, 13$. Cross-check by an independent route (all connected graphs from `geng` with at most $2n-3$ edges, then the apex planarity test): identical counts for $n = 6$ to 10.

**Pruning lemma.** Let $G = H + v$ with $N = N(v)$, $|N| \le 2$, and let $\mu_1 \ge \mu_2 \ge \cdots$ be the eigenvalues of $H$ with orthonormal eigenvectors $x_i$. Away from the $\mu_i$, eigenvalues of $G$ are the roots of $f(\lambda) = \lambda - \sum_i c_i/(\lambda - \mu_i)$ with $c_i = (x_i \cdot \mathbf 1_N)^2$ and $\sum c_i = |N|$. If $\lambda_2(G) = \lambda > \mu_2$, interlacing gives $\mu_2 < \lambda \le \mu_1$, so the $i = 1$ term is $\le 0$ and every other term is positive with denominator at least $\lambda - \mu_2$; hence $\lambda \le |N|/(\lambda - \mu_2)$, i.e. $\mu_2 \ge \lambda - |N|/\lambda \ge \lambda - 2/\lambda$. If $\lambda_2(G) \ge T > 0$ then (as $x - 2/x$ is increasing) $\mu_2(H) \ge T - 2/T$, and the removed vertex can be taken non-cut, so $H$ is connected outerplanar. So a maximiser on $N$ vertices is reached from the chain of thresholds $T_N = $ (conjectured value $- 10^{-7}$), $T_{m-1} = T_m - 2/T_m$, keeping at each level only graphs with $\lambda_2 \ge T_m$ (`prune.sh`, `lfilt.cpp`, `lam2.cpp`).

Runs: $N = 10$ from level 7 (`prune_10.log`); $N = 12$ from level 9 (`prune_12.log`); $N = 14$ from level 10, all 20,074 graphs (`prune_14.log`: kept 111,563, 355,808, 62,233 at levels 11–13, then 1 graph). $N = 16$ starts from all 111,604 graphs on 11 vertices; level 12 kept 646,408 (`prune_16.log`).

The eigenvalue threshold is applied in floating point with a $10^{-7}$ margin below the conjectured value and $10^{-9}$ in the filter, so the search cannot miss a graph that ties or beats the conjecture by more than rounding.

## Files

`lam2.cpp` (top $\lambda_2$ values in a graph6 stream), `lfilt.cpp` (filter by $\lambda_2$), `prune.sh`, `lev.sh`, `lev2.sh`, `lev.log`, `prune_*.log`, `pr12_final.g6`, `pr14_final.g6`, `conj.py`, `conj_out.txt`, `aop.cpp` (annealing; argument 5 = 1 starts restart 0 at the conjectured graph, argument 6 = start temperature), `aop_out.txt`, `aop3_out.txt`, `aop3_detail.txt`, `chk3.py`. The full graph lists (`op_n.g6`, about 200 MB at $n = 13$) were left in scratch space, not copied.

## Literature check

Read: 2309.08548 (theorems for large $n$, Remark 1, the $n = 12$ exception). Section 6 of the paper was not read. No later paper on the small-$n$ case was found in a brief search. Treat the $n = 14$ (and, if it finishes, 16) confirmations as new but minor.
