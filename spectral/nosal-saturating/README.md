# Li's second-order question on K₄-saturating non-edges: −23/81 can be improved to −395/1377

Worked out Nov 26 2026. Exact certificates plus an asymptotic derivation. Not posted anywhere.

## The question

Yongtao Li, "Counting $K_4$-saturating non-edges in Nosal graphs", arXiv 2611.13847 (Nov 11 2026). A graph is a Nosal graph if $\lambda(G) > \sqrt m$ (strict). For a $K_4$-free graph, a non-edge $uv$ is $K_4$-saturating if $N(u)\cap N(v)$ contains an edge, and $f(G)$ is the number of such non-edges. Let

$$\psi(m) = \min\{f(G) : e(G)=m,\ G \text{ is } K_4\text{-free},\ \lambda(G) > \sqrt m\}.$$

The paper proves $\frac m9 - \sqrt m < \psi(m) < \frac m9 + \sqrt m$ for $m \ge 500$, and $\psi(m) > \frac m9 - \frac13\sqrt m$ for large m (from Theorem 1.4). Its graphs $G'$ give $\psi(m) < \frac m9 - \frac{23}{81}\sqrt m$ for infinitely many m. Section 6 ends (read through a fetch tool):

> Thus, the lower limit of $(\psi(m) - m/9)/\sqrt{m}$ lies between −1/3 and −23/81. It would be interesting to find its exact value.

## New: the lower limit is at most −395/1377 ≈ −0.286855

The paper's $G'$ is $I_t \vee (K_{d,d} \cup sK_1)$ with $4 \mid t$, $d = t/4$ and $s = 9t/2 - 1$ (one isolated vertex fewer than the boundary graph $G_{t,1/4}$, which has $\lambda^2 = m$ exactly). Deleting that vertex leaves a slack $\lambda^2 - m \approx t/145$, which the paper does not use.

**Construction.** Put a matching on the isolated part: $G_t = I_t \vee (K_{d,d} \cup pK_2 \cup sK_1)$ with $d = t/4$, $2p + s = 9t/2 - 1$, and p as large as the Nosal condition allows.

- Each matching edge adds 1 to m and leaves f unchanged: two vertices of the isolated part, or one of them and a vertex of $K_{d,d}$, have common neighbourhood $I_t$, which is independent. So still $f = \binom t2 + 2\binom d2$.
- $G_t$ is $K_4$-free: $I_t$, both sides of $K_{d,d}$ and the matched part are independent sets apart from the matching edges, and a matched pair has only $I_t$ as common neighbours.
- Each matching edge lowers the slack by about $d/(2t+d) = 1/9$, so about $t/17$ of them fit.

**Asymptotics.** With classes $I, D_1, D_2, P$ (matched), $S$ (isolated), the Perron equations give

$$\lambda^2 - m = \frac{d^2(2t+d-\lambda)}{\lambda - d} + \frac{p(2t+1-\lambda)}{\lambda-1}.$$

Writing $\lambda = 2t + d - \varepsilon$ and $p = \pi t$ with $d = t/4$, the eigenvalue equation gives $\frac{145}{32}\varepsilon + \frac{8}{9}\pi = 1 + O(1/t)$. The slack is positive iff $\varepsilon > \frac{32}{9}\pi$, that is iff $\pi < \frac1{17}$. Then

$$f - \frac m9 = -\frac34 t + \frac t9 - \frac{p}{9} + O(1) = -\Big(\frac{395}{612}\Big)t + O(1), \qquad \sqrt m = \frac94 t + O(1),$$

so $(f - m/9)/\sqrt m \to -\frac{395}{1377} = -\frac13 + \frac{64}{1377}$. The paper's value is $-\frac{23}{81} = -\frac{391}{1377}$ (the case $\pi = 0$). Hence

$$\liminf_{m\to\infty} \frac{\psi(m) - m/9}{\sqrt m} \le -\frac{395}{1377} \approx -0.286855 < -\frac{23}{81} \approx -0.283951.$$

The same graphs also give $f < \frac19\lambda^2 - c\lambda$ with $c \to \frac{395}{1377}$, since $\lambda^2 - m = O(1)$. So the best coefficient in Li's Theorem 1.4 lies in $[\frac{395}{1377}, \frac13]$, not just $[\frac{23}{81}, \frac13]$.

## Checks

- `cert.py`: exact Collatz–Wielandt certificates (rational Perron-vector approximation, Fractions) for the 5-class equitable quotient at t = 40, 400, 4000, 40000, 400000. Each certifies $\lambda > \sqrt m$ with the maximal p. The values of $(f - m/9)/\sqrt m$ are −0.287094, −0.286857, −0.286859, −0.286856, −0.286856, converging to −395/1377 = −0.286855. The ratio p/t tends to 1/17 (23529 at t = 400000). Output: `cert_out.txt`.
- `verify.py`: a second code path. It builds the whole adjacency matrix, checks $K_4$-freeness and counts f by brute force over all pairs, and computes $\lambda$ of the full matrix with numpy. At t = 40, d = 10 (239 vertices): p = 2 gives m = 8062, f = 870, $\lambda^2 - m = 0.0665$; p = 3 fails ($\lambda^2 - m = -0.039$). Output: `verify_a40.txt`.
- `k2.py`: the same numbers from a float quotient, and with two isolated vertices removed for comparison (worse, about −0.2404).
- Refinements that did not help, at t = 4000 (`refine.py`, numbers in LOG §39): an extra vertex joined to part of $I_t$, $d_1 \ne d_2$, and d off $t/4$ by 1 or 2 all give a less negative value. A local search (`sa.py`) at t = 8 and t = 12 found only the matching edge.
- `thr.py`: with $d_1 \ne d_2$ and no matching, the threshold number of isolated vertices sits just below the integer $4t + d_1 + d_2$, never above, so asymmetry gives nothing.

## Caveats

- This improves the known bound on the lower limit; it does not determine it. The true value is still somewhere in $[-\frac13, -\frac{395}{1377}]$.
- The paper was read through fetch tools (verbatim text for the definitions and the closing sentence of Section 6; the rest partly as summaries). It uses $pK_2$ in its join construction only to hit every m, and its 23/81 graphs $G'$ contain no matching.
- The asymptotic derivation is a first-order expansion. The exact certificates cover the five values of t above, not all t.
