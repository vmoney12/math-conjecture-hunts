# Chromatic log-derivative conjecture: small counterexamples

## The conjecture

Dong, Ge, Gong, Ning, Ouyang and Tay (J. Graph Theory 96 (2021) 343–360; arXiv 1803.08658) conjectured:

> Let $G$ be a graph of order $n$. Then $\dfrac{d^k}{dx^k}\ln\big[(-1)^nP(G,x)\big]<0$ for all $k\ge 2$ and $x\in(-\infty,0)$.

Two 2026 papers prove it only for $x$ far from $0$, and both still call it open:
- Yang (arXiv 2603.07510, Conjecture 1.3) proves it for $x\le -6.66\,\Delta k$.
- Ning and Yang (arXiv 2604.13221, Conjecture 1.4) prove it for $x\le -3.01\,\Delta k$.

## Status: already refuted by others (informally)

A public GitHub issue opened on Oct 27, 2026 (the-omega-institute/trureturing #22764) already gives a counterexample. It uses the theta graph $\Theta(7,7,7)$: three paths of 7 edges between two poles, 20 vertices. At $x=-1$ and $k=5$ the derivative is positive. The issue says it was not independently audited, so we rechecked it exactly here:

$$\frac{d^5}{dx^5}\ln P(\Theta(7,7,7),x)\Big|_{x=-1}=\frac{558835859111752710016430691303}{5061397078105038614084902487500}\approx 0.1104>0.$$

So the conjecture is false. This is not a new result, and our part is only a refinement.

## What we add: 12-vertex counterexamples

$\Theta(\ell_1,\dots,\ell_m)$ is two poles joined by internally disjoint paths with $\ell_i$ edges. It has $2+\sum(\ell_i-1)$ vertices and
$$P(\Theta,q)=q\prod_i s_{\ell_i}+q(q-1)\prod_i d_{\ell_i},\qquad s_\ell=\frac{(q-1)^\ell+(-1)^\ell(q-1)}{q},\quad d_\ell=\frac{(q-1)^\ell-(-1)^\ell}{q}.$$

Exact rational values of $\frac{d^k}{dx^k}\ln[(-1)^nP(G,x)]$ (all positive):

| graph | vertices | $x$ | $k$ | value |
|---|---|---|---|---|
| $\Theta(4,4,5)$ | 12 | $-27/2$ | 44, 45 | $1.41$, $4.81$ |
| $\Theta(3,5,5)$ | 12 | $-27$ | 87, 88 | $63.8$, $525$ |
| $\Theta(4,5,5)$ | 13 | $-8$ | 25 to 32 | $0.231$ to $2399$ |

$P(\Theta(4,4,5),q)=q^{12}-13q^{11}+78q^{10}-286q^9+715q^8-1287q^7+1716q^6-1715q^5+1279q^4-690q^3+246q^2-44q$.

None of these graphs has a chromatic root with negative real part. The failure comes from many complex roots just right of the imaginary axis that outweigh the root at $0$. Using $\frac{d^k}{dx^k}\ln((-1)^nP)=-(k-1)!\sum_r (r-x)^{-k}$ with $x=-k/\lambda$, the sign for large $k$ follows the sign of $h(\lambda)=\sum_r e^{-\lambda r}$. Whenever $h(\lambda)<0$ for some $\lambda>0$, the conjecture fails for every large enough $k$. $\Theta(4,4,5)$ and $\Theta(3,5,5)$ are the smallest theta graphs with $h<0$. The closest at 11 vertices is $\Theta(4,4,4)$, with $\min h\approx 0.041$.

## How it was checked

- `verify.py` (pure Python, exact rationals):
  - computes each chromatic polynomial twice, by deletion–contraction and by the closed form above, and checks that they agree;
  - Taylor-shifts the polynomial to $x_0$, takes the power series of the logarithm exactly, and reads off $k!\,c_k$;
  - also checks that the neighbouring $k$ on each side is negative.
  The output is in `verify_output.txt` and ends with "ALL CHECKS PASSED". The $\Theta(4,5,5)$, $k=25$ value was also cross-checked with high-precision roots ($0.2308616618508\ldots$, matching).
- `screen_le9.py` checks every connected graph on 3 to 9 vertices: 23,073 distinct chromatic polynomials, computed by a subset DP over nauty's graph lists. It tests $h(\lambda)$ on $\lambda\in[0.02,40]$ and the sign on an $(x,k)$ grid with $k$ up to 200, in floating point. **No graph on 9 or fewer vertices fails.** So the smallest counterexample has 10, 11 or 12 vertices. Orders 10 and 11 were not checked.
