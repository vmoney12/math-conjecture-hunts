# A070823: a(20) is divisible by $13^2$

**Status as of Nov 26, 2026 (04:41 UTC):** A070823 is "$a(1)=0$, $a(2)=1$, $a(n+2) = |\mathrm{concat}(a(n+1),a(n)) - \mathrm{concat}(a(n),a(n+1))|$" (Benoit Cloitre, 2002). The page, read Nov 26, lists 12 terms (up to 83 digits) and asks, unsigned:

> Is a(n) always of the form 2^a*3^b*b(n) where b(n) is a squarefree number?

Epoch AI's "OEIS Open" benchmark (arXiv:2608.11941) lists it as Cloitre's 2003 conjecture "for every $n>2$, $a(n)$ is divisible by 3 and can be written as $2^r 3^s m$ with $m$ squarefree". The page has no answer and searches found none. It is in that benchmark, and the paper names only 100 of its 147 settled entries, so a model may have answered it there without the page being updated.

## Counterexample

$a(20)$, a 3869-digit number, is divisible by $13^2$ but not $13^3$. So the answer is no.

Writing $\ell(x)$ for the number of decimal digits, $\mathrm{concat}(x,y) = x\,10^{\ell(y)} + y$, so
$$a(n+2) = \bigl|\,a(n+1)\,(10^{\ell(a(n))}-1) - a(n)\,(10^{\ell(a(n+1))}-1)\,\bigr| .$$
Any common factor of two consecutive terms divides every later term. From $a(14)$ on, $7\cdot 11\cdot 13 = 1001$ divides every term, and at $n = 20$ the factor 13 shows up a second time:
$$a(20) = 3^{21}\cdot 7\cdot 11\cdot 13^2\cdot 21649\cdot 513239\cdot m,$$
where $m$ has no prime factor below $10^7$.

## Smaller $n$

- $a(3), \dots, a(12)$: fully factored with PARI/GP (`fac.gp`, output in `fac.out`; large factors are BPSW probable primes). All have the asked-for form.
- $a(13), \dots, a(19)$ (133 to 2391 digits): no square $p^2$ with $5 \le p \le 10^7$ divides any of them. Their large cofactors aren't factored, so a smaller counterexample isn't ruled out. Heuristically about 9% of random numbers fail the form, so one among $a(13)..a(19)$ wouldn't be surprising.

## Checks

- `g.py` (Python + gmpy2): builds the terms by literal string concatenation, checks the first 11 against the page, and trial-divides by $p^2$ for primes $5 \le p \le 10^5$.
- `verify.gp` (PARI/GP, separate code): builds the terms from the formula above, checks $a(12)$ against the page's 83-digit term, and prints $v_{13}(a(n))$ for $n \le 25$: it is 2 at $n = 20$ and 1 for the other $n$ from 14 to 25.
- `small.py`: trial division of $a(13)..a(20)$ by every prime $5 \le p \le 10^7$.
- Not checked in Lean.

Run from this folder: `python3 g.py 20 100000` and `gp -q verify.gp`.
