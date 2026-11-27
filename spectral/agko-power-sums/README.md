# Akbari–Ghorbani–Koolen–Oboudi problem (EJC 17 (2010) R115): answered YES, with a proof

Worked out Nov 26 2026, 18:55–19:14 UTC. Not posted anywhere. Literature check (below) found no earlier answer, but it was not exhaustive.

## The problem

For a graph $G$ with Laplacian $L = D - A$ and signless Laplacian $Q = D + A$, let
$$f_G(\alpha) = \sum_{q_i > 0} q_i^\alpha - \sum_{\mu_i > 0} \mu_i^\alpha .$$
Akbari, Ghorbani, Koolen and Oboudi proved $f_G \ge 0$ on $(0,1]$ and $[2,3]$ and $f_G \le 0$ on $[1,2]$, showed that both signs occur on $(2k-1, 2k)$ for $k \ge 2$, and asked (their only open problem):

> Is it true that for any graph $G$, the function $f_G(\alpha)$ is non-negative for $\alpha \in (2k, 2k+1)$, where $k = 2, 3, \dots$?

## Result

**Theorem.** For every graph $G$, every integer $k \ge 1$ and every $\alpha \in (2k, 2k+1)$, $f_G(\alpha) \ge 0$, with equality iff $G$ is bipartite. (k = 1 is the 2010 paper's own $(2,3)$ case.)

## Proof

Write $\alpha = 2k + \beta$ with $0 < \beta < 1$, and let $N = 2k+1$.

**Step 1 (integral form).** For $x \ge 0$, $x^{\beta} = \frac{\sin \pi\beta}{\pi}\int_0^\infty t^{\beta-1}\frac{x}{x+t}\,dt$, so
$$f_G(\alpha) = \frac{\sin\pi\beta}{\pi}\int_0^\infty t^{\beta-1} F(t)\,dt,\qquad F(t) = \operatorname{tr}\varphi_t(Q) - \operatorname{tr}\varphi_t(L),\quad \varphi_t(x) = \frac{x^{N}}{x+t}.$$
(Zero eigenvalues contribute nothing. $F(t) \to f_G(2k)$ as $t \to 0$ and $F(t) = O(1/t)$ as $t \to \infty$, so the integral converges.) It suffices to show $F(t) > 0$ for all $t > 0$ when $G$ is not bipartite.

**Step 2 (polynomial plus resolvent).** Division gives $\varphi_t(x) = \sum_{j=0}^{2k}(-t)^j x^{2k-j} - \frac{t^{N}}{x+t}$, so
$$F(t) = P(t) + t^{N} h(t),\qquad h(t) = \operatorname{tr}(L+tI)^{-1} - \operatorname{tr}(Q+tI)^{-1},$$
with $P$ a polynomial in $t$. Put $M = D + tI$. Since $M \pm A \succ 0$, $\rho(M^{-1}A) < 1$ and the Neumann series give
$$h(t) = 2\sum_{j\ \text{odd}} \operatorname{tr}\big((M^{-1}A)^j M^{-1}\big) = \sum_{j\ \text{odd}} \frac{2}{j}\sum_{W} \big[d_{v_0},\dots,d_{v_{j-1}}\big]_x \frac{1}{(x+t)^2},$$
where $W = (v_0,\dots,v_{j-1})$ runs over closed walks of length $j$, and $[\cdots]_x$ is the divided difference in $x$ at the degrees along the walk. (Each walk contributes $(d_{v_0}+t)^{-2}\prod_{s\ge1}(d_{v_s}+t)^{-1}$; averaging over rotations gives $-\frac{d}{dt}\prod_s (d_{v_s}+t)^{-1}$, and $\prod_s (x_s+t)^{-1} = [x_0,\dots,x_{j-1}]\frac{1}{x+t}$ for odd $j$.)

**Step 3 (cancel the polynomial part).** Let $H_j(t)$ be the $j$-th term of $t^{N}h(t)$. For $j \ge N$, $H_j = O(1/t)$. For odd $j \le 2k-1$, subtract the polynomial part of its expansion at $t = \infty$:
$$H_j - \mathrm{Poly}(H_j) = \frac{2}{j}\sum_W \big[d_{v_0},\dots,d_{v_{j-1}}\big]_x R(x,t),\qquad R(x,t) = \frac{t^{N}}{(x+t)^2} - \sum_{r=0}^{2k-1}(r+1)(-x)^r t^{2k-1-r} = t^{2k-1} g'(x/t),$$
with $g(y) = y^{N}/(1+y)$. Then $F - \sum_{j\le 2k-1}(H_j - \mathrm{Poly}(H_j)) - \sum_{j \ge N} H_j$ is a polynomial that is $O(1/t)$, hence zero:
$$F(t) = \sum_{\substack{j\ \text{odd}\\ 3 \le j \le 2k-1}} \frac{2}{j}\sum_W \big[d_{v_0},\dots\big]_x R(x,t) \;+\; \sum_{\substack{j\ \text{odd}\\ j \ge 2k+1}} H_j(t).$$
(Length-1 closed walks don't exist.) Each $H_j$ is a sum of positive terms, one per closed walk of length $j$. A non-bipartite graph has closed walks of every odd length from its odd girth on, so the second sum is $> 0$.

**Step 4 (sign of the divided differences).** By scaling, $[x_0,\dots,x_{j-1}]_x R(x,t) = t^{2k-j}\,[x_0/t,\dots,x_{j-1}/t]_y\, g'(y) = t^{2k-j}\, g^{(j)}(\xi)/(j-1)!$ for some $\xi > 0$ (Hermite–Genocchi; degrees on a walk are $\ge 1$). So it suffices that $g^{(j)}(y) > 0$ for $y > 0$ and odd $j \le 2k-1$.

**Lemma.** For odd $N$ and odd $n \le N-2$,
$$(1+y)^{n+1}\frac{d^n}{dy^n}\frac{y^N}{1+y} = n!\,(N-n)\binom{N}{n}\sum_{s=0}^{n}\binom{n}{s}\frac{y^{N-n+s}}{N-n+s},$$
which has positive coefficients.

*Proof.* Leibniz gives coefficient $n!\sum_{i}(-1)^i\binom{N}{n-i}\binom{n-i}{s-i}$ for $y^{N-n+s}$, whose generating polynomial is $T(u) = \sum_{a=0}^{n}\binom{N}{a}(1+u)^a(-u)^{n-a}$. Writing the partial binomial sum through the incomplete beta integral, $T(u) = u^{n-N}\big[1 - (N-n)\binom{N}{n}\int_0^{1+u}s^n(1-s)^{N-n-1}ds\big] = (N-n)\binom{N}{n}\,u^{n-N}\int_0^u (1+v)^n v^{N-n-1}\,dv$ (using $\int_0^1 = B(n+1,N-n)$ and $N-n-1$ odd). Expanding $(1+v)^n$ gives the formula. ∎

Hence every term in Step 3 is $\ge 0$ and $F(t) > 0$ for non-bipartite $G$; for bipartite $G$, $Q$ and $L$ are similar and $f_G \equiv 0$. ∎

Remark: the same argument with $x^{2k}/(x+t)$ in place of $x^{2k+1}/(x+t)$ leaves a remainder of the wrong sign, consistent with the paper's examples of both signs on $(2k-1,2k)$. For odd girth $\ge 2k+1$ the polynomial part vanishes outright and the proof reduces to $h(t) > 0$.

## Checks (verify_proof.py, verify_out.txt)

- Lemma's closed form checked symbolically (sympy) for every odd $N \le 31$ and odd $n \le N-2$.
- $R(x,t) = t^{2k-1}g'(x/t)$ checked symbolically for $k \le 6$.
- On random non-bipartite graphs (6–10 vertices), the per-length terms of Step 3 were computed from matrices: each is positive for $3 \le j \le 2k-1$, and their sum matches the spectral $F(t)$ to $10^{-9}$ relative.
- The integral of Step 1 reproduces $f_G(4.3)$ and $f_G(6.7)$ for the Petersen graph plus an edge to 10 digits.
- `Fk.cpp` / Fk_check.txt: $F(t) \ge 0$ (up to rounding) for $k = 1..5$ on every connected graph to 8 vertices.

## Exhaustive search before the proof (no counterexample)

- `psumB.cpp`: every connected graph to 9 vertices (10 running when the proof was found), grids on (4,5), (6,7), (8,9): no negative value (exhaustive_all_graphs.txt). The smallest values are at odd cycles, just above the even integer.
- `psumD.cpp`: triangle-free non-bipartite graphs to 12 vertices, odd cycles excluded: no negative value (high_girth_11_12.txt).

## Literature check

Read: the 2010 paper itself (statement above); Ashraf 1408.0639; Bozkurt Altındağ–Bozkurt 1411.4850; Pirzada–Ganie–Alhevaz–Baghipur (Indian J. Pure Appl. Math. 2020, cites the 2010 paper, distance version only); Liu–Tang 2606.30996 (cites it as background, no answer); Samanta–Deepshikha–Das 2406.06922 (unrelated). Several searches found no paper answering the problem. Treat novelty as likely but unconfirmed.
