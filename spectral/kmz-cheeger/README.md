# Kempton–Muthuprakash–Zaitzeff Conjecture 1 (Cheeger constant of a graph and its complement): false as printed

Checked Nov 26 2026. Exact rational arithmetic (`verify.py`, prints ALL CONFIRMED; output in `verify_output.txt`) plus an exhaustive nauty search. Not Lean. Not posted anywhere.

**Classification: false as printed, with finitely many small exceptions. Not counted as a new counterexample.** The failures are complete or near-complete graphs whose complement is disconnected, at 5, 7, 9, 10 and 13 vertices. The natural repair (G and its complement both connected) holds for every graph to 11 vertices.

## The conjecture

M. Kempton, M. Zaitzeff, K. Muthuprakash, arXiv 2606.12751 v1 (Jun 10 2026, no later version or journal reference on the abs page). Read through a fetch tool on Nov 26 2026.

- h(G) = min over X of e(X, X̄) / min(vol X, vol X̄), vol = sum of degrees; h = 0 if G is disconnected.
- **Conjecture 1.** If G ≠ S_n (the star), then max{h(G), h(Gᶜ)} ≤ h(K_3 ∨ E_{n−3}).
- No other hypothesis and no bound on n. The evidence is plots for n = 4..9 (Figure 5). The paper also gives closed forms for h(K_3 ∨ E_{n−3}) and for K_{n−1} plus a pendant vertex.

## Results

1. **Literal slip.** Only G = S_n is excluded, so G = K_{n−1} ∪ K_1 (whose complement is S_n, with h = 1) breaks it for every n. Clearly unintended; my searches exclude both G and Gᶜ being a star.
2. **With neither G nor Gᶜ a star**, exhaustive search of all graphs up to complementation:

| n | ref h(K_3 ∨ E_{n−3}) | violations | largest max{h(G),h(Gᶜ)} |
|---|---|---|---|
| 5 | 5/7 | 1 (K_5) | 3/4 |
| 6 | 7/11 | 0 | 7/11 (tie) |
| 7 | 3/5 | 5 (K_7, K_7 − e, three K_7 minus two edges) | 2/3 |
| 8 | 5/8 | 0 | 5/8 (tie) |
| 9 | 3/5 | 2 (K_9, K_9 − e) | 5/8 |
| 10 | 7/12 | 2 (K_9 plus a pendant vertex; complement of K_{1,7} ∪ K_2) | 10/17 |
| 11 | 3/5 | 0 (509,498,932 graphs) | 3/5 (ties: K_11 and K_3 ∨ E_8) |

   K_13 also breaks it: h(K_13) = 7/12 > 19/33.
3. **Why it stops.** h(K_n) = ⌈n/2⌉/(n−1) → 1/2, while h(K_3 ∨ E_{n−3}) → 5/9. For odd n the comparison reduces to n² − 17n + 34 < 0, true only for n ≤ 14, so complete graphs fail only at n = 5, 7, 9, 13 (n = 11 ties). The paper's own K_{n−1}-plus-pendant family wins only at n = 10.
4. **Both connected.** Requiring G and Gᶜ both connected, it holds for every graph to 11 vertices. The largest values at n = 5..10 are 1/2, 5/9, 4/7, 11/19, 11/19, 19/33, all strictly below the bound.
5. **Larger n.** Simulated annealing on edge flips (n = 12..20, 12 runs per n: 6 on the printed reading, 3 of them started at K_n, and 6 with both graphs connected; 40,000 steps to n = 16, 15,000 above) found nothing above the bound except K_13 (log: search/ann.log). Families K_n, K_{n−1} + pendant and K_r ∨ E_{n−r} checked exactly for n = 14..26: none above.

## Files

- `verify.py`: brute-force exact Cheeger constants (Fraction) for K_5, K_7, K_9, K_13, K_11 (tie), K_7 − e, K_9 plus a pendant, the complement of K_{1,7} ∪ K_2, and K_7 ∪ K_1.
- Search code (scratch, not kept here): Gray-code Cheeger enumeration with exact cross-multiplied comparisons and an early exit; geng over graphs with at most ⌊n(n−1)/4⌋ edges, both G and Gᶜ tested.

## Caveats

- The fetch of the paper was cut after Proposition 8; a summary of the rest mentions no other Cheeger conjecture.
- The paper's figures stop at 9 vertices yet K_5, K_7 and K_9 already break the stated inequality, so the authors may have meant a different reading (for example both graphs connected). Under that reading nothing here refutes it.
