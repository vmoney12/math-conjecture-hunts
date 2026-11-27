# Díaz–Julio–Rojo Conjecture 1 (arXiv 1804.06335): FALSE, the star $K_{1,4}$ is a counterexample

Checked Nov 26 2026. Not posted anywhere.

## Statement

R. C. Díaz, A. I. Julio, O. Rojo, "New bounds on the distance Laplacian and distance signless Laplacian spectral radii", arXiv 1804.06335 (2018). For a connected graph G on n vertices with transmissions $\mathrm{Tr}(v_i)$, Wiener index W, distance matrix D and distance Laplacian $L = \mathrm{Tr}(G) - D(G)$, the paper compares two upper bounds on the largest distance Laplacian eigenvalue $\partial_1^L$:

- (3), from Xue–Lin–Das–Shu (arXiv 1705.07419, Thm 4.4): $\partial_1^L < \max_i \mathrm{Tr}(v_i) + \sqrt{\|D\|_F^2 - \tfrac1n \sum_i \mathrm{Tr}(v_i)^2}$.
- (9), the paper's Theorem 11: $\partial_1^L \le \frac{2W}{n-1} + \sqrt{\frac{n-2}{n-1}\left(\|L\|_F^2 - \frac{(2W)^2}{n-1}\right)}$, with $\|L\|_F^2 = \sum_i \mathrm{Tr}(v_i)^2 + \sum_{i\ne j} d_{ij}^2$.

Proposition 12 there shows (9) ≤ (3) for transmission-regular graphs. **Conjecture 1** ("based on numerous numerical computations"): for non-transmission-regular graphs the bound (9) improves the bound (3).

## Counterexample

For the star $K_{1,n-1}$ (centre transmission $n-1$, leaf transmission $2n-3$, $W = (n-1)^2$):

$$B_9 = 3n-4, \qquad B_3 = 2n-3 + \sqrt{\tfrac{(n-1)(5n-8)}{n}}, \qquad \partial_1^L = 2n-1.$$

So $B_9 - B_3 = (n-1) - \sqrt{(n-1)(5n-8)/n}$, which is positive iff $n(n-1) > 5n-8$, i.e. $(n-2)(n-4) > 0$. The bound (9) is **worse** than (3) for every star with $n \ge 5$ (equal at n = 4). Smallest case: $K_{1,4}$ with $B_9 = 11$, $B_3 = 7 + \tfrac{2}{5}\sqrt{85} \approx 10.6878$, true value 9. Asymptotically $B_9 \approx 3n$ while $B_3 \approx 2n + \sqrt{5n}$.

It is not only stars. Over all connected non-transmission-regular graphs:

| n | connected | transmission regular | (9) ≥ (3) | largest (9) − (3) |
|---|---|---|---|---|
| 4 | 6 | 2 | 1 (equality, $K_{1,3}$) | 0 |
| 5 | 21 | 2 | 1 ($K_{1,4}$) | 0.312182 |
| 6 | 112 | 5 | 7 | 0.718256 |
| 7 | 853 | 4 | 53 (52 strict) | 1.189298 |
| 8 | 11,117 | 15 | 569 | 1.850669 |
| 9 | 261,080 | 23 | 11,991 | 2.715286 |
| 10 | 11,716,571 | 120 | 486,678 | 3.578561 |

## Files and checks

- `djr.cpp`: both bounds for every connected graph from `nauty-geng -c`, integer distance sums, double square roots; output in `exhaustive.txt`.
- `verify.py`: independent exact check (sympy, networkx distances). Confirms the closed forms for stars n = 4..12, the exact largest distance Laplacian eigenvalue $2n-1$, the factorisation $n^2-6n+8 = (n-2)(n-4)$, and recounts n ≤ 7 exactly (same numbers as `djr.cpp`). Output in `verify_out.txt`.
- The two bound formulas and the conjecture's wording were re-read from the paper (Theorem 6, Theorem 11, Proposition 12, Conjecture 1). The conjecture has no range of n or extra hypothesis.

## Status

One web search found no follow-up that addresses Conjecture 1. The comparison is elementary, so someone may have noticed it without writing it down.
