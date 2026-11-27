# A302984 (Zhi-Wei Sun, Apr 16 2018): counterexamples to its conjecture

Status: Nov 26, 2026 (20:11 UTC). A current copy of the page was read at about 20:10 UTC (footer "Last modified November 26 15:10 EST 2026"). It states the conjecture as open, verified for n = 6..10^9, with no comment reporting a counterexample.

## The claim

a(n) counts representations $n = x^2 + 2y^2 + 2^z + 5\cdot 2^w$ with $x, y, z, w \ge 0$.

Conjecture (OEIS COMMENTS): a(n) > 0 for all n > 5. The page says it was verified for n = 6..10^9.

## The counterexamples

Between 10^9 and 10^10 exactly four n have a(n) = 0:

| n | power pairs that work for n-1 | for n | for n+1 |
|---|---|---|---|
| 4,375,339,279 | 44 | 0 | 331 |
| 6,285,378,879 | 24 | 0 | 136 |
| 8,525,602,079 | 24 | 0 | 370 |
| 9,731,038,079 | 24 | 0 | 152 |

(The numbers count pairs (z, w) for which $n - 2^z - 5\cdot 2^w$ is $x^2 + 2y^2$, not full representations.) Since a(2n) > 0 whenever a(n) > 0, these zeros do not force zeros at their doubles, and none were checked there.

## How it was checked

Three independent programs, all exact integer arithmetic:

1. `p4.c` (C, OpenMP): bitset of every $x^2 + 2y^2 \le N$, then for each n tests $n - (2^z + 5\cdot 2^w)$ for all 1,052 pairs. Run: `./p4 1 2 1 5 1000000000 10000000000`, output in `p4_1e9_1e10.out`. Its first 30 terms match the OEIS DATA exactly. (An earlier run, n = 1..10^9, found no zero beyond n = 5, matching the page.)
2. `v.py` (Python, sympy): uses the fact that $x^2 + 2y^2$ (discriminant −8, class number 1) represents m exactly when every prime $p \equiv 5, 7 \pmod 8$ divides m to an even power; the criterion is first checked against direct search for m < 5000.
3. `c.gp` (PARI/GP): tests each m with PARI's own binary-form solver `qfbsolve(Qfb(1,0,2), m, 3)`, and computes the first 30 terms by direct search (they match the DATA).

Programs 2 and 3 agree on the pair counts for n-1, n, n+1 in all four cases.

Nothing posted, nothing sent to the OEIS.
