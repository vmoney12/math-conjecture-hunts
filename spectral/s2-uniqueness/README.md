# Counterexamples to Zhou–Du–He Conjecture 1 (maximal q1 + q2 for given cyclomatic number)

Found Nov 25–26 2026. Computer-checked with exact arithmetic (sympy) plus an independent 40-digit numeric path (mpmath) and an exhaustive nauty search (Eigen). Not formalised in Lean. Not posted anywhere.

## The conjecture

Z.-M. Zhou, Z.-B. Du, C.-X. He, "Extremal graphs for the sum of the first two largest signless Laplacian eigenvalues", arXiv 2504.04389 (v1, Apr 6 2025, the only version; no journal reference shown).

Let Q = D + A be the signless Laplacian, S_2(G) = q1 + q2 the sum of its two largest eigenvalues, and c(G) = e − n + ω the cyclomatic number.

Conjecture 1 (verbatim): "Among all connected graphs with n vertices and 1 ≤ c(G) ≤ n−2, G(n−2−c(G),c(G)) ≅ G(s,n−2−s) is the unique graph with maximal value of S_2(G)."

The paper says Conjecture 1 holds for c(G) = 1 (by its Theorem 1.3). Nothing else about it is proved there.

### What G(s, t) is

The paper defines G(s, n−2−s) only by a figure: it is the equality class of Li and Guo's theorem (the paper's Theorem 1.1), Laplacian μ1 + μ2 ≤ e + 3 with equality iff G ≅ G(s, n−2−s), 0 ≤ s ≤ n−3. I could not see the figure, so I pinned the graph down without it:

- Exhaustive check (`eqclass.py`, all connected graphs, n = 4..9): the connected graphs with μ1 + μ2 = e + 3 are exactly n − 2 graphs, one for each c = 1..n−2, namely K_1 ∨ (K_{1,c} ∪ (n−2−c)K_1).
- That graph has n = s + t + 2 vertices and e = s + 2t + 1 edges with s = n−2−c, t = c. This matches the edge-count parametrisation in the paper's Theorem 1.2, G(s, (e−1−s)/2).

So G(s, t) = K_1 ∨ (K_{1,t} ∪ sK_1): a hub joined to everything, plus a star K_{1,t} among the other vertices. G(n−2−c, c) is the unique member of the class with cyclomatic number c.

## Counterexample 1: c = 3, every n ≥ 5 (uniqueness fails)

- G(n−5, 3) = K_1 ∨ (K_{1,3} ∪ (n−5)K_1)
- T(n) = K_1 ∨ (K_3 ∪ (n−4)K_1)

Both are connected, with n vertices, n + 2 edges and c = 3, and they are not isomorphic. They have identical signless Laplacian characteristic polynomials, so S_2 is the same. So G(n−5, 3) cannot be the unique maximiser. Either T ties it, or something beats both. Either way the conjecture fails for c = 3, which is inside its range 1 ≤ c ≤ n−2 for every n ≥ 5.

Why they are Q-cospectral, for every n: K_{1,3} and K_3 ∪ K_1 have the same Q-spectrum {4, 1, 1, 0} and the same main part (all-ones vector decomposition 3/(y−4) + 1/y). For a join with K_1, the Schur complement gives

det(xI − Q(K_1 ∨ H)) = det((x−1)I − Q(H)) · [(x − n + 1) − 1ᵀ((x−1)I − Q(H))⁻¹ 1],

which depends only on the Q-spectrum and main part of H. The extra isolated vertices are the same on both sides.

T is not in the class G(s, t): its Laplacian has μ1 + μ2 = e + 2, not e + 3.

Exhaustive search (`s2.cpp`, all connected graphs, n = 5..10, every c): at c = 3 the maximum of S_2 is attained by exactly these two graphs, for every n from 5 to 10. So in fact G(n−5, 3) is a maximiser, and T is a second one.

| n | max S_2 at c = 3 | maximisers |
|---|---|---|
| 5 | 9.37228132 | 2 (G(0, 3) and T) |
| 6 | 10.51881669 | 2 |
| 7 | 11.60555128 | 2 |
| 8 | 12.66432541 | 2 |
| 9 | 13.70722311 | 2 |
| 10 | 14.74008433 | 2 |

(At n = 5, G(0, 3) = K_1 ∨ K_{1,3} = K_2 ∨ 3K_1, and T = K_4 with a pendant vertex at one corner.)

## Counterexample 2: n = 5, c = 2 (the conjectured graph is not even maximal)

G(1, 2) = K_1 ∨ (K_{1,2} ∪ K_1) has S_2 = 9 − r ≈ 8.4893, where r ∈ (1/2, 1) is the smallest root of x³ − 9x² + 20x − 8. The bowtie K_1 ∨ 2K_2 (also connected, n = 5, e = 6, c = 2) has S_2 = (13 + √17)/2 ≈ 8.5616 > 17/2 > S_2(G(1, 2)). Exact proof in `verify_n5c2.py`. The bowtie is the unique maximiser there.

This is a single small case. Counterexample 1 is the substantive one.

## Everything else matches

For every other (n, c) with 5 ≤ n ≤ 10 and 1 ≤ c ≤ n − 2, the exhaustive search finds G(n−2−c, c) as the unique maximiser (`check_maximisers.py` on `exhaustive_s2_maximisers.log`). So the natural fix is to exclude c = 3 (and n = 5, c = 2) or to state "a maximiser" instead of "the unique graph".

## Status as far as I can find

- Searches (web, arXiv listing, the earlier Zhou–He–Shan paper arXiv 2310.08880) found no follow-up, correction or refutation.
- The conjecture first appears in 2504.04389.
- Semantic Scholar's API was blocked from here, so I could not list citing papers.

## How it was checked

- `verify.py`, n = 5..15:
  - networkx: the graphs are non-isomorphic, connected and have e = n + 2.
  - sympy: exact equality of the Q characteristic polynomials.
  - sympy: exact Laplacian roots give μ1 + μ2 = e + 3 for G(n−5, 3) and e + 2 for T.
  - mpmath: 40-digit q1 + q2 of both graphs, difference below 1e−30.
  - Prints ALL CONFIRMED.
- `eqclass.py`: identifies G(s, t) exhaustively, n = 4..9.
- `verify_n5c2.py`: exact interval argument for n = 5, c = 2.
- `s2.cpp` + nauty geng: maximum of S_2 per (n, c) with ties, n ≤ 10. Output in `exhaustive_s2_maximisers.log`.
- `check_maximisers.py`: compares each maximiser with G(n−2−c, c).

## Caveat

The identification of G(s, t) rests on the paper's own Theorems 1.1 and 1.2 plus the exhaustive equality-class check above, not on seeing Fig. 1. If Fig. 1 showed something else, the conjecture's graph would not be in the Li–Guo equality class the paper says it is. Counterexample 1 does not need the identification at all for its uniqueness part if the authors' graph is either of the two tied graphs; if their G(n−5, 3) is any other graph, the exhaustive search shows it is not a maximiser for n ≤ 10.
