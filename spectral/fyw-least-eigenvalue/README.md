# Counterexamples to the Fan–Yu–Wang least-eigenvalue minimiser conjecture

Found Nov 26 2026. Computer-checked: exhaustive search of all graphs to 9 vertices (nauty geng + Eigen), plus exact root isolation over Q (sympy) and an independent 50-digit eigenvalue path (mpmath). Not formalised in Lean. Not posted anywhere.

## The conjecture

Y.-Z. Fan, G.-D. Yu, Y. Wang, "The chromatic number and the least eigenvalue of a graph", Electron. J. Combin. 19 (2012) #P39.

For 3 ≤ χ ≤ n − 1 they define G(a, a0) := (K_a + O_{a0}) ∨ (K_b + O_{b0}), with 1 ≤ a ≤ χ − 1, b = χ − a and a0 + b0 = n − χ ("+" is disjoint union, O_k is k isolated vertices). It has order n and chromatic number χ.

- Their Lemma 2.1: every graph of order n and chromatic number χ (3 ≤ χ ≤ n − 1) with minimum least eigenvalue is some G(a, a0).
- Their Theorem 3.3: for 3 ≤ χ ≤ n/2, "the graph G(⌈χ/2⌉, ⌊(n − χ)/2⌋) is the unique one whose least eigenvalue attains the minimum".
- Conjecture (end of their Section 3): "we conjecture that they hold for all graphs G without limitation on the range of χ(G)", i.e. Theorem 3.3 for all 3 ≤ χ ≤ n − 1.

Status before this: Q. Tang and C. Elphick, "Proof of a conjectured spectral upper bound on the chromatic number of a graph", Electron. J. Combin. 33(2) (2026) #P2.65 (arXiv 2511.07712), restate it ("Fan, Yu and Wang also conjectured that this theorem remains true for the full range 3 ≤ χ ≤ n − 1"), prove it when n and χ are both even, and leave the other parity cases open: "We believe the conclusion still holds, although a concise and unified algebraic proof … remains elusive." Searches found no counterexample or other follow-up.

## Counterexample

Smallest: n = 9, χ = 8.

- Conjectured minimiser G(4, 0) = K_4 ∨ (K_4 ∪ K_1) (graph6 `H~~~~~o`): λ_min = −2.0771263790…
- Competitor G(3, 1) = (K_3 ∪ K_1) ∨ K_5 (graph6 `Hw~~~~~`): λ_min = −2.0801036218… , smaller.

Both have 9 vertices and chromatic number 8 (each contains K_8; the extra vertex reuses a colour from the side it is not joined to). So G(⌈χ/2⌉, ⌊(n − χ)/2⌋) is not the minimiser, let alone the unique one. The exhaustive search over all 274,668 graphs on 9 vertices finds (K_3 ∪ K_1) ∨ K_5 as the unique minimiser for χ = 8, and the conjecture correct for every other χ at n = 9 and for every χ at n ≤ 8.

The balanced-clique choice a = ⌈χ/2⌉ is what fails: the true minimiser takes cliques of sizes 3 and 5 rather than 4 and 4.

## It fails infinitely often (numerically), in all three open parity cases but "both odd"

Within the family G(a, a0) (which by FYW's Lemma 2.1 contains every minimiser), `family.py` finds the minimiser for every n ≤ 40 and 3 ≤ χ ≤ n − 1. The conjectured graph is wrong in 47 cases, all with χ > n/2 and never with n, χ both even (the proved case) or both odd:

- χ = n − 1: every odd n ≥ 9 and every even n ≥ 24;
- χ = n − 3: every odd n ≥ 17;
- χ = n − 5: every odd n ≥ 27;
- χ = n − 7: odd n ≥ 35 (to 40).

For χ = n − 1, n = 2m + 1, the competitor (K_{m−1} ∪ K_1) ∨ K_{m+1} beats K_m ∨ (K_m ∪ K_1) at every n checked up to 10,001 (gap about 4.8·10⁻⁵ there, shrinking slowly); for n = 2m even, (K_{m−2} ∪ K_1) ∨ K_{m+1} beats K_m ∨ (K_{m−1} ∪ K_1) at every even n checked from 24 to 2,000. These large-n values are 40-digit numerics on the equitable quotient, not exact.

## How it was checked

- `verify.py` (prints ALL CONFIRMED), for 17 cases n = 9..27:
  - builds both graphs, checks order n, a clique of size χ, and an explicit proper χ-colouring;
  - exact: factors the integer characteristic polynomial of each full adjacency matrix over Q and isolates every real root in a rational interval of width 10⁻¹⁵ (sympy); the competitor's least-root interval lies strictly below the conjectured graph's;
  - second path: 50-digit mpmath eigenvalues of the full matrices, consistent with the intervals.
- `chi.cpp` + nauty geng: every graph on n ≤ 9 vertices; chromatic number by backtracking, least eigenvalue by Eigen; minimum per χ with ties. Outputs `exhaustive_n6.txt` … `exhaustive_n9.txt`. (The same run checks Tang–Elphick's Conjecture 8 edge bound; no violation.)
- `family.py`: minimiser within the G(a, a0) family via the equitable quotient, n ≤ 40.

## Caveats

- The conjectured graph's definition is from the paper's text (no figure needed); the readings G(4, 0) and G(4, 1) give isomorphic graphs, so the n = 9 counterexample does not depend on which side carries the extra vertex.
- Only the minimiser statement fails. The lower bound on λ_min and the upper bound on χ (FYW Theorems 3.1 and 3.2) were proved for all 3 ≤ χ ≤ n − 1 by Tang and Elphick and are not affected.
