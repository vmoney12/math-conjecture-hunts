# A058077: Masad's conjecture holds whenever $p_{n+2} < 4\cdot10^{18}$

**Status as of Nov 26, 2026 (09:10 UTC):** not a counterexample. A proof for every $n$ with $p_{n+2} < 4\cdot10^{18}$, held for the morning update.

$a(n) = \binom{p_{n+1}}{p_n}$. The page (re-read fresh Nov 26) gives Masad's 2019 conjecture: if $n > 1$, $a(n+1)$ has the same number of digits as $a(n)$, and $a(n+1) > a(n)$, then $p_{n+1} - p_n = p_{n+2} - p_{n+1}$. The page says it was checked for $n < 3\cdot10^7$.

## Result

1. **Direct check, every $p_{n+2} \le 10^9$** (`m.c`, libprimesieve and long-double $\log_{10}$ sums; output `m1e9.out`): 50,847,532 values of $n$. The hypothesis holds 1,328,400 times and the gaps are equal every time. The only near-ties the code flags are $n = 1, 2$, outside the conjecture. `m.py` (exact integers with gmpy2) agrees for every $p_{n+2} < 3\cdot10^5$.
2. **Proof for every $n$ with $p_{n+2} < 4\cdot10^{18}$**, below.
3. **Beyond $4\cdot10^{18}$** the same argument works as long as no prime gap $g$ below $q$ has $g^2 \gtrsim q\ln q$. That follows from Cramér's conjecture ($g = O(\ln^2 q)$), but not from RH, so the general case stays open.

## The argument

Write $q = p_{n+1}$, $g = q - p_n$ and $h = p_{n+2} - q$. Then $a(n) = \binom{q}{g}$ and $a(n+1) = \binom{q+h}{h}$.

**If $h > g$, then $a(n+1)$ has more digits.** As $\binom{q+h}{h}$ increases with $h$ and $h \ge g+1$,
$$\frac{a(n+1)}{a(n)} \ \ge\ \frac{\binom{q+g+1}{g+1}}{\binom{q}{g}} \ \ge\ \frac{\binom{q}{g+1}}{\binom{q}{g}} = \frac{q-g}{g+1} = \frac{p_n}{g+1}.$$
Dusart (2010) proved there is a prime in $\big(x,\ x(1 + \tfrac{1}{2\ln^2 x})\big]$ for $x \ge 3275$, so $g \le p_n/(2\ln^2 p_n)$ and $p_n/(g+1) \ge 10$ once $p_n \ge 3275$. Then $a(n+1) \ge 10\,a(n)$. This half holds for every $n$, unconditionally.

**If $h < g$, then $a(n+1) < a(n)$.** Here $h \le g - 1$, so
$$\frac{a(n+1)}{a(n)} \ \le\ \frac{\binom{q+g-1}{g-1}}{\binom{q}{g}} = \frac{g}{q}\prod_{i=1}^{g-1}\frac{q+i}{q-i} \ \le\ \frac{g}{q}\exp\!\Big(\frac{g(g-1)}{q-g+1}\Big),$$
using $\frac{q+i}{q-i} = 1 + \frac{2i}{q-i} \le e^{2i/(q-g+1)}$. Every prime gap below $4\cdot10^{18}$ is at most 1476 (Oliveira e Silva, Herzog and Pardi, Math. Comp. 83 (2014)). For $10^7 \le q < 4\cdot10^{18}$ and $g \le 1476$ the bound is at most $1.5\cdot10^{-4}\cdot e^{0.22} < 1$.

So when $10^7 \le q < 4\cdot10^{18}$, the hypothesis (same digits and $a(n+1) > a(n)$) forces $h = g$. The direct check covers $q < 10^7$. $\square$

## Checks and limits

- The proof uses two published results (Dusart's prime interval, the maximal-gap table to $4\cdot10^{18}$) that I didn't re-derive. Not checked in Lean.
- `m.c` treats a case as ambiguous when a $\log_{10}$ value is within $10^{-9}$ of an integer or of the other value; only $n = 1, 2$ came up.
