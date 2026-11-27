# Smallest unicyclic graphs whose independence polynomial is not log-concave

**Source.** V. E. Levit and O. Kadrawi, "Closing Trees into Unicyclic Counterexamples", arXiv:2603.17114 (March 2026), Problem 6.5: find the smallest unicyclic graphs whose independence polynomial $I(G;x)=\sum_k a_k x^k$ is not log-concave. The paper proves that the closures $U_{k,r}$ are unimodal but not log-concave (Theorem 4.6, Theorem 4.10), but it states no minimum order.

**Result.**
- No connected unicyclic graph on $n \le 21$ vertices has a non-log-concave independence polynomial. This was an exhaustive check of all 88,679,838 unicyclic graphs on 3 to 21 vertices.
- At $n=22$ there are exactly **6** such graphs among all 164,235,501 unicyclic graphs.
- So the smallest order is **22**, compared with 26 for trees (Kadrawi–Levit 2023).
- One of the six is the paper's $U_{3,0}$. The paper never says that $U_{3,0}$ has 22 vertices.

All six graphs share these properties:
- Each has a 4-cycle $x_1y_1x_2y_2$ (an even cycle).
- Each has $\alpha=12$ and a unique maximum independent set.
- Each is unimodal.
- Each fails log-concavity only at the penultimate index, $a_{11}^2 < a_{10}a_{12}$.

Structure: $y_1, y_2$ carry $p, q \in \{2,3\}$ pendant $P_2$'s. Each $x_i$ carries one pendant spider $S_{j_i}$, which is a vertex with $j_i$ pendant $P_2$'s and $2j_i+1$ vertices. The parameters satisfy $p+q+j_1+j_2=8$.

| graph6 | $(p,q;j_1,j_2)$ | $a_{10}, a_{11}, a_{12}$ | $a_{10}a_{12}-a_{11}^2$ |
|---|---|---|---|
| `U???????C?G?G?C?@??G??_?@??@?E?_?{O?G{??` | (3,3;0,2) | 892, 29, 1 | 51 |
| `U???????C?G?G?C?@??G??_?@??@?F?_?[O?_{??` | (2,3;0,3) = $U_{3,0}$ | 860, 29, 1 | 19 |
| `U???????C?G?G?C?@??G??_?@?C@?A?_?wo?@{??` | (3,3;1,1) | 806, 28, 1 | 22 |
| `U???????C?G?G?C?@??G??_?@?C@?B?_?Wo?@{??` | (2,3;1,2) | 711, 26, 1 | 35 |
| `U???????C?G?G?C?@??G??_?@?C@?B@_?Wo?@s??` | (2,2;1,3) | 679, 26, 1 | 3 |
| `U???????C?G?G?C?@??G??_?@?E@?@__?Ko??{??` | (2,2;2,2) | 620, 24, 1 | 44 |

The full polynomials are in `n22_nonlc.txt`. For example, $I(U_{3,0};x) = 1 + 22x + 209x^2 + 1136x^3 + 3934x^4 + 9116x^5 + 14383x^6 + 15331x^7 + 10631x^8 + 4385x^9 + 860x^{10} + 29x^{11} + x^{12}$, and here $29^2 = 841 < 860$.

This bears on Conjecture 6.1 (parity-separated frontiers): every minimal example is an even-cycle (4-cycle) closure. The smallest odd-cycle example is not determined here; it needs $n \ge 23$, which means 468M+ graphs.

**How it was checked.**
1. `ulc.c` reads graph6 from `nauty-geng -c n n:n`, which gives all connected unicyclic graphs.
   - It finds the cycle by stripping leaves.
   - It deletes one cycle edge $uv$ and computes $I(G)=I(T)-x^2 I(T-N[u]-N[v])$ with an exact tree DP.
   - It tests $a_k^2 \ge a_{k-1}a_{k+1}$ in 128-bit integers.
2. `n=22` was run in 180 res/mod chunks (`drive.py`). Each chunk was recorded only on a clean exit.
3. The graph totals match an independent Pólya count of unicyclic graphs (`count_uni.py`: dihedral necklaces of rooted trees, OEIS A001429) for every $n$ from 17 to 22.
4. `verify.py` recomputes the six polynomials independently, using a memoized vertex-deletion recursion on bitmasks. It also confirms that each graph is connected and has 22 edges.
5. `nauty-labelg` confirms the six are pairwise non-isomorphic.
6. `cmp.py` compares the polynomials from `ulc` and from the independent recursion on 1,509 graphs: random 21- and 22-vertex unicyclic graphs plus each run's minimum-ratio graph. There were 0 mismatches. `ulcchk.py` is an earlier brute-force check on random graphs, also with 0 mismatches.
7. `paper_construction.py` builds $U_{k,r}$ from the paper's Definition 4.1:
   - It starts from $T_{3,m,n}$, the centre $v_0$ joined to $v_1, v_2, v_3$, where $v_1, v_2, v_3$ carry $3, m, n$ pendant $P_2$'s.
   - It adds the edge $v_1a_{2,1}$.
   - It reproduces the paper's Example 5.3 polynomial exactly for $U_{4,0}$ (26 vertices).
   - It gives $U_{3,0}$ on 22 vertices.

`counts.txt` has the per-order totals and the minimum ratio $a_k^2/(a_{k-1}a_{k+1})$.

This is a question in the paper, not a conjecture, so it is logged in the tally only.
