# A262959 (Zhi-Wei Sun, Oct 2015): 9052 and 11808 break conjecture (i)

Status: Nov 27, 2026, 01:46 UTC. The OEIS page was read twice tonight (about 01:44 and 01:46 UTC); the second read was asked specifically and found no mention of 9052 or 11808, and no exception, range or later comment on part (i). A web search for the sequence with 9052 found nothing related. The b-file was not opened. Nothing posted, nothing sent to the OEIS.

## The claim

A262959 lists the positive integers that cannot be written as

$$n = x^4 + y^2 + \frac{z(z+1)}{2}, \qquad x, y \ge 0,\ z \ge 1.$$

The page's COMMENTS read:

"Conjecture: (i) Each term is congruent to one of 3, 4, 5, 9 modulo 10."

"(ii) a(n+1) - a(n) > 4 for all n > 0."

No range or exception is attached to either part.

## The counterexample to (i)

$$a(99) = 9052 \equiv 2 \pmod{10}, \qquad a(117) = 11808 \equiv 8 \pmod{10}.$$

Neither number has a representation $x^4 + y^2 + z(z+1)/2$ with $z \ge 1$. They are the only two terms up to $10^7$ outside the classes 3, 4, 5, 9 (703 terms in all; see `r1e7.out`).

A note on how this could have been missed: the entry's own comment says $a(139) - a(138) = 18089 - 18084 = 5$, and our list gives exactly those values at those indices only because 9052 and 11808 are counted. So Sun's own list very likely contains both numbers; the statement of (i) seems to have been read off the 50 terms shown as DATA, which stop at 4114. This makes it a slip in the stated conjecture rather than a deep miss, but the page as it stands asserts (i) for all terms.

Part (ii) holds to $10^7$ (smallest gap 5); a run to $10^{10}$ is in progress.

## How it was checked

1. `t.c` (C, OpenMP): bitmap of $\{y^2 + z(z+1)/2 : y \ge 0, z \ge 1\}$, then a word-level test of every shift $x^4$. Run `./t 10000000` (`r1e7.out`): reproduces the page's 50 DATA terms and its $a(138) = 18084$, $a(139) = 18089$; the only terms not $\equiv 3, 4, 5, 9 \pmod{10}$ are 9052 and 11808.
2. `v.py` (Python, direct definition with exact integer square-root tests of $8m+1$), all $n \le 20000$ (`v.out`): 144 terms, the same two failures at the same indices.
3. `c.gp` (PARI/GP, `issquare(8m+1)` and `sqrtint`), all $n \le 20000$ (`c.out`): the same.

The three programs share no code.
