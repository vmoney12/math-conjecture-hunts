# A302982 (Zhi-Wei Sun, Apr 16 2018): counterexamples to its conjecture

Status: Nov 26, 2026 (19:46 UTC). The A302982 page was fetched twice at about 19:44 UTC, but both times the fetch returned an old copy (footer "Last modified February 17 2019"). That copy states the conjecture as open, verified for n = 4..2·10^8, with no comment reporting a counterexample. A current copy of the companion page A302983 (footer Nov 26, 2026) still lists A302982 among "similar conjectures" with no note of a disproof, and a web search for the first counterexample turned up nothing. A check of the live A302982 page is still owed before anything goes public.

## The claim

a(n) counts representations $n = x^2 + 5y^2 + 2^z + 3\cdot 2^w$ with $x, y, z, w \ge 0$.

Conjecture (OEIS COMMENTS): a(n) > 0 for all n > 3. The page says it was verified for n = 4..2·10^8.

## The counterexamples

Below 10^9 the only n > 3 with a(n) = 0 are:

| n | a(n-1) | a(n) | a(n+1) |
|---|---|---|---|
| 558,556,427 | 56 | 0 | 55 |
| 640,123,571 | 52 | 0 | 292 |
| 683,305,451 | 76 | 0 | 66 |

All three are above the page's verified range of 2·10^8. Since a(4n) > 0 whenever a(n) > 0 (multiply a representation by 4), a zero at n does not immediately give zeros elsewhere, but 4n can still fail; that was not checked.

## How it was checked

Three independent programs, all exact integer arithmetic:

1. `p4.c` (C, OpenMP): marks every value of $x^2 + 5y^2 \le N$ in a bitset, then for each n tests $n - (2^z + 3\cdot 2^w)$ against the bitset for all 868 pairs (z, w). Run: `./p4 1 5 1 3 1 1000000000`, output in `a302982_1e9.out`. Its first 30 terms match the OEIS DATA exactly.
2. `v.py` (Python): loops over z, w, y and tests whether the remainder is a perfect square with `isqrt`. Run: `python3 v.py 558556427 640123571 683305451`. Same first 30 terms, same counts for n-1, n, n+1.
3. `c.gp` (PARI/GP): loops over w, z, x and tests whether $(m - x^2)/5$ is an integer square with `issquare`. Output in `c.out`. Same first 30 terms, same counts.

## Still to do

- Read the live A302982 page (the fetch tool only returned a 2019 copy).
- A run to 10^10 is in progress, to count further zeros.
- Nothing posted, nothing sent to the OEIS.

## Update, Nov 26 20:12 UTC: run to 10^10

`./p4 1 5 1 3 1 10000000000` (output in `p4_1e10.out`) finds 57 values of n > 3 with a(n) = 0 below 10^10, the three above included. Python (`v.py`) independently confirmed three more of them: 1,019,139,947 (neighbours 92, 75), 1,046,891,187 (35, 703) and 9,648,566,891 (64, 34). The other 51 rest on p4.c alone.
