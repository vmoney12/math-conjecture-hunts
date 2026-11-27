# You–Yang vertex-connectivity conjecture (Conjecture 4.1, arXiv 1306.1386): the open range −1 ≤ α ≤ 1 settled

Worked out Nov 26 2026, 19:17–19:28 UTC. Not posted anywhere. Literature check (below) found no earlier answer, but it was not exhaustive.

## The conjecture

L. You and J. Yang, "Notes on the sum of powers of the signless Laplacian eigenvalues of graphs", Ars Combin. 117 (2014), arXiv 1306.1386. Read through a fetch tool (text conversion).

- $S_\alpha(G) = \sum q_i^\alpha$ over the **nonzero** eigenvalues of $Q = D + A$.
- $V_n^k$ = connected graphs on $n$ vertices with vertex connectivity $\kappa(G) \le k$, $1 \le k \le n-1$.
- $b_\alpha(n,k) = k(n-2)^\alpha + (n-k-2)(n-3)^\alpha + \big[n-2+\tfrac k2 \pm \tfrac12\sqrt{(k-2n)^2+16(k-n+1)}\big]^\alpha$ (both signs), which is $S_\alpha$ of $G(1) = K_k \vee (K_1 \cup K_{n-k-1})$.

**Conjecture 4.1.** For $G \in V_n^k$:
1. if $0 < \alpha < 1$, then $S_\alpha(G) \le b_\alpha(n,k)$, with equality iff $G = G(1)$;
2. if $\alpha < 0$, then $S_\alpha(G) \ge b_\alpha(n,k)$, with equality iff $G = G(1)$.

You–Yang proved the upper bound for $\alpha \ge 1$ (their Theorem 4.3); Rojo–Lenes had $\alpha = 1/2$ (incidence energy). F. Ashraf (arXiv 1408.0639) showed part 2 fails for $\alpha < -1$ and wrote: "The validity of Conjecture 4 for −1≤α≤1 remains open."

## Results

**Theorem A (part 1 is true).** For every $0 < \alpha < 1$ and every $G \in V_n^k$, $S_\alpha(G) \le b_\alpha(n,k)$, with equality iff $G = G(1)$.

**Theorem B (part 2 is false for every α < 0).**
- $K_{2,3} \in V_5^2$ has $S_\alpha(K_{2,3}) < b_\alpha(5,2)$ for **every** $\alpha < 0$. At $\alpha = -1$: $23/15 < 13/6$.
- For every $n \ge 4$ and $1 \le k \le n-2$, the star $K_{1,n-1}$ breaks it for $-\ln\frac{n}{n-1}\big/\ln(2n-2) < \alpha < 0$.
- Other examples: $K_{4,4} \in V_8^4$ at $\alpha = -1/2$ gives $3 + \frac{1}{2\sqrt2} \approx 3.353553 < 3.373723 \approx b_{-1/2}(8,4)$.

The cause is the zero eigenvalue of a bipartite graph: it drops out of $S_\alpha$, so a connected bipartite graph has $n-1$ terms while $G(1)$ has $n$.

**Theorem C (part 2 holds for non-bipartite graphs on [−1, 0)).** For $-1 \le \alpha < 0$ and every non-bipartite $G \in V_n^k$, $S_\alpha(G) \ge b_\alpha(n,k)$, with equality iff $G = G(1)$.

So in Ashraf's open range: part 1 is true; part 2 is false as stated, and true once bipartite graphs are excluded.

## Proof of Theorem B

$Q(K_{2,3})$ has eigenvalues $5, 3, 2, 2, 0$, and $G(1)$ for $(n,k) = (5,2)$ has $3, 3, 2, 4 \pm 2\sqrt2$. So
$$b_\alpha(5,2) - S_\alpha(K_{2,3}) = \big[(4-2\sqrt2)^\alpha - 2^\alpha\big] + \big[3^\alpha - 5^\alpha\big] + (4+2\sqrt2)^\alpha,$$
and for $\alpha < 0$ each bracket is positive because $4 - 2\sqrt2 < 2$ and $3 < 5$. $\kappa(K_{2,3}) = 2$.

Star: $S_\alpha(K_{1,n-1}) = n^\alpha + n - 2 < n-1$ for $\alpha < 0$, and $\kappa = 1 \le k$. For $n \ge 4$, $G(1)$ contains a triangle, so all $n$ of its $Q$-eigenvalues lie in $(0, 2n-2]$ and $b_\alpha(n,k) \ge n(2n-2)^\alpha$, which exceeds $n-1$ in the stated range. ∎

## Proof of Theorems A and C

**Step 1 (reduction to $G(i)$).** Let $G(i) = K_k \vee (K_i \cup K_{n-k-i})$. For $k \le n-2$, every $G \in V_n^k$ is a spanning subgraph of some $G(i)$ with $1 \le i \le (n-k)/2$: take a minimum vertex cut, add every edge that keeps it a cut, then move vertices from the two sides into the cut until it has $k$ vertices, keeping at least one on each side. For $k = n-1$, $G(1) = K_n$. Adding an edge adds a PSD matrix to $Q$, so every eigenvalue weakly increases and the trace rises by 2.
- For $\alpha > 0$ this gives $S_\alpha(G) \le S_\alpha(G(i))$, strictly unless $G = G(i)$ (zero eigenvalues contribute nothing).
- For non-bipartite $G$ and $\alpha < 0$, every $Q$-eigenvalue of $G$ and of $G(i)$ is positive, so $S_\alpha(G) \ge S_\alpha(G(i))$, strictly unless $G = G(i)$.

