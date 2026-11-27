# Wang–Guo Conjecture 4.1 (J. Algebraic Combin. 59 (2024) 213–224, arXiv 2208.13139): false for every $s \ge 3$

Worked out Nov 26 2026, 22:30–22:40 UTC. Not posted anywhere. Literature check (below) found no earlier disproof, but it was not exhaustive.

## The conjecture

Z. Wang, J.-M. Guo, "Maximum degree and spectral radius of graphs in terms of size", arXiv 2208.13139; published in J. Algebraic Combin. 59 (2024) 213–224. Read through a fetch tool (arXiv text in full; the journal page in part, and its conjecture only in summary). Concluding remarks, stated "in terms of order":

> **Conjecture 4.1.** Let $s \ge 1$ be an integer and $n \ge f(s)$, where $f(s)$ is a function on $s$. If $G$ is a graph of order $n$ and $\rho(G) \ge \frac{1+\sqrt{4(n-s)+1}}{2}$, then $K_{1,n-s} \subseteq G$ or $C_4 \subseteq G$.

Write $B_s(n) = \frac{1+\sqrt{4(n-s)+1}}{2}$. The paper notes that $s = 1$ is Nikiforov's theorem ($B_1(n) = \rho(F_n)$, the friendship graph). No connectivity is assumed.

## Result

**Theorem.** Let $q$ be a prime power, $n = q^2+q+1$, and let $ER_q$ be the Erdős–Rényi orthogonal-polarity graph without loops (points of $\mathrm{PG}(2,q)$, $x \sim y$ iff $x \cdot y = 0$, $x \ne y$). Then $ER_q$ is $C_4$-free with maximum degree $q+1$, and
- $\rho(ER_q) > B_s(n)$ for every $s \ge 4$;
- $\rho(ER_q) > B_3(n)$ when $q$ is odd.

Since $q+1 < n - s$ once $q^2 > s$, $ER_q$ contains no $K_{1,n-s}$. So for each $s \ge 3$ there are infinitely many $n$ with a counterexample, and no $f(s)$ rescues Conjecture 4.1. It is true for $s = 1$ (Nikiforov). The case $s = 2$ stays open; $ER_q$ falls short there ($\rho \approx q+1-\frac1q+\frac1{q^2}$ against $B_2 \approx q+1-\frac{1}{2q+1}$, see `verify_out.txt`).

Example: $q = 5$, $n = 31$: $\rho = 5.83265 > B_3 = 5.81507$, $\Delta = 6$, no $C_4$, while $K_{1,28}$ would need degree 28.

## Proof

$ER_q$ is $C_4$-free: two distinct points have exactly one common orthogonal point ($x \times y$), so at most one common neighbour. Each point has $q+1$ orthogonal points; the $q+1$ absolute points ($x \cdot x = 0$) lose their loop, so degrees are $q+1$ and $q$.

**$s \ge 4$ (all $q$).** $\rho \ge 2m/n = q+1-\varepsilon$ with $\varepsilon = \frac{q+1}{n}$, since the degree sum is $n(q+1)-(q+1)$. With $(2B_s-1)^2 = (2q+1)^2 - 4(s-1)$, the inequality $q+1-\varepsilon > B_s$ is equivalent to $4(s-1) > 4\varepsilon(2q+1) - 4\varepsilon^2$. And $3 - \varepsilon(2q+1) = \frac{q^2+2}{q^2+q+1} > 0$, so it holds for $s \ge 4$.

**$s = 3$ ($q$ odd).** The absolute points form the conic $x_0^2+x_1^2+x_2^2 = 0$, and $ER_q$ is the polarity graph of that conic. Split the points into absolute ($q+1$), external ($q(q+1)/2$, on two tangents) and internal ($q(q-1)/2$). A tangent line carries its point of contact and $q$ external points; a secant line carries 2 absolute, $\frac{q-1}{2}$ external and $\frac{q-1}{2}$ internal points; a passant line carries $\frac{q+1}{2}$ of each. The neighbours of a point are the other points of its polar line, so the partition is equitable with quotient
$$\begin{pmatrix} 0 & q & 0 \\ 2 & \frac{q-1}{2} & \frac{q-1}{2} \\ 0 & \frac{q+1}{2} & \frac{q+1}{2}\end{pmatrix}, \qquad p(x) = x^3 - qx^2 - 2qx + q^2 + q,$$
and $\rho(ER_q)$ is the largest root of $p$. Put $y = B_3$, so $y^2 = y + q^2 + q - 2$. Reducing,
$$p(y) = (q^2-2q-1)\,y - (q^3-q^2-4q+2),$$
which is negative iff $y < q+1-\frac{q-3}{q^2-2q-1}$ (for $q \ge 3$). Now $y = q+1-\delta$ with $\delta = \frac{4}{(2q+1)+\sqrt{(2q+1)^2-8}} > \frac{2}{2q+1}$, and $2(q^2-2q-1) - (q-3)(2q+1) = q+1 > 0$ gives $\frac{2}{2q+1} > \frac{q-3}{q^2-2q-1}$. So $p(B_3) < 0$, hence $p$ has a root above $B_3$, and $\rho(ER_q) > B_3$. ∎

The margin is small: $\rho - B_3 \approx \frac{1}{2q^2}$ (e.g. $1.76 \times 10^{-4}$ at $q = 53$).

## Checks

- `verify.py`, `verify_out.txt`: every prime $q$ from 3 to 53 ($n$ up to 2,863): $C_4$-freeness from $A^2$, maximum degree $q+1$, the three class sizes, equitability and the quotient matrix checked entry by entry, $\rho$ from the matrix equal to the largest root of $p$ to 12 digits, and the exact sign of $p(B_s)$ for $s = 2, 3$ (positive for $s = 2$, negative for $s = 3$, every $q$).
- `algebra.py`, `algebra_out.txt`: sympy check of the characteristic polynomial, the reduction of $p(B_3)$, and the two inequalities used.
- `er_scan.py`: the first scan (primes 2 to 53, every $s$ with $q^2 > s$ up to 39); $\rho \ge B_s$ for all $s \ge 3$ in range.

## Literature check

Read: 2208.13139 (statement, theorems and references; polarity graphs not mentioned); the journal page (J. Algebraic Combin. 59 (2024) 213–224; abstract verbatim, the conjecture in summary only); Wei–Lou–He, arXiv 2601.17726 (cites Wang–Guo, proves a size-based signless Laplacian analogue, does not address Conjecture 4.1); Yu–Li, EJC 32(2) P2.23 (does not cite it); Liu–Ning's survey 2305.10290 (predates the journal version, nothing related). The journal page shows 6 citations, not all identified. The polarity graph is the standard near-extremal $C_4$-free graph (Nikiforov's bound $\rho \le \frac{1+\sqrt{4n-3}}2$ is met by $ER_q$ with loops), so the observation is easy and may have been made elsewhere; treat novelty as likely but unconfirmed.
