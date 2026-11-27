# Li–Guo (Filomat 2025): the signless Laplacian conjecture fails for every cycle C_{4k+3}

Found Nov 26 2026. Exact check (`verify.py`, sympy plus an independent closed form against mpmath at 50 digits) and an exhaustive nauty screen. Not formalised in Lean. Not posted anywhere.

## Source

W.-J. Li, J.-M. Guo, "A new conjecture on Laplacian eigenvalues and degree sequence of a graph", Filomat 39:13 (2025) 4551–4564, doi 10.2298/FIL2513551L.

Notation: degrees d_1 ≥ … ≥ d_n, Laplacian eigenvalues μ_i of L = D − A, signless Laplacian eigenvalues q_i of Q = D + A, S_k = μ_1 + … + μ_k, and

$$R(G) = \Big(1 - \frac{1}{d_1}\Big)\sum_{i=1}^n d_i(d_i-1).$$

- Conjecture 1.1: $\sum_{\mu_i \ge 2} (\mu_i - 2)^2 \le R(G)$ for every graph $G \ne C_{4k+1}$. (The authors exclude C_{4k+1} themselves, Remark 2.)
- Conjecture 1.2 ("the weaker conjecture", via Cauchy–Schwarz): $S_k(G) \le 2k + \sqrt{k\,R(G)}$ for every graph G and k = 1, …, n. No exception is stated.
- Conjecture 2.22 (last line of the paper): $\sum_{q_i \ge 2} (q_i - 2)^2 \le R(G)$ for every graph G. No exception is stated.

Statements were read from the published PDF text (Filomat site); the "≠" and square-root glyphs were garbled in extraction and restored from context.

## Result 1: Conjecture 2.22 is false for every cycle C_{4k+3}, k ≥ 0

Smallest case, the triangle K_3 = C_3: Q has eigenvalues 4, 1, 1, so the left side is (4 − 2)² = 4, while R = (1 − 1/2)·6 = 3.

General proof. For C_n, q_j = 2 + 2cos(2πj/n), d_1 = 2, R = n. With n = 4k + 3, q_j ≥ 2 exactly for |j| ≤ k, so by the Dirichlet kernel

$$\sum_{q_j\ge 2}(q_j-2)^2=\sum_{|j|\le k}4\cos^2\frac{2\pi j}{n}=2(2k+1)+\frac{\sin\big((2k+1)\tfrac{2\pi}{n}\big)}{\sin\tfrac{2\pi}{n}}=(n-1)+\frac{1}{\cos(\pi/n)},$$

using $(2k+1)\cdot 2\pi/n = \pi - \pi/n$. Hence the left side exceeds R = n by $1/\cos(\pi/n) - 1 > 0$. (For n = 4k + 1 the same computation gives $(n+1) - 1/\cos(\pi/n) < n$, so those cycles are fine.)

This is the mirror image of the authors' own C_{4k+1} exception: for an odd cycle the Q-spectrum is 4 minus the L-spectrum, so the two left sides add up to 2n.

## Result 2: Conjecture 1.2 as printed is false for C_5

At k = 2: S_2(C_5) = 5 + √5 ≈ 7.2361, but 2k + √(kR) = 4 + √10 ≈ 7.1623. (5 + √5 > 4 + √10 ⟺ √5 > 2.) This only says the C_{4k+1} exception of Conjecture 1.1 was not carried over to 1.2; C_9 to C_39 satisfy 1.2.

## Exhaustive screen (`screen.cpp`, all connected graphs)

| n | graphs | 1.1 violators | 1.2 violators | 2.22 violators |
|---|---|---|---|---|
| 3 | 2 | 0 | 0 | 1 (C_3) |
| 4 | 6 | 0 | 0 | 0 |
| 5 | 21 | 1 (C_5, excluded) | 1 (C_5) | 0 |
| 6 | 112 | 0 | 0 | 0 |
| 7 | 853 | 0 | 0 | 1 (C_7) |
| 8 | 11117 | 0 | 0 | 0 |
| 9 | 261080 | 1 (C_9, excluded) | 0 | 0 |
| 10 | 11716571 | 0 | 0 | 0 |

So up to 10 vertices the only failures are the cycles above. With "G ≠ C_{4k+3}" added to 2.22 and "G ≠ C_5" to 1.2, both held everywhere I looked (also cycle-plus-tail, cycle-plus-chord, coronas and two cycles sharing a vertex or joined by an edge, cycles up to 31). The paper reports a computer check of Conjecture 1.1 only (connected graphs to 9 vertices), none for 2.22.

## Status

Searches found no follow-up to the paper, so as far as I can tell nobody has pointed this out. It is a missing exception rather than a deep failure: the corrected statement still looks plausible.

## Files
- `verify.py`: exact check, C_3 to C_23 for 2.22 and C_5 for 1.2. Prints ALL CONFIRMED.
- `screen.cpp`: exhaustive screen over graph6 input (`nauty-geng -cq n | ./screen`).

## Novelty note (Nov 26, ~23:08 UTC)

A web search returned a GitHub issue title, "Open problem (preregistration): refute Li–Guo Conjecture 2.22 on signless Laplacian eigenvalues and degree sequence (Filomat 2025, DOI:10.2298/FIL2513551L)" (the-omega-institute, issue 23307). Only the title was seen. Someone else may have the same refutation, so do not treat it as new without checking.