So it suffices to compare $G(i)$ with $G(1)$ for $2 \le i \le (n-k)/2$, which needs $n - k \ge 4$.

**Step 2 (spectrum of $G(i)$).** With $b = n-k-i$, the $Q$-eigenvalues of $G(i)$ are $n-2$ (multiplicity $k$), $i+k-2$ (multiplicity $i-1$), $b+k-2$ (multiplicity $b-1$), and the two roots of
$$\lambda^2 - (2n+k-4)\lambda + 4ib + 2(k-2)(n-1).$$
(The 3×3 quotient matrix always has $n-2$ as an eigenvalue. At $i = 1$ this gives You–Yang's formula, since $(2n+k-4)^2 - 16(n-k-1) - 8(k-2)(n-1) = (k-2n)^2 + 16(k-n+1)$.) Both $G(1)$ and $G(i)$ contain triangles, so all $n$ eigenvalues are positive.

**Step 3 (Stieltjes form).** Let $R_G(t) = \operatorname{tr}(Q(G) + tI)^{-1}$. For $0 < \alpha < 1$ and $0 < \beta < 1$,
$$\lambda^\alpha = \frac{\sin\pi\alpha}{\pi}\int_0^\infty t^{\alpha-1}\frac{\lambda}{\lambda+t}\,dt,\qquad \lambda^{-\beta} = \frac{\sin\pi\beta}{\pi}\int_0^\infty \frac{t^{-\beta}}{\lambda+t}\,dt .$$
Since $\sum \lambda/(\lambda+t) = n - tR(t)$ when all $n$ eigenvalues are positive,
$$S_\alpha(G(1)) - S_\alpha(G(i)) = \frac{\sin\pi\alpha}{\pi}\int_0^\infty t^{\alpha}\big[R_{G(i)}(t) - R_{G(1)}(t)\big]dt,$$
$$S_{-\beta}(G(i)) - S_{-\beta}(G(1)) = \frac{\sin\pi\beta}{\pi}\int_0^\infty t^{-\beta}\big[R_{G(i)}(t) - R_{G(1)}(t)\big]dt,$$
and $S_{-1} = R(0)$. Both theorems therefore follow from the lemma below.

**Lemma.** For $k \ge 1$, $2 \le i \le (n-k)/2$ and $t \ge 0$: $R_{G(i)}(t) > R_{G(1)}(t)$.

*Proof.* By Step 2,
$$R_{G(i)}(t) = \frac{k}{n-2+t} + \frac{i-1}{i+k-2+t} + \frac{b-1}{b+k-2+t} + \frac{2n+k-4+2t}{t^2 + (2n+k-4)t + 4ib + 2(k-2)(n-1)} .$$
Substitute $i = 2 + x$, $n - k = 2i + y$, $k = 1 + z$ with $x, y, z \ge 0$. Over a common denominator, $R_{G(i)}(t) - R_{G(1)}(t) = \mathrm{NUM}/\mathrm{DEN}$, where DEN is a product of five factors with nonnegative coefficients and positive constant terms, and NUM is a polynomial of total degree 7 in $x, y, z, t$ with 261 terms, every coefficient positive (smallest 2, constant term 8). Both are printed in numerator_polynomial.txt. Hence NUM, DEN > 0. ∎

Remark: the Stieltjes form exists only for exponents in $(-1, 1)$, plus $\alpha = -1$ through $R(0)$. That fits Ashraf's failure of part 2 for $\alpha < -1$ even among non-bipartite graphs.

## Checks

- `yy.cpp`, `cmp.py`, `exhaustive_out5–9.txt`, `cmp_out.txt`: every connected graph to 9 vertices (261,080 at $n = 9$), $\kappa$ by brute force, $\alpha \in \{\pm0.1, \pm0.3, \pm0.5, \pm0.7, \pm0.9, -1\}$. Part 1 is never violated. Part 2 is violated 87 times, and every minimiser is bipartite.
- `recheck.py`, `recheck_out.txt`: $K_{2,3}$ against $b_\alpha(5,2)$ at $\alpha = -1/10, -1/2, -1, -2, -5, -20$, exactly in sympy (40 digits). $b$ is computed from the formula and from the graph's own eigenvalues, and the two agree. Also $K_{4,4}$ at $\alpha = -1/2$.
- `scan.py`, `scan_out.txt`: for $n \le 40$, every $(n,k)$ has a complete bipartite $K_{s,n-s}$ ($s \le k$) below $b_\alpha$ for some $\alpha \in [-1, 0)$.
- `rprove.py`: all coefficients of NUM and DEN are nonnegative. Numeric $R_{G(i)} - R_{G(1)} > 0$ for $n \le 120$, all $k, i$ and 11 values of $t$ (minimum $1.6 \times 10^{-6}$).
- `rverify.py`, `rverify_out.txt`: the closed form of $R_{G(i)}(t) - R_{G(1)}(t)$ matches traces of actual matrix inverses on 300 random cases (relative error $\le 4\times10^{-14}$).
- `fam.py`, `fam_out.txt`: within the family $G(i)$, $G(1)$ is optimal for $n \le 300$ on the $\alpha$ grid (no violation).

## Literature check

Read: You–Yang arXiv 1306.1386 (statement and the $\alpha \ge 1$ proof); Ashraf arXiv 1408.0639 (part 2 false for $\alpha < -1$; $-1 \le \alpha \le 1$ open); Bozkurt Altındağ–Bozkurt arXiv 1411.4850 (does not treat this conjecture). Searches found no later paper settling the range. Treat novelty as likely but unconfirmed. Ashraf's Proposition 11 itself was not re-read word for word; nothing here depends on it.
