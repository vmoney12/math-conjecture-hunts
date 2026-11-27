# A272084 (Zhi-Wei Sun, Apr 2016): a(3013) = 1, missing from the a(n) = 1 list

Status: Nov 27, 2026, 02:44 UTC. The OEIS page was read twice tonight (about 02:34 and 02:37 UTC); the second read was asked specifically and found neither 3013 nor 12052 anywhere on the page (DATA, comments, examples, cross-references), and no verification range, exception or later comment on the conjecture. The b-file (n = 1..10000) was not opened. Nothing posted, nothing sent to the OEIS.

## The claim

The NAME, as the page has it: "Number of ordered ways to write n as x^2 + y^2 + z^2 + w^2 with 4*x^2 + 5*y^2 + 20*z*w a square, where x,y,z,w are nonnegative integers with z < w."

Conjecture (i), as printed: "a(n) > 0 for all n > 0, and a(n) = 1 only for n = 2^k*q (k = 0,1,2,... and q = 1, 3, 7), 4^k*m (k = 0,1,2,... and m = 21, 30, 38, 62, 70, 77, 142, 217, 237, 302, 382, 406, 453, 670)."

No range is attached.

## The counterexample (second part of (i))

$$a(3013) = 1, \qquad 3013 = 23\cdot 131,$$

and 3013 is not of either listed form (it is odd and not 1, 3 or 7, and not one of the m values). The one representation is

$$3013 = 22^2 + 48^2 + 0^2 + 15^2, \qquad 4\cdot 22^2 + 5\cdot 48^2 + 20\cdot 0\cdot 15 = 13456 = 116^2,$$

with $z = 0 < w = 15$.

Up to $10^6$ the values with $a(n) = 1$ that are not on the list are exactly

$$3013,\ 12052,\ 48208,\ 192832,\ 771328 \quad (= 4^k\cdot 3013,\ k = 0,\dots,4),$$

so the list seems to be missing $m = 3013$. Every listed value does have $a(n) = 1$ (158 values with $a(n) = 1$ up to $10^6$), and no $n \le 10^6$ has $a(n) = 0$, so the first part of (i) holds there.

Parts (ii) to (iv) of the same entry (four triples with $ax^2 + by^2 + czw$, $(3x+5y)^2 - 24zw$, ten pairs with $ax^2 + byz$, and the three products $(x^2-y^2)(\cdots)$) all hold up to $10^5$.

## How it was checked

1. `t.c` (C, OpenMP): saturating counts over all $(x, y, z, w)$ with $z < w$. Reproduces the page's DATA for $n = 1..100$ exactly. Run `./t 1000000` (`r1e6.out`).
2. `v2.py` (Python, exact integers): an independent count of $a(n)$ for all $n \le 13000$ (`v2.out`): no zeros, and the only $a(n) = 1$ values off the list are 3013 and 12052.
3. `v.py` (Python): lists every representation of 3012, 3013, 3014 and 12052 (`v.out`): 3013 has exactly one, (22, 48, 0, 15).
4. `c.gp` (PARI/GP, `issquare`): $a(3013) = 1$ with the same representation (`c.out`).

The C, Python and PARI programs share no code.
