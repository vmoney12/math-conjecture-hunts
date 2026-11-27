# Pandey's parity conjecture for generalized Petersen graphs is false

## The conjecture

R. Pandey, "Parity-Dependent Real-Rootedness in Independence Polynomials of Generalized Petersen Graphs", arXiv 2601.03293 (v1, Jan 5 2026; no later version or comment).

> **Conjecture 4.1 (Parity Conjecture).** For all integers $n\ge 2k+1$, the independence polynomial $I(GP(n,k),x)$ has only real roots if and only if $k$ is even.

$GP(n,k)$ has outer cycle $u_0\cdots u_{n-1}$, spokes $u_iv_i$ and inner edges $v_iv_{i+k}$ (indices mod $n$), with $1\le k<n/2$. The paper reports computations for $k\in\{1,2,3,4\}$ and $20\le n\le 30$. It states that all roots were real for $k=2$, $n=25$ and for $k=4$, $n=20$.

## Counterexamples

**"If" direction ($k$ even, not real-rooted).** The smallest is $GP(9,2)$:

$$I(GP(9,2),x)=1+18x+126x^2+438x^3+801x^4+747x^5+303x^6+27x^7,$$

which has only 5 real roots out of 7 (exact Sturm count). The other two roots are $-0.85655\pm0.05554\,i$.

The failure is not confined to small $n$. $GP(n,2)$ fails to be real-rooted for every $n$ from 14 to 60, so it fails at every $n$ in the paper's own range. Two cases the paper names:

- $GP(25,2)$ has degree 20 with 18 real roots and the pair $-0.87221\pm0.07396\,i$.
- $GP(20,4)$ has degree 16 with 14 real roots and the pair $-1.18336\pm0.04285\,i$.

Both contradict the paper's report. For $k=4$, the only real-rooted cases with $n\le30$ are $n=10,12,15$.

**"Only if" direction ($k$ odd, real-rooted).**

- $GP(3,1)$, the triangular prism: $I=1+6x+6x^2$, which is real-rooted.
- $GP(7,3)$: $I=1+14x+70x^2+154x^3+147x^4+49x^5$, with all 5 roots real.

The statement also contradicts itself. $GP(n,k)\cong GP(n,l)$ whenever $kl\equiv\pm1\pmod n$, so for example $GP(11,2)\cong GP(11,5)$ and $GP(7,2)\cong GP(7,3)$. Such a pair has one even and one odd parameter but only one polynomial.

**What survives.** Every $I(GP(n,k),x)$ with $k\le4$ and $n\le30$ is log-concave.

## Full table for $k\le4$, $n\le30$ (exact)

| $k$ | real-rooted for $n=$ | not real-rooted for |
|---|---|---|
| 1 | 3 | every $n$ from 4 to 30 |
| 2 | 5, 6, 7, 8, 12, 13 | 9, 10, 11 and every $n$ from 14 to 30 (and 31 to 60) |
| 3 | 7 | every $n$ from 8 to 30 |
| 4 | 10, 12, 15 | all other $n$ from 9 to 30 |

## How it was checked

- `gptm.py` computes $I(GP(n,k),x)$ exactly as $\mathrm{Tr}(T^n)$. The transfer matrix has state $(u_i,v_{i-k+1},\dots,v_i)$, and the coefficients are exact Python integers.
- `gpind.py` computes the same polynomial by memoised deletion of a vertex, $I(G)=I(G-v)+x\,I(G-N[v])$, on the actual graph.
- The two methods agree for every $5\le n\le12$ and every $k$, and for $GP(20,2)$, $GP(25,2)$, $GP(9,2)$, $GP(7,3)$ and $GP(20,4)$.
- Sanity checks: the code gives the Petersen graph $GP(5,2)$ as $1+10x+30x^2+30x^3+5x^4$, and the triangular prism as $1+6x+6x^2$.
- Real roots are counted exactly with sympy's `count_roots`, which uses Sturm-type isolation over the rationals. The non-real pairs were located with mpmath at 60 to 80 digits.
- The imaginary parts are around 0.04 to 0.08, far from rounding level. A likely source of the paper's error is that it speaks of "all $2n$ roots", while the polynomial has degree $\alpha(GP(n,k))<n$. So a different polynomial was probably computed there.

All output is in `output.txt`. The scripts are `scan.py` (the table), `cross.py` and `cross2.py` (the two methods and the roots), and `extra.py` ($k=2$ up to 60 and log-concavity).

## Status

We found no later paper, version or comment that refutes this. A web search on Nov 26 2026 turned up only the paper itself.
