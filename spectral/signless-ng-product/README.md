# Ashraf–Tayfeh-Rezaie's question on max q₁(G)q₁(Ḡ): the proposed limit is too small

Worked out Nov 26 2026. Short exact argument plus numerical checks. Not posted anywhere.

## The question

F. Ashraf and B. Tayfeh-Rezaie, "Nordhaus–Gaddum type inequalities for Laplacian and signless Laplacian eigenvalues", Electron. J. Combin. 21(3) (2014) #P3.6, arXiv 1402.2995. Here $q_1$ is the largest eigenvalue of the signless Laplacian $Q = D + A$. The closing Problem of Section 4 (checked in both the arXiv version and the published PDF) reads:

> Let $\rho(n) := \max\{q_1(G)q_1(\bar G) : G$ a simple graph of order $n\}$. Is it true that $\lim_{n\to\infty} \rho(n)/n^2$ exists and equals $\frac{5}{18}(4+\sqrt{14})$?

The constant comes from their Proposition 21: with $n = 6k+s$, $-3 \le s \le 2$, the complete split graph $H_n = K_k \vee \overline{K_{n-k}}$ has $q_1(H_n)q_1(\bar H_n) = \frac{5}{18}(4+\sqrt{14})\,n^2 + O(n) \approx 2.150460\,n^2$. This disproved Aouchiche–Hansen's conjecture $q_1(G)q_1(\bar G) \le 2n(n-2)$.

## The answer is no: k = n/6 is not the best choice in their own family

For $H_{n,k} = K_k \vee \overline{K_{n-k}}$ the partition (clique, independent set) is equitable with quotient $\begin{pmatrix} n+k-2 & n-k \\ k & k\end{pmatrix}$, so

$$q_1(H_{n,k}) = \tfrac{n}{2} + k - 1 + \tfrac12\sqrt{n^2+4nk-4n-4k^2+4}, \qquad q_1(\bar H_{n,k}) = q_1(K_{n-k}\cup \overline{K_k}) = 2(n-k-1).$$

With $k = \alpha n$ the product is $f(\alpha)\,n^2 + O(n)$, where

$$f(\alpha) = 2(1-\alpha)\Big(\tfrac12 + \alpha + \tfrac12\sqrt{1+4\alpha-4\alpha^2}\Big).$$

The paper's constant is $f(1/6) = \frac{5}{18}(4+\sqrt{14})$. But

$$f'(1/6) = 2\Big(\tfrac16 - \tfrac{\sqrt{14}}{21}\Big) < 0,$$

since $(\sqrt{14}/21)^2 = 14/441 > 1/36$. So $f$ is still decreasing at $1/6$ and a slightly smaller $\alpha$ does better. Setting $f' = 0$ and clearing the square root gives the cubic

$$16\alpha^3 - 32\alpha^2 + 17\alpha - 2 = 0,$$

whose root in $(0, 1/2)$ is $\alpha^* = 0.1642692293057\ldots$, with

$$f(\alpha^*) = 2.1504879982119912\ldots > 2.1504603852149837\ldots = \tfrac{5}{18}(4+\sqrt{14}).$$

Taking $k = \lfloor \alpha^* n \rfloor$ gives $\rho(n) \ge f(\alpha^*)n^2 - O(n)$, so $\liminf \rho(n)/n^2 \ge f(\alpha^*)$. Hence the limit, if it exists, is not $\frac{5}{18}(4+\sqrt{14})$. The gap is small (about $2.76 \times 10^{-5}$), but the answer to the question as posed is no.

A rational certificate avoids the cubic: $\alpha = 41/250$ already gives $f(41/250) > \frac{5}{18}(4+\sqrt{14})$ (exact sympy comparison in `verify.py`).

## Checks

- `exactf.py` (mpmath, 40 digits): $\alpha^*$, $f(\alpha^*)$, and the exact product $P(n,k)$ maximised over k. The best k at n = 600, 6000, 60000, 600000 is 99, 986, 9856, 98562 (all about $0.1643n$, never $n/6$), and $P(n,k)/n^2$ beats the k = n/6 value at every one of them. At n = 600000 the best ratio is 2.1504787, already above the paper's constant.
- `verify.py` (second code path): builds the graphs explicitly as adjacency matrices and computes $q_1$ of the graph and its complement with numpy; matches the formula. At n = 600, 1800, 3000 the choices k = 99, 296, 493 give $q_1q_1/n^2$ = 2.1411862, 2.1473851, 2.1486259 against 2.1411658, 2.1473597, 2.1485997 for k = n/6. Exact check: $f(41/250) - \frac{5}{18}(4+\sqrt{14}) = 2.73 \times 10^{-5} > 0$.
- `ng.cpp` (all graphs, nauty geng, Eigen): exact $\rho(n)$ for n ≤ 10. For n ≤ 8, $\rho(n) = 2n(n-2)$ (the star). For n = 9 and 10 the maximiser is $K_2 \vee \overline{K_{n-2}}$ ($\rho(9) = 127.4817$, $\rho(10) = 163.1960$), again a complete split graph. Every maximiser lies in the split family.
- `blocks.py` and `dens.py`: maximise $q_1 q_1$ over step graphons (block blow-ups with 0/1 or arbitrary block densities, up to 6 blocks) using the quotient-matrix formula. Nothing beats $f(\alpha^*)$; the optimiser always returns the split structure with clique fraction 0.8357 = 1 − α*. So the true limit is plausibly $f(\alpha^*)$, the largest root's value above. An upper bound would need a proof; the only bound I know is $\rho(n) \le ((3n-4)/2)^2 \approx 2.25n^2$ from the sum bound $q_1(G)+q_1(\bar G) \le 3n-4$.

## Caveats

- This is an optimisation slip in the paper's own family rather than a new structure, so it is a small point. The natural corrected question is whether $\lim \rho(n)/n^2 = f(\alpha^*) \approx 2.150488$.
- Searches found no later paper on this Problem (checked Huang–Lin arXiv 1904.13225, Chen–Guo–Li–Wang EJC 32(4) P4.37, Yu–Wang–Guo arXiv 1407.5170, and several web searches). Someone may still have noticed it without publishing.
- The paper's text was read through fetch tools.
