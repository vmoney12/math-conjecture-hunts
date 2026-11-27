# Lin–Wang–Cai Conjecture 5.4 is false: the conjectured broom does not maximise μ₁/a among trees from 19 vertices on

Worked out Nov 26 2026. Exhaustive search over all trees to 23 vertices plus an exact certificate. Not posted anywhere.

## The conjecture

Z. Lin, J. Wang, M. Cai, "The Laplacian spectral ratio of connected graphs", arXiv 2302.10491 (read through a fetch tool; a paper by the same authors, "New bounds on the Laplacian spectral ratio of connected graphs", appeared in Czechoslovak Math. J. 74 (2024) 1207–1220, and I have not checked whether the conjecture is repeated there).

For a connected graph, $R_L(G) = \mu_1(G)/a(G)$, the largest Laplacian eigenvalue over the algebraic connectivity. The broom $B_n^t$ is the path $P_{n-t-1}$ with one end vertex joined to the centre of the star $K_{1,t}$ (n vertices, a hub with t leaves). Conjecture 5.4, for trees T on $n \ge 8$ vertices:

$$R_L(K_{1,n-1}) \le R_L(T) \le \begin{cases} R_L\big(B_n^{(n-3)/2}\big) & n \text{ odd},\\ R_L\big(B_n^{(n-4)/2}\big) & n \text{ even},\end{cases}$$

with equality on the right only for that broom. The paper's evidence is a computation at n = 9, where it lists $R_L(B_9^3) > R_L(B_9^2) > R_L(B_9^4) > R_L(P_9)$. My broom construction reproduces those values (34.274, 32.861, 32.276, 32.163), so the convention matches.

## Counterexample

At n = 19 the conjecture names $B_{19}^{8}$, but $B_{19}^{7}$ does better:

$$R_L(B_{19}^{7}) = 254.278886\ldots > 254.245908\ldots = R_L(B_{19}^{8}).$$

Certified exactly (`exact.py`): isolating intervals of width $10^{-30}$ for $a$ and $\mu_1$ from the Laplacian characteristic polynomials (sympy) give disjoint intervals for the two ratios. The same certificate at n = 21 gives $R_L(B_{21}^{8}) = 337.681755 > 336.686430 = R_L(B_{21}^{9})$.

## Exhaustive search (`tr.cpp`, every tree to 23 vertices, nauty gentreeg, Eigen)

- The maximiser over all trees is a broom for every n from 8 to 23.
- It is the conjectured broom for n = 8 to 18, 20 and 22.
- For n = 19, 21 and 23 it is $B_n^{(n-5)/2}$ instead: values 254.278886, 337.681755 and 437.465095, against 254.245908, 336.686430 and 435.333338 for the conjectured brooms. At n = 19 and 21 the conjectured broom is the runner-up.
- The minimum is always the star ($R_L = n$), matching the lower half of the conjecture.

Counts per n and the maximising graph6 strings are in `trees_n5-23.txt` (14,828,074 trees at n = 23).

## Beyond 23 vertices (brooms only, `scan.py`)

Since any broom is a tree, a better broom is already a counterexample. Comparing the conjectured broom with nearby brooms shows the conjecture fails for every odd n from 19 to 59, every n from 29 to 60, and at n = 80, 100, 150 and 200 (`scan_out.txt`). The best broom has $t/n$ around 0.37 to 0.46 rather than about 1/2, and beats the conjectured one by up to about 1.3%. So the failure is not a small-n effect; the conjectured index t is simply too large.

## Status and caveats

- The lower half (star minimises $R_L$) is You–Liu's conjecture $\lambda_2/\lambda_n \le 1/n$ for trees, proved by Ma–Tang–Wang–Zheng (arXiv 2604.17907, Apr 2026). That paper says the other half of the You–Liu conjecture (path maximises) was disproved by Lin, Cai and Wang, which is where Conjecture 5.4 came from. I found no paper on the broom half (searches for the spectral ratio and brooms, the CMJ paper's abstract, 2604.17907, 2605.14176 and 2402.15669, which are about other ratios). Someone may still have noticed it.
- I have not shown that the maximiser over all trees is a broom for n > 23; the natural corrected question is whether it is always a broom $B_n^{t}$ and for which t.
- The conjecture's statement comes from fetched text, not the PDF itself.
