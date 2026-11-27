# Jia–Song Conjecture 3.8 (remoteness + second distance eigenvalue) is false as printed

Found Nov 26 2026. Exact check in `verify.py` (sympy root isolation plus a separate 50-digit mpmath path), plus a short proof for every odd n ≥ 5. Not formalised in Lean. Not posted anywhere.

**Status caveat:** a GitHub issue in google-deepmind/formal-conjectures (#7257) is titled "Formalize Jia–Song Conjecture 3.8 and the corrected remoteness–distance-eigenvalue extremum". I could not read it (GitHub reads outside attached repos are not allowed here), but the title suggests someone has already found that the statement needs correcting. So this is NOT claimed as new. It may only be the equality clause they corrected; see below.

## The conjecture

H. Jia, H. Song, "Remoteness and distance, distance (signless) Laplacian eigenvalues of a graph", J. Inequal. Appl. 2018:69, Conjecture 3.8 (restated as open in the Aouchiche–Rather survey, arXiv 2310.12777, Oct 2023):

Let G (≇ K_n, K_n − e) be a connected graph of order n ≥ 4 with remoteness ρ. Then ρ + ∂2 ≥ n/(n−1) + (n − 1 − √((n−1)² + 8))/2, with equality iff G ≅ K_n − 2e (two matching edges).

Here ρ = max_v Tr(v)/(n−1) and ∂1 ≥ ∂2 ≥ … are the distance eigenvalues.

## Two problems

1. **The equality clause is wrong.** K_n − 2e has ∂2 = 0 and ρ = n/(n−1), so ρ + ∂2 = n/(n−1), strictly above the bound. The right-hand side is exactly ρ + ∂2 of K_n − e (whose ∂2 is the smaller root of x² − (n−1)x − 2), which the hypothesis excludes.
2. **The inequality itself fails.** Let F_a = K_1 ∨ 2K_a (two copies of K_{a+1} sharing one vertex), n = 2a + 1.
   - Equitable partition {hub, clique 1, clique 2} gives D-spectrum: −1 (multiplicity 2a − 2), −a − 1, and the two roots of x² − (3a − 1)x − 2a. The smaller root s lies in (−1, 0) since the quadratic is a > 0 at −1 and −2a < 0 at 0. So ∂2 = s = (3a − 1 − √(9a² + 2a + 1))/2.
   - Every non-hub vertex has transmission 3a, so ρ = 3/2.
   - RHS − LHS = 1/(2a) + (X − Y − a)/2 with X = √(9a² + 2a + 1), Y = √(4a² + 8). Since X > 3a + 1/3 and Y < 2a + 2/a, this is > 1/6 − 1/(2a) ≥ 0 for a ≥ 3. For a = 2 (the bowtie, n = 5): LHS = (8 − √41)/2 ≈ 0.79844 < RHS = 13/4 − √6 ≈ 0.80051 (exact: equivalent to 6 < (14.75/6)², i.e. 6 < 6.043).
   - So the conjecture fails for every odd n ≥ 5. As n → ∞, LHS → 5/6 while RHS → 1.
   - Even n: K_1 ∨ (K_a ∪ K_{a+1}) fails for every even n from 10 to 30 (exact check); numerically it keeps failing beyond.

Exhaustive screen of all connected graphs (nauty geng, excluding K_n and K_n − e):

| n | graphs | violators |
|---|---|---|
| 4 | 4 | 0 |
| 5 | 19 | 1 (the bowtie) |
| 6 | 110 | 0 |
| 7 | 851 | 1 (K_1 ∨ 2K_3) |
| 8 | 11115 | 0 |
| 9 | 261078 | 1 (K_1 ∨ 2K_4) |
| 10 | 11716569 | 1 (K_1 ∨ (K_4 ∪ K_5)) |

So it holds for n = 4, 6, 8 and fails for n = 5, 7 and every n ≥ 9 (families above). At each n from 5 to 10 the violator, when there is one, is unique.

These graphs are the class K_n^{n1,…,nk} (a dominating vertex plus disjoint cliques) that Liu–Xue–Guo (arXiv 1504.04225) already identified as having very small ∂2.

## Files
- `verify.py`: exact check for K_1 ∨ 2K_a (a = 2..15) and K_1 ∨ (K_a ∪ K_{a+1}) (a = 4..14). Prints ALL CONFIRMED.
