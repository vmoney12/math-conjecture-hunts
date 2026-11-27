# Foley–Hoàng–Merkel Conjecture 4.3: (claw, net)-free graphs are e-positive

**Source.** A. M. Foley, C. T. Hoàng, O. D. Merkel, "Classes of graphs with e-positive chromatic symmetric function", Electron. J. Combin. 26(3) (2019) P3.51, arXiv:1808.03391. Conjecture 4.3: if $G$ is not e-positive then $G$ has an induced claw or an induced net. Equivalently (their Conj. 4.2), $G$ is strongly e-positive iff it is (claw, net)-free. They checked all graphs on at most 9 vertices.

**Result: holds for every graph on at most 13 vertices.** No counterexample.

Since $X_{G\sqcup H}=X_GX_H$, and products of e-positive functions are e-positive, it is enough to check connected graphs.

| $n$ | connected (claw, net)-free graphs | not e-positive |
|---|---|---|
| 10 | 22,386 | 0 |
| 11 | 158,791 | 0 |
| 12 | 1,570,272 | 0 |
| 13 | 22,882,200 | 0 |

The full table for $n \le 13$ is in `counts.txt`.

**Method.**
1. *Generation.* The class is hereditary, and every connected graph has a vertex whose removal leaves it connected. So the connected (claw, net)-free graphs on $n+1$ vertices are exactly the one-vertex extensions of those on $n$ vertices that create no induced claw or net through the new vertex (`ext.c`, `ext2.c`). Each candidate is canonicalised with nauty's `labelg` and deduplicated. `ext2.c` only accepts children whose new vertex has minimum degree among the non-cut vertices; at 12 vertices it reproduces `ext.c` exactly.
2. *e-expansion.* `epos.c` enumerates the stable partitions of $G$ by type. It forms $X_G=\sum_\mu r_\mu(G)\,\tilde m_\mu$ in the augmented monomial basis, then converts to the e-basis with the exact integer inverse of the 0–1 matrix count matrix $M_{\lambda\mu}$ (`mkinv.py`; the largest entry at $n=13$ is small).

**Checks.**
- With the net test switched off, the generator reproduces OEIS A022562 (connected claw-free graphs) exactly for $n\le 11$: 1, 1, 2, 5, 14, 50, 191, 881, 4494, 26389, 184749.
- The net test agrees with a brute-force search over all 6-subsets for every claw-free graph on 8 and 9 vertices.
- `epos` gives $X_{K_{1,3}}=4e_4+5e_{31}-2e_{22}+e_{211}$, $X_{P_4}=4e_4+2e_{31}+2e_{22}$, a coefficient of $-6$ on $e_{33}$ for the net, and e-positivity for the 3-sun.
- For every graph tested, the sum of the e-coefficients equals the number of acyclic orientations $(-1)^n\chi_G(-1)$, computed separately from the same partitions (Stanley).
- Among the 26,389 connected claw-free graphs on 10 vertices, 618 are not e-positive, and each of them contains an induced net, as the conjecture predicts.

**Consequence.** The net contains an induced co-diamond $K_2\cup 2K_1$: take a triangle vertex with its pendant, plus the other two pendants. So every (claw, co-diamond)-free graph is (claw, net)-free, and Hamel–Hoàng–Tuero's Open Problem 6.2 (arXiv:1709.03354) also holds for every graph on at most 13 vertices.
