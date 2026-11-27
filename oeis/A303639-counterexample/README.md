# A303639 (Zhi-Wei Sun, 2018): a counterexample to its conjecture

Status: Nov 26, 2026, 20:31 UTC. The page was read twice today (about 20:20 and 20:30 UTC). Both times it came back as plain text with no footer, so its date can't be confirmed; it still says the conjecture is verified for n = 2..6·10^8, and no comment mentions a counterexample or the number 800,322,180. A web search for the number found nothing related. Nothing posted, nothing sent to the OEIS.

## The claim

a(n) counts the ways to write n as

$$n = a^2 + b^2 + \binom{2c+1}{c} + \binom{2d+1}{d}, \qquad 0 \le a \le b,\ 0 \le c \le d .$$

The values $\binom{2c+1}{c}$ are A001700: 1, 3, 10, 35, 126, 462, 1716, 6435, 24310, 92378, 352716, 1352078, 5200300, 20058300, 77558760, 300540195, 1166803110, ...

Conjecture (OEIS COMMENTS): a(n) > 0 for all n > 1. Verified on the page for n = 2..6·10^8.

## The counterexample

$$n = 800{,}322{,}180 = 2^2\cdot 3\cdot 5\cdot 7\cdot 19\cdot 100291 .$$

There are 136 pairs $c \le d$ with $\binom{2c+1}{c} + \binom{2d+1}{d} \le n$ (the 16 values up to 300,540,195). For every one of them, $n - \binom{2c+1}{c} - \binom{2d+1}{d}$ is not a sum of two squares. So a(800322180) = 0. It is the only n in 6·10^8..10^10 with no representation.

The neighbours work easily: 800,322,179 has 16 working pairs, 800,322,181 has 20, 800,322,178 has 23, 800,322,182 has 15, 800,322,184 has 28.

## How it was checked

1. `pp.c` (C, OpenMP; terms from `a001700.txt`): bitset of all $a^2 + b^2 \le N$, then for each n tests $n - s$ for the sorted pair sums s. Run: `./pp 1 1 a001700.txt 600000000 10000000000`. It reproduces the page's first 30 terms. Output in `pp_6e8_1e10.out`: one zero, at 800,322,180; every other n up to 10^10 needed at most 139 of the 171 pair sums.
2. `v.py` (Python, sympy): for each pair, decides whether $n - s$ is a sum of two squares by factoring it (every prime $\equiv 3 \pmod 4$ to an even power). It reproduces the first 30 terms by brute force. Result: 0 of 136 pairs (`v.out`).
3. `c.gp` (PARI/GP): for each pair, direct search over $a \le \sqrt{m/2}$ with `issquare(m - a^2)`, no factoring. It reproduces the first 30 terms. Result: 0 of 136 pairs (`c.out`).

The three methods share no code.
