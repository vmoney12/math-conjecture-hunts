# Real stability of chromatic symmetric functions of Dyck-path graphs

**Conjecture 6.5** (Matherne–Morales–Selover, arXiv 2201.07333, Selecta Math. 2024):

> Let $d$ be a Dyck path. Then $X_{G(d)}$, restricted to any finite number of variables, is stable.

Here *stable* means the polynomial has no zero in $\mathcal H^k$, the product of open upper half-planes. The paper's evidence was "a random assortment of univariate specializations" (no sizes given). It also states the weaker **Conjecture 6.3**: the same polynomials are Lorentzian. That one was checked for $n\le 7$ and $k\le 8$.

## Status: already disproved (outside this hunt)

Per Alexandersson's symmetricfunctions.com page on Lorentzian polynomials, R. I. Liu and C. Vinzant found a unit interval graph with area sequence `01121121` ($n=8$) whose chromatic symmetric polynomial is **not Lorentzian**. Stable homogeneous polynomials with nonnegative coefficients are Lorentzian (Brändén–Huh), so that one graph refutes both 6.3 and 6.5.

I rechecked that example exactly (`lor_exact.py`). In $k=4$ variables, take $\alpha=(3,2,1,0)$. The Hessian of $\partial^\alpha X_G$ is

$$H=\begin{pmatrix}0&0&960&1056\\0&0&1584&1728\\960&1584&1584&4704\\1056&1728&4704&4704\end{pmatrix}.$$

Its characteristic polynomial is $\lambda^4-6288\lambda^3-22208256\lambda^2-12654600192\lambda+191102976$, which has exactly 2 positive roots (Sturm). A Lorentzian quadratic can have at most one, so the example is not Lorentzian.

## Extra finding: the path $P_7$ is not stable in 3 variables

**Method.** $f=X_G(x_1,\dots,x_k)$ is homogeneous with nonnegative coefficients, so $f$ is real stable iff $f(a+t\mathbf 1)$ is real-rooted in $t$ for every $a\in\mathbb R^k$.

- *Why it suffices:* the positive orthant lies inside the hyperbolicity cone, by Gårding.
- *What was run:* $f(a+t\mathbf 1)$ is computed from the $e$-expansion (`epos.c` with the inverse Kostka-type matrices). Roots are found numerically in batch, and every flagged case is rechecked with exact Sturm sequences (`lines.py`).
- *Validation:* the same test flags $C_4$, the claw, and many non-indifference graphs.

**Witness.** $G=P_7$, the path, which is $G(d)$ for the Hessenberg function $(2,3,4,5,6,7,7)$ (area sequence `0111111`). Then

$$X_{P_7}(t-2,\;t+1,\;t)=192t^7-448t^6-182t^5+710t^4+136t^3-320t^2-88t+8.$$

This polynomial is square-free and has only 5 real roots (exact Sturm count). The non-real pair is $t_0\approx-0.742494192380164\pm0.0420494671470358\,i$.

So $z=(t_0-2,\;t_0+1,\;t_0)$ has $\operatorname{Im} z_j=0.04205>0$ for all $j$, and $X_{P_7}(z)=0$. Summing all $3\cdot 2^6$ proper colourings at $z$ in 40-digit arithmetic gives $|X_{P_7}(z)|\approx 1.5\times10^{-39}$ (`witness.py`, `verify_p7.py`).

**Why it matters.** MMS checked Conjecture 6.3 for all $n\le 7$, and `lor.py` finds $X_{P_7}$ Lorentzian for $k=3,4$. So within Dyck-path graphs, stability already fails at 7 vertices, where the Lorentzian property still holds. The smallest failure is the path itself, in only 3 variables.

## Other results

**Diagonal specialisations.** These are $X_G(t^{\times j},1^{\times(k-j)})$ (`diag.c`, `chk.py`), a necessary but weak condition. They are real-rooted for every Dyck-path graph with $n\le 11$ and $k\le n+2$, about 3.2 million polynomials in all. This test does not see $P_7$.

**Random lines.**

- $n\le 6$: all connected Dyck-path graphs pass.
- $n=7$: $P_7$ fails, for $k=3$ (circle scan), $k=4$ and $k=7$. One more graph fails at $k=7$: Hessenberg $(3,3,4,5,7,7,7)$, graph6 `FxCGW`.
- $n=8$: 18 of the 429 connected graphs fail at $k=4$, with 1000 random lines each. The list is in `failing_n8_k4.txt`.
