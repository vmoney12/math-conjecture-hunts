# Counterexamples to the Brouwer-type conjecture for distance signless Laplacian eigenvalues

Found Nov 25 2026. Computer-checked in exact rational arithmetic by two independent code paths (`verify.py`). Not formalised in Lean. Not posted anywhere.

## The conjecture

A. Alhevaz, M. Baghipur, H. A. Ganie, S. Pirzada, "Brouwer type conjecture for the eigenvalues of distance signless Laplacian matrix of a graph", Linear and Multilinear Algebra 69 (13) (2021) 2423–2440, doi 10.1080/03081087.2019.1679074.

For a connected graph G on n vertices, let D(G) be the distance matrix, Tr(G) the diagonal matrix of transmissions, and D^Q(G) = Tr(G) + D(G). Let M_k(G) be the sum of the k largest eigenvalues of D^Q(G) and W(G) the Wiener index (sum of distances over unordered pairs, so trace D^Q = 2W).

Conjecture (as restated in 2026 by Mushtaq, Pirzada and Khan, Rev. Un. Mat. Argentina 69 (2026) 193–202, "Problem 1"; Pirzada is an author of the original): if G is a connected graph of order n that is not a path, then

    M_k(G) <= W(G) + C(k+2, 3)   for k = 2, ..., n.

The original paper is paywalled and I could not read its text. Its abstract says the conjecture holds for diameter 1 and 2 (all k) and for k = n−1, n (all graphs), which fits this form. The binomial C(k+2,3) is confirmed by the cubic polynomials in the 2026 paper's proofs. The counterexamples below also break the weaker variants M_k <= W + C(k+1,2) and M_k <= W + floor((k+2)/3), since those right-hand sides are smaller.

Status as far as I can find: still treated as open. Restated as open in Feb 2026 (Mushtaq–Pirzada–Khan); a 2026 J. Comb. Optim. paper (Zhang, Wang, Miao) proves cases of diameter 3 and 4. Searches for a counterexample or refutation (web, arXiv, Semantic Scholar's 28 citing papers) found none. Caveat: I could not read the full text of the original paper, the 2026 J. Comb. Optim. paper, or the 2026 Discrete Appl. Math. survey by Rather, Ganie and Wang.

## Counterexamples

Smallest: 6 vertices. Exhaustive screen of all connected graphs (nauty geng):

| n | connected graphs | violators | violators that are not paths |
|---|---|---|---|
| 4 | 6 | 1 (P4) | 0 |
| 5 | 21 | 1 (P5) | 0 |
| 6 | 112 | 7 | 6 |
| 7 | 853 | 17 | 16 |
| 8 | 11117 | 62 | 61 |
| 9 | 261080 | 232 | 231 |

All violators have diameter at least 4. Lists for n = 6, 7, 8 are in `dq_violators_n*.g6`.

Checked exactly (`python3 verify.py`, prints ALL CONFIRMED):

1. **T6, a tree.** The path 0-1-2-3-4 with an extra leaf 5 on vertex 1 (the spider with legs 3, 1, 1). n = 6, W = 32, k = 3: bound W + C(5,3) = 42, but M_3 = 43.5238... > 42.
2. **U6, unicyclic.** Triangle 0-1-2 with the path 0-3-4-5 attached. W = 31, k = 3: bound 41, M_3 = 42.5856... > 41.
3. **B6, two cycles.** Edges 02 04 05 13 15 24 25 (graph6 `EQj_`). W = 28, k = 3: bound 38, M_3 = 38.3664... > 38.
4. **T20.** Path on 19 vertices plus a leaf on its second vertex. W = 1313, k = 13: bound 1768, M_13 = 1971.459... > 1768.

How it was checked:
- CHECK 1 (Ky Fan): for any full-rank n×k matrix X, trace((XᵀX)⁻¹XᵀMX) ≤ M_k. X is an integer-rounded copy of numerical eigenvectors; the trace is computed in exact rationals and exceeds the bound. Distances by BFS.
- CHECK 2: the integer characteristic polynomial of D^Q, real roots isolated in rational intervals of width 1e-9 (sympy), and the sum of the lower ends of the k largest roots exceeds the bound. Distances by Floyd–Warshall.

## It fails for whole families, by a cubic margin

With numpy (not exact), the gap M_k − W − C(k+2,3) for three families:

| n | path + leaf on 2nd vertex | triangle + tail | K4 minus an edge + tail |
|---|---|---|---|
| 10 | 17.6 | 17.1 | 13.6 |
| 20 | 203 | 203 | 193 |
| 40 | 1881 | 1880 | 1855 |
| 60 | 6605 | 6604 | 6564 |

The gap grows like about 0.03 n³, so excluding finitely many more graphs, or adding a lower-order term, would not save the statement. Large diameter is what breaks it.

## Side result: the distance Laplacian version (Zhou–Wang–Chai 2025) fails for every path

Zhou, Wang, Chai, Comput. Appl. Math. 44 (2025) 138, proposed the analogue for the distance Laplacian D^L = Tr − D: U_r(G) ≤ W(G) + C(r+2,3). Huang (arXiv 2606.06945, June 2026) already noted that K_{1,3} (r = 2) and K_{1,4} (r = 3) break it, so this one is not new as a refutation. New here, as far as I can find:
- every path P_n with n ≥ 4 breaks it, by about 0.03 n³ (P20: U_14 = 2138.74 > 1890; P40: U_29 = 17196.2 > 15155);
- the comb on 12 vertices (path of 6, one leaf on each vertex, diameter 7) breaks it (U_7 = 300.11 > 290), which contradicts the uniform-caterpillar theorem claimed in Alali et al., AIMS Math. 11 (2026), at least for one reading of their definition.
Exact checks: `python3 verify_dl.py`.

## Files
- `verify.py`: exact two-path check of the signless counterexamples.
- `verify_dl.py`: same for the distance Laplacian side result.
- `screen.cpp`: exhaustive screen over graph6 input (`-DSIGN=1` signless, `-DSIGN=-1` distance Laplacian).
- `dq_violators_n6.g6`, `_n7`, `_n8`: every violating connected graph on 6, 7, 8 vertices.
